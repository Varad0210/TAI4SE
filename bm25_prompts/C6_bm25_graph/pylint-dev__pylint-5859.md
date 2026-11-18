# pylint-dev__pylint-5859 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `pylint/checkers/misc.py` |
| Gold in BM25 view | ✅ #1 of 55 files |
| View tokens | 4061 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `pylint/checkers/misc.py` |
| SWE-agent `none` | ✅ | submitted | 5 | `pylint/checkers/misc.py` |
| SWE-agent `mask` | ✅ | submitted | 5 | `pylint/checkers/misc.py` |
| SWE-agent `custom` | ✅ | submitted | 5 | `pylint/checkers/misc.py` |

## Issue

````text
"--notes" option ignores note tags that are entirely punctuation
### Bug description

If a note tag specified with the `--notes` option is entirely punctuation, pylint won't report a fixme warning (W0511).

```python
# YES: yes
# ???: no
```

`pylint test.py --notes="YES,???"` will return a fixme warning (W0511) for the first line, but not the second.

### Configuration

```ini
Default
```


### Command used

```shell
pylint test.py --notes="YES,???"
```


### Pylint output

```shell
************* Module test
test.py:1:1: W0511: YES: yes (fixme)
```


### Expected behavior

```
************* Module test
test.py:1:1: W0511: YES: yes (fixme)
test.py:2:1: W0511: ???: no (fixme)
```

### Pylint version

```shell
pylint 2.12.2
astroid 2.9.0
Python 3.10.2 (main, Feb  2 2022, 05:51:25) [Clang 13.0.0 (clang-1300.0.29.3)]
```


### OS / Environment

macOS 11.6.1

### Additional dependencies

_No response_

````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] pylint/checkers/misc.py  ◀ GOLD
  L155 EncodingChecker.process_tokens(self, tokens)  ◀ GOLD
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message  ◀ GOLD
  L119 EncodingChecker.open(self)  ◀ GOLD
[#2] pylint/config/option.py
  L54 _yn_validator(opt, _, value)
[#3] pylint/testutils/functional/lint_module_output_update.py
  L38 LintModuleOutputUpdate._check_output_text(self, _: MessageCounter, expected_output: List[OutputLine], actual_output: List[OutputLine]) -> None
  L27 LintModuleOutputUpdate.__init__(self, test_file: FunctionalTestFile, config: Optional[Config]=None) -> None
[#4] pylint/testutils/decorator.py
  L56 set_config_directly(**kwargs)
  L12 set_config(**kwargs)
    calls: PyLinter.make_options
[#5] pylint/pyreverse/vcg_printer.py
  L189 VCGPrinter._open_graph(self) -> None
[#6] pylint/lint/pylinter.py
  L1390 PyLinter._report_evaluation(self)
  L222 PyLinter.make_options() -> Tuple[Tuple[str, OptionDict], ...]
    called by: set_config
  L1429 PyLinter._get_message_state_scope(self, msgid: str, line: Optional[int]=None, confidence: Optional[interfaces.Confidence]=None) -> Optional[Literal[0, 1, 2]]
  L1042 PyLinter.check(self, files_or_modules: Union[Sequence[str], str]) -> None
    calls: PyLinter._get_file_descr_from_stdin
    called by: Run.__init__, SpellingChecker._check_spelling
  L1154 PyLinter._get_file_descr_from_stdin(filepath: str) -> FileItem
    called by: PyLinter.check
  [bridge] L1597 PyLinter.add_message(self, msgid: str, line: Optional[int]=None, node: Optional[nodes.NodeNG]=None, args: Optional[Any]=None, confidence: Optional[interfaces.Confidence]=None, col_offset: Optional[int]=None, end_lineno: Optional[int]=None, end_col_offset: Optional[int]=None) -> None
    called by: EncodingChecker.process_tokens, CodeStyleChecker._check_consider_using_assignment_expr, OptionsManagerMixIn._parse_toml
[#7] pylint/checkers/similar.py
  L271 remove_successives(all_couples: CplIndexToCplLines_T) -> None
    calls: BaseLayout.append
    called by: Similar._find_common
  L314 filter_noncode_lines(ls_1: 'LineSet', stindex_1: Index, ls_2: 'LineSet', stindex_2: Index, common_lines_nb: int) -> int
    called by: Similar._find_common
  L403 Similar._compute_sims(self) -> List[Tuple[int, Set[LinesChunkLimits_T]]]
    calls: BaseLayout.append
    called by: SimilarChecker.close
  L469 Similar._find_common(self, lineset1: 'LineSet', lineset2: 'LineSet') -> Generator[Commonality, None, None]
    calls: remove_successives, filter_noncode_lines, hash_lineset
  L230 hash_lineset(lineset: 'LineSet', min_common_lines: int=DEFAULT_MIN_SIMILARITY_LINE) -> Tuple[HashToIndex_T, IndexToLines_T]
    calls: BaseLayout.append
    called by: Similar._find_common
  [bridge] L844 SimilarChecker.close(self)
    calls: Similar._compute_sims
    called by: DotPrinter.generate, DotBackend.generate
[#8] pylint/testutils/checker_test_case.py
  L35 CheckerTestCase.assertAddsMessages(self, *messages: MessageTest, ignore_position: bool=False) -> Generator[None, None, None]
    called by: CheckerTestCase.assertNoMessages
  L29 CheckerTestCase.assertNoMessages(self)
    calls: CheckerTestCase.assertAddsMessages
[#9] pylint/extensions/code_style.py
  L182 CodeStyleChecker._check_consider_using_assignment_expr(self, node: nodes.If) -> None
    calls: CodeStyleChecker._check_ignore_assignment_expr_suggestion, UnittestLinter.add_message, BaseChecker.add_message
  L276 CodeStyleChecker._check_ignore_assignment_expr_suggestion(node: nodes.If, name: Optional[str]) -> bool
    called by: CodeStyleChecker._check_consider_using_assignment_expr
[#10] script/bump_changelog.py
  L58 get_next_versions(version: str, version_type: VersionType) -> List[str]
  L126 do_checks(content, next_version, version, version_type)
[#11] pylint/testutils/output_line.py
  L114 OutputLine.from_csv(cls, row: Union[Sequence[str], str], check_endline: bool=True) -> 'OutputLine'
    calls: OutputLine._get_column
  L30 MalformedOutputLineException.__init__(self, row: Union[Sequence[str], str], exception: Exception) -> None
  L95 OutputLine._get_column(column: str) -> int
    called by: OutputLine.from_csv
[#12] pylint/utils/utils.py
  L332 _format_option_value(optdict, value)
    called by: _expand_default, _ini_format
  L360 _ini_format(stream: TextIO, options: List[Tuple]) -> None
    calls: _format_option_value
  [bridge] L126 get_rst_title(title, character)
    called by: builder_inited [doc/exts/pylint_extensions.py], _write_redirect_pages, _write_messages_list_page
[#13] pylint/testutils/get_test_info.py
  L11 _get_tests_info(input_dir: str, msg_dir: str, prefix: str, suffix: str) -> List[Tuple[str, str]]
    calls: BaseLayout.append
[#14] pylint/checkers/deprecated.py
  L125 DeprecatedMixin.deprecated_arguments(self, method: str) -> Iterable[Tuple[Union[int, None], str]]
[#15] pylint/epylint.py
  L140 py_run(command_options='', return_std=False, stdout=None, stderr=None)
  L79 lint(filename, options=())
[#16] pylint/checkers/refactoring/refactoring_checker.py
  L705 RefactoringChecker._is_dict_get_block(self, node)
    calls: safe_infer
  L575 RefactoringChecker.process_tokens(self, tokens)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L504 RefactoringChecker._check_simplifiable_if(self, node)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L770 RefactoringChecker._check_consider_using_min_max_builtin(self, node: nodes.If)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L933 RefactoringChecker._check_consider_using_comprehension_constructor(self, node)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L853 RefactoringChecker._check_simplifiable_ifexp(self, node)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L1034 RefactoringChecker._check_super_with_arguments(self, node)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L1638 RefactoringChecker._is_and_or_ternary(node)
[#17] pylint/checkers/strings.py
  L934 str_eval(token)
[#18] pylint/config/option_manager_mixin.py
  L299 OptionsManagerMixIn._parse_toml(self, config_file: Union[Path, str], parser: configparser.ConfigParser) -> None
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L25 _expand_default(self, option)
    calls: _format_option_value
[#19] pylint/reporters/base_reporter.py
  L41 BaseReporter.set_output(self, output: Optional[TextIO]=None) -> None
[#20] pylint/checkers/base.py
  L1439 BasicChecker.visit_assert(self, node: nodes.Assert) -> None
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L864 BasicErrorChecker._check_redefinition(self, redeftype, node)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L1881 NameChecker.leave_module(self, _: nodes.Module) -> None
    calls: BaseLayout.append
  L1107 BasicChecker.visit_comprehension(self, node: nodes.Comprehension) -> None
    calls: BasicChecker._check_using_constant_test, check_messages
  L1112 BasicChecker._check_using_constant_test(self, node, test)
    calls: UnittestLinter.add_message
    called by: BasicChecker.visit_comprehension, BasicChecker.visit_if
  L1379 BasicChecker.visit_break(self, node: nodes.Break) -> None
    calls: check_messages
  L1099 BasicChecker.visit_if(self, node: nodes.If) -> None
    calls: BasicChecker._check_using_constant_test, check_messages
  L1571 BasicChecker.visit_with(self, node: nodes.With) -> None
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L1103 BasicChecker.visit_ifexp(self, node: nodes.IfExp) -> None
    calls: BasicChecker._check_using_constant_test, check_messages
[#21] pylint/checkers/classes/class_checker.py
  L1762 ClassChecker._check_accessed_members(self, node, accessed)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
[#22] pylint/lint/run.py
  L73 Run.__init__(self, args, reporter=None, exit=True, do_exit=UNUSED_PARAM_SENTINEL)
    calls: _cpu_count, preprocess_options, PyLinter.check
  L22 _cpu_count() -> int
    called by: Run.__init__
[#23] pylint/testutils/global_test_linter.py
  L10 create_test_linter()
[#24] pylint/__init__.py
  L64 modify_sys_path() -> None
[#25] pylint/checkers/base_checker.py
  L150 BaseChecker.create_message_definition_from_tuple(self, msgid, msg_tuple)
  [bridge] L114 BaseChecker.add_message(self, msgid: str, line: Optional[int]=None, node: Optional[nodes.NodeNG]=None, args: Any=None, confidence: Optional[Confidence]=None, col_offset: Optional[int]=None, end_lineno: Optional[int]=None, end_col_offset: Optional[int]=None) -> None
    called by: EncodingChecker.process_tokens, CodeStyleChecker._check_consider_using_assignment_expr, OptionsManagerMixIn._parse_toml
[#26] pylint/extensions/comparetozero.py
  L55 CompareToZeroChecker.visit_compare(self, node: nodes.Compare) -> None
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
[#27] doc/exts/pylint_extensions.py
  L18 builder_inited(app)
    calls: BaseLayout.append, DiagramWriter.write, BaseWriter.write
[#28] pylint/pyreverse/dot_printer.py
  L129 DotPrinter.generate(self, outputfile: str) -> None
    calls: SimilarChecker.close, ImportsChecker.close
[#29] pylint/extensions/empty_comment.py
  L23 comment_part_of_string(line, comment_idx)
[#30] pylint/utils/file_state.py
  L58 FileState._collect_block_lines(self, msgs_store: 'MessageDefinitionStore', node: nodes.NodeNG, msg_state: MessageStateDict) -> None
  L132 FileState.handle_ignored_message(self, state_scope: Optional[Literal[0, 1, 2]], msgid: str, line: Optional[int]) -> None
[#31] pylint/checkers/typecheck.py
  L217 _string_distance(seq1, seq2)
  L1899 TypeChecker.visit_compare(self, node: nodes.Compare) -> None
    calls: TypeChecker._check_membership_test, check_messages
  L1885 TypeChecker._check_membership_test(self, node)
    calls: supports_membership_test, UnittestLinter.add_message
    called by: TypeChecker.visit_compare
  L1322 TypeChecker._check_isinstance_args(self, node)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
[#32] pylint/extensions/_check_docs_utils.py
  L784 NumpyDocstring.match_param_docs(self) -> Tuple[Set[str], Set[str]]
[#33] pylint/testutils/functional/find_functional_tests.py
  L31 get_functional_test_files_from_directory(input_dir: Union[Path, str]) -> List[FunctionalTestFile]
    calls: BaseLayout.append
[#34] pylint/graph.py
  L86 DotBackend.generate(self, outputfile: Optional[str]=None, mapfile: Optional[str]=None) -> str
    calls: DiagramWriter.write, BaseWriter.write, SimilarChecker.close
[#35] doc/exts/pylint_messages.py
  L175 _write_redirect_pages(old_messages: OldMessagesDict) -> None
    calls: DiagramWriter.write, BaseWriter.write, get_rst_title
  L115 _write_messages_list_page(messages_dict: MessagesDict, old_messages_dict: OldMessagesDict) -> None
    calls: DiagramWriter.write, BaseWriter.write, get_rst_title
[#36] pylint/lint/report_functions.py
  L42 report_messages_by_module_stats(sect, stats: LinterStats, _: LinterStats)
    calls: BaseLayout.append
[#37] pylint/checkers/raw_metrics.py
  L102 get_type(tokens, start_index)
[#38] pylint/checkers/imports.py
  L685 ImportsChecker._record_import(self, node, importedmodnode)
    calls: BaseLayout.append
  L142 _make_tree_defs(mod_files_list)
  [bridge] L493 ImportsChecker.close(self)
    calls: UnittestLinter.add_message
    called by: DotPrinter.generate, DotBackend.generate
[#39] pylint/lint/utils.py
  L18 prepare_crash_report(ex: Exception, filepath: str, crash_file_path: str) -> Path
    calls: DiagramWriter.write, BaseWriter.write
  L71 preprocess_options(args, search_for)
    called by: Run.__init__
[#40] pylint/extensions/emptystring.py
  L50 CompareToEmptyStringChecker.visit_compare(self, node: nodes.Compare) -> None
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
[#41] pylint/checkers/utils.py
  L1625 is_sys_guard(node: nodes.If) -> bool
  L1212 supports_membership_test(value: nodes.NodeNG) -> bool
    called by: TypeChecker._check_membership_test
  L860 uninferable_final_decorators(node: nodes.Decorators) -> List[Optional[Union[nodes.Attribute, nodes.Name]]]
    calls: BaseLayout.append, safe_infer
  L1647 is_typing_guard(node: nodes.If) -> bool
  L1124 _supports_membership_test_protocol(value: nodes.NodeNG) -> bool
  [bridge] L488 check_messages(*messages: str) -> Callable
    called by: BasicChecker.visit_assert, CompareToZeroChecker.visit_compare, TypeChecker.visit_compare
  [bridge] L1242 safe_infer(node: nodes.NodeNG, context=None) -> Optional[nodes.NodeNG]
    called by: RefactoringChecker._is_dict_get_block, BasicErrorChecker._check_redefinition, TypeChecker._check_membership_test
[#42] doc/exts/pylint_features.py
  L15 builder_inited(app)
    calls: DiagramWriter.write, BaseWriter.write
[#43] pylint/extensions/for_any_all.py
  L49 ConsiderUsingAnyOrAllChecker._build_suggested_string(node: nodes.For, final_return_bool: bool) -> str
[#44] pylint/lint/expand_modules.py
  L19 get_python_path(filepath: str) -> str
[#45] pylint/checkers/spelling.py
  L351 SpellingChecker._check_spelling(self, msgid, line, line_num)
    calls: PyLinter.check, UnittestLinter.add_message, BaseChecker.add_message
  L292 SpellingChecker.open(self)
[#46] pylint/checkers/variables.py
  L2142 VariablesChecker._is_never_evaluated(defnode: nodes.NamedExpr, defnode_parent: nodes.IfExp) -> bool
    calls: safe_infer
[#47] pylint/pyreverse/inspector.py
  L290 Linker.compute_module(self, context_name, mod_path)
[#48] pylint/reporters/ureports/text_writer.py
  L82 TextWriter.default_table(self, layout: 'Table', table_content: List[List[str]], cols_width: List[int]) -> None
    calls: DiagramWriter.write, BaseWriter.write
[#49] pylint/reporters/text.py
  L292 ColorizedTextReporter.__init__(self, output: Optional[TextIO]=None, color_mapping: Union[ColorMappingDict, Dict[str, Tuple[Optional[str], Optional[str]]], None]=None) -> None
  L136 colorize_ansi(msg: str, msg_style: Union[MessageStyle, str, None]=None, style: Optional[str]=None, **kwargs: Optional[str]) -> str
[#50] pylint/checkers/format.py
  L191 _last_token_on_line_is(tokens, line_end, token)
[#51] pylint/checkers/unicode.py
  L230 _byte_to_str_length(codec: str) -> int
[#52] pylint/testutils/unittest_linter.py
  L29 UnittestLinter.add_message(self, msg_id: str, line: Optional[int]=None, node: Optional[nodes.NodeNG]=None, args: Any=None, confidence: Optional[Confidence]=None, col_offset: Optional[int]=None, end_lineno: Optional[int]=None, end_col_offset: Optional[int]=None) -> None
    called by: EncodingChecker.process_tokens, CodeStyleChecker._check_consider_using_assignment_expr, OptionsManagerMixIn._parse_toml
[#53] pylint/reporters/ureports/nodes.py
  [bridge] L56 BaseLayout.append(self, child: VNode) -> None
    called by: remove_successives, _get_tests_info, builder_inited [doc/exts/pylint_extensions.py]
[#54] pylint/pyreverse/writer.py
  [bridge] L70 DiagramWriter.write(self, diadefs)
    called by: builder_inited [doc/exts/pylint_extensions.py], DotBackend.generate, _write_redirect_pages
[#55] pylint/reporters/ureports/base_writer.py
  [bridge] L63 BaseWriter.write(self, string: str) -> None
    called by: builder_inited [doc/exts/pylint_extensions.py], DotBackend.generate, _write_redirect_pages
```

## Pure 10k model response

```text
REASONING: The issue is related to how pylint processes note tags specified with the `--notes` option. The code responsible for parsing these notes is in the `EncodingChecker` class within the `pylint/checkers/misc.py` file. Specifically, the method `process_tokens` is where the logic for handling note tags is implemented.

FILES:
pylint/checkers/misc.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
"--notes" option ignores note tags that are entirely punctuation
### Bug description

If a note tag specified with the `--notes` option is entirely punctuation, pylint won't report a fixme warning (W0511).

```python
# YES: yes
# ???: no
```

`pylint test.py --notes="YES,???"` will return a fixme warning (W0511) for the first line, but not the second.

### Configuration

```ini
Default
```


### Command used

```shell
pylint test.py --notes="YES,???"
```


### Pylint output

```shell
************* Module test
test.py:1:1: W0511: YES: yes (fixme)
```


### Expected behavior

```
************* Module test
test.py:1:1: W0511: YES: yes (fixme)
test.py:2:1: W0511: ???: no (fixme)
```

### Pylint version

```shell
pylint 2.12.2
astroid 2.9.0
Python 3.10.2 (main, Feb  2 2022, 05:51:25) [Clang 13.0.0 (clang-1300.0.29.3)]
```


### OS / Environment

macOS 11.6.1

### Additional dependencies

_No response_

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
pylint/checkers/misc.py
  L155 EncodingChecker.process_tokens(self, tokens)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L119 EncodingChecker.open(self)
pylint/config/option.py
  L54 _yn_validator(opt, _, value)
pylint/testutils/functional/lint_module_output_update.py
  L38 LintModuleOutputUpdate._check_output_text(self, _: MessageCounter, expected_output: List[OutputLine], actual_output: List[OutputLine]) -> None
  L27 LintModuleOutputUpdate.__init__(self, test_file: FunctionalTestFile, config: Optional[Config]=None) -> None
pylint/testutils/decorator.py
  L56 set_config_directly(**kwargs)
  L12 set_config(**kwargs)
    calls: PyLinter.make_options
pylint/pyreverse/vcg_printer.py
  L189 VCGPrinter._open_graph(self) -> None
pylint/lint/pylinter.py
  L1390 PyLinter._report_evaluation(self)
  L222 PyLinter.make_options() -> Tuple[Tuple[str, OptionDict], ...]
    called by: set_config
  L1429 PyLinter._get_message_state_scope(self, msgid: str, line: Optional[int]=None, confidence: Optional[interfaces.Confidence]=None) -> Optional[Literal[0, 1, 2]]
  L1042 PyLinter.check(self, files_or_modules: Union[Sequence[str], str]) -> None
    calls: PyLinter._get_file_descr_from_stdin
    called by: Run.__init__, SpellingChecker._check_spelling
  L1154 PyLinter._get_file_descr_from_stdin(filepath: str) -> FileItem
    called by: PyLinter.check
  [bridge] L1597 PyLinter.add_message(self, msgid: str, line: Optional[int]=None, node: Optional[nodes.NodeNG]=None, args: Optional[Any]=None, confidence: Optional[interfaces.Confidence]=None, col_offset: Optional[int]=None, end_lineno: Optional[int]=None, end_col_offset: Optional[int]=None) -> None
    called by: EncodingChecker.process_tokens, CodeStyleChecker._check_consider_using_assignment_expr, OptionsManagerMixIn._parse_toml
pylint/checkers/similar.py
  L271 remove_successives(all_couples: CplIndexToCplLines_T) -> None
    calls: BaseLayout.append
    called by: Similar._find_common
  L314 filter_noncode_lines(ls_1: 'LineSet', stindex_1: Index, ls_2: 'LineSet', stindex_2: Index, common_lines_nb: int) -> int
    called by: Similar._find_common
  L403 Similar._compute_sims(self) -> List[Tuple[int, Set[LinesChunkLimits_T]]]
    calls: BaseLayout.append
    called by: SimilarChecker.close
  L469 Similar._find_common(self, lineset1: 'LineSet', lineset2: 'LineSet') -> Generator[Commonality, None, None]
    calls: remove_successives, filter_noncode_lines, hash_lineset
  L230 hash_lineset(lineset: 'LineSet', min_common_lines: int=DEFAULT_MIN_SIMILARITY_LINE) -> Tuple[HashToIndex_T, IndexToLines_T]
    calls: BaseLayout.append
    called by: Similar._find_common
  [bridge] L844 SimilarChecker.close(self)
    calls: Similar._compute_sims
    called by: DotPrinter.generate, DotBackend.generate
pylint/testutils/checker_test_case.py
  L35 CheckerTestCase.assertAddsMessages(self, *messages: MessageTest, ignore_position: bool=False) -> Generator[None, None, None]
    called by: CheckerTestCase.assertNoMessages
  L29 CheckerTestCase.assertNoMessages(self)
    calls: CheckerTestCase.assertAddsMessages
pylint/extensions/code_style.py
  L182 CodeStyleChecker._check_consider_using_assignment_expr(self, node: nodes.If) -> None
    calls: CodeStyleChecker._check_ignore_assignment_expr_suggestion, UnittestLinter.add_message, BaseChecker.add_message
  L276 CodeStyleChecker._check_ignore_assignment_expr_suggestion(node: nodes.If, name: Optional[str]) -> bool
    called by: CodeStyleChecker._check_consider_using_assignment_expr
script/bump_changelog.py
  L58 get_next_versions(version: str, version_type: VersionType) -> List[str]
  L126 do_checks(content, next_version, version, version_type)
pylint/testutils/output_line.py
  L114 OutputLine.from_csv(cls, row: Union[Sequence[str], str], check_endline: bool=True) -> 'OutputLine'
    calls: OutputLine._get_column
  L30 MalformedOutputLineException.__init__(self, row: Union[Sequence[str], str], exception: Exception) -> None
  L95 OutputLine._get_column(column: str) -> int
    called by: OutputLine.from_csv
pylint/utils/utils.py
  L332 _format_option_value(optdict, value)
    called by: _expand_default, _ini_format
  L360 _ini_format(stream: TextIO, options: List[Tuple]) -> None
    calls: _format_option_value
  [bridge] L126 get_rst_title(title, character)
    called by: builder_inited [doc/exts/pylint_extensions.py], _write_redirect_pages, _write_messages_list_page
pylint/testutils/get_test_info.py
  L11 _get_tests_info(input_dir: str, msg_dir: str, prefix: str, suffix: str) -> List[Tuple[str, str]]
    calls: BaseLayout.append
pylint/checkers/deprecated.py
  L125 DeprecatedMixin.deprecated_arguments(self, method: str) -> Iterable[Tuple[Union[int, None], str]]
pylint/epylint.py
  L140 py_run(command_options='', return_std=False, stdout=None, stderr=None)
  L79 lint(filename, options=())
pylint/checkers/refactoring/refactoring_checker.py
  L705 RefactoringChecker._is_dict_get_block(self, node)
    calls: safe_infer
  L575 RefactoringChecker.process_tokens(self, tokens)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L504 RefactoringChecker._check_simplifiable_if(self, node)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L770 RefactoringChecker._check_consider_using_min_max_builtin(self, node: nodes.If)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L933 RefactoringChecker._check_consider_using_comprehension_constructor(self, node)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L853 RefactoringChecker._check_simplifiable_ifexp(self, node)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L1034 RefactoringChecker._check_super_with_arguments(self, node)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L1638 RefactoringChecker._is_and_or_ternary(node)
pylint/checkers/strings.py
  L934 str_eval(token)
pylint/config/option_manager_mixin.py
  L299 OptionsManagerMixIn._parse_toml(self, config_file: Union[Path, str], parser: configparser.ConfigParser) -> None
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L25 _expand_default(self, option)
    calls: _format_option_value
pylint/reporters/base_reporter.py
  L41 BaseReporter.set_output(self, output: Optional[TextIO]=None) -> None
pylint/checkers/base.py
  L1439 BasicChecker.visit_assert(self, node: nodes.Assert) -> None
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L864 BasicErrorChecker._check_redefinition(self, redeftype, node)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L1881 NameChecker.leave_module(self, _: nodes.Module) -> None
    calls: BaseLayout.append
  L1107 BasicChecker.visit_comprehension(self, node: nodes.Comprehension) -> None
    calls: BasicChecker._check_using_constant_test, check_messages
  L1112 BasicChecker._check_using_constant_test(self, node, test)
    calls: UnittestLinter.add_message
    called by: BasicChecker.visit_comprehension, BasicChecker.visit_if
  L1379 BasicChecker.visit_break(self, node: nodes.Break) -> None
    calls: check_messages
  L1099 BasicChecker.visit_if(self, node: nodes.If) -> None
    calls: BasicChecker._check_using_constant_test, check_messages
  L1571 BasicChecker.visit_with(self, node: nodes.With) -> None
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
  L1103 BasicChecker.visit_ifexp(self, node: nodes.IfExp) -> None
    calls: BasicChecker._check_using_constant_test, check_messages
pylint/checkers/classes/class_checker.py
  L1762 ClassChecker._check_accessed_members(self, node, accessed)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
pylint/lint/run.py
  L73 Run.__init__(self, args, reporter=None, exit=True, do_exit=UNUSED_PARAM_SENTINEL)
    calls: _cpu_count, preprocess_options, PyLinter.check
  L22 _cpu_count() -> int
    called by: Run.__init__
pylint/testutils/global_test_linter.py
  L10 create_test_linter()
pylint/__init__.py
  L64 modify_sys_path() -> None
pylint/checkers/base_checker.py
  L150 BaseChecker.create_message_definition_from_tuple(self, msgid, msg_tuple)
  [bridge] L114 BaseChecker.add_message(self, msgid: str, line: Optional[int]=None, node: Optional[nodes.NodeNG]=None, args: Any=None, confidence: Optional[Confidence]=None, col_offset: Optional[int]=None, end_lineno: Optional[int]=None, end_col_offset: Optional[int]=None) -> None
    called by: EncodingChecker.process_tokens, CodeStyleChecker._check_consider_using_assignment_expr, OptionsManagerMixIn._parse_toml
pylint/extensions/comparetozero.py
  L55 CompareToZeroChecker.visit_compare(self, node: nodes.Compare) -> None
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
doc/exts/pylint_extensions.py
  L18 builder_inited(app)
    calls: BaseLayout.append, DiagramWriter.write, BaseWriter.write
pylint/pyreverse/dot_printer.py
  L129 DotPrinter.generate(self, outputfile: str) -> None
    calls: SimilarChecker.close, ImportsChecker.close
pylint/extensions/empty_comment.py
  L23 comment_part_of_string(line, comment_idx)
pylint/utils/file_state.py
  L58 FileState._collect_block_lines(self, msgs_store: 'MessageDefinitionStore', node: nodes.NodeNG, msg_state: MessageStateDict) -> None
  L132 FileState.handle_ignored_message(self, state_scope: Optional[Literal[0, 1, 2]], msgid: str, line: Optional[int]) -> None
pylint/checkers/typecheck.py
  L217 _string_distance(seq1, seq2)
  L1899 TypeChecker.visit_compare(self, node: nodes.Compare) -> None
    calls: TypeChecker._check_membership_test, check_messages
  L1885 TypeChecker._check_membership_test(self, node)
    calls: supports_membership_test, UnittestLinter.add_message
    called by: TypeChecker.visit_compare
  L1322 TypeChecker._check_isinstance_args(self, node)
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
pylint/extensions/_check_docs_utils.py
  L784 NumpyDocstring.match_param_docs(self) -> Tuple[Set[str], Set[str]]
pylint/testutils/functional/find_functional_tests.py
  L31 get_functional_test_files_from_directory(input_dir: Union[Path, str]) -> List[FunctionalTestFile]
    calls: BaseLayout.append
pylint/graph.py
  L86 DotBackend.generate(self, outputfile: Optional[str]=None, mapfile: Optional[str]=None) -> str
    calls: DiagramWriter.write, BaseWriter.write, SimilarChecker.close
doc/exts/pylint_messages.py
  L175 _write_redirect_pages(old_messages: OldMessagesDict) -> None
    calls: DiagramWriter.write, BaseWriter.write, get_rst_title
  L115 _write_messages_list_page(messages_dict: MessagesDict, old_messages_dict: OldMessagesDict) -> None
    calls: DiagramWriter.write, BaseWriter.write, get_rst_title
pylint/lint/report_functions.py
  L42 report_messages_by_module_stats(sect, stats: LinterStats, _: LinterStats)
    calls: BaseLayout.append
pylint/checkers/raw_metrics.py
  L102 get_type(tokens, start_index)
pylint/checkers/imports.py
  L685 ImportsChecker._record_import(self, node, importedmodnode)
    calls: BaseLayout.append
  L142 _make_tree_defs(mod_files_list)
  [bridge] L493 ImportsChecker.close(self)
    calls: UnittestLinter.add_message
    called by: DotPrinter.generate, DotBackend.generate
pylint/lint/utils.py
  L18 prepare_crash_report(ex: Exception, filepath: str, crash_file_path: str) -> Path
    calls: DiagramWriter.write, BaseWriter.write
  L71 preprocess_options(args, search_for)
    called by: Run.__init__
pylint/extensions/emptystring.py
  L50 CompareToEmptyStringChecker.visit_compare(self, node: nodes.Compare) -> None
    calls: UnittestLinter.add_message, BaseChecker.add_message, PyLinter.add_message
pylint/checkers/utils.py
  L1625 is_sys_guard(node: nodes.If) -> bool
  L1212 supports_membership_test(value: nodes.NodeNG) -> bool
    called by: TypeChecker._check_membership_test
  L860 uninferable_final_decorators(node: nodes.Decorators) -> List[Optional[Union[nodes.Attribute, nodes.Name]]]
    calls: BaseLayout.append, safe_infer
  L1647 is_typing_guard(node: nodes.If) -> bool
  L1124 _supports_membership_test_protocol(value: nodes.NodeNG) -> bool
  [bridge] L488 check_messages(*messages: str) -> Callable
    called by: BasicChecker.visit_assert, CompareToZeroChecker.visit_compare, TypeChecker.visit_compare
  [bridge] L1242 safe_infer(node: nodes.NodeNG, context=None) -> Optional[nodes.NodeNG]
    called by: RefactoringChecker._is_dict_get_block, BasicErrorChecker._check_redefinition, TypeChecker._check_membership_test
doc/exts/pylint_features.py
  L15 builder_inited(app)
    calls: DiagramWriter.write, BaseWriter.write
pylint/extensions/for_any_all.py
  L49 ConsiderUsingAnyOrAllChecker._build_suggested_string(node: nodes.For, final_return_bool: bool) -> str
pylint/lint/expand_modules.py
  L19 get_python_path(filepath: str) -> str
pylint/checkers/spelling.py
  L351 SpellingChecker._check_spelling(self, msgid, line, line_num)
    calls: PyLinter.check, UnittestLinter.add_message, BaseChecker.add_message
  L292 SpellingChecker.open(self)
pylint/checkers/variables.py
  L2142 VariablesChecker._is_never_evaluated(defnode: nodes.NamedExpr, defnode_parent: nodes.IfExp) -> bool
    calls: safe_infer
pylint/pyreverse/inspector.py
  L290 Linker.compute_module(self, context_name, mod_path)
pylint/reporters/ureports/text_writer.py
  L82 TextWriter.default_table(self, layout: 'Table', table_content: List[List[str]], cols_width: List[int]) -> None
    calls: DiagramWriter.write, BaseWriter.write
pylint/reporters/text.py
  L292 ColorizedTextReporter.__init__(self, output: Optional[TextIO]=None, color_mapping: Union[ColorMappingDict, Dict[str, Tuple[Optional[str], Optional[str]]], None]=None) -> None
  L136 colorize_ansi(msg: str, msg_style: Union[MessageStyle, str, None]=None, style: Optional[str]=None, **kwargs: Optional[str]) -> str
pylint/checkers/format.py
  L191 _last_token_on_line_is(tokens, line_end, token)
pylint/checkers/unicode.py
  L230 _byte_to_str_length(codec: str) -> int
pylint/testutils/unittest_linter.py
  L29 UnittestLinter.add_message(self, msg_id: str, line: Optional[int]=None, node: Optional[nodes.NodeNG]=None, args: Any=None, confidence: Optional[Confidence]=None, col_offset: Optional[int]=None, end_lineno: Optional[int]=None, end_col_offset: Optional[int]=None) -> None
    called by: EncodingChecker.process_tokens, CodeStyleChecker._check_consider_using_assignment_expr, OptionsManagerMixIn._parse_toml
pylint/reporters/ureports/nodes.py
  [bridge] L56 BaseLayout.append(self, child: VNode) -> None
    called by: remove_successives, _get_tests_info, builder_inited [doc/exts/pylint_extensions.py]
pylint/pyreverse/writer.py
  [bridge] L70 DiagramWriter.write(self, diadefs)
    called by: builder_inited [doc/exts/pylint_extensions.py], DotBackend.generate, _write_redirect_pages
pylint/reporters/ureports/base_writer.py
  [bridge] L63 BaseWriter.write(self, string: str) -> None
    called by: builder_inited [doc/exts/pylint_extensions.py], DotBackend.generate, _write_redirect_pages
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
