"""Pass random methods of a repository in the layout of graph_search, with gold-file methods added.

This is a control for bm25_method_graph (graph_search). Only the selection of the
rows changes. The links, the bridges, the budget rule and the text layout are the
same as in graph_search:

    graph_search   rows = the top k BM25 methods for the issue
    graph_random   rows = n_gold random methods of the gold files
                        + (n_rows - n_gold) random methods of all other files

The caller gives n_rows and n_gold. To compare with graph_search, use the counts
that bm25_method_graph shows for the same task, so both views have the same size
and the same number of gold-file methods.

The tool shuffles the rows with the seed. The file order is the order of the first
row of each file, so the position of a gold file is random. If the rows are over
max_tokens, the tool removes rows from the end of the shuffled list, as graph_search
does with its lowest-ranked rows.

This tool reads the gold files, so it is an oracle condition. Use it only to
analyze the effect of the selection rule. The issue text is not used.

Python API:
    from graph_random import index_repository, random_method_graph
    graph = index_repository("/path/to/repo")
    result = random_method_graph(graph, ["pkg/mod.py"], n_rows=100, n_gold=9, seed="task:0")
    print(result.text)
"""

import random
from dataclasses import dataclass, field
from typing import Callable, List, Sequence

try:
    from ._common import DEFAULT_GLOBS, tiktoken_token_count, make_result, select_files
    from .ast_search import _group_by_path
    from .bm25_prefilter import DEFAULT_MAX_TOKENS
    from .graph_search import (DEFAULT_MAX_BRIDGES, DEFAULT_MAX_LINKS_PER_ROW, GraphSearchResult,
                               _build_graph, _fit_view, _Graph, _Index, _index_file,
                               _render_view, _select_bridges)
except ImportError:
    from _common import DEFAULT_GLOBS, tiktoken_token_count, make_result, select_files
    from ast_search import _group_by_path
    from bm25_prefilter import DEFAULT_MAX_TOKENS
    from graph_search import (DEFAULT_MAX_BRIDGES, DEFAULT_MAX_LINKS_PER_ROW, GraphSearchResult,
                              _build_graph, _fit_view, _Graph, _Index, _index_file,
                              _render_view, _select_bridges)


@dataclass
class IndexedRepository:
    """The methods, the BM25 corpus and the code graph of one repository checkout."""

    index: _Index
    graph: _Graph
    excluded_test_files: int
    warnings: List[str] = field(default_factory=list)


@dataclass
class RandomGraphResult(GraphSearchResult):
    """A result with the counts of the random selection."""

    seed: str = ""
    requested_rows: int = 0
    requested_gold_rows: int = 0
    gold_rows: int = 0          # gold-file rows in the output, after the budget
    gold_pool_size: int = 0     # methods in the gold files


def index_repository(
    repo_root,
    include_globs: Sequence[str] = DEFAULT_GLOBS,
    include_tests: bool = False,
) -> IndexedRepository:
    """Parse all selected Python files once. Many selections can use the result."""
    root, paths, excluded = select_files(repo_root, include_globs, include_tests)
    warnings: List[str] = []
    index = _Index()
    for rel_path in paths:
        if rel_path.endswith(".py"):
            _index_file(root / rel_path, rel_path, index, warnings)
    return IndexedRepository(index, _build_graph(index), excluded, warnings)


def random_method_graph(
    repo: IndexedRepository,
    gold_files: Sequence[str],
    n_rows: int,
    n_gold: int,
    seed: str,
    max_tokens: int = DEFAULT_MAX_TOKENS,
    max_bridges: int = DEFAULT_MAX_BRIDGES,
    max_links_per_row: int = DEFAULT_MAX_LINKS_PER_ROW,
    token_counter: Callable[[str], int] = tiktoken_token_count,
) -> RandomGraphResult:
    """Return n_rows random rows (n_gold of them from the gold files) with links and bridges."""
    if n_rows < 1 or n_gold < 0 or n_gold > n_rows:
        raise ValueError(f"need 0 <= n_gold <= n_rows and n_rows >= 1, got {n_gold}, {n_rows}")
    gold = set(gold_files)
    methods = repo.index.methods
    gold_pool = [hit for hit in methods if hit.path in gold]
    other_pool = [hit for hit in methods if hit.path not in gold]
    rng = random.Random(seed)
    picked = rng.sample(gold_pool, min(n_gold, len(gold_pool)))
    picked += rng.sample(other_pool, min(n_rows - len(picked), len(other_pool)))
    rng.shuffle(picked)

    graph = repo.graph
    warnings = list(repo.warnings)
    limit = max_bridges if max_links_per_row > 0 else 0
    available = _select_bridges(graph, picked, limit)
    rows, bridges, linked = _fit_view(graph, picked, available, max_links_per_row,
                                      max_tokens, token_counter)
    if picked and not rows:
        warnings.append(f"no method passed: first row is over max_tokens={max_tokens}")

    lines, link_count = _render_view(graph, rows, bridges, linked, max_links_per_row)
    selected_paths = list(_group_by_path(rows + bridges))
    base = make_result(lines, len(selected_paths), repo.excluded_test_files, warnings,
                       max_tokens, token_counter)
    return RandomGraphResult(
        text=base.text,
        token_count=base.token_count,
        over_budget=base.over_budget,
        file_count=base.file_count,
        excluded_test_files=base.excluded_test_files,
        warnings=base.warnings,
        selected_methods=rows,
        selected_paths=selected_paths,
        indexed_method_count=len(methods),
        dropped_for_budget=len(picked) - len(rows),
        bridge_methods=bridges,
        link_count=link_count,
        dropped_bridges=len(available) - len(bridges),
        rows_with_links_removed=len(rows) - linked if max_links_per_row > 0 else 0,
        seed=seed,
        requested_rows=n_rows,
        requested_gold_rows=n_gold,
        gold_rows=sum(hit.path in gold for hit in rows),
        gold_pool_size=len(gold_pool),
    )
