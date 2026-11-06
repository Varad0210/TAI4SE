"""Rank repository methods against an issue with BM25 and pass only the top methods.

The ranking indexes the path, qualified name, signature and body of each function
and method. The output shows no bodies. Each file path is followed by the line
number and the qualified signature of each passed method:

    sklearn/svm/base.py
      L120 BaseLibSVM.fit(self, X, y, sample_weight=None)
      L310 BaseLibSVM.predict(self, X)

Files are in the order of their best-ranked method. In a file, methods are in
rank order. A nested function is not a separate entry. Its text is part of the
body of the outer function.

The tool passes the top k methods. If they are over max_tokens, it removes the
lowest-ranked methods until the text fits. It removes complete rows only.

This is a static tool. The issue text is the only query and no model is called.
A file with no methods, or a file that does not parse, gives no rows. A parse
failure adds a warning.

The caller must check out the repository at the commit under study. The tool
parses files with ast. It never imports or runs repository code.

Python API:
    from ast_search import bm25_method_signatures
    result = bm25_method_signatures(issue_text, "/path/to/repo", k=100)
    print(result.text)

Command line:
    python ast_search.py /path/to/repo --issue-file issue.txt --k 100
"""

import argparse
import ast
import sys
import tokenize
import warnings as py_warnings
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from rank_bm25 import BM25Okapi

try:
    from ._common import (DEFAULT_GLOBS, CompressionResult, add_common_arguments,
                          tiktoken_token_count, make_result, print_result, select_files)
    from .bm25_prefilter import (BM25_B, BM25_K1, DEFAULT_K, DEFAULT_MAX_TOKENS,
                                 tokenize_text)
    from .file_signature import _FUNCTION_NODES, _TRY_NODES, _WITH_NODES
except ImportError:
    from _common import (DEFAULT_GLOBS, CompressionResult, add_common_arguments,
                         tiktoken_token_count, make_result, print_result, select_files)
    from bm25_prefilter import (BM25_B, BM25_K1, DEFAULT_K, DEFAULT_MAX_TOKENS,
                                tokenize_text)
    from file_signature import _FUNCTION_NODES, _TRY_NODES, _WITH_NODES

INDENT = "  "


@dataclass
class MethodHit:
    path: str
    qualified_name: str
    signature: str
    line: int
    score: float = 0.0


@dataclass
class MethodSearchResult(CompressionResult):
    """A result with the passed methods in rank order."""

    selected_methods: List[MethodHit] = field(default_factory=list)
    selected_paths: List[str] = field(default_factory=list)
    indexed_method_count: int = 0
    dropped_for_budget: int = 0


def bm25_method_signatures(
    issue_text: str,
    repo_root,
    k: int = DEFAULT_K,
    max_tokens: int = DEFAULT_MAX_TOKENS,
    include_globs: Sequence[str] = DEFAULT_GLOBS,
    include_tests: bool = False,
    token_counter: Callable[[str], int] = tiktoken_token_count,
) -> MethodSearchResult:
    """Return the signatures and paths of the top k methods that fit max_tokens.

    A method with no issue term in its indexed text has no evidence, so it does
    not pass. Methods with equal scores are in path and line order, so the ranking
    is stable.
    """
    if k < 1:
        raise ValueError(f"k must be at least 1, got {k}")
    if max_tokens < 1:
        raise ValueError(f"max_tokens must be at least 1, got {max_tokens}")
    query = list(tokenize_text(issue_text))
    if not query:
        raise ValueError("issue_text has no searchable tokens")

    root, paths, excluded = select_files(repo_root, include_globs, include_tests)
    warnings: List[str] = []
    methods: List[MethodHit] = []
    corpus: List[List[str]] = []
    for rel_path in paths:
        if rel_path.endswith(".py"):
            _index_file(root / rel_path, rel_path, methods, corpus, warnings)

    candidates = _rank(query, methods, corpus)[:k]
    kept = _fit_budget(candidates, max_tokens, token_counter)
    if candidates and not kept:
        warnings.append(f"no method passed: rank 1 row is over max_tokens={max_tokens}")

    selected_paths = list(_group_by_path(kept))
    base = make_result(_render(kept), len(selected_paths), excluded, warnings,
                       max_tokens, token_counter)
    return MethodSearchResult(
        text=base.text,
        token_count=base.token_count,
        over_budget=base.over_budget,
        file_count=base.file_count,
        excluded_test_files=base.excluded_test_files,
        warnings=base.warnings,
        selected_methods=kept,
        selected_paths=selected_paths,
        indexed_method_count=len(methods),
        dropped_for_budget=len(candidates) - len(kept),
    )


def _index_file(
    path: Path,
    rel_path: str,
    methods: List[MethodHit],
    corpus: List[List[str]],
    warnings: List[str],
) -> None:
    """Add the methods of one file to the index. On a parse error, record a warning."""
    try:
        with tokenize.open(path) as handle:
            source = handle.read()
        # Old repositories often cause SyntaxWarning, such as for invalid escapes.
        with py_warnings.catch_warnings():
            py_warnings.simplefilter("ignore")
            tree = ast.parse(source)
        found: List[Tuple[str, ast.AST]] = []
        _collect_functions(tree.body, "", found)
        # Use "\n" only. str.splitlines also splits at characters such as form
        # feed, and then the ast line numbers do not match.
        lines = source.split("\n")
        file_methods = []
        file_corpus = []
        path_tokens = list(tokenize_text(rel_path))
        for class_name, node in found:
            hit = _make_hit(rel_path, class_name, node)
            body = "\n".join(lines[node.lineno - 1:node.end_lineno])
            file_methods.append(hit)
            file_corpus.append([*path_tokens, *tokenize_text(hit.signature), *tokenize_text(body)])
    except (SyntaxError, UnicodeError, ValueError, OSError, RecursionError) as error:
        warnings.append(f"{rel_path}: no rows, parse failed: {error}")
        return
    methods.extend(file_methods)
    corpus.extend(file_corpus)


def _collect_functions(
    body: Sequence[ast.stmt],
    class_name: str,
    found: List[Tuple[str, ast.AST]],
) -> None:
    """Find functions in the same statements that file_signature looks in."""
    for node in body:
        if isinstance(node, _FUNCTION_NODES):
            found.append((class_name, node))
        elif isinstance(node, ast.ClassDef):
            inner = f"{class_name}.{node.name}" if class_name else node.name
            _collect_functions(node.body, inner, found)
        elif isinstance(node, ast.If):
            _collect_functions(node.body, class_name, found)
            _collect_functions(node.orelse, class_name, found)
        elif isinstance(node, _TRY_NODES):
            _collect_functions(node.body, class_name, found)
            for handler in node.handlers:
                _collect_functions(handler.body, class_name, found)
            _collect_functions(node.orelse, class_name, found)
            _collect_functions(node.finalbody, class_name, found)
        elif isinstance(node, _WITH_NODES):
            _collect_functions(node.body, class_name, found)


def _make_hit(rel_path: str, class_name: str, node) -> MethodHit:
    qualified_name = f"{class_name}.{node.name}" if class_name else node.name
    prefix = "async " if isinstance(node, ast.AsyncFunctionDef) else ""
    returns = f" -> {ast.unparse(node.returns)}" if node.returns else ""
    signature = f"{prefix}{qualified_name}({ast.unparse(node.args)}){returns}"
    return MethodHit(rel_path, qualified_name, signature, node.lineno)


def _rank(query: List[str], methods: List[MethodHit], corpus: List[List[str]]) -> List[MethodHit]:
    """Return the methods that hold an issue term, best match first."""
    if not methods:
        return []
    terms = set(query)
    scores = BM25Okapi(corpus, k1=BM25_K1, b=BM25_B).get_scores(query)
    ranked = []
    for method, document, score in zip(methods, corpus, scores):
        if not terms.isdisjoint(document):
            method.score = float(score)
            ranked.append(method)
    ranked.sort(key=lambda hit: (-hit.score, hit.path, hit.line))
    return ranked


def _fit_budget(
    candidates: List[MethodHit],
    max_tokens: int,
    token_counter: Callable[[str], int],
) -> List[MethodHit]:
    """Return the longest rank prefix that the search finds to fit max_tokens."""
    low, high = 0, len(candidates)
    while low < high:
        middle = (low + high + 1) // 2
        if token_counter("\n".join(_render(candidates[:middle]))) <= max_tokens:
            low = middle
        else:
            high = middle - 1
    return candidates[:low]


def _group_by_path(hits: Sequence[MethodHit]) -> Dict[str, List[MethodHit]]:
    """Group hits by file. A dict keeps the order of the best hit of each file."""
    groups: Dict[str, List[MethodHit]] = {}
    for hit in hits:
        groups.setdefault(hit.path, []).append(hit)
    return groups


def _render(hits: Sequence[MethodHit]) -> List[str]:
    lines: List[str] = []
    for path, group in _group_by_path(hits).items():
        lines.append(path)
        lines.extend(f"{INDENT}L{hit.line} {hit.signature}" for hit in group)
    return lines


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Print the top BM25 methods for an issue.")
    add_common_arguments(parser)
    parser.set_defaults(max_tokens=DEFAULT_MAX_TOKENS)
    issue = parser.add_mutually_exclusive_group(required=True)
    issue.add_argument("--issue", help="issue text")
    issue.add_argument("--issue-file", help="file that holds the issue text")
    parser.add_argument("--k", type=int, default=DEFAULT_K)
    args = parser.parse_args(argv)

    issue_text = args.issue
    if args.issue_file is not None:
        issue_text = Path(args.issue_file).read_text(encoding="utf-8", errors="replace")

    result = bm25_method_signatures(
        issue_text,
        args.repo_root,
        k=args.k,
        max_tokens=args.max_tokens,
        include_globs=args.include_globs or DEFAULT_GLOBS,
        include_tests=args.include_tests,
    )
    print_result(result)
    print(
        f"indexed_methods={result.indexed_method_count} k={args.k} "
        f"dropped_for_budget={result.dropped_for_budget}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
