"""List the file paths of a repository, one path on each line.

The caller must check out the repository at the commit under study.
The tool does not open the files.

Python API:
    from file_path import list_file_paths
    print(list_file_paths("/path/to/repo").text)

Command line:
    python file_path.py /path/to/repo --max-tokens 32000
"""

import argparse
import sys
from typing import Callable, Optional, Sequence

try:
    from ._common import (DEFAULT_GLOBS, CompressionResult, add_common_arguments,
                          tiktoken_token_count, make_result, print_result, select_files)
except ImportError:
    from _common import (DEFAULT_GLOBS, CompressionResult, add_common_arguments,
                         tiktoken_token_count, make_result, print_result, select_files)


def list_file_paths(
    repo_root,
    include_globs: Sequence[str] = DEFAULT_GLOBS,
    include_tests: bool = False,
    max_tokens: Optional[int] = None,
    token_counter: Callable[[str], int] = tiktoken_token_count,
) -> CompressionResult:
    """Return the sorted file paths of the repository at repo_root."""
    _, paths, excluded = select_files(repo_root, include_globs, include_tests)
    return make_result(paths, len(paths), excluded, [], max_tokens, token_counter)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Print the file paths of a repository.")
    add_common_arguments(parser)
    args = parser.parse_args(argv)
    print_result(list_file_paths(
        args.repo_root,
        include_globs=args.include_globs or DEFAULT_GLOBS,
        include_tests=args.include_tests,
        max_tokens=args.max_tokens,
    ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
