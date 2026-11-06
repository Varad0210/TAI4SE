"""List each file path with its class and function signatures.

The caller must check out the repository at the commit under study. The tool
parses files with ast. It never imports or runs repository code.

Python API:
    from file_signature import extract_file_signatures
    print(extract_file_signatures("/path/to/repo").text)

Command line:
    python file_signature.py /path/to/repo --max-tokens 32000
"""

import argparse
import ast
import sys
import tokenize
import warnings as py_warnings
from pathlib import Path
from typing import Callable, List, Optional, Sequence

try:
    from ._common import (DEFAULT_GLOBS, CompressionResult, add_common_arguments,
                          tiktoken_token_count, make_result, print_result, select_files)
except ImportError:
    from _common import (DEFAULT_GLOBS, CompressionResult, add_common_arguments,
                         tiktoken_token_count, make_result, print_result, select_files)

INDENT = "  "

_FUNCTION_NODES = (ast.FunctionDef, ast.AsyncFunctionDef)
_TRY_NODES = (ast.Try, ast.TryStar) if hasattr(ast, "TryStar") else (ast.Try,)
_WITH_NODES = (ast.With, ast.AsyncWith)


def extract_file_signatures(
    repo_root,
    include_globs: Sequence[str] = DEFAULT_GLOBS,
    include_tests: bool = False,
    max_tokens: Optional[int] = None,
    token_counter: Callable[[str], int] = tiktoken_token_count,
) -> CompressionResult:
    """Return the paths and signatures of the repository at repo_root.

    A file with no signatures, a file that is not Python and a file that does
    not parse each stay in the view as a path. A parse failure adds a warning.
    """
    root, paths, excluded = select_files(repo_root, include_globs, include_tests)
    lines: List[str] = []
    warnings: List[str] = []
    for rel_path in paths:
        lines.append(rel_path)
        if rel_path.endswith(".py"):
            lines.extend(_render_file(root / rel_path, rel_path, warnings))
    return make_result(lines, len(paths), excluded, warnings, max_tokens, token_counter)


def _render_file(path: Path, rel_path: str, warnings: List[str]) -> List[str]:
    """Return the signatures of one file. On a parse error, record a warning."""
    lines: List[str] = []
    try:
        with tokenize.open(path) as handle:
            source = handle.read()
        # Old repositories often cause SyntaxWarning, such as for invalid escapes.
        with py_warnings.catch_warnings():
            py_warnings.simplefilter("ignore")
            tree = ast.parse(source)
        _render_body(tree.body, 1, lines)
    except (SyntaxError, UnicodeError, ValueError, OSError, RecursionError) as error:
        warnings.append(f"{rel_path}: path only, parse failed: {error}")
        return []
    return lines


def _render_body(body: Sequence[ast.stmt], depth: int, lines: List[str]) -> None:
    for node in body:
        if isinstance(node, _FUNCTION_NODES):
            lines.append(INDENT * depth + _function_signature(node))
        elif isinstance(node, ast.ClassDef):
            lines.append(INDENT * depth + _class_header(node))
            _render_body(node.body, depth + 1, lines)
        elif isinstance(node, ast.If):
            _render_body(node.body, depth, lines)
            _render_body(node.orelse, depth, lines)
        elif isinstance(node, _TRY_NODES):
            _render_body(node.body, depth, lines)
            for handler in node.handlers:
                _render_body(handler.body, depth, lines)
            _render_body(node.orelse, depth, lines)
            _render_body(node.finalbody, depth, lines)
        elif isinstance(node, _WITH_NODES):
            _render_body(node.body, depth, lines)


def _function_signature(node) -> str:
    prefix = "async def" if isinstance(node, ast.AsyncFunctionDef) else "def"
    returns = f" -> {ast.unparse(node.returns)}" if node.returns else ""
    return f"{prefix} {node.name}({ast.unparse(node.args)}){returns}:"


def _class_header(node: ast.ClassDef) -> str:
    parts = [ast.unparse(base) for base in node.bases]
    parts += [ast.unparse(keyword) for keyword in node.keywords]
    bases = f"({', '.join(parts)})" if parts else ""
    return f"class {node.name}{bases}:"


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Print file paths with class and function signatures.")
    add_common_arguments(parser)
    args = parser.parse_args(argv)
    print_result(extract_file_signatures(
        args.repo_root,
        include_globs=args.include_globs or DEFAULT_GLOBS,
        include_tests=args.include_tests,
        max_tokens=args.max_tokens,
    ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
