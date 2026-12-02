# pylint-dev__pylint-7993 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `pylint/reporters/text.py` |
| Gold in BM25 view | ✅ #1 of 57 files |
| View tokens | 4346 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `pylint/reporters/text.py` |
| SWE-agent `none` | ✅ | submitted | 5 | `pylint/reporters/text.py` |
| SWE-agent `mask` | ✅ | submitted | 6 | `pylint/reporters/text.py` |
| SWE-agent `custom` | ✅ | submitted | 5 | `pylint/reporters/text.py` |

## Issue

````text
Using custom braces in message template does not work
### Bug description

Have any list of errors:

On pylint 1.7 w/ python3.6 - I am able to use this as my message template
```
$ pylint test.py --msg-template='{{ "Category": "{category}" }}'
No config file found, using default configuration
************* Module [redacted].test
{ "Category": "convention" }
{ "Category": "error" }
{ "Category": "error" }
{ "Category": "convention" }
{ "Category": "convention" }
{ "Category": "convention" }
{ "Category": "error" }
```

However, on Python3.9 with Pylint 2.12.2, I get the following:
```
$ pylint test.py --msg-template='{{ "Category": "{category}" }}'
[redacted]/site-packages/pylint/reporters/text.py:206: UserWarning: Don't recognize the argument '{ "Category"' in the --msg-template. Are you sure it is supported on the current version of pylint?
  warnings.warn(
************* Module [redacted].test
" }
" }
" }
" }
" }
" }
```

Is this intentional or a bug?

### Configuration

_No response_

### Command used

```shell
pylint test.py --msg-template='{{ "Category": "{category}" }}'
```


### Pylint output

```shell
[redacted]/site-packages/pylint/reporters/text.py:206: UserWarning: Don't recognize the argument '{ "Category"' in the --msg-template. Are you sure it is supported on the current version of pylint?
  warnings.warn(
************* Module [redacted].test
" }
" }
" }
" }
" }
" }
```


### Expected behavior

Expect the dictionary to print out with `"Category"` as the key.

### Pylint version

```shell
Affected Version:
pylint 2.12.2
astroid 2.9.2
Python 3.9.9+ (heads/3.9-dirty:a2295a4, Dec 21 2021, 22:32:52) 
[GCC 4.8.5 20150623 (Red Hat 4.8.5-44)]


Previously working version:
No config file found, using default configuration
pylint 1.7.4, 
astroid 1.6.6
Python 3.6.8 (default, Nov 16 2020, 16:55:22) 
[GCC 4.8.5 20150623 (Red Hat 4.8.5-44)]
```


### OS / Environment

_No response_

### Additional dependencies

_No response_

````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] pylint/reporters/text.py  ◀ GOLD
  L166 TextReporter.on_set_current_module(self, module: str, filepath: str | None) -> None  ◀ GOLD
    called by: PyLinter.set_current_module  ◀ GOLD
  L290 ColorizedTextReporter.handle_message(self, msg: Message) -> None  ◀ GOLD
    calls: TextReporter.write_message, colorize_ansi, add  ◀ GOLD
  L188 TextReporter.write_message(self, msg: Message) -> None  ◀ GOLD
    calls: Message.format  ◀ GOLD
    called by: ColorizedTextReporter.handle_message  ◀ GOLD
  L224 ParseableTextReporter.__init__(self, output: TextIO | None=None) -> None  ◀ GOLD
  L114 colorize_ansi(msg: str, msg_style: MessageStyle | str | None=None, style: str='', **kwargs: str | None) -> str  ◀ GOLD
    called by: ColorizedTextReporter.handle_message  ◀ GOLD
  L159 TextReporter.__init__(self, output: TextIO | None=None) -> None  ◀ GOLD
[#2] pylint/config/help_formatter.py
  L33 _HelpFormatter.get_long_description() -> str
[#3] doc/exts/pylint_messages.py
  L319 _write_messages_list_page(messages_dict: MessagesDict, old_messages_dict: OldMessagesDict) -> None
    calls: DiagramWriter.write, BaseWriter.write
    called by: build_messages_pages
  L229 _get_category_directory(category: str) -> Path
    called by: _get_message_path, _write_message_page
  L145 _get_all_messages(linter: PyLinter) -> Tuple[MessagesDict, OldMessagesDict]
    calls: BaseLayout.append
    called by: build_messages_pages
  L312 _write_single_message_page(category_dir: Path, message: MessageData) -> None
    calls: DiagramWriter.write, BaseWriter.write
    called by: _write_message_page
  L233 _get_message_path(category: str, message: MessageData) -> Path
    calls: _get_category_directory
    called by: _message_needs_update
  L396 _write_redirect_old_page(category_dir: Path, old_name: Tuple[str, str], new_names: List[Tuple[str, str]]) -> None
    calls: DiagramWriter.write, BaseWriter.write
    called by: _write_redirect_pages
  L297 _write_single_shared_message_page(category_dir: Path, messages: List[MessageData]) -> None
    calls: DiagramWriter.write, BaseWriter.write
    called by: _write_message_page
  L238 _write_message_page(messages_dict: MessagesDict) -> None
    calls: _get_category_directory, _write_single_message_page, _write_single_shared_message_page
  L386 _write_redirect_pages(old_messages: OldMessagesDict) -> None
    calls: _write_redirect_old_page
    called by: build_messages_pages
  L219 _message_needs_update(message_data: MessageData, category: str) -> bool
    calls: _get_message_path
    called by: _write_message_page
  [bridge] L421 build_messages_pages(app: Optional[Sphinx]) -> None
    calls: _write_messages_list_page, _get_all_messages, _write_message_page
[#4] pylint/testutils/output_line.py
  L84 OutputLine.from_csv(cls, row: Sequence[str] | str, check_endline: bool=True) -> OutputLine
    calls: OutputLine._get_column
  L64 OutputLine._get_column(column: str | int) -> int
    called by: OutputLine.from_csv
[#5] pylint/lint/base_options.py
  L37 _make_linter_options(linter: PyLinter) -> Options
    called by: PyLinter.__init__
  L397 _make_run_options(self: Run) -> Options
    called by: Run.__init__
[#6] pylint/checkers/base_checker.py
  L193 BaseChecker.create_message_definition_from_tuple(self, msgid: str, msg_tuple: MessageDefinitionTuple) -> MessageDefinition
    calls: implements
    called by: BaseChecker.get_full_documentation
  L93 BaseChecker.__str__(self) -> str
    calls: _ArgumentsProvider.options_and_values, BaseChecker.get_full_documentation
  L168 BaseChecker.check_consistency(self) -> None
    calls: BaseLayout.append
  [bridge] L105 BaseChecker.get_full_documentation(self, msgs: dict[str, MessageDefinitionTuple], options: Iterator[tuple[str, OptionDict, Any]], reports: tuple[tuple[str, str, ReportsCallable], ...], doc: str | None=None, module: str | None=None, show_options: bool=True) -> str
    calls: BaseChecker.create_message_definition_from_tuple
    called by: BaseChecker.__str__, builder_inited
[#7] doc/data/messages/t/too-many-branches/good.py
  L1 num_to_word(x)
[#8] pylint/utils/file_state.py
  L93 FileState._set_state_on_block_lines(self, msgs_store: MessageDefinitionStore, node: nodes.NodeNG, msg: MessageDefinition, msg_state: dict[int, bool]) -> None
    calls: FileState._set_message_state_in_block
  L129 FileState._set_message_state_in_block(self, msg: MessageDefinition, lines: dict[int, bool], node: nodes.NodeNG, firstchildlineno: int) -> None
    called by: FileState._set_state_on_block_lines
  L37 FileState.__init__(self, modname: str | None=None, msg_store: MessageDefinitionStore | None=None, node: nodes.Module | None=None, *, is_base_filestate: bool=False) -> None
[#9] pylint/config/arguments_manager.py
  L599 _ArgumentsManager.load_configuration(self, **kwargs: Any) -> None
    called by: PyLinter.load_plugin_configuration
  L496 _ArgumentsManager.load_provider_defaults(self) -> None
    calls: _ArgumentsProvider.load_defaults
  L431 _ArgumentsManager.generate_config(self, stream: TextIO | None=None, skipsections: tuple[str, ...]=()) -> None
    calls: format_section
    called by: generate_interactive_config, _GenerateRCFileAction.__call__
  L508 _ArgumentsManager.read_config_file(self, config_file: Path | None=None, verbose: bool=False) -> None
  L296 _ArgumentsManager.register_options_provider(self, provider: ConfigProvider, own_group: bool=True) -> None
    calls: BaseLayout.append
  L681 _ArgumentsManager._generate_config_file(self) -> str
    calls: add
    called by: generate_interactive_config
  L63 _ArgumentsManager.__init__(self, prog: str, usage: str | None=None, description: str | None=None) -> None
  L583 _ArgumentsManager.load_config_file(self) -> None
    calls: _ArgumentsManager.global_set_option
  L671 _ArgumentsManager.global_set_option(self, opt: str, value: Any) -> None
    called by: _ArgumentsManager.load_config_file
  L653 _ArgumentsManager.cb_set_provider_option(self, option, opt, value, parser)
[#10] pylint/lint/utils.py
  L18 prepare_crash_report(ex: Exception, filepath: str, crash_file_path: str) -> Path
    calls: DiagramWriter.write
    called by: PyLinter._lint_files, PyLinter._get_asts
  L66 get_fatal_error_message(filepath: str, issue_template_path: Path) -> str
    called by: PyLinter._lint_files, PyLinter._get_asts
[#11] pylint/testutils/functional/lint_module_output_update.py
  L31 LintModuleOutputUpdate.__init__(self, test_file: FunctionalTestFile, config: Config | None=None) -> None
  L42 LintModuleOutputUpdate._check_output_text(self, _: MessageCounter, expected_output: list[OutputLine], actual_output: list[OutputLine]) -> None
[#12] pylint/lint/pylinter.py
  L940 PyLinter._astroid_module_checker(self) -> Iterator[Callable[[nodes.Module], bool | None]]
    calls: BaseLayout.append, implements
    called by: PyLinter.check
  L493 PyLinter.enable_fail_on_messages(self) -> None
    calls: BaseLayout.append, add
    called by: _config_initialization
  L1157 PyLinter._report_evaluation(self) -> int | None
    calls: load_results
  L745 PyLinter._lint_files(self, ast_mapping: dict[FileItem, nodes.Module | None], check_astroid_module: Callable[[nodes.Module], bool | None]) -> None
    calls: prepare_crash_report, get_fatal_error_message
    called by: PyLinter.check
  L647 PyLinter.check(self, files_or_modules: Sequence[str] | str) -> None
    calls: PyLinter._astroid_module_checker, PyLinter._lint_files
    called by: Run.__init__
  L381 PyLinter.load_plugin_configuration(self) -> None
    calls: _ArgumentsManager.load_configuration, PyLinter.add_message
    called by: _config_initialization
  L701 PyLinter._get_asts(self, fileitems: Iterator[FileItem], data: str | None) -> dict[FileItem, nodes.Module | None]
    calls: prepare_crash_report, get_fatal_error_message
    called by: PyLinter.check
  L896 PyLinter.set_current_module(self, modname: str | None, filepath: str | None=None) -> None
    calls: TextReporter.on_set_current_module
    called by: _config_initialization, PyLinter._get_asts
  L271 PyLinter.__init__(self, options: Options=(), reporter: reporters.BaseReporter | reporters.MultiReporter | None=None, option_groups: tuple[tuple[str, str], ...]=(), pylintrc: str | None=None) -> None
    calls: _make_linter_options
  [bridge] L1292 PyLinter.add_message(self, msgid: str, line: int | None=None, node: nodes.NodeNG | None=None, args: Any | None=None, confidence: interfaces.Confidence | None=None, col_offset: int | None=None, end_lineno: int | None=None, end_col_offset: int | None=None) -> None
    called by: _config_initialization, PyLinter._lint_files, PyLinter.load_plugin_configuration
[#13] pylint/epylint.py
  L64 lint(filename: str, options: Sequence[str]=()) -> int
  L145 py_run(command_options: str='', return_std: bool=False, stdout: TextIO | int | None=None, stderr: TextIO | int | None=None) -> tuple[StringIO, StringIO] | None
[#14] pylint/testutils/_primer/primer_run_command.py
  L53 RunCommand._filter_fatal_errors(messages: list[OldJsonExport]) -> list[Message]
    calls: BaseLayout.append
[#15] pylint/message/message.py
  L34 Message.__init__(self, msg_id: str, symbol: str, location: tuple[str, str, str, str, int, int] | MessageLocationTuple, msg: str, confidence: Confidence | None) -> None
  L73 Message.format(self, template: str) -> str
    called by: TextReporter.write_message
[#16] doc/data/messages/t/too-many-branches/bad.py
  L1 num_to_word(x)
[#17] pylint/config/_pylint_config/generate_command.py
  L21 generate_interactive_config(linter: PyLinter) -> None
    calls: _ArgumentsManager.generate_config, _ArgumentsManager._generate_config_file, OptionsManagerMixIn.generate_config
[#18] pylint/config/arguments_provider.py
  L81 _ArgumentsProvider.load_defaults(self) -> None
    called by: _ArgumentsManager.load_provider_defaults
  L100 _ArgumentsProvider.option_attrname(self, opt: str, optdict: OptionDict | None=None) -> str
  L185 _ArgumentsProvider.options_and_values(self, options: Options | None=None) -> Iterator[tuple[str, OptionDict, Any]]
    called by: get_plugins_info, _get_checkers_infos, BaseChecker.__str__
  L155 _ArgumentsProvider.options_by_section(self) -> Iterator[tuple[str, list[tuple[str, OptionDict, Any]]] | tuple[None, dict[str, list[tuple[str, OptionDict, Any]]]]]
    calls: BaseLayout.append
    called by: OptionsManagerMixIn.generate_config
[#19] pylint/lint/run.py
  L118 Run.__init__(self, args: Sequence[str], reporter: BaseReporter | None=None, exit: bool=True, do_exit: Any=UNUSED_PARAM_SENTINEL) -> None
    calls: _config_initialization, _make_run_options, PyLinter.check
[#20] pylint/utils/utils.py
  L359 format_section(stream: TextIO, section: str, options: list[tuple[str, OptionDict, Any]], doc: str | None=None) -> None
    called by: _ArgumentsManager.generate_config, OptionsManagerMixIn.generate_config
  L414 IsortDriver.__init__(self, config: argparse.Namespace) -> None
  [bridge] L134 get_rst_title(title: str, character: str) -> str
    called by: _write_messages_list_page, _write_redirect_old_page, builder_inited
[#21] pylint/checkers/deprecated.py
  L146 DeprecatedMixin.deprecated_arguments(self, method: str) -> Iterable[tuple[int | None, str]]
[#22] pylint/extensions/typing.py
  L166 TypingChecker.open(self) -> None
[#23] script/get_unused_message_id_category.py
  L21 get_next_code_category(message_ids: list[str]) -> int
[#24] pylint/config/callback_actions.py
  L261 _GenerateRCFileAction.__call__(self, parser: argparse.ArgumentParser, namespace: argparse.Namespace, values: str | Sequence[Any] | None, option_string: str | None='--generate-rcfile') -> None
    calls: _ArgumentsManager.generate_config, OptionsManagerMixIn.generate_config
[#25] doc/data/messages/t/too-many-return-statements/bad.py
  L1 to_string(x)
[#26] pylint/lint/message_state_handler.py
  L85 _MessageStateHandler._get_messages_to_set(self, msgid: str, enable: bool, ignore_unknown: bool=False) -> list[MessageDefinition]
[#27] pylint/testutils/checker_test_case.py
  L43 CheckerTestCase.assertAddsMessages(self, *messages: MessageTest, ignore_position: bool=False) -> Generator[None, None, None]
[#28] pylint/constants.py
  L105 _warn_about_old_home(pylint_home: pathlib.Path) -> None
    calls: DiagramWriter.write, BaseWriter.write
[#29] doc/exts/pylint_extensions.py
  L92 get_plugins_info(linter, doc_files)
    calls: _ArgumentsProvider.options_and_values
    called by: builder_inited
  L24 builder_inited(app: Optional[Sphinx]) -> None
    calls: get_plugins_info, BaseLayout.append, DiagramWriter.write
[#30] pylint/checkers/similar.py
  L250 remove_successive(all_couples: CplIndexToCplLines_T) -> None
    calls: BaseLayout.append
[#31] pylint/config/config_file_parser.py
  L34 _ConfigurationFileParser._parse_ini_file(self, file_path: Path) -> tuple[dict[str, str], list[str]]
[#32] pylint/config/config_initialization.py
  L20 _config_initialization(linter: PyLinter, args_list: list[str], reporter: reporters.BaseReporter | reporters.MultiReporter | None=None, config_file: None | str | Path=None, verbose_mode: bool=False) -> list[str]
    calls: PyLinter.enable_fail_on_messages, PyLinter.load_plugin_configuration
    called by: Run.__init__
[#33] pylint/checkers/unsupported_version.py
  L47 UnsupportedVersionChecker.open(self) -> None
[#34] pylint/config/option_manager_mixin.py
  L237 OptionsManagerMixIn.read_config_file(self, config_file: Path | None=None, verbose: bool=False) -> None
  [bridge] L197 OptionsManagerMixIn.generate_config(self, stream: TextIO | None=None, skipsections: tuple[str, ...]=()) -> None
    calls: format_section
    called by: generate_interactive_config, _GenerateRCFileAction.__call__
[#35] pylint/message/message_definition_store.py
  L26 MessageDefinitionStore.__init__(self) -> None
[#36] doc/data/messages/a/assert-on-string-literal/bad.py
  L1 test_division()
[#37] pylint/checkers/typecheck.py
  L1906 TypeChecker._includes_version_compatible_overload(self, attrs: list)
[#38] pylint/reporters/json_reporter.py
  L83 JSONReporter.serialize(message: Message) -> OldJsonExport
[#39] pylint/config/find_default_config_files.py
  L115 find_pylintrc() -> str | None
[#40] pylint/utils/docs.py
  L20 _get_checkers_infos(linter: PyLinter) -> dict[str, dict[str, Any]]
    calls: _ArgumentsProvider.options_and_values
[#41] pylint/__init__.py
  L80 modify_sys_path() -> None
[#42] pylint/testutils/get_test_info.py
  L13 _get_tests_info(input_dir: str, msg_dir: str, prefix: str, suffix: str) -> list[tuple[str, str]]
    calls: BaseLayout.append
[#43] pylint/interfaces.py
  L63 Interface.is_implemented_by(cls: type[Interface] | tuple[type[Interface], ...], instance: BaseChecker) -> bool
    calls: implements
  [bridge] L71 implements(obj: BaseChecker, interface: type[Interface] | tuple[type[Interface], ...]) -> bool
    called by: BaseChecker.create_message_definition_from_tuple, PyLinter._astroid_module_checker, Interface.is_implemented_by
[#44] pylint/lint/caching.py
  L28 load_results(base: str | Path, pylint_home: str | Path=PYLINT_HOME) -> LinterStats | None
    called by: PyLinter._report_evaluation
[#45] pylint/checkers/base/basic_error_checker.py
  L208 BasicErrorChecker.open(self) -> None
[#46] pylint/config/argument.py
  L91 _py_version_transformer(value: str) -> tuple[int, ...]
[#47] doc/data/messages/a/assert-on-string-literal/good.py
  L1 test_division()
[#48] pylint/checkers/unicode.py
  L420 UnicodeChecker._determine_codec(stream: io.BytesIO) -> tuple[str, int]
  L234 _byte_to_str_length(codec: str) -> int
[#49] pylint/checkers/format.py
  L277 FormatChecker._check_keyword_parentheses(self, tokens: list[tokenize.TokenInfo], start: int) -> None
    calls: PyLinter.add_message
[#50] pylint/extensions/private_import.py
  L104 PrivateImportChecker._name_is_private(name: str) -> bool
[#51] pylint/checkers/refactoring/recommendation_checker.py
  L66 RecommendationChecker.open(self) -> None
[#52] pylint/testutils/reporter_for_tests.py
  L37 GenericTestReporter.finalize(self) -> str
    calls: BaseLayout.append
[#53] pylint/pyreverse/utils.py
  L33 get_default_options() -> list[str]
[#54] pylint/reporters/ureports/nodes.py
  [bridge] L59 BaseLayout.append(self, child: VNode) -> None
    called by: PyLinter._astroid_module_checker, RunCommand._filter_fatal_errors, PyLinter.enable_fail_on_messages
[#55] pylint/pyreverse/writer.py
  [bridge] L60 DiagramWriter.write(self, diadefs: Iterable[ClassDiagram | PackageDiagram]) -> None
    called by: _write_messages_list_page, prepare_crash_report, _write_single_message_page
[#56] pylint/reporters/ureports/base_writer.py
  [bridge] L62 BaseWriter.write(self, string: str) -> None
    called by: _write_messages_list_page, prepare_crash_report, _write_single_message_page
[#57] doc/data/messages/a/assignment-from-no-return/bad.py
  [bridge] L1 add(x, y)
    called by: PyLinter.enable_fail_on_messages, ColorizedTextReporter.handle_message, _ArgumentsManager._generate_config_file
```

## Pure 10k model response

```text
REASONING: The issue is related to the `--msg-template` option in Pylint, which is used to customize the output format. The problem arises because the template uses curly braces `{}` which are not recognized by the `TextReporter` class in Pylint 2.12.2. This suggests that the `TextReporter` class has been updated to handle curly braces differently, causing the error.

FILES:
pylint/reporters/text.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Using custom braces in message template does not work
### Bug description

Have any list of errors:

On pylint 1.7 w/ python3.6 - I am able to use this as my message template
```
$ pylint test.py --msg-template='{{ "Category": "{category}" }}'
No config file found, using default configuration
************* Module [redacted].test
{ "Category": "convention" }
{ "Category": "error" }
{ "Category": "error" }
{ "Category": "convention" }
{ "Category": "convention" }
{ "Category": "convention" }
{ "Category": "error" }
```

However, on Python3.9 with Pylint 2.12.2, I get the following:
```
$ pylint test.py --msg-template='{{ "Category": "{category}" }}'
[redacted]/site-packages/pylint/reporters/text.py:206: UserWarning: Don't recognize the argument '{ "Category"' in the --msg-template. Are you sure it is supported on the current version of pylint?
  warnings.warn(
************* Module [redacted].test
" }
" }
" }
" }
" }
" }
```

Is this intentional or a bug?

### Configuration

_No response_

### Command used

```shell
pylint test.py --msg-template='{{ "Category": "{category}" }}'
```


### Pylint output

```shell
[redacted]/site-packages/pylint/reporters/text.py:206: UserWarning: Don't recognize the argument '{ "Category"' in the --msg-template. Are you sure it is supported on the current version of pylint?
  warnings.warn(
************* Module [redacted].test
" }
" }
" }
" }
" }
" }
```


### Expected behavior

Expect the dictionary to print out with `"Category"` as the key.

### Pylint version

```shell
Affected Version:
pylint 2.12.2
astroid 2.9.2
Python 3.9.9+ (heads/3.9-dirty:a2295a4, Dec 21 2021, 22:32:52) 
[GCC 4.8.5 20150623 (Red Hat 4.8.5-44)]


Previously working version:
No config file found, using default configuration
pylint 1.7.4, 
astroid 1.6.6
Python 3.6.8 (default, Nov 16 2020, 16:55:22) 
[GCC 4.8.5 20150623 (Red Hat 4.8.5-44)]
```


### OS / Environment

_No response_

### Additional dependencies

_No response_

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
pylint/reporters/text.py
  L166 TextReporter.on_set_current_module(self, module: str, filepath: str | None) -> None
    called by: PyLinter.set_current_module
  L290 ColorizedTextReporter.handle_message(self, msg: Message) -> None
    calls: TextReporter.write_message, colorize_ansi, add
  L188 TextReporter.write_message(self, msg: Message) -> None
    calls: Message.format
    called by: ColorizedTextReporter.handle_message
  L224 ParseableTextReporter.__init__(self, output: TextIO | None=None) -> None
  L114 colorize_ansi(msg: str, msg_style: MessageStyle | str | None=None, style: str='', **kwargs: str | None) -> str
    called by: ColorizedTextReporter.handle_message
  L159 TextReporter.__init__(self, output: TextIO | None=None) -> None
pylint/config/help_formatter.py
  L33 _HelpFormatter.get_long_description() -> str
doc/exts/pylint_messages.py
  L319 _write_messages_list_page(messages_dict: MessagesDict, old_messages_dict: OldMessagesDict) -> None
    calls: DiagramWriter.write, BaseWriter.write
    called by: build_messages_pages
  L229 _get_category_directory(category: str) -> Path
    called by: _get_message_path, _write_message_page
  L145 _get_all_messages(linter: PyLinter) -> Tuple[MessagesDict, OldMessagesDict]
    calls: BaseLayout.append
    called by: build_messages_pages
  L312 _write_single_message_page(category_dir: Path, message: MessageData) -> None
    calls: DiagramWriter.write, BaseWriter.write
    called by: _write_message_page
  L233 _get_message_path(category: str, message: MessageData) -> Path
    calls: _get_category_directory
    called by: _message_needs_update
  L396 _write_redirect_old_page(category_dir: Path, old_name: Tuple[str, str], new_names: List[Tuple[str, str]]) -> None
    calls: DiagramWriter.write, BaseWriter.write
    called by: _write_redirect_pages
  L297 _write_single_shared_message_page(category_dir: Path, messages: List[MessageData]) -> None
    calls: DiagramWriter.write, BaseWriter.write
    called by: _write_message_page
  L238 _write_message_page(messages_dict: MessagesDict) -> None
    calls: _get_category_directory, _write_single_message_page, _write_single_shared_message_page
  L386 _write_redirect_pages(old_messages: OldMessagesDict) -> None
    calls: _write_redirect_old_page
    called by: build_messages_pages
  L219 _message_needs_update(message_data: MessageData, category: str) -> bool
    calls: _get_message_path
    called by: _write_message_page
  [bridge] L421 build_messages_pages(app: Optional[Sphinx]) -> None
    calls: _write_messages_list_page, _get_all_messages, _write_message_page
pylint/testutils/output_line.py
  L84 OutputLine.from_csv(cls, row: Sequence[str] | str, check_endline: bool=True) -> OutputLine
    calls: OutputLine._get_column
  L64 OutputLine._get_column(column: str | int) -> int
    called by: OutputLine.from_csv
pylint/lint/base_options.py
  L37 _make_linter_options(linter: PyLinter) -> Options
    called by: PyLinter.__init__
  L397 _make_run_options(self: Run) -> Options
    called by: Run.__init__
pylint/checkers/base_checker.py
  L193 BaseChecker.create_message_definition_from_tuple(self, msgid: str, msg_tuple: MessageDefinitionTuple) -> MessageDefinition
    calls: implements
    called by: BaseChecker.get_full_documentation
  L93 BaseChecker.__str__(self) -> str
    calls: _ArgumentsProvider.options_and_values, BaseChecker.get_full_documentation
  L168 BaseChecker.check_consistency(self) -> None
    calls: BaseLayout.append
  [bridge] L105 BaseChecker.get_full_documentation(self, msgs: dict[str, MessageDefinitionTuple], options: Iterator[tuple[str, OptionDict, Any]], reports: tuple[tuple[str, str, ReportsCallable], ...], doc: str | None=None, module: str | None=None, show_options: bool=True) -> str
    calls: BaseChecker.create_message_definition_from_tuple
    called by: BaseChecker.__str__, builder_inited
doc/data/messages/t/too-many-branches/good.py
  L1 num_to_word(x)
pylint/utils/file_state.py
  L93 FileState._set_state_on_block_lines(self, msgs_store: MessageDefinitionStore, node: nodes.NodeNG, msg: MessageDefinition, msg_state: dict[int, bool]) -> None
    calls: FileState._set_message_state_in_block
  L129 FileState._set_message_state_in_block(self, msg: MessageDefinition, lines: dict[int, bool], node: nodes.NodeNG, firstchildlineno: int) -> None
    called by: FileState._set_state_on_block_lines
  L37 FileState.__init__(self, modname: str | None=None, msg_store: MessageDefinitionStore | None=None, node: nodes.Module | None=None, *, is_base_filestate: bool=False) -> None
pylint/config/arguments_manager.py
  L599 _ArgumentsManager.load_configuration(self, **kwargs: Any) -> None
    called by: PyLinter.load_plugin_configuration
  L496 _ArgumentsManager.load_provider_defaults(self) -> None
    calls: _ArgumentsProvider.load_defaults
  L431 _ArgumentsManager.generate_config(self, stream: TextIO | None=None, skipsections: tuple[str, ...]=()) -> None
    calls: format_section
    called by: generate_interactive_config, _GenerateRCFileAction.__call__
  L508 _ArgumentsManager.read_config_file(self, config_file: Path | None=None, verbose: bool=False) -> None
  L296 _ArgumentsManager.register_options_provider(self, provider: ConfigProvider, own_group: bool=True) -> None
    calls: BaseLayout.append
  L681 _ArgumentsManager._generate_config_file(self) -> str
    calls: add
    called by: generate_interactive_config
  L63 _ArgumentsManager.__init__(self, prog: str, usage: str | None=None, description: str | None=None) -> None
  L583 _ArgumentsManager.load_config_file(self) -> None
    calls: _ArgumentsManager.global_set_option
  L671 _ArgumentsManager.global_set_option(self, opt: str, value: Any) -> None
    called by: _ArgumentsManager.load_config_file
  L653 _ArgumentsManager.cb_set_provider_option(self, option, opt, value, parser)
pylint/lint/utils.py
  L18 prepare_crash_report(ex: Exception, filepath: str, crash_file_path: str) -> Path
    calls: DiagramWriter.write
    called by: PyLinter._lint_files, PyLinter._get_asts
  L66 get_fatal_error_message(filepath: str, issue_template_path: Path) -> str
    called by: PyLinter._lint_files, PyLinter._get_asts
pylint/testutils/functional/lint_module_output_update.py
  L31 LintModuleOutputUpdate.__init__(self, test_file: FunctionalTestFile, config: Config | None=None) -> None
  L42 LintModuleOutputUpdate._check_output_text(self, _: MessageCounter, expected_output: list[OutputLine], actual_output: list[OutputLine]) -> None
pylint/lint/pylinter.py
  L940 PyLinter._astroid_module_checker(self) -> Iterator[Callable[[nodes.Module], bool | None]]
    calls: BaseLayout.append, implements
    called by: PyLinter.check
  L493 PyLinter.enable_fail_on_messages(self) -> None
    calls: BaseLayout.append, add
    called by: _config_initialization
  L1157 PyLinter._report_evaluation(self) -> int | None
    calls: load_results
  L745 PyLinter._lint_files(self, ast_mapping: dict[FileItem, nodes.Module | None], check_astroid_module: Callable[[nodes.Module], bool | None]) -> None
    calls: prepare_crash_report, get_fatal_error_message
    called by: PyLinter.check
  L647 PyLinter.check(self, files_or_modules: Sequence[str] | str) -> None
    calls: PyLinter._astroid_module_checker, PyLinter._lint_files
    called by: Run.__init__
  L381 PyLinter.load_plugin_configuration(self) -> None
    calls: _ArgumentsManager.load_configuration, PyLinter.add_message
    called by: _config_initialization
  L701 PyLinter._get_asts(self, fileitems: Iterator[FileItem], data: str | None) -> dict[FileItem, nodes.Module | None]
    calls: prepare_crash_report, get_fatal_error_message
    called by: PyLinter.check
  L896 PyLinter.set_current_module(self, modname: str | None, filepath: str | None=None) -> None
    calls: TextReporter.on_set_current_module
    called by: _config_initialization, PyLinter._get_asts
  L271 PyLinter.__init__(self, options: Options=(), reporter: reporters.BaseReporter | reporters.MultiReporter | None=None, option_groups: tuple[tuple[str, str], ...]=(), pylintrc: str | None=None) -> None
    calls: _make_linter_options
  [bridge] L1292 PyLinter.add_message(self, msgid: str, line: int | None=None, node: nodes.NodeNG | None=None, args: Any | None=None, confidence: interfaces.Confidence | None=None, col_offset: int | None=None, end_lineno: int | None=None, end_col_offset: int | None=None) -> None
    called by: _config_initialization, PyLinter._lint_files, PyLinter.load_plugin_configuration
pylint/epylint.py
  L64 lint(filename: str, options: Sequence[str]=()) -> int
  L145 py_run(command_options: str='', return_std: bool=False, stdout: TextIO | int | None=None, stderr: TextIO | int | None=None) -> tuple[StringIO, StringIO] | None
pylint/testutils/_primer/primer_run_command.py
  L53 RunCommand._filter_fatal_errors(messages: list[OldJsonExport]) -> list[Message]
    calls: BaseLayout.append
pylint/message/message.py
  L34 Message.__init__(self, msg_id: str, symbol: str, location: tuple[str, str, str, str, int, int] | MessageLocationTuple, msg: str, confidence: Confidence | None) -> None
  L73 Message.format(self, template: str) -> str
    called by: TextReporter.write_message
doc/data/messages/t/too-many-branches/bad.py
  L1 num_to_word(x)
pylint/config/_pylint_config/generate_command.py
  L21 generate_interactive_config(linter: PyLinter) -> None
    calls: _ArgumentsManager.generate_config, _ArgumentsManager._generate_config_file, OptionsManagerMixIn.generate_config
pylint/config/arguments_provider.py
  L81 _ArgumentsProvider.load_defaults(self) -> None
    called by: _ArgumentsManager.load_provider_defaults
  L100 _ArgumentsProvider.option_attrname(self, opt: str, optdict: OptionDict | None=None) -> str
  L185 _ArgumentsProvider.options_and_values(self, options: Options | None=None) -> Iterator[tuple[str, OptionDict, Any]]
    called by: get_plugins_info, _get_checkers_infos, BaseChecker.__str__
  L155 _ArgumentsProvider.options_by_section(self) -> Iterator[tuple[str, list[tuple[str, OptionDict, Any]]] | tuple[None, dict[str, list[tuple[str, OptionDict, Any]]]]]
    calls: BaseLayout.append
    called by: OptionsManagerMixIn.generate_config
pylint/lint/run.py
  L118 Run.__init__(self, args: Sequence[str], reporter: BaseReporter | None=None, exit: bool=True, do_exit: Any=UNUSED_PARAM_SENTINEL) -> None
    calls: _config_initialization, _make_run_options, PyLinter.check
pylint/utils/utils.py
  L359 format_section(stream: TextIO, section: str, options: list[tuple[str, OptionDict, Any]], doc: str | None=None) -> None
    called by: _ArgumentsManager.generate_config, OptionsManagerMixIn.generate_config
  L414 IsortDriver.__init__(self, config: argparse.Namespace) -> None
  [bridge] L134 get_rst_title(title: str, character: str) -> str
    called by: _write_messages_list_page, _write_redirect_old_page, builder_inited
pylint/checkers/deprecated.py
  L146 DeprecatedMixin.deprecated_arguments(self, method: str) -> Iterable[tuple[int | None, str]]
pylint/extensions/typing.py
  L166 TypingChecker.open(self) -> None
script/get_unused_message_id_category.py
  L21 get_next_code_category(message_ids: list[str]) -> int
pylint/config/callback_actions.py
  L261 _GenerateRCFileAction.__call__(self, parser: argparse.ArgumentParser, namespace: argparse.Namespace, values: str | Sequence[Any] | None, option_string: str | None='--generate-rcfile') -> None
    calls: _ArgumentsManager.generate_config, OptionsManagerMixIn.generate_config
doc/data/messages/t/too-many-return-statements/bad.py
  L1 to_string(x)
pylint/lint/message_state_handler.py
  L85 _MessageStateHandler._get_messages_to_set(self, msgid: str, enable: bool, ignore_unknown: bool=False) -> list[MessageDefinition]
pylint/testutils/checker_test_case.py
  L43 CheckerTestCase.assertAddsMessages(self, *messages: MessageTest, ignore_position: bool=False) -> Generator[None, None, None]
pylint/constants.py
  L105 _warn_about_old_home(pylint_home: pathlib.Path) -> None
    calls: DiagramWriter.write, BaseWriter.write
doc/exts/pylint_extensions.py
  L92 get_plugins_info(linter, doc_files)
    calls: _ArgumentsProvider.options_and_values
    called by: builder_inited
  L24 builder_inited(app: Optional[Sphinx]) -> None
    calls: get_plugins_info, BaseLayout.append, DiagramWriter.write
pylint/checkers/similar.py
  L250 remove_successive(all_couples: CplIndexToCplLines_T) -> None
    calls: BaseLayout.append
pylint/config/config_file_parser.py
  L34 _ConfigurationFileParser._parse_ini_file(self, file_path: Path) -> tuple[dict[str, str], list[str]]
pylint/config/config_initialization.py
  L20 _config_initialization(linter: PyLinter, args_list: list[str], reporter: reporters.BaseReporter | reporters.MultiReporter | None=None, config_file: None | str | Path=None, verbose_mode: bool=False) -> list[str]
    calls: PyLinter.enable_fail_on_messages, PyLinter.load_plugin_configuration
    called by: Run.__init__
pylint/checkers/unsupported_version.py
  L47 UnsupportedVersionChecker.open(self) -> None
pylint/config/option_manager_mixin.py
  L237 OptionsManagerMixIn.read_config_file(self, config_file: Path | None=None, verbose: bool=False) -> None
  [bridge] L197 OptionsManagerMixIn.generate_config(self, stream: TextIO | None=None, skipsections: tuple[str, ...]=()) -> None
    calls: format_section
    called by: generate_interactive_config, _GenerateRCFileAction.__call__
pylint/message/message_definition_store.py
  L26 MessageDefinitionStore.__init__(self) -> None
doc/data/messages/a/assert-on-string-literal/bad.py
  L1 test_division()
pylint/checkers/typecheck.py
  L1906 TypeChecker._includes_version_compatible_overload(self, attrs: list)
pylint/reporters/json_reporter.py
  L83 JSONReporter.serialize(message: Message) -> OldJsonExport
pylint/config/find_default_config_files.py
  L115 find_pylintrc() -> str | None
pylint/utils/docs.py
  L20 _get_checkers_infos(linter: PyLinter) -> dict[str, dict[str, Any]]
    calls: _ArgumentsProvider.options_and_values
pylint/__init__.py
  L80 modify_sys_path() -> None
pylint/testutils/get_test_info.py
  L13 _get_tests_info(input_dir: str, msg_dir: str, prefix: str, suffix: str) -> list[tuple[str, str]]
    calls: BaseLayout.append
pylint/interfaces.py
  L63 Interface.is_implemented_by(cls: type[Interface] | tuple[type[Interface], ...], instance: BaseChecker) -> bool
    calls: implements
  [bridge] L71 implements(obj: BaseChecker, interface: type[Interface] | tuple[type[Interface], ...]) -> bool
    called by: BaseChecker.create_message_definition_from_tuple, PyLinter._astroid_module_checker, Interface.is_implemented_by
pylint/lint/caching.py
  L28 load_results(base: str | Path, pylint_home: str | Path=PYLINT_HOME) -> LinterStats | None
    called by: PyLinter._report_evaluation
pylint/checkers/base/basic_error_checker.py
  L208 BasicErrorChecker.open(self) -> None
pylint/config/argument.py
  L91 _py_version_transformer(value: str) -> tuple[int, ...]
doc/data/messages/a/assert-on-string-literal/good.py
  L1 test_division()
pylint/checkers/unicode.py
  L420 UnicodeChecker._determine_codec(stream: io.BytesIO) -> tuple[str, int]
  L234 _byte_to_str_length(codec: str) -> int
pylint/checkers/format.py
  L277 FormatChecker._check_keyword_parentheses(self, tokens: list[tokenize.TokenInfo], start: int) -> None
    calls: PyLinter.add_message
pylint/extensions/private_import.py
  L104 PrivateImportChecker._name_is_private(name: str) -> bool
pylint/checkers/refactoring/recommendation_checker.py
  L66 RecommendationChecker.open(self) -> None
pylint/testutils/reporter_for_tests.py
  L37 GenericTestReporter.finalize(self) -> str
    calls: BaseLayout.append
pylint/pyreverse/utils.py
  L33 get_default_options() -> list[str]
pylint/reporters/ureports/nodes.py
  [bridge] L59 BaseLayout.append(self, child: VNode) -> None
    called by: PyLinter._astroid_module_checker, RunCommand._filter_fatal_errors, PyLinter.enable_fail_on_messages
pylint/pyreverse/writer.py
  [bridge] L60 DiagramWriter.write(self, diadefs: Iterable[ClassDiagram | PackageDiagram]) -> None
    called by: _write_messages_list_page, prepare_crash_report, _write_single_message_page
pylint/reporters/ureports/base_writer.py
  [bridge] L62 BaseWriter.write(self, string: str) -> None
    called by: _write_messages_list_page, prepare_crash_report, _write_single_message_page
doc/data/messages/a/assignment-from-no-return/bad.py
  [bridge] L1 add(x, y)
    called by: PyLinter.enable_fail_on_messages, ColorizedTextReporter.handle_message, _ArgumentsManager._generate_config_file
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
