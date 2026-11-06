"""Pass the top BM25 methods of an issue with a selected part of the code graph.

The ranking is the same as in ast_search. The graph part of the output has two
additions:

    links    calls, called by and overrides, between the methods in the output
    bridges  methods outside the top k that link to at least two top k methods

    sklearn/svm/base.py
      L120 BaseLibSVM.fit(self, X, y, sample_weight=None)
        calls: BaseLibSVM._sparse_fit, check_array
        overrides: BaseEstimator.fit
    sklearn/utils/validation.py
      [bridge] L300 check_array(array, accept_sparse=False)
        called by: BaseLibSVM.fit, SVC.predict

Files are in the order of their best-ranked method. Bridges follow the ranked
methods. If a link name is not unique in the output, the file path follows it.

Links are approximate, because the tool matches names and never runs code:

    self.name() or cls.name()  a method of the same class, if the class has one
    name()                     a module-level function, in the same file first
    other.name()               any function or method with this name
    class C(B), method m       overrides B.m, if a class B has a method m

The tool removes a match that has more than MAX_NAME_MATCHES targets. It does not
link dunder names, such as __init__.

If the text is over max_tokens, the tool removes content in this order: bridges,
links of the lowest-ranked methods, then the lowest-ranked methods. With no
bridges and no links, the output is the same as the output of ast_search.

The caller must check out the repository at the commit under study. The tool
parses files with ast. It never imports or runs repository code. No model is
called.

Python API:
    from graph_search import bm25_method_graph
    result = bm25_method_graph(issue_text, "/path/to/repo", k=100)
    print(result.text)

Command line:
    python graph_search.py /path/to/repo --issue-file issue.txt --k 100
"""

import argparse
import ast
import sys
import tokenize
import warnings as py_warnings
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Optional, Sequence, Set, Tuple

try:
    from ._common import (DEFAULT_GLOBS, add_common_arguments, tiktoken_token_count,
                          make_result, print_result, select_files)
    from .ast_search import (INDENT, MethodHit, MethodSearchResult, _collect_functions,
                             _fit_budget, _group_by_path, _make_hit, _rank)
    from .bm25_prefilter import DEFAULT_K, DEFAULT_MAX_TOKENS, tokenize_text
except ImportError:
    from _common import (DEFAULT_GLOBS, add_common_arguments, tiktoken_token_count,
                         make_result, print_result, select_files)
    from ast_search import (INDENT, MethodHit, MethodSearchResult, _collect_functions,
                            _fit_budget, _group_by_path, _make_hit, _rank)
    from bm25_prefilter import DEFAULT_K, DEFAULT_MAX_TOKENS, tokenize_text

DEFAULT_MAX_BRIDGES = 10
DEFAULT_MAX_LINKS_PER_ROW = 3
MAX_NAME_MATCHES = 10
MIN_BRIDGE_LINKS = 2

BRIDGE_MARK = "[bridge] "
_RECEIVERS_OF_SAME_CLASS = {"self", "cls"}
# The output order of the link types on a row.
_LINK_TYPES = ("calls", "called by", "overrides")


@dataclass
class GraphSearchResult(MethodSearchResult):
    """A result with the passed bridges and the effect of the budget."""

    bridge_methods: List[MethodHit] = field(default_factory=list)
    link_count: int = 0
    dropped_bridges: int = 0
    rows_with_links_removed: int = 0


@dataclass
class _Call:
    name: str
    receiver: Optional[str]  # None for a bare name() call.
    is_attribute: bool


@dataclass
class _Index:
    methods: List[MethodHit] = field(default_factory=list)
    corpus: List[List[str]] = field(default_factory=list)
    calls: List[List[_Call]] = field(default_factory=list)
    class_names: List[str] = field(default_factory=list)
    # (path, class name without outer classes) -> names of the base classes.
    bases: Dict[Tuple[str, str], Set[str]] = field(default_factory=lambda: defaultdict(set))


@dataclass
class _Graph:
    methods: List[MethodHit]
    calls: Dict[int, Set[int]]
    called_by: Dict[int, Set[int]]
    overrides: Dict[int, Set[int]]
    neighbors: Dict[int, Set[int]]
    node_of: Dict[int, int]


def bm25_method_graph(
    issue_text: str,
    repo_root,
    k: int = DEFAULT_K,
    max_tokens: int = DEFAULT_MAX_TOKENS,
    max_bridges: int = DEFAULT_MAX_BRIDGES,
    max_links_per_row: int = DEFAULT_MAX_LINKS_PER_ROW,
    include_globs: Sequence[str] = DEFAULT_GLOBS,
    include_tests: bool = False,
    token_counter: Callable[[str], int] = tiktoken_token_count,
) -> GraphSearchResult:
    """Return the top k methods, their links and the bridges that fit max_tokens.

    If max_links_per_row is 0, the output has no bridges, because no link could
    show why a bridge is in the output.
    """
    if k < 1:
        raise ValueError(f"k must be at least 1, got {k}")
    if max_tokens < 1:
        raise ValueError(f"max_tokens must be at least 1, got {max_tokens}")
    if max_bridges < 0:
        raise ValueError(f"max_bridges must be at least 0, got {max_bridges}")
    if max_links_per_row < 0:
        raise ValueError(f"max_links_per_row must be at least 0, got {max_links_per_row}")
    query = list(tokenize_text(issue_text))
    if not query:
        raise ValueError("issue_text has no searchable tokens")

    root, paths, excluded = select_files(repo_root, include_globs, include_tests)
    warnings: List[str] = []
    index = _Index()
    for rel_path in paths:
        if rel_path.endswith(".py"):
            _index_file(root / rel_path, rel_path, index, warnings)

    graph = _build_graph(index)
    candidates = _rank(query, index.methods, index.corpus)[:k]
    limit = max_bridges if max_links_per_row > 0 else 0
    available = _select_bridges(graph, candidates, limit)
    rows, bridges, linked = _fit_view(graph, candidates, available, max_links_per_row,
                                      max_tokens, token_counter)
    if candidates and not rows:
        warnings.append(f"no method passed: rank 1 row is over max_tokens={max_tokens}")

    lines, link_count = _render_view(graph, rows, bridges, linked, max_links_per_row)
    shown = rows + bridges
    selected_paths = list(_group_by_path(shown))
    base = make_result(lines, len(selected_paths), excluded, warnings, max_tokens, token_counter)
    return GraphSearchResult(
        text=base.text,
        token_count=base.token_count,
        over_budget=base.over_budget,
        file_count=base.file_count,
        excluded_test_files=base.excluded_test_files,
        warnings=base.warnings,
        selected_methods=rows,
        selected_paths=selected_paths,
        indexed_method_count=len(index.methods),
        dropped_for_budget=len(candidates) - len(rows),
        bridge_methods=bridges,
        link_count=link_count,
        dropped_bridges=len(available) - len(bridges),
        rows_with_links_removed=len(rows) - linked if max_links_per_row > 0 else 0,
    )


def _index_file(path: Path, rel_path: str, index: _Index, warnings: List[str]) -> None:
    """Add one file to the index. On a parse error, record a warning.

    The ranking text of each method is the same as in ast_search.
    """
    try:
        with tokenize.open(path) as handle:
            source = handle.read()
        # Old repositories often cause SyntaxWarning, such as for invalid escapes.
        with py_warnings.catch_warnings():
            py_warnings.simplefilter("ignore")
            tree = ast.parse(source)
        found: List[Tuple[str, ast.AST]] = []
        _collect_functions(tree.body, "", found)
        # Use "\n" only, so that the ast line numbers match. See ast_search.
        lines = source.split("\n")
        path_tokens = list(tokenize_text(rel_path))
        added = []
        for class_name, node in found:
            hit = _make_hit(rel_path, class_name, node)
            body = "\n".join(lines[node.lineno - 1:node.end_lineno])
            tokens = [*path_tokens, *tokenize_text(hit.signature), *tokenize_text(body)]
            added.append((hit, tokens, _find_calls(node), class_name))
        bases = _find_bases(tree)
    except (SyntaxError, UnicodeError, ValueError, OSError, RecursionError) as error:
        warnings.append(f"{rel_path}: no rows, parse failed: {error}")
        return
    for hit, tokens, calls, class_name in added:
        index.methods.append(hit)
        index.corpus.append(tokens)
        index.calls.append(calls)
        index.class_names.append(class_name)
    for class_name, base_names in bases.items():
        index.bases[(rel_path, class_name)].update(base_names)


def _find_calls(function: ast.AST) -> List[_Call]:
    """Return the distinct calls in a function, with nested functions included."""
    found: Dict[Tuple[str, Optional[str], bool], _Call] = {}
    for node in ast.walk(function):
        if not isinstance(node, ast.Call):
            continue
        target = node.func
        if isinstance(target, ast.Name):
            call = _Call(target.id, None, False)
        elif isinstance(target, ast.Attribute):
            receiver = target.value.id if isinstance(target.value, ast.Name) else ""
            call = _Call(target.attr, receiver, True)
        else:
            continue
        found[(call.name, call.receiver, call.is_attribute)] = call
    return list(found.values())


def _find_bases(tree: ast.AST) -> Dict[str, Set[str]]:
    bases: Dict[str, Set[str]] = defaultdict(set)
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            for base in node.bases:
                if isinstance(base, ast.Name):
                    bases[node.name].add(base.id)
                elif isinstance(base, ast.Attribute):
                    bases[node.name].add(base.attr)
    return bases


def _is_dunder(name: str) -> bool:
    return name.startswith("__") and name.endswith("__")


def _simple_name(hit: MethodHit) -> str:
    return hit.qualified_name.rsplit(".", 1)[-1]


def _build_graph(index: _Index) -> _Graph:
    all_by_name: Dict[str, List[int]] = defaultdict(list)
    functions_by_name: Dict[str, List[int]] = defaultdict(list)
    functions_in_file: Dict[Tuple[str, str], List[int]] = defaultdict(list)
    methods_of_class: Dict[Tuple[str, str, str], List[int]] = defaultdict(list)
    methods_by_class_name: Dict[Tuple[str, str], List[int]] = defaultdict(list)

    for node, hit in enumerate(index.methods):
        name = _simple_name(hit)
        class_name = index.class_names[node]
        all_by_name[name].append(node)
        if class_name:
            methods_of_class[(hit.path, class_name, name)].append(node)
            simple_class = class_name.rsplit(".", 1)[-1]
            methods_by_class_name[(simple_class, name)].append(node)
        else:
            functions_by_name[name].append(node)
            functions_in_file[(hit.path, name)].append(node)

    def resolve(source: int, call: _Call) -> List[int]:
        hit = index.methods[source]
        if not call.is_attribute:
            return functions_in_file.get((hit.path, call.name)) or functions_by_name.get(call.name, [])
        if call.receiver in _RECEIVERS_OF_SAME_CLASS and index.class_names[source]:
            own = methods_of_class.get((hit.path, index.class_names[source], call.name))
            if own:
                return own
        return all_by_name.get(call.name, [])

    calls: Dict[int, Set[int]] = defaultdict(set)
    called_by: Dict[int, Set[int]] = defaultdict(set)
    overrides: Dict[int, Set[int]] = defaultdict(set)
    neighbors: Dict[int, Set[int]] = defaultdict(set)

    for source, source_calls in enumerate(index.calls):
        for call in source_calls:
            if _is_dunder(call.name):
                continue
            targets = resolve(source, call)
            if len(targets) > MAX_NAME_MATCHES:
                continue
            for target in targets:
                if target != source:
                    calls[source].add(target)
                    called_by[target].add(source)
                    neighbors[source].add(target)
                    neighbors[target].add(source)

    for node, hit in enumerate(index.methods):
        class_name = index.class_names[node]
        name = _simple_name(hit)
        if not class_name or _is_dunder(name):
            continue
        simple_class = class_name.rsplit(".", 1)[-1]
        for base in index.bases.get((hit.path, simple_class), ()):
            targets = methods_by_class_name.get((base, name), [])
            if len(targets) > MAX_NAME_MATCHES:
                continue
            for target in targets:
                if target != node:
                    overrides[node].add(target)
                    neighbors[node].add(target)
                    neighbors[target].add(node)

    node_of = {id(hit): node for node, hit in enumerate(index.methods)}
    return _Graph(index.methods, calls, called_by, overrides, neighbors, node_of)


def _select_bridges(graph: _Graph, rows: List[MethodHit], limit: int) -> List[MethodHit]:
    """Return the methods outside rows that connect at least two rows.

    A method with more connections is first. For equal counts, a connection to a
    better-ranked row is first.
    """
    if limit < 1:
        return []
    rank = {graph.node_of[id(hit)]: position for position, hit in enumerate(rows)}
    connections: Dict[int, Set[int]] = defaultdict(set)
    for node in rank:
        for neighbor in graph.neighbors.get(node, ()):
            if neighbor not in rank:
                connections[neighbor].add(node)

    bridges = [node for node, linked in connections.items() if len(linked) >= MIN_BRIDGE_LINKS]

    def priority(node: int):
        hit = graph.methods[node]
        return (-len(connections[node]), min(rank[r] for r in connections[node]), hit.path, hit.line)

    bridges.sort(key=priority)
    return [graph.methods[node] for node in bridges[:limit]]


def _fit_view(
    graph: _Graph,
    rows: List[MethodHit],
    bridges: List[MethodHit],
    max_links: int,
    max_tokens: int,
    token_counter: Callable[[str], int],
) -> Tuple[List[MethodHit], List[MethodHit], int]:
    """Return the rows, the bridges and the count of rows with links that fit."""

    def fits(view_rows, view_bridges, linked) -> bool:
        lines, _ = _render_view(graph, view_rows, view_bridges, linked, max_links)
        return token_counter("\n".join(lines)) <= max_tokens

    def longest(count: int, test: Callable[[int], bool]) -> int:
        """Find the highest value in 0..count that passes. The value 0 must pass."""
        low, high = 0, count
        while low < high:
            middle = (low + high + 1) // 2
            if test(middle):
                low = middle
            else:
                high = middle - 1
        return low

    if fits(rows, bridges, len(rows)):
        return rows, bridges, len(rows)
    if fits(rows, [], len(rows)):
        kept = longest(len(bridges), lambda count: fits(rows, bridges[:count], len(rows)))
        return rows, bridges[:kept], len(rows)
    if fits(rows, [], 0):
        linked = longest(len(rows), lambda count: fits(rows, [], count))
        return rows, [], linked

    return _fit_budget(rows, max_tokens, token_counter), [], 0


def _render_view(
    graph: _Graph,
    rows: List[MethodHit],
    bridges: List[MethodHit],
    linked_rows: int,
    max_links: int,
) -> Tuple[List[str], int]:
    """Return the output lines and the count of links in them.

    Only rows[:linked_rows] and the bridges show links. A link always ends at a
    method in the output.
    """
    shown = rows + bridges
    position = {graph.node_of[id(hit)]: place for place, hit in enumerate(shown)}
    with_links = {graph.node_of[id(hit)] for hit in rows[:linked_rows]}
    with_links.update(graph.node_of[id(hit)] for hit in bridges)
    bridge_nodes = {graph.node_of[id(hit)] for hit in bridges}
    name_counts = Counter(hit.qualified_name for hit in shown)

    def label(node: int) -> str:
        hit = graph.methods[node]
        if name_counts[hit.qualified_name] > 1:
            return f"{hit.qualified_name} [{hit.path}]"
        return hit.qualified_name

    lines: List[str] = []
    link_count = 0
    for path, group in _group_by_path(shown).items():
        lines.append(path)
        for hit in group:
            node = graph.node_of[id(hit)]
            mark = BRIDGE_MARK if node in bridge_nodes else ""
            lines.append(f"{INDENT}{mark}L{hit.line} {hit.signature}")
            if node not in with_links or max_links < 1:
                continue
            links = _links_of(graph, node, position)[:max_links]
            link_count += len(links)
            for link_type in _LINK_TYPES:
                names = [label(target) for kind, target in links if kind == link_type]
                if names:
                    lines.append(f"{INDENT * 2}{link_type}: {', '.join(names)}")
    return lines, link_count


def _links_of(graph: _Graph, node: int, position: Dict[int, int]) -> List[Tuple[str, int]]:
    """Return the links to methods in the output. A link to a better-ranked method is first."""

    def inside(targets: Iterable[int]) -> List[int]:
        return [target for target in targets if target in position]

    links = [("calls", target) for target in inside(graph.calls.get(node, ()))]
    links += [("called by", target) for target in inside(graph.called_by.get(node, ()))]
    links += [("overrides", target) for target in inside(graph.overrides.get(node, ()))]
    links.sort(key=lambda link: (position[link[1]], _LINK_TYPES.index(link[0])))
    return links


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Print the top BM25 methods for an issue with a selected part of the code graph.")
    add_common_arguments(parser)
    parser.set_defaults(max_tokens=DEFAULT_MAX_TOKENS)
    issue = parser.add_mutually_exclusive_group(required=True)
    issue.add_argument("--issue", help="issue text")
    issue.add_argument("--issue-file", help="file that holds the issue text")
    parser.add_argument("--k", type=int, default=DEFAULT_K)
    parser.add_argument("--max-bridges", type=int, default=DEFAULT_MAX_BRIDGES)
    parser.add_argument("--max-links-per-row", type=int, default=DEFAULT_MAX_LINKS_PER_ROW)
    args = parser.parse_args(argv)

    issue_text = args.issue
    if args.issue_file is not None:
        issue_text = Path(args.issue_file).read_text(encoding="utf-8", errors="replace")

    result = bm25_method_graph(
        issue_text,
        args.repo_root,
        k=args.k,
        max_tokens=args.max_tokens,
        max_bridges=args.max_bridges,
        max_links_per_row=args.max_links_per_row,
        include_globs=args.include_globs or DEFAULT_GLOBS,
        include_tests=args.include_tests,
    )
    print_result(result)
    print(
        f"indexed_methods={result.indexed_method_count} k={args.k} "
        f"bridges={len(result.bridge_methods)} links={result.link_count} "
        f"dropped_for_budget={result.dropped_for_budget} "
        f"dropped_bridges={result.dropped_bridges} "
        f"rows_with_links_removed={result.rows_with_links_removed}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
