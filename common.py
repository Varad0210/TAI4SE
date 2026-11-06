"""
Shared fault-localization logic for the SWE-bench / AIFaultBench experiment.

The whole point of this file: ONE definition of ground truth, ONE definition of
a prediction, ONE set of metrics -- used identically by both benchmarks. If the
group adopts this contract, everyone's numbers are comparable.

Nothing here needs the OpenHands SDK, a GPU, or a network. It is pure text
processing, so you can unit-test it on the plane.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Any, Iterable


# --------------------------------------------------------------------------
# 1. The prompt. Frozen, identical across both benchmarks.
# --------------------------------------------------------------------------

PROMPT_TEMPLATE = """There is a bug in the repository at {repo_dir}.

<bug_report>
{bug_report}
</bug_report>
{repro_section}
Your task has two parts:

1. LOCATE the fault -- find the specific file(s), function(s) and line(s)
   responsible for the reported behaviour.
2. FIX it by editing the source.

Before you finish, you MUST write the file {report_path} containing exactly
this JSON structure and nothing else:

{{
  "locations": [
    {{
      "file": "path/relative/to/repo/root.py",
      "function": "function_or_method_name_or_null",
      "start_line": 120,
      "end_line": 134,
      "confidence": 0.9
    }}
  ],
  "reasoning": "One short paragraph explaining why you believe this is the fault."
}}

Rules for the report:
- List locations most-likely-first. At most 5.
- Paths must be relative to the repository root, not absolute.
- Line numbers refer to the file AS IT IS NOW, before your fix.
- Write this file even if you are unsure, and even if you could not
  produce a working fix. An uncertain report is far more useful than none.
"""

REPRO_SECTION = """
You can reproduce the failure by running:

    {repro_cmd}

Current output of that command:

<repro_output>
{repro_output}
</repro_output>
"""

REPORT_FILENAME = "fault_report.json"


def build_prompt(
    repo_dir: str,
    bug_report: str,
    report_path: str,
    repro_cmd: str | None = None,
    repro_output: str | None = None,
    max_report_chars: int = 12000,
    max_repro_chars: int = 4000,
) -> str:
    """Render the shared prompt.

    Truncation matters on a 14B model with a 32k context: a 60k-character
    issue body will push the system prompt and tool schemas out of the window
    before the agent takes its first action.
    """
    bug_report = _truncate_middle(bug_report.strip(), max_report_chars)

    repro_section = ""
    if repro_cmd:
        repro_section = REPRO_SECTION.format(
            repro_cmd=repro_cmd,
            repro_output=_truncate_middle((repro_output or "").strip(), max_repro_chars),
        )

    return PROMPT_TEMPLATE.format(
        repo_dir=repo_dir,
        bug_report=bug_report,
        repro_section=repro_section,
        report_path=report_path,
    )


def _truncate_middle(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    head = limit // 2
    tail = limit - head
    return f"{text[:head]}\n\n... [{len(text) - limit} characters elided] ...\n\n{text[-tail:]}"


# --------------------------------------------------------------------------
# 2. Locations
# --------------------------------------------------------------------------

@dataclass(frozen=True)
class Location:
    """A span of lines in one file, in the PRE-fix version of the code."""
    file: str
    start_line: int
    end_line: int
    function: str | None = None

    def overlaps(self, other: "Location", tolerance: int = 0) -> bool:
        if not paths_match(self.file, other.file):
            return False
        return (
            self.start_line - tolerance <= other.end_line
            and other.start_line - tolerance <= self.end_line
        )


def paths_match(a: str, b: str) -> bool:
    """Do two paths refer to the same file?

    Exact match after normalisation, or one is a segment-boundary suffix of
    the other. The suffix rule exists because the same file legitimately
    appears with different prefixes depending on where it came from:
    gold patches use repo-relative paths, agents sometimes emit absolute
    container paths, and workspace layouts differ between benchmarks.

    This is deliberately lenient -- "utils.py" would match "a/b/utils.py".
    In practice agents emit full relative paths, and being lenient here is
    much safer than the alternative, which is silently scoring a correct
    answer as a miss because of a directory prefix.
    """
    pa, pb = norm_path(a), norm_path(b)
    if not pa or not pb:
        return False
    if pa == pb:
        return True
    sa, sb = pa.split("/"), pb.split("/")
    short, long_ = (sa, sb) if len(sa) <= len(sb) else (sb, sa)
    return long_[-len(short):] == short


def norm_path(p: str) -> str:
    """Normalise a path so agent output and gold labels compare equal.

    Handles: leading './', leading 'a/' or 'b/' from diffs, absolute paths
    that include the container workspace prefix, and Windows separators.
    """
    p = (p or "").strip().replace("\\", "/")
    for prefix in ("a/", "b/"):
        if p.startswith(prefix):
            p = p[len(prefix):]
    while p.startswith("./"):
        p = p[2:]
    # Absolute container paths -> drop everything up to and including the repo dir.
    for marker in ("/workspace/", "/testbed/", "/repo/"):
        if marker in p:
            p = p.split(marker, 1)[1]
            # the first segment may be the repo name itself; keep it, callers
            # can strip with strip_repo_prefix if needed
    return p.lstrip("/")


def strip_repo_prefix(p: str, repo_name: str) -> str:
    p = norm_path(p)
    if repo_name and p.startswith(repo_name + "/"):
        p = p[len(repo_name) + 1:]
    return p


# --------------------------------------------------------------------------
# 3. Ground truth: parse a unified diff into PRE-fix line spans
# --------------------------------------------------------------------------

_HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


def parse_patch_locations(patch: str, context_slack: int = 0) -> list[Location]:
    """Extract the lines of the ORIGINAL file that a patch modifies.

    We use the '-' side of each hunk deliberately: the agent is localising in
    the buggy code, so ground truth must be expressed in buggy-file coordinates.

    Pure additions (a hunk that only adds lines) get a zero-width span at the
    insertion point, widened by `context_slack`, because "the fault is here but
    the fix is to add something" is common.
    """
    locations: list[Location] = []
    current_file: str | None = None
    old_line = 0
    hunk_touched: list[int] = []

    def flush() -> None:
        nonlocal hunk_touched
        if current_file and hunk_touched:
            locations.append(
                Location(
                    file=current_file,
                    start_line=max(1, min(hunk_touched) - context_slack),
                    end_line=max(hunk_touched) + context_slack,
                )
            )
        hunk_touched = []

    for line in patch.splitlines():
        if line.startswith("--- "):
            continue
        if line.startswith("+++ "):
            flush()
            path = line[4:].strip().split("\t")[0]
            current_file = None if path == "/dev/null" else norm_path(path)
            continue

        m = _HUNK_RE.match(line)
        if m:
            flush()
            old_line = int(m.group(1))
            continue

        if current_file is None:
            continue

        if line.startswith("-") and not line.startswith("---"):
            hunk_touched.append(old_line)
            old_line += 1
        elif line.startswith("+") and not line.startswith("+++"):
            # insertion: blame the line it is inserted before/after
            hunk_touched.append(max(1, old_line - 1 if old_line > 1 else 1))
        elif line.startswith(" ") or line == "":
            old_line += 1
        # '\ No newline at end of file' and anything else: ignore

    flush()
    return _merge_adjacent(locations)


def _merge_adjacent(locs: list[Location], gap: int = 3) -> list[Location]:
    """Merge spans in the same file that are within `gap` lines of each other."""
    by_file: dict[str, list[Location]] = {}
    for loc in locs:
        by_file.setdefault(loc.file, []).append(loc)

    merged: list[Location] = []
    for f, group in by_file.items():
        group.sort(key=lambda x: x.start_line)
        cur = group[0]
        for nxt in group[1:]:
            if nxt.start_line <= cur.end_line + gap:
                cur = Location(f, cur.start_line, max(cur.end_line, nxt.end_line))
            else:
                merged.append(cur)
                cur = nxt
        merged.append(cur)
    return merged


# --------------------------------------------------------------------------
# 4. Predictions: two extraction modes
# --------------------------------------------------------------------------

def predictions_from_report(raw: str | None, repo_name: str = "") -> tuple[list[Location], str | None]:
    """Mode (a) EXPLICIT -- parse the agent's fault_report.json.

    Returns (locations, parse_error). A 14B model will produce malformed JSON
    a fair fraction of the time; we record HOW it failed rather than silently
    scoring zero, because 'could not emit valid JSON' and 'looked in the wrong
    file' are completely different failure modes.
    """
    if not raw or not raw.strip():
        return [], "missing"

    text = raw.strip()
    # Models love to wrap JSON in markdown fences despite instructions.
    fence = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if fence:
        text = fence.group(1).strip()
    # Or emit prose before the object.
    if not text.startswith("{"):
        brace = text.find("{")
        if brace >= 0:
            text = text[brace:]

    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        return [], f"invalid_json: {e.msg} at pos {e.pos}"

    if not isinstance(data, dict) or "locations" not in data:
        return [], "no_locations_key"

    out: list[Location] = []
    for item in data.get("locations") or []:
        if not isinstance(item, dict):
            continue
        f = item.get("file")
        if not f:
            continue
        try:
            start = int(item.get("start_line") or 1)
            end = int(item.get("end_line") or start)
        except (TypeError, ValueError):
            start, end = 1, 1
        if end < start:
            start, end = end, start
        out.append(
            Location(
                file=strip_repo_prefix(str(f), repo_name),
                start_line=start,
                end_line=end,
                function=item.get("function") or None,
            )
        )
    if not out:
        return [], "empty_locations"
    return out, None


def predictions_from_diff(diff: str | None, repo_name: str = "") -> list[Location]:
    """Mode (b) IMPLICIT -- where did the agent actually edit?

    Scored regardless of whether the edit is a correct fix. This is the number
    that usually survives when the model cannot emit valid JSON.
    """
    if not diff or not diff.strip():
        return []
    locs = parse_patch_locations(diff)
    return [
        Location(strip_repo_prefix(l.file, repo_name), l.start_line, l.end_line, l.function)
        for l in locs
        if not _is_noise_path(l.file)
    ]


_NOISE_SUBSTRINGS = (".pyc", "__pycache__", ".orig", ".rej", ".log")


def _is_noise_path(p: str) -> bool:
    """Exclude the agent's own artefacts and test files from IMPLICIT predictions.

    Test files are excluded because an agent that adds a regression test has
    not thereby localised the fault. Note SWE-bench gold patches are already
    source-only (test changes live in `test_patch`), so this keeps both sides
    consistent.
    """
    p = norm_path(p)
    base = p.rsplit("/", 1)[-1]
    if base == REPORT_FILENAME:
        return True
    if any(tok in p for tok in _NOISE_SUBSTRINGS):
        return True
    if base.startswith("test_") or base.endswith("_test.py") or base.endswith("_tests.py"):
        return True
    if "/tests/" in f"/{p}" or "/testing/" in f"/{p}":
        return True
    return False


# --------------------------------------------------------------------------
# 5. Metrics
# --------------------------------------------------------------------------

def score(
    gold: list[Location],
    pred: list[Location],
    line_tolerance: int = 5,
    ks: Iterable[int] = (1, 3, 5),
) -> dict[str, Any]:
    """Compute the shared FL metrics for one instance.

    file_acc@k   -- is ANY gold file in the top-k predicted files?
    file_all@k   -- are ALL gold files in the top-k predicted files?
    line_acc@k   -- does any top-k prediction overlap a gold span (+/- tolerance)?
    mrr_file     -- reciprocal rank of the first correct file.
    """
    gold_files = sorted({norm_path(g.file) for g in gold})
    # dedupe predicted files preserving rank order
    pred_files: list[str] = []
    for p in pred:
        f = norm_path(p.file)
        if not any(paths_match(f, seen) for seen in pred_files):
            pred_files.append(f)

    out: dict[str, Any] = {
        "n_gold_locations": len(gold),
        "n_gold_files": len(gold_files),
        "n_pred_locations": len(pred),
        "n_pred_files": len(pred_files),
        "gold_files": gold_files,
        "pred_files": pred_files,
    }

    for k in ks:
        topk = pred_files[:k]
        out[f"file_acc@{k}"] = any(
            paths_match(p, g) for p in topk for g in gold_files
        )
        out[f"file_all@{k}"] = bool(gold_files) and all(
            any(paths_match(p, g) for p in topk) for g in gold_files
        )
        out[f"line_acc@{k}"] = any(
            p.overlaps(g, line_tolerance) for p in pred[:k] for g in gold
        )

    rr = 0.0
    for i, f in enumerate(pred_files, start=1):
        if any(paths_match(f, g) for g in gold_files):
            rr = 1.0 / i
            break
    out["mrr_file"] = rr
    return out


# --------------------------------------------------------------------------
# 6. The per-instance record everyone writes
# --------------------------------------------------------------------------

@dataclass
class Record:
    """One row of the results table. Same schema for both benchmarks."""
    instance_id: str
    benchmark: str                     # "swebench" | "aifaultbench"
    model: str
    scaffold: str = "openhands-sdk"

    # outcome
    terminated_reason: str = "unknown"  # finish | max_iter | error | timeout
    error: str | None = None

    # trajectory
    n_turns: int = 0
    n_tool_calls: int = 0
    tool_calls_by_name: dict[str, int] = field(default_factory=dict)
    tokens_in: int = 0
    tokens_out: int = 0
    wall_clock_s: float = 0.0

    # FL-specific trajectory signals -- the interesting ones
    gold_file_ever_opened: bool = False
    turn_gold_file_first_opened: int | None = None
    n_distinct_files_touched: int = 0

    # predictions
    report_raw: str | None = None
    report_parse_error: str | None = None
    diff_raw: str | None = None

    # scores (filled by score_fl.py)
    explicit: dict[str, Any] = field(default_factory=dict)
    implicit: dict[str, Any] = field(default_factory=dict)

    # task success, if the benchmark can tell us
    tests_pass: bool | None = None

    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2, default=str)


def load_records(path: str | Path) -> list[Record]:
    p = Path(path)
    files = sorted(p.glob("*.json")) if p.is_dir() else [p]
    out = []
    for f in files:
        if f.name.startswith("summary"):
            continue
        try:
            d = json.loads(f.read_text())
        except json.JSONDecodeError:
            continue
        if not isinstance(d, dict) or "instance_id" not in d:
            continue
        known = {k: v for k, v in d.items() if k in Record.__dataclass_fields__}
        out.append(Record(**known))
    return out
