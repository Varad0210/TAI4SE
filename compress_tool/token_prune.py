"""Prune the tokens of a repository view to a token budget with LLMLingua-2. Path lines stay.

The input is a view of file blocks, as file_signature and bm25_prefilter write them:
an unindented path line, then indented rows. The tool keeps every path line as it
is. It compresses only the rows of each file with LLMLingua-2: a token classifier
gives each word a probability to keep, and LLMLingua-2 keeps the most probable words.

    input  (40K tokens)                    output (10K tokens)
    django/db/models/deletion.py           django/db/models/deletion.py
      class Collector:                       Collector
        def add(self, objs, source=None):    add(self source=None):

Settings:
    - Each file body is one LLMLingua-2 context. The context-level filter is off,
      so no file is removed and the file order stays.
    - Newline is a forced token, so row breaks mostly stay. LLMLingua-2 removes the
      leading spaces, so the tool indents every pruned row by two spaces. The nesting
      of classes and methods is lost.
    - The tool sets the LLMLingua-2 rate, counts the full text with tiktoken, and
      corrects the rate until the text fits max_tokens (at most max_attempts calls).
      After one text over and one text under the budget, it interpolates the rate.

If the input fits max_tokens, the tool returns it unchanged. If the path lines alone
do not fit, the tool removes the last files first (this does not occur at our budgets).

The model was trained on meeting transcripts (MeetingBank), not on code.

Python API:
    from token_prune import load_compressor, prune_view
    result = prune_view(view_text, max_tokens=10000, compressor=load_compressor())
"""

from dataclasses import dataclass
from typing import Callable, List, Optional, Tuple

try:
    from ._common import CompressionResult, tiktoken_token_count
except ImportError:
    from _common import CompressionResult, tiktoken_token_count

DEFAULT_MODEL = "microsoft/llmlingua-2-xlm-roberta-large-meetingbank"
INDENT = "  "
FORCE_TOKENS = ["\n"]
MIN_RATE = 0.01


@dataclass
class PruneResult(CompressionResult):
    """A result with the input size and the rate that LLMLingua-2 used."""

    input_tokens: int = 0
    path_tokens: int = 0       # tokens of the path lines alone
    pruned: bool = False       # False if the input already fit
    rate: float = 1.0          # LLMLingua-2 rate of the returned text
    ratio: float = 1.0         # input_tokens / token_count
    attempts: int = 0          # LLMLingua-2 calls
    dropped_files: int = 0     # files removed because the path lines alone were over budget
    rows_removed_all: bool = False  # no rate fit, so the output is the path lines only


def load_compressor(model_name: str = DEFAULT_MODEL, device: str = "cuda"):
    from llmlingua import PromptCompressor  # heavy import: only when pruning is needed
    return PromptCompressor(model_name=model_name, use_llmlingua2=True, device_map=device)


def split_blocks(text: str) -> List[Tuple[str, List[str]]]:
    """Return (path line, rows) for each file block. A block starts at an unindented line."""
    blocks: List[Tuple[str, List[str]]] = []
    for line in text.splitlines():
        if line and not line[0].isspace():
            blocks.append((line, []))
        elif blocks:
            blocks[-1][1].append(line)
    return blocks


def _render(paths: List[str], bodies: List[str]) -> str:
    lines: List[str] = []
    for path, body in zip(paths, bodies):
        lines.append(path)
        lines.extend(INDENT + row.strip() for row in body.split("\n") if row.strip())
    return "\n".join(lines)


def prune_view(
    text: str,
    max_tokens: int,
    compressor=None,
    token_counter: Callable[[str], int] = tiktoken_token_count,
    max_attempts: int = 6,
    tolerance: float = 0.03,
) -> PruneResult:
    """Return the view with pruned rows that fits max_tokens.

    The tool stops when the text is in [max_tokens * (1 - tolerance), max_tokens].
    Otherwise it returns the largest text that fits.
    """
    input_tokens = token_counter(text)
    if input_tokens <= max_tokens:
        return PruneResult(text=text, token_count=input_tokens, over_budget=False,
                           file_count=len(split_blocks(text)), excluded_test_files=0,
                           input_tokens=input_tokens)
    blocks = split_blocks(text)
    paths = [path for path, _ in blocks]
    bodies = ["\n".join(rows) for _, rows in blocks]
    dropped = 0
    while paths and token_counter("\n".join(paths)) > max_tokens:
        paths.pop()
        bodies.pop()
        dropped += 1
    path_tokens = token_counter("\n".join(paths))
    with_rows = [i for i, body in enumerate(bodies) if body.strip()]
    row_tokens = token_counter("\n".join(bodies[i] for i in with_rows))
    target = max_tokens - path_tokens
    if compressor is None:
        compressor = load_compressor()

    best: Optional[Tuple[str, int, float]] = None
    under: Optional[Tuple[float, int]] = None   # (rate, tokens) of the best text that fits
    over: Optional[Tuple[float, int]] = None    # (rate, tokens) of the smallest text over the budget
    goal = max_tokens * (1 - tolerance / 2)
    rate = min(1.0, max(MIN_RATE, target / max(row_tokens, 1) * 0.95))
    attempts = 0
    for attempts in range(1, max_attempts + 1):
        out = compressor.compress_prompt([bodies[i] for i in with_rows], rate=rate,
                                         force_tokens=FORCE_TOKENS, drop_consecutive=True,
                                         use_context_level_filter=False)
        pruned = out["compressed_prompt_list"]
        if len(pruned) != len(with_rows):
            raise RuntimeError(f"LLMLingua-2 gave {len(pruned)} contexts for {len(with_rows)} inputs")
        new_bodies = list(bodies)
        for i, body in zip(with_rows, pruned):
            new_bodies[i] = body
        candidate = _render(paths, new_bodies)
        n = token_counter(candidate)
        if n <= max_tokens and (best is None or n > best[1]):
            best = (candidate, n, rate)
        if max_tokens * (1 - tolerance) <= n <= max_tokens:
            break
        if n <= max_tokens:
            under = (rate, n) if under is None or n > under[1] else under
        else:
            over = (rate, n) if over is None or n < over[1] else over
        if under and over and over[1] > under[1]:
            # Interpolate between the two closest points around the goal.
            rate = under[0] + (goal - under[1]) * (over[0] - under[0]) / (over[1] - under[1])
        else:
            # Scale the rate by the error in the row tokens. Aim a little low when over.
            rows_now = max(n - path_tokens, 1)
            rate = rate * (goal - path_tokens) / rows_now * (0.98 if n > max_tokens else 1.0)
        rate = min(1.0, max(MIN_RATE, rate))

    rows_removed_all = best is None
    if best is None:
        candidate = "\n".join(paths)
        best = (candidate, token_counter(candidate), 0.0)
    final, n, used_rate = best
    return PruneResult(
        text=final,
        token_count=n,
        over_budget=n > max_tokens,
        file_count=len(paths),
        excluded_test_files=0,
        input_tokens=input_tokens,
        path_tokens=path_tokens,
        pruned=True,
        rate=round(used_rate, 4),
        ratio=round(input_tokens / max(n, 1), 3),
        attempts=attempts,
        dropped_files=dropped,
        rows_removed_all=rows_removed_all,
    )
