"""Rank repository files against an issue with BM25 and pass only the top files.

The ranking indexes the path and the full content of each file. The two
prefilters use the same ranking and differ only in their output form:

    bm25_file_paths       one path on each line
    bm25_file_signatures  each path with its class and function signatures

Each prefilter passes the top k files in rank order. If the top k files are over
max_tokens, it removes the lowest-ranked files until the text fits. It removes
complete files only, so a file is never cut at the middle.

The caller must check out the repository at the commit under study. The tool
only reads files. It never imports or runs repository code.

Python API:
    from bm25_prefilter import bm25_file_signatures
    result = bm25_file_signatures(issue_text, "/path/to/repo", k=30, max_tokens=10000)
    print(result.text)

Command line:
    python bm25_prefilter.py /path/to/repo --issue-file issue.txt --form signature
"""

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterator, List, Optional, Sequence, Tuple

from rank_bm25 import BM25Okapi

try:
    from ._common import (DEFAULT_GLOBS, CompressionResult, add_common_arguments,
                          tiktoken_token_count, make_result, print_result, select_files)
    from .file_signature import _render_file
except ImportError:
    from _common import (DEFAULT_GLOBS, CompressionResult, add_common_arguments,
                         tiktoken_token_count, make_result, print_result, select_files)
    from file_signature import _render_file

DEFAULT_K = 100
DEFAULT_MAX_TOKENS = 10_000

# Standard Okapi BM25 values.
BM25_K1 = 1.5
BM25_B = 0.75

_WORD = re.compile(r"\w+")
_WORD_PART = re.compile(r"[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+|[A-Z]+|\d+")


@dataclass
class RankedFile:
    path: str
    score: float


@dataclass
class PrefilterResult(CompressionResult):
    """A result with the passed files in rank order."""

    selected_paths: List[str] = field(default_factory=list)
    ranked_file_count: int = 0
    dropped_for_budget: int = 0


def tokenize_text(text: str) -> Iterator[str]:
    """Return lowercase tokens, with the full identifier and each of its parts.

    getUserName gives getusername, get, user and name.
    get_user gives get_user, get and user.
    """
    for match in _WORD.finditer(text):
        word = match.group()
        full = word.lower()
        yield full
        parts = _WORD_PART.findall(word)
        if len(parts) > 1 or (parts and parts[0].lower() != full):
            for part in parts:
                yield part.lower()


def rank_files(
    issue_text: str,
    repo_root,
    include_globs: Sequence[str] = DEFAULT_GLOBS,
    include_tests: bool = False,
) -> Tuple[Path, List[RankedFile], int, List[str]]:
    """Rank all selected files, best match first.

    Return the root, the ranked files, the excluded test count and the warnings.
    Files with equal scores are in path order, so the ranking is stable.
    """
    query = list(tokenize_text(issue_text))
    if not query:
        raise ValueError("issue_text has no searchable tokens")

    root, paths, excluded = select_files(repo_root, include_globs, include_tests)
    warnings: List[str] = []
    if not paths:
        return root, [], excluded, warnings

    corpus = [_document_tokens(root / rel_path, rel_path, warnings) for rel_path in paths]
    scores = BM25Okapi(corpus, k1=BM25_K1, b=BM25_B).get_scores(query)
    ranked = [RankedFile(rel_path, float(score)) for rel_path, score in zip(paths, scores)]
    ranked.sort(key=lambda item: (-item.score, item.path))
    return root, ranked, excluded, warnings


def bm25_file_paths(
    issue_text: str,
    repo_root,
    k: int = DEFAULT_K,
    max_tokens: int = DEFAULT_MAX_TOKENS,
    include_globs: Sequence[str] = DEFAULT_GLOBS,
    include_tests: bool = False,
    token_counter: Callable[[str], int] = tiktoken_token_count,
) -> PrefilterResult:
    """Return the paths of the top k files that fit max_tokens."""
    return _prefilter(issue_text, repo_root, False, k, max_tokens,
                      include_globs, include_tests, token_counter)


def bm25_file_signatures(
    issue_text: str,
    repo_root,
    k: int = DEFAULT_K,
    max_tokens: int = DEFAULT_MAX_TOKENS,
    include_globs: Sequence[str] = DEFAULT_GLOBS,
    include_tests: bool = False,
    token_counter: Callable[[str], int] = tiktoken_token_count,
) -> PrefilterResult:
    """Return the paths and signatures of the top k files that fit max_tokens."""
    return _prefilter(issue_text, repo_root, True, k, max_tokens,
                      include_globs, include_tests, token_counter)


def _prefilter(
    issue_text: str,
    repo_root,
    with_signatures: bool,
    k: int,
    max_tokens: int,
    include_globs: Sequence[str],
    include_tests: bool,
    token_counter: Callable[[str], int],
) -> PrefilterResult:
    if k < 1:
        raise ValueError(f"k must be at least 1, got {k}")
    if max_tokens < 1:
        raise ValueError(f"max_tokens must be at least 1, got {max_tokens}")

    root, ranked, excluded, warnings = rank_files(
        issue_text, repo_root, include_globs, include_tests)
    candidates = ranked[:k]

    lines: List[str] = []
    selected: List[str] = []
    for candidate in candidates:
        file_warnings: List[str] = []
        file_lines = [candidate.path]
        if with_signatures and candidate.path.endswith(".py"):
            file_lines.extend(_render_file(root / candidate.path, candidate.path, file_warnings))
        # Stop at the first file that does not fit, so the output stays a rank prefix.
        if token_counter("\n".join(lines + file_lines)) > max_tokens:
            break
        lines.extend(file_lines)
        selected.append(candidate.path)
        warnings.extend(file_warnings)

    dropped = len(candidates) - len(selected)
    if candidates and not selected:
        warnings.append(f"no file passed: rank 1 file is over max_tokens={max_tokens}")

    base = make_result(lines, len(selected), excluded, warnings, max_tokens, token_counter)
    return PrefilterResult(
        text=base.text,
        token_count=base.token_count,
        over_budget=base.over_budget,
        file_count=base.file_count,
        excluded_test_files=base.excluded_test_files,
        warnings=base.warnings,
        selected_paths=selected,
        ranked_file_count=len(ranked),
        dropped_for_budget=dropped,
    )


def _document_tokens(path: Path, rel_path: str, warnings: List[str]) -> List[str]:
    """Return the tokens of the path and the content of one file.

    If the file does not open, the path is the complete document and the tool
    records a warning.
    """
    try:
        content = path.read_bytes().decode("utf-8", errors="replace")
    except OSError as error:
        warnings.append(f"{rel_path}: path only in index, read failed: {error}")
        content = ""
    return [*tokenize_text(rel_path), *tokenize_text(content)]


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Print the top BM25 files for an issue.")
    add_common_arguments(parser)
    parser.set_defaults(max_tokens=DEFAULT_MAX_TOKENS)
    issue = parser.add_mutually_exclusive_group(required=True)
    issue.add_argument("--issue", help="issue text")
    issue.add_argument("--issue-file", help="file that holds the issue text")
    parser.add_argument("--form", choices=("path", "signature"), required=True)
    parser.add_argument("--k", type=int, default=DEFAULT_K)
    args = parser.parse_args(argv)

    issue_text = args.issue
    if args.issue_file is not None:
        issue_text = Path(args.issue_file).read_text(encoding="utf-8", errors="replace")

    prefilter = bm25_file_paths if args.form == "path" else bm25_file_signatures
    result = prefilter(
        issue_text,
        args.repo_root,
        k=args.k,
        max_tokens=args.max_tokens,
        include_globs=args.include_globs or DEFAULT_GLOBS,
        include_tests=args.include_tests,
    )
    print_result(result)
    print(
        f"ranked_files={result.ranked_file_count} k={args.k} "
        f"dropped_for_budget={result.dropped_for_budget}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
