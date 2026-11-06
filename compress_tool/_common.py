"""File selection and result handling shared by the compression tools.

Both tools use this code, so each condition in an experiment sees the same files.
"""

import fnmatch
import os
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Callable, Iterable, List, Optional, Sequence, Tuple

import tiktoken

DEFAULT_GLOBS = ("*.py",)
TOKEN_ENCODING = "o200k_base"

# Hidden directories are also skipped. See _walk_files.
SKIPPED_DIRS = {"__pycache__", "node_modules", "venv", "env"}

# Only "tests" counts as a test directory. "test" and "testing" stay in the
# view because they can hold source code, such as django/test/ and
# sympy/testing/. A fault can be in those files.
TEST_DIRS = {"tests"}
TEST_FILE_PATTERNS = ("test_*.py", "*_test.py", "conftest.py")


def approximate_token_count(text: str) -> int:
    """Estimate tokens as one token for each 4 characters."""
    return (len(text) + 3) // 4


@lru_cache(maxsize=1)
def _token_encoding() -> tiktoken.Encoding:
    # The first use downloads the encoding if it is not in the tiktoken cache.
    return tiktoken.get_encoding(TOKEN_ENCODING)


def tiktoken_token_count(text: str) -> int:
    """Count tokens with TOKEN_ENCODING.

    Repository text can hold strings such as "<|endoftext|>". The count treats
    these strings as usual text, so they do not cause an error.
    """
    return len(_token_encoding().encode(text, disallowed_special=()))


@dataclass
class CompressionResult:
    text: str
    token_count: int
    over_budget: bool
    file_count: int
    excluded_test_files: int
    warnings: List[str] = field(default_factory=list)


def select_files(
    repo_root,
    include_globs: Sequence[str] = DEFAULT_GLOBS,
    include_tests: bool = False,
) -> Tuple[Path, List[str], int]:
    """Return the root, the selected relative paths and the excluded test count.

    In include_globs, "*" also matches "/".
    """
    root = Path(repo_root)
    if not root.is_dir():
        raise NotADirectoryError(f"repo_root is not a directory: {root}")

    selected: List[str] = []
    excluded_test_files = 0
    for rel_path in _walk_files(root):
        if not _matches_any(rel_path, include_globs):
            continue
        if not include_tests and _is_test_file(rel_path):
            excluded_test_files += 1
            continue
        selected.append(rel_path)
    return root, selected, excluded_test_files


def make_result(
    lines: Sequence[str],
    file_count: int,
    excluded_test_files: int,
    warnings: List[str],
    max_tokens: Optional[int],
    token_counter: Callable[[str], int],
) -> CompressionResult:
    """Build a result. The text is never cut, because a cut can remove the fault location."""
    text = "\n".join(lines)
    token_count = token_counter(text)
    return CompressionResult(
        text=text,
        token_count=token_count,
        over_budget=max_tokens is not None and token_count > max_tokens,
        file_count=file_count,
        excluded_test_files=excluded_test_files,
        warnings=warnings,
    )


def add_common_arguments(parser) -> None:
    parser.add_argument("repo_root")
    parser.add_argument("--include-glob", action="append", dest="include_globs")
    parser.add_argument("--include-tests", action="store_true")
    parser.add_argument("--max-tokens", type=int)


def print_result(result: CompressionResult) -> None:
    print(result.text)
    for warning in result.warnings:
        print(f"warning: {warning}", file=sys.stderr)
    print(
        f"files={result.file_count} excluded_test_files={result.excluded_test_files} "
        f"tokens={result.token_count} over_budget={result.over_budget}",
        file=sys.stderr,
    )


def _walk_files(root: Path) -> Iterable[str]:
    """Return relative POSIX file paths in a stable order."""
    found = []
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in SKIPPED_DIRS]
        for name in files:
            path = Path(current) / name
            if not path.is_symlink():
                found.append(path.relative_to(root).as_posix())
    return sorted(found)


def _matches_any(rel_path: str, patterns: Sequence[str]) -> bool:
    for pattern in patterns:
        if fnmatch.fnmatchcase(rel_path, pattern):
            return True
        if pattern.startswith("**/") and fnmatch.fnmatchcase(rel_path, pattern[3:]):
            return True
    return False


def _is_test_file(rel_path: str) -> bool:
    *dirs, name = rel_path.split("/")
    if any(d in TEST_DIRS for d in dirs):
        return True
    return any(fnmatch.fnmatchcase(name, p) for p in TEST_FILE_PATTERNS)
