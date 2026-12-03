# pytest-dev__pytest-6116 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `src/_pytest/main.py` |
| Gold in BM25 view | ✅ #27 of 34 files |
| View tokens | 1815 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `src/_pytest/config/argparsing.py` |
| SWE-agent `none` | ❌ | submitted | 6 | `src/_pytest/python_api.py` |
| SWE-agent `mask` | ❌ | submitted | 5 | `src/_pytest/config/argparsing.py` |
| SWE-agent `custom` | ❌ | submitted | 5 | `src/_pytest/config/argparsing.py` |

## Issue

```text
pytest --collect-only needs a one char shortcut command
I find myself needing to run `--collect-only` very often and that cli argument is a very long to type one. 

I do think that it would be great to allocate a character for it, not sure which one yet. Please use up/down thumbs to vote if you would find it useful or not and eventually proposing which char should be used. 

Clearly this is a change very easy to implement but first I want to see if others would find it useful or not.
pytest --collect-only needs a one char shortcut command
I find myself needing to run `--collect-only` very often and that cli argument is a very long to type one. 

I do think that it would be great to allocate a character for it, not sure which one yet. Please use up/down thumbs to vote if you would find it useful or not and eventually proposing which char should be used. 

Clearly this is a change very easy to implement but first I want to see if others would find it useful or not.

```

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] src/_pytest/python_api.py
  L337 approx(expected, rel=None, abs=None, nan_ok=False)
  L133 ApproxNumpy._yield_comparisons(self, actual)
  L565 raises(expected_exception: Union['Type[_E]', Tuple['Type[_E]', ...]], *args: Any, match: Optional[Union[str, 'Pattern']]=None, **kwargs: Any) -> Union['RaisesContext[_E]', Optional[_pytest._code.ExceptionInfo[_E]]]
  L281 ApproxScalar.tolerance(self)
  L89 ApproxBase._check_type(self)
  L245 ApproxScalar.__eq__(self, actual)
[#2] src/_pytest/capture.py
  L740 _readline_workaround()
  L281 capfd(request)
  L298 capfdbinary(request)
  L315 _install_capture_fixture_on_item(request, capture_class)
  L765 _py36_windowsconsoleio_workaround(stream)
  L255 capsys(request)
  L268 capsysbinary(request)
  L724 _colorama_workaround()
[#3] src/_pytest/hookspec.py
  L250 pytest_pycollect_makemodule(path, parent)
  L362 pytest_runtest_teardown(item, nextitem)
  L38 pytest_addoption(parser, pluginmanager)
  L472 pytest_assertion_pass(item, lineno, orig, expl)
  L315 pytest_runtest_protocol(item, nextitem)
  L188 pytest_ignore_collect(path, config)
[#4] src/_pytest/python.py
  L919 Metafunc.parametrize(self, argnames, argvalues, indirect=False, ids=None, scope=None)
  L133 pytest_configure(config)
  L674 _get_first_non_fixture_func(obj, names)
  L201 pytest_pycollect_makeitem(collector, name, obj)
  L1096 _find_parametrized_scope(argnames, arg2fixturedefs, indirect)
  L442 Module._inject_setup_module_fixture(self)
  L498 Module._importtestmodule(self)
[#5] src/_pytest/reports.py
  L207 TestReport.__init__(self, nodeid, location, keywords, outcome, longrepr, when, sections=(), duration=0, user_properties=None, **extra)
  L175 BaseReport._from_json(cls, reportdict)
[#6] src/_pytest/debugging.py
  L128 pytestPDB._get_pdb_wrapper_class(cls, pdb_cls, capman)
[#7] src/_pytest/fixtures.py
  L1064 fixture(callable_or_scope=None, *args, scope='function', params=None, autouse=False, ids=None, name=None)
  L468 FixtureRequest.getfixturevalue(self, argname)
  L967 wrap_function_to_error_out_if_called_directly(function, fixture_marker)
  L1300 FixtureManager._getautousenames(self, nodeid)
  L447 FixtureRequest.applymarker(self, marker)
  L913 resolve_fixture_function(fixturedef, request)
  L785 _teardown_yield_fixture(fixturefunc, it)
  L311 FuncFixtureInfo.prune_dependency_tree(self)
  L111 add_funcarg_pseudo_fixture_def(collector, metafunc, fixturemanager)
[#8] src/_pytest/config/argparsing.py
  L173 Argument.__init__(self, *names, **attrs)
  L302 OptionGroup.addoption(self, *optnames, **attrs)
  L253 Argument._set_opt_strings(self, opts)
[#9] src/_pytest/assertion/__init__.py
  L36 register_assert_rewrite(*names)
[#10] src/_pytest/assertion/rewrite.py
  L334 _saferepr(obj)
  L348 _format_assertmsg(obj)
  L67 AssertionRewritingHook.find_spec(self, name, path=None, target=None)
  L147 AssertionRewritingHook._early_rewrite_bailout(self, name, state)
  L107 AssertionRewritingHook.exec_module(self, module)
  L1024 try_makedirs(cache_dir) -> bool
[#11] src/_pytest/compat.py
  L104 getfuncargnames(function, *, name: str='', is_method=False, cls=None)
  L239 get_real_func(obj)
  L47 fspath(p)
[#12] src/_pytest/_code/code.py
  L1082 filter_traceback(entry)
  L334 Traceback.filter(self, fn=lambda x: not x.ishidden())
  L302 Traceback.cut(self, path=None, lineno=None, firstlineno=None, excludepath=None)
  L346 Traceback.getcrashentry(self)
  L1009 ReprFileLocation.toterminal(self, tw) -> None
  L784 FormattedExcinfo._truncate_recursive_traceback(self, traceback)
[#13] src/_pytest/cacheprovider.py
  L69 Cache.makedir(self, name)
[#14] src/_pytest/recwarn.py
  L35 deprecated_call(func=None, *args, **kwargs)
  L77 warns(expected_warning: Union['Type[Warning]', Tuple['Type[Warning]', ...]], *args: Any, match: Optional[Union[str, 'Pattern']]=None, **kwargs: Any) -> Union['WarningsChecker', Any]
[#15] src/_pytest/outcomes.py
  L139 xfail(reason: str='') -> 'NoReturn'
  L92 skip(msg: str='', *, allow_module_level: bool=False) -> 'NoReturn'
[#16] src/_pytest/mark/structures.py
  L296 MarkGenerator.__getattr__(self, name: str) -> MarkDecorator
  L271 store_mark(obj, mark)
  L390 NodeMarkers.find(self, name)
[#17] src/_pytest/assertion/util.py
  L188 _diff_text(left: str, right: str, verbose: int=0) -> List[str]
  L294 _compare_eq_sequence(left: Sequence[Any], right: Sequence[Any], verbose: int=0) -> List[str]
[#18] src/_pytest/pytester.py
  L822 Testdir.inline_run(self, *args, plugins=(), no_reraise_ctrlc=False)
  L550 Testdir.finalize(self)
  L958 Testdir.parseconfig(self, *args)
  L1022 Testdir.getmodulecol(self, source, configargs=(), withinit=False)
  L1203 Testdir.runpytest_subprocess(self, *args, timeout=None) -> RunResult
  L1372 LineMatcher.fnmatch_lines(self, lines2)
[#19] src/_pytest/monkeypatch.py
  L286 MonkeyPatch.undo(self)
  L133 MonkeyPatch.setattr(self, target, name, value=notset, raising=True)
  L111 MonkeyPatch.context(self)
  L222 MonkeyPatch.setenv(self, name, value, prepend=None)
  L170 MonkeyPatch.delattr(self, target, name=notset, raising=True)
[#20] testing/python/metafunc.py
  L75 TestMetafunc.test_find_parametrized_scope(self)
[#21] src/_pytest/terminal.py
  L1070 _make_plural(count, noun)
[#22] testing/python/collect.py
  L1147 test_dont_collect_non_function_callable(testdir)
[#23] src/_pytest/junitxml.py
  L344 _check_record_param_type(param, v)
[#24] src/_pytest/tmpdir.py
  L117 pytest_configure(config) -> None
[#25] src/_pytest/config/__init__.py
  L598 _get_plugin_specs_as_list(specs)
  L361 PytestPluginManager.pytest_configure(self, config)
  L379 PytestPluginManager._set_initial_conftests(self, namespace)
[#26] src/_pytest/assertion/truncate.py
  L37 _truncate_explanation(input_lines, max_lines=None, max_chars=None)
[#27] src/_pytest/main.py  ◀ GOLD
  L666 Session._matchnodes(self, matching, names)  ◀ GOLD
  L502 Session._collect(self, arg)  ◀ GOLD
  L46 pytest_addoption(parser)  ◀ GOLD
[#28] src/_pytest/doctest.py
  L632 _get_report_choice(key: str) -> int
  L584 _get_checker() -> 'doctest.OutputChecker'
[#29] src/_pytest/_code/source.py
  L308 getstatementrange_ast(lineno: int, source: Source, assertion: bool=False, astnode: Optional[ast.AST]=None) -> Tuple[ast.AST, int, int]
[#30] src/_pytest/mark/__init__.py
  L146 pytest_configure(config)
[#31] testing/python/fixtures.py
  L1653 TestAutouseDiscovery.test_callables_nocode(self, testdir)
  L4055 test_fixture_param_shadowing(testdir)
[#32] testing/python/approx.py
  L165 TestApprox.test_default_tolerances(self)
[#33] src/_pytest/logging.py
  L91 PercentStyleMultiline._get_auto_indent(auto_indent_option) -> int
[#34] src/_pytest/pathlib.py
  L220 maybe_delete_a_numbered_dir(path: Path) -> None
```

## Pure 10k model response

```text
REASONING: The issue is about adding a shortcut for the `--collect-only` command in pytest. This change would affect the command-line interface, so it would need to be implemented in the `argparsing.py` file, which handles parsing command-line arguments in pytest.

FILES:
src/_pytest/config/argparsing.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
pytest --collect-only needs a one char shortcut command
I find myself needing to run `--collect-only` very often and that cli argument is a very long to type one. 

I do think that it would be great to allocate a character for it, not sure which one yet. Please use up/down thumbs to vote if you would find it useful or not and eventually proposing which char should be used. 

Clearly this is a change very easy to implement but first I want to see if others would find it useful or not.
pytest --collect-only needs a one char shortcut command
I find myself needing to run `--collect-only` very often and that cli argument is a very long to type one. 

I do think that it would be great to allocate a character for it, not sure which one yet. Please use up/down thumbs to vote if you would find it useful or not and eventually proposing which char should be used. 

Clearly this is a change very easy to implement but first I want to see if others would find it useful or not.

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
src/_pytest/python_api.py
  L337 approx(expected, rel=None, abs=None, nan_ok=False)
  L133 ApproxNumpy._yield_comparisons(self, actual)
  L565 raises(expected_exception: Union['Type[_E]', Tuple['Type[_E]', ...]], *args: Any, match: Optional[Union[str, 'Pattern']]=None, **kwargs: Any) -> Union['RaisesContext[_E]', Optional[_pytest._code.ExceptionInfo[_E]]]
  L281 ApproxScalar.tolerance(self)
  L89 ApproxBase._check_type(self)
  L245 ApproxScalar.__eq__(self, actual)
src/_pytest/capture.py
  L740 _readline_workaround()
  L281 capfd(request)
  L298 capfdbinary(request)
  L315 _install_capture_fixture_on_item(request, capture_class)
  L765 _py36_windowsconsoleio_workaround(stream)
  L255 capsys(request)
  L268 capsysbinary(request)
  L724 _colorama_workaround()
src/_pytest/hookspec.py
  L250 pytest_pycollect_makemodule(path, parent)
  L362 pytest_runtest_teardown(item, nextitem)
  L38 pytest_addoption(parser, pluginmanager)
  L472 pytest_assertion_pass(item, lineno, orig, expl)
  L315 pytest_runtest_protocol(item, nextitem)
  L188 pytest_ignore_collect(path, config)
src/_pytest/python.py
  L919 Metafunc.parametrize(self, argnames, argvalues, indirect=False, ids=None, scope=None)
  L133 pytest_configure(config)
  L674 _get_first_non_fixture_func(obj, names)
  L201 pytest_pycollect_makeitem(collector, name, obj)
  L1096 _find_parametrized_scope(argnames, arg2fixturedefs, indirect)
  L442 Module._inject_setup_module_fixture(self)
  L498 Module._importtestmodule(self)
src/_pytest/reports.py
  L207 TestReport.__init__(self, nodeid, location, keywords, outcome, longrepr, when, sections=(), duration=0, user_properties=None, **extra)
  L175 BaseReport._from_json(cls, reportdict)
src/_pytest/debugging.py
  L128 pytestPDB._get_pdb_wrapper_class(cls, pdb_cls, capman)
src/_pytest/fixtures.py
  L1064 fixture(callable_or_scope=None, *args, scope='function', params=None, autouse=False, ids=None, name=None)
  L468 FixtureRequest.getfixturevalue(self, argname)
  L967 wrap_function_to_error_out_if_called_directly(function, fixture_marker)
  L1300 FixtureManager._getautousenames(self, nodeid)
  L447 FixtureRequest.applymarker(self, marker)
  L913 resolve_fixture_function(fixturedef, request)
  L785 _teardown_yield_fixture(fixturefunc, it)
  L311 FuncFixtureInfo.prune_dependency_tree(self)
  L111 add_funcarg_pseudo_fixture_def(collector, metafunc, fixturemanager)
src/_pytest/config/argparsing.py
  L173 Argument.__init__(self, *names, **attrs)
  L302 OptionGroup.addoption(self, *optnames, **attrs)
  L253 Argument._set_opt_strings(self, opts)
src/_pytest/assertion/__init__.py
  L36 register_assert_rewrite(*names)
src/_pytest/assertion/rewrite.py
  L334 _saferepr(obj)
  L348 _format_assertmsg(obj)
  L67 AssertionRewritingHook.find_spec(self, name, path=None, target=None)
  L147 AssertionRewritingHook._early_rewrite_bailout(self, name, state)
  L107 AssertionRewritingHook.exec_module(self, module)
  L1024 try_makedirs(cache_dir) -> bool
src/_pytest/compat.py
  L104 getfuncargnames(function, *, name: str='', is_method=False, cls=None)
  L239 get_real_func(obj)
  L47 fspath(p)
src/_pytest/_code/code.py
  L1082 filter_traceback(entry)
  L334 Traceback.filter(self, fn=lambda x: not x.ishidden())
  L302 Traceback.cut(self, path=None, lineno=None, firstlineno=None, excludepath=None)
  L346 Traceback.getcrashentry(self)
  L1009 ReprFileLocation.toterminal(self, tw) -> None
  L784 FormattedExcinfo._truncate_recursive_traceback(self, traceback)
src/_pytest/cacheprovider.py
  L69 Cache.makedir(self, name)
src/_pytest/recwarn.py
  L35 deprecated_call(func=None, *args, **kwargs)
  L77 warns(expected_warning: Union['Type[Warning]', Tuple['Type[Warning]', ...]], *args: Any, match: Optional[Union[str, 'Pattern']]=None, **kwargs: Any) -> Union['WarningsChecker', Any]
src/_pytest/outcomes.py
  L139 xfail(reason: str='') -> 'NoReturn'
  L92 skip(msg: str='', *, allow_module_level: bool=False) -> 'NoReturn'
src/_pytest/mark/structures.py
  L296 MarkGenerator.__getattr__(self, name: str) -> MarkDecorator
  L271 store_mark(obj, mark)
  L390 NodeMarkers.find(self, name)
src/_pytest/assertion/util.py
  L188 _diff_text(left: str, right: str, verbose: int=0) -> List[str]
  L294 _compare_eq_sequence(left: Sequence[Any], right: Sequence[Any], verbose: int=0) -> List[str]
src/_pytest/pytester.py
  L822 Testdir.inline_run(self, *args, plugins=(), no_reraise_ctrlc=False)
  L550 Testdir.finalize(self)
  L958 Testdir.parseconfig(self, *args)
  L1022 Testdir.getmodulecol(self, source, configargs=(), withinit=False)
  L1203 Testdir.runpytest_subprocess(self, *args, timeout=None) -> RunResult
  L1372 LineMatcher.fnmatch_lines(self, lines2)
src/_pytest/monkeypatch.py
  L286 MonkeyPatch.undo(self)
  L133 MonkeyPatch.setattr(self, target, name, value=notset, raising=True)
  L111 MonkeyPatch.context(self)
  L222 MonkeyPatch.setenv(self, name, value, prepend=None)
  L170 MonkeyPatch.delattr(self, target, name=notset, raising=True)
testing/python/metafunc.py
  L75 TestMetafunc.test_find_parametrized_scope(self)
src/_pytest/terminal.py
  L1070 _make_plural(count, noun)
testing/python/collect.py
  L1147 test_dont_collect_non_function_callable(testdir)
src/_pytest/junitxml.py
  L344 _check_record_param_type(param, v)
src/_pytest/tmpdir.py
  L117 pytest_configure(config) -> None
src/_pytest/config/__init__.py
  L598 _get_plugin_specs_as_list(specs)
  L361 PytestPluginManager.pytest_configure(self, config)
  L379 PytestPluginManager._set_initial_conftests(self, namespace)
src/_pytest/assertion/truncate.py
  L37 _truncate_explanation(input_lines, max_lines=None, max_chars=None)
src/_pytest/main.py
  L666 Session._matchnodes(self, matching, names)
  L502 Session._collect(self, arg)
  L46 pytest_addoption(parser)
src/_pytest/doctest.py
  L632 _get_report_choice(key: str) -> int
  L584 _get_checker() -> 'doctest.OutputChecker'
src/_pytest/_code/source.py
  L308 getstatementrange_ast(lineno: int, source: Source, assertion: bool=False, astnode: Optional[ast.AST]=None) -> Tuple[ast.AST, int, int]
src/_pytest/mark/__init__.py
  L146 pytest_configure(config)
testing/python/fixtures.py
  L1653 TestAutouseDiscovery.test_callables_nocode(self, testdir)
  L4055 test_fixture_param_shadowing(testdir)
testing/python/approx.py
  L165 TestApprox.test_default_tolerances(self)
src/_pytest/logging.py
  L91 PercentStyleMultiline._get_auto_indent(auto_indent_option) -> int
src/_pytest/pathlib.py
  L220 maybe_delete_a_numbered_dir(path: Path) -> None
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
