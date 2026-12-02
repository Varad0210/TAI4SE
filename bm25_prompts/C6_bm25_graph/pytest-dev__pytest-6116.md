# pytest-dev__pytest-6116 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `src/_pytest/main.py` |
| Gold in BM25 view | ✅ #27 of 38 files |
| View tokens | 3186 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `src/_pytest/config/argparsing.py` |
| SWE-agent `none` | ❌ | submitted | 12 | `_pytest/__init__.py` |
| SWE-agent `mask` | ❌ | step_limit | 30 | — |
| SWE-agent `custom` | ❌ | format_error | 1 | — |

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

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] src/_pytest/python_api.py
  L337 approx(expected, rel=None, abs=None, nan_ok=False)
    called by: TestApprox.test_default_tolerances
  L133 ApproxNumpy._yield_comparisons(self, actual)
  L565 raises(expected_exception: Union['Type[_E]', Tuple['Type[_E]', ...]], *args: Any, match: Optional[Union[str, 'Pattern']]=None, **kwargs: Any) -> Union['RaisesContext[_E]', Optional[_pytest._code.ExceptionInfo[_E]]]
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L281 ApproxScalar.tolerance(self)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L89 ApproxBase._check_type(self)
  L245 ApproxScalar.__eq__(self, actual)
[#2] src/_pytest/capture.py
  L740 _readline_workaround()
  L281 capfd(request)
    calls: _install_capture_fixture_on_item, skip
  L298 capfdbinary(request)
    calls: _install_capture_fixture_on_item, skip
  L315 _install_capture_fixture_on_item(request, capture_class)
    called by: capfd, capfdbinary, capsys
  L765 _py36_windowsconsoleio_workaround(stream)
  L255 capsys(request)
    calls: _install_capture_fixture_on_item
  L268 capsysbinary(request)
    calls: _install_capture_fixture_on_item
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
    calls: _find_parametrized_scope, PercentStyleMultiline.format, ColoredLevelFormatter.format
  L133 pytest_configure(config)
  L674 _get_first_non_fixture_func(obj, names)
    called by: Module._inject_setup_module_fixture
  L201 pytest_pycollect_makeitem(collector, name, obj)
    calls: xfail, get_real_func, PercentStyleMultiline.format
  L1096 _find_parametrized_scope(argnames, arg2fixturedefs, indirect)
    called by: Metafunc.parametrize, TestMetafunc.test_find_parametrized_scope
  L442 Module._inject_setup_module_fixture(self)
    calls: fixture, _get_first_non_fixture_func
  L498 Module._importtestmodule(self)
    calls: Traceback.filter, PercentStyleMultiline.format, ColoredLevelFormatter.format
[#5] src/_pytest/reports.py
  L207 TestReport.__init__(self, nodeid, location, keywords, outcome, longrepr, when, sections=(), duration=0, user_properties=None, **extra)
  L175 BaseReport._from_json(cls, reportdict)
[#6] src/_pytest/debugging.py
  L128 pytestPDB._get_pdb_wrapper_class(cls, pdb_cls, capman)
    calls: Cache.get, MarkEvaluator.get
[#7] src/_pytest/fixtures.py
  L1064 fixture(callable_or_scope=None, *args, scope='function', params=None, autouse=False, ids=None, name=None)
    calls: Cache.get, MarkEvaluator.get
    called by: Module._inject_setup_module_fixture
  L468 FixtureRequest.getfixturevalue(self, argname)
  L967 wrap_function_to_error_out_if_called_directly(function, fixture_marker)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L1300 FixtureManager._getautousenames(self, nodeid)
  L447 FixtureRequest.applymarker(self, marker)
  L913 resolve_fixture_function(fixturedef, request)
  L785 _teardown_yield_fixture(fixturefunc, it)
  L311 FuncFixtureInfo.prune_dependency_tree(self)
  L111 add_funcarg_pseudo_fixture_def(collector, metafunc, fixturemanager)
    calls: _NodeReporter.append, Cache.get, MarkEvaluator.get
[#8] src/_pytest/config/argparsing.py
  L173 Argument.__init__(self, *names, **attrs)
    calls: Argument._set_opt_strings, Cache.get, MarkEvaluator.get
  L302 OptionGroup.addoption(self, *optnames, **attrs)
    called by: pytest_addoption [src/_pytest/main.py]
  L253 Argument._set_opt_strings(self, opts)
    calls: _NodeReporter.append
    called by: Argument.__init__
[#9] src/_pytest/assertion/__init__.py
  L36 register_assert_rewrite(*names)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
[#10] src/_pytest/assertion/rewrite.py
  L334 _saferepr(obj)
    calls: saferepr
  L348 _format_assertmsg(obj)
    calls: _NodeReporter.append, saferepr
  L67 AssertionRewritingHook.find_spec(self, name, path=None, target=None)
    calls: AssertionRewritingHook._early_rewrite_bailout
  L147 AssertionRewritingHook._early_rewrite_bailout(self, name, state)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format
    called by: AssertionRewritingHook.find_spec
  L107 AssertionRewritingHook.exec_module(self, module)
    calls: try_makedirs, PercentStyleMultiline.format, ColoredLevelFormatter.format
  L1024 try_makedirs(cache_dir) -> bool
    calls: fspath
    called by: AssertionRewritingHook.exec_module
[#11] src/_pytest/compat.py
  L104 getfuncargnames(function, *, name: str='', is_method=False, cls=None)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L239 get_real_func(obj)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format
    called by: pytest_pycollect_makeitem
  L47 fspath(p)
    called by: try_makedirs
[#12] src/_pytest/_code/code.py
  L1082 filter_traceback(entry)
  L334 Traceback.filter(self, fn=lambda x: not x.ishidden())
    called by: Module._importtestmodule
  L302 Traceback.cut(self, path=None, lineno=None, firstlineno=None, excludepath=None)
  L346 Traceback.getcrashentry(self)
  L1009 ReprFileLocation.toterminal(self, tw) -> None
    calls: NodeMarkers.find, PercentStyleMultiline.format, ColoredLevelFormatter.format
  L784 FormattedExcinfo._truncate_recursive_traceback(self, traceback)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
[#13] src/_pytest/cacheprovider.py
  L69 Cache.makedir(self, name)
  [bridge] L89 Cache.get(self, key, default)
    called by: pytestPDB._get_pdb_wrapper_class, fixture, Argument.__init__
  [bridge] L59 Cache.warn(self, fmt, **args)
    called by: Argument.__init__, MarkGenerator.__getattr__, pytest_pycollect_makeitem
[#14] src/_pytest/recwarn.py
  L35 deprecated_call(func=None, *args, **kwargs)
    calls: warns
  L77 warns(expected_warning: Union['Type[Warning]', Tuple['Type[Warning]', ...]], *args: Any, match: Optional[Union[str, 'Pattern']]=None, **kwargs: Any) -> Union['WarningsChecker', Any]
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format
    called by: deprecated_call
[#15] src/_pytest/outcomes.py
  L139 xfail(reason: str='') -> 'NoReturn'
    called by: pytest_pycollect_makeitem
  L92 skip(msg: str='', *, allow_module_level: bool=False) -> 'NoReturn'
    called by: capfd, capfdbinary
  [bridge] L119 fail(msg: str='', pytrace: bool=True) -> 'NoReturn'
    called by: raises, getfuncargnames, MarkGenerator.__getattr__
[#16] src/_pytest/mark/structures.py
  L296 MarkGenerator.__getattr__(self, name: str) -> MarkDecorator
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L271 store_mark(obj, mark)
  L390 NodeMarkers.find(self, name)
    called by: ReprFileLocation.toterminal, PytestPluginManager._set_initial_conftests, PercentStyleMultiline.format
[#17] src/_pytest/assertion/util.py
  L188 _diff_text(left: str, right: str, verbose: int=0) -> List[str]
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L294 _compare_eq_sequence(left: Sequence[Any], right: Sequence[Any], verbose: int=0) -> List[str]
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
[#18] src/_pytest/pytester.py
  L822 Testdir.inline_run(self, *args, plugins=(), no_reraise_ctrlc=False)
    calls: MonkeyPatch.setenv, _NodeReporter.append
    called by: TestAutouseDiscovery.test_callables_nocode
  L550 Testdir.finalize(self)
    calls: MonkeyPatch.undo
  L958 Testdir.parseconfig(self, *args)
  L1022 Testdir.getmodulecol(self, source, configargs=(), withinit=False)
  L1203 Testdir.runpytest_subprocess(self, *args, timeout=None) -> RunResult
  L1372 LineMatcher.fnmatch_lines(self, lines2)
    called by: test_dont_collect_non_function_callable, test_fixture_param_shadowing
[#19] src/_pytest/monkeypatch.py
  L286 MonkeyPatch.undo(self)
    called by: MonkeyPatch.context, Testdir.finalize
  L133 MonkeyPatch.setattr(self, target, name, value=notset, raising=True)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format
    called by: pytest_configure [src/_pytest/tmpdir.py]
  L111 MonkeyPatch.context(self)
    calls: MonkeyPatch.undo
  L222 MonkeyPatch.setenv(self, name, value, prepend=None)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format
    called by: Testdir.inline_run
  L170 MonkeyPatch.delattr(self, target, name=notset, raising=True)
    calls: _NodeReporter.append, Cache.get, MarkEvaluator.get
[#20] testing/python/metafunc.py
  L75 TestMetafunc.test_find_parametrized_scope(self)
    calls: _find_parametrized_scope
[#21] src/_pytest/terminal.py
  L1070 _make_plural(count, noun)
[#22] testing/python/collect.py
  L1147 test_dont_collect_non_function_callable(testdir)
    calls: LineMatcher.fnmatch_lines
[#23] src/_pytest/junitxml.py
  L344 _check_record_param_type(param, v)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  [bridge] L96 _NodeReporter.append(self, node)
    called by: Metafunc.parametrize, _format_assertmsg, Testdir.inline_run
[#24] src/_pytest/tmpdir.py
  L117 pytest_configure(config) -> None
    calls: MonkeyPatch.setattr, _NodeReporter.append
[#25] src/_pytest/config/__init__.py
  L598 _get_plugin_specs_as_list(specs)
  L361 PytestPluginManager.pytest_configure(self, config)
  L379 PytestPluginManager._set_initial_conftests(self, namespace)
    calls: NodeMarkers.find
[#26] src/_pytest/assertion/truncate.py
  L37 _truncate_explanation(input_lines, max_lines=None, max_chars=None)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
[#27] src/_pytest/main.py  ◀ GOLD
  L666 Session._matchnodes(self, matching, names)  ◀ GOLD
    calls: _NodeReporter.append  ◀ GOLD
  L502 Session._collect(self, arg)  ◀ GOLD
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format  ◀ GOLD
  L46 pytest_addoption(parser)  ◀ GOLD
    calls: OptionGroup.addoption  ◀ GOLD
[#28] src/_pytest/doctest.py
  L632 _get_report_choice(key: str) -> int
  L584 _get_checker() -> 'doctest.OutputChecker'
[#29] src/_pytest/_code/source.py
  L308 getstatementrange_ast(lineno: int, source: Source, assertion: bool=False, astnode: Optional[ast.AST]=None) -> Tuple[ast.AST, int, int]
[#30] src/_pytest/mark/__init__.py
  L146 pytest_configure(config)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
[#31] testing/python/fixtures.py
  L1653 TestAutouseDiscovery.test_callables_nocode(self, testdir)
    calls: Testdir.inline_run
  L4055 test_fixture_param_shadowing(testdir)
    calls: LineMatcher.fnmatch_lines
[#32] testing/python/approx.py
  L165 TestApprox.test_default_tolerances(self)
    calls: approx
[#33] src/_pytest/logging.py
  L91 PercentStyleMultiline._get_auto_indent(auto_indent_option) -> int
    called by: PercentStyleMultiline.format
  [bridge] L139 PercentStyleMultiline.format(self, record)
    called by: Metafunc.parametrize, register_assert_rewrite, raises
  [bridge] L67 ColoredLevelFormatter.format(self, record)
    called by: Metafunc.parametrize, register_assert_rewrite, raises
[#34] src/_pytest/pathlib.py
  L220 maybe_delete_a_numbered_dir(path: Path) -> None
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
[#35] src/_pytest/warning_types.py
  [bridge] L127 UnformattedWarning.format(self, **kwargs: Any) -> _W
    called by: Metafunc.parametrize, register_assert_rewrite, raises
[#36] src/_pytest/mark/evaluate.py
  [bridge] L113 MarkEvaluator.get(self, attr, default=None)
    called by: pytestPDB._get_pdb_wrapper_class, fixture, Argument.__init__
[#37] src/_pytest/nodes.py
  [bridge] L134 Node.warn(self, warning)
    called by: Argument.__init__, MarkGenerator.__getattr__, pytest_pycollect_makeitem
[#38] src/_pytest/_io/saferepr.py
  [bridge] L75 saferepr(obj: Any, maxsize: int=240) -> str
    called by: _saferepr, _format_assertmsg, get_real_func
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
    called by: TestApprox.test_default_tolerances
  L133 ApproxNumpy._yield_comparisons(self, actual)
  L565 raises(expected_exception: Union['Type[_E]', Tuple['Type[_E]', ...]], *args: Any, match: Optional[Union[str, 'Pattern']]=None, **kwargs: Any) -> Union['RaisesContext[_E]', Optional[_pytest._code.ExceptionInfo[_E]]]
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L281 ApproxScalar.tolerance(self)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L89 ApproxBase._check_type(self)
  L245 ApproxScalar.__eq__(self, actual)
src/_pytest/capture.py
  L740 _readline_workaround()
  L281 capfd(request)
    calls: _install_capture_fixture_on_item, skip
  L298 capfdbinary(request)
    calls: _install_capture_fixture_on_item, skip
  L315 _install_capture_fixture_on_item(request, capture_class)
    called by: capfd, capfdbinary, capsys
  L765 _py36_windowsconsoleio_workaround(stream)
  L255 capsys(request)
    calls: _install_capture_fixture_on_item
  L268 capsysbinary(request)
    calls: _install_capture_fixture_on_item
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
    calls: _find_parametrized_scope, PercentStyleMultiline.format, ColoredLevelFormatter.format
  L133 pytest_configure(config)
  L674 _get_first_non_fixture_func(obj, names)
    called by: Module._inject_setup_module_fixture
  L201 pytest_pycollect_makeitem(collector, name, obj)
    calls: xfail, get_real_func, PercentStyleMultiline.format
  L1096 _find_parametrized_scope(argnames, arg2fixturedefs, indirect)
    called by: Metafunc.parametrize, TestMetafunc.test_find_parametrized_scope
  L442 Module._inject_setup_module_fixture(self)
    calls: fixture, _get_first_non_fixture_func
  L498 Module._importtestmodule(self)
    calls: Traceback.filter, PercentStyleMultiline.format, ColoredLevelFormatter.format
src/_pytest/reports.py
  L207 TestReport.__init__(self, nodeid, location, keywords, outcome, longrepr, when, sections=(), duration=0, user_properties=None, **extra)
  L175 BaseReport._from_json(cls, reportdict)
src/_pytest/debugging.py
  L128 pytestPDB._get_pdb_wrapper_class(cls, pdb_cls, capman)
    calls: Cache.get, MarkEvaluator.get
src/_pytest/fixtures.py
  L1064 fixture(callable_or_scope=None, *args, scope='function', params=None, autouse=False, ids=None, name=None)
    calls: Cache.get, MarkEvaluator.get
    called by: Module._inject_setup_module_fixture
  L468 FixtureRequest.getfixturevalue(self, argname)
  L967 wrap_function_to_error_out_if_called_directly(function, fixture_marker)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L1300 FixtureManager._getautousenames(self, nodeid)
  L447 FixtureRequest.applymarker(self, marker)
  L913 resolve_fixture_function(fixturedef, request)
  L785 _teardown_yield_fixture(fixturefunc, it)
  L311 FuncFixtureInfo.prune_dependency_tree(self)
  L111 add_funcarg_pseudo_fixture_def(collector, metafunc, fixturemanager)
    calls: _NodeReporter.append, Cache.get, MarkEvaluator.get
src/_pytest/config/argparsing.py
  L173 Argument.__init__(self, *names, **attrs)
    calls: Argument._set_opt_strings, Cache.get, MarkEvaluator.get
  L302 OptionGroup.addoption(self, *optnames, **attrs)
    called by: pytest_addoption [src/_pytest/main.py]
  L253 Argument._set_opt_strings(self, opts)
    calls: _NodeReporter.append
    called by: Argument.__init__
src/_pytest/assertion/__init__.py
  L36 register_assert_rewrite(*names)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
src/_pytest/assertion/rewrite.py
  L334 _saferepr(obj)
    calls: saferepr
  L348 _format_assertmsg(obj)
    calls: _NodeReporter.append, saferepr
  L67 AssertionRewritingHook.find_spec(self, name, path=None, target=None)
    calls: AssertionRewritingHook._early_rewrite_bailout
  L147 AssertionRewritingHook._early_rewrite_bailout(self, name, state)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format
    called by: AssertionRewritingHook.find_spec
  L107 AssertionRewritingHook.exec_module(self, module)
    calls: try_makedirs, PercentStyleMultiline.format, ColoredLevelFormatter.format
  L1024 try_makedirs(cache_dir) -> bool
    calls: fspath
    called by: AssertionRewritingHook.exec_module
src/_pytest/compat.py
  L104 getfuncargnames(function, *, name: str='', is_method=False, cls=None)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L239 get_real_func(obj)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format
    called by: pytest_pycollect_makeitem
  L47 fspath(p)
    called by: try_makedirs
src/_pytest/_code/code.py
  L1082 filter_traceback(entry)
  L334 Traceback.filter(self, fn=lambda x: not x.ishidden())
    called by: Module._importtestmodule
  L302 Traceback.cut(self, path=None, lineno=None, firstlineno=None, excludepath=None)
  L346 Traceback.getcrashentry(self)
  L1009 ReprFileLocation.toterminal(self, tw) -> None
    calls: NodeMarkers.find, PercentStyleMultiline.format, ColoredLevelFormatter.format
  L784 FormattedExcinfo._truncate_recursive_traceback(self, traceback)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
src/_pytest/cacheprovider.py
  L69 Cache.makedir(self, name)
  [bridge] L89 Cache.get(self, key, default)
    called by: pytestPDB._get_pdb_wrapper_class, fixture, Argument.__init__
  [bridge] L59 Cache.warn(self, fmt, **args)
    called by: Argument.__init__, MarkGenerator.__getattr__, pytest_pycollect_makeitem
src/_pytest/recwarn.py
  L35 deprecated_call(func=None, *args, **kwargs)
    calls: warns
  L77 warns(expected_warning: Union['Type[Warning]', Tuple['Type[Warning]', ...]], *args: Any, match: Optional[Union[str, 'Pattern']]=None, **kwargs: Any) -> Union['WarningsChecker', Any]
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format
    called by: deprecated_call
src/_pytest/outcomes.py
  L139 xfail(reason: str='') -> 'NoReturn'
    called by: pytest_pycollect_makeitem
  L92 skip(msg: str='', *, allow_module_level: bool=False) -> 'NoReturn'
    called by: capfd, capfdbinary
  [bridge] L119 fail(msg: str='', pytrace: bool=True) -> 'NoReturn'
    called by: raises, getfuncargnames, MarkGenerator.__getattr__
src/_pytest/mark/structures.py
  L296 MarkGenerator.__getattr__(self, name: str) -> MarkDecorator
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L271 store_mark(obj, mark)
  L390 NodeMarkers.find(self, name)
    called by: ReprFileLocation.toterminal, PytestPluginManager._set_initial_conftests, PercentStyleMultiline.format
src/_pytest/assertion/util.py
  L188 _diff_text(left: str, right: str, verbose: int=0) -> List[str]
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L294 _compare_eq_sequence(left: Sequence[Any], right: Sequence[Any], verbose: int=0) -> List[str]
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
src/_pytest/pytester.py
  L822 Testdir.inline_run(self, *args, plugins=(), no_reraise_ctrlc=False)
    calls: MonkeyPatch.setenv, _NodeReporter.append
    called by: TestAutouseDiscovery.test_callables_nocode
  L550 Testdir.finalize(self)
    calls: MonkeyPatch.undo
  L958 Testdir.parseconfig(self, *args)
  L1022 Testdir.getmodulecol(self, source, configargs=(), withinit=False)
  L1203 Testdir.runpytest_subprocess(self, *args, timeout=None) -> RunResult
  L1372 LineMatcher.fnmatch_lines(self, lines2)
    called by: test_dont_collect_non_function_callable, test_fixture_param_shadowing
src/_pytest/monkeypatch.py
  L286 MonkeyPatch.undo(self)
    called by: MonkeyPatch.context, Testdir.finalize
  L133 MonkeyPatch.setattr(self, target, name, value=notset, raising=True)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format
    called by: pytest_configure [src/_pytest/tmpdir.py]
  L111 MonkeyPatch.context(self)
    calls: MonkeyPatch.undo
  L222 MonkeyPatch.setenv(self, name, value, prepend=None)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format
    called by: Testdir.inline_run
  L170 MonkeyPatch.delattr(self, target, name=notset, raising=True)
    calls: _NodeReporter.append, Cache.get, MarkEvaluator.get
testing/python/metafunc.py
  L75 TestMetafunc.test_find_parametrized_scope(self)
    calls: _find_parametrized_scope
src/_pytest/terminal.py
  L1070 _make_plural(count, noun)
testing/python/collect.py
  L1147 test_dont_collect_non_function_callable(testdir)
    calls: LineMatcher.fnmatch_lines
src/_pytest/junitxml.py
  L344 _check_record_param_type(param, v)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  [bridge] L96 _NodeReporter.append(self, node)
    called by: Metafunc.parametrize, _format_assertmsg, Testdir.inline_run
src/_pytest/tmpdir.py
  L117 pytest_configure(config) -> None
    calls: MonkeyPatch.setattr, _NodeReporter.append
src/_pytest/config/__init__.py
  L598 _get_plugin_specs_as_list(specs)
  L361 PytestPluginManager.pytest_configure(self, config)
  L379 PytestPluginManager._set_initial_conftests(self, namespace)
    calls: NodeMarkers.find
src/_pytest/assertion/truncate.py
  L37 _truncate_explanation(input_lines, max_lines=None, max_chars=None)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
src/_pytest/main.py
  L666 Session._matchnodes(self, matching, names)
    calls: _NodeReporter.append
  L502 Session._collect(self, arg)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
  L46 pytest_addoption(parser)
    calls: OptionGroup.addoption
src/_pytest/doctest.py
  L632 _get_report_choice(key: str) -> int
  L584 _get_checker() -> 'doctest.OutputChecker'
src/_pytest/_code/source.py
  L308 getstatementrange_ast(lineno: int, source: Source, assertion: bool=False, astnode: Optional[ast.AST]=None) -> Tuple[ast.AST, int, int]
src/_pytest/mark/__init__.py
  L146 pytest_configure(config)
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
testing/python/fixtures.py
  L1653 TestAutouseDiscovery.test_callables_nocode(self, testdir)
    calls: Testdir.inline_run
  L4055 test_fixture_param_shadowing(testdir)
    calls: LineMatcher.fnmatch_lines
testing/python/approx.py
  L165 TestApprox.test_default_tolerances(self)
    calls: approx
src/_pytest/logging.py
  L91 PercentStyleMultiline._get_auto_indent(auto_indent_option) -> int
    called by: PercentStyleMultiline.format
  [bridge] L139 PercentStyleMultiline.format(self, record)
    called by: Metafunc.parametrize, register_assert_rewrite, raises
  [bridge] L67 ColoredLevelFormatter.format(self, record)
    called by: Metafunc.parametrize, register_assert_rewrite, raises
src/_pytest/pathlib.py
  L220 maybe_delete_a_numbered_dir(path: Path) -> None
    calls: PercentStyleMultiline.format, ColoredLevelFormatter.format, UnformattedWarning.format
src/_pytest/warning_types.py
  [bridge] L127 UnformattedWarning.format(self, **kwargs: Any) -> _W
    called by: Metafunc.parametrize, register_assert_rewrite, raises
src/_pytest/mark/evaluate.py
  [bridge] L113 MarkEvaluator.get(self, attr, default=None)
    called by: pytestPDB._get_pdb_wrapper_class, fixture, Argument.__init__
src/_pytest/nodes.py
  [bridge] L134 Node.warn(self, warning)
    called by: Argument.__init__, MarkGenerator.__getattr__, pytest_pycollect_makeitem
src/_pytest/_io/saferepr.py
  [bridge] L75 saferepr(obj: Any, maxsize: int=240) -> str
    called by: _saferepr, _format_assertmsg, get_real_func
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
