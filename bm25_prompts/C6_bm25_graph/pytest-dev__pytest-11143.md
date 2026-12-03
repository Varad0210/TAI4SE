# pytest-dev__pytest-11143 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `src/_pytest/assertion/rewrite.py` |
| Gold in BM25 view | ✅ #7 of 20 files |
| View tokens | 3948 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `testing/python/collect.py` |
| SWE-agent `none` | ❌ | submitted | 7 | `testing/python/collect.py` |
| SWE-agent `mask` | ❌ | step_limit | 30 | — |
| SWE-agent `custom` | ❌ | submitted | 9 | `testing/python/metafunc.py` |

## Issue

````text
Rewrite fails when first expression of file is a number and mistaken as docstring 
<!--
Thanks for submitting an issue!

Quick check-list while reporting bugs:
-->

- [x] a detailed description of the bug or problem you are having
- [x] output of `pip list` from the virtual environment you are using
- [x] pytest and operating system versions
- [x] minimal example if possible
```
Installing collected packages: zipp, six, PyYAML, python-dateutil, MarkupSafe, importlib-metadata, watchdog, tomli, soupsieve, pyyaml-env-tag, pycparser, pluggy, packaging, mergedeep, Markdown, jinja2, iniconfig, ghp-import, exceptiongroup, click, websockets, urllib3, tqdm, smmap, pytest, pyee, mkdocs, lxml, importlib-resources, idna, cssselect, charset-normalizer, cffi, certifi, beautifulsoup4, attrs, appdirs, w3lib, typing-extensions, texttable, requests, pyzstd, pytest-metadata, pyquery, pyppmd, pyppeteer, pynacl, pymdown-extensions, pycryptodomex, pybcj, pyasn1, py, psutil, parse, multivolumefile, mkdocs-autorefs, inflate64, gitdb, fake-useragent, cryptography, comtypes, bs4, brotli, bcrypt, allure-python-commons, xlwt, xlrd, rsa, requests-html, pywinauto, python-i18n, python-dotenv, pytest-rerunfailures, pytest-html, pytest-check, PySocks, py7zr, paramiko, mkdocstrings, loguru, GitPython, ftputil, crcmod, chardet, brotlicffi, allure-pytest
Successfully installed GitPython-3.1.31 Markdown-3.3.7 MarkupSafe-2.1.3 PySocks-1.7.1 PyYAML-6.0 allure-pytest-2.13.2 allure-python-commons-2.13.2 appdirs-1.4.4 attrs-23.1.0 bcrypt-4.0.1 beautifulsoup4-4.12.2 brotli-1.0.9 brotlicffi-1.0.9.2 bs4-0.0.1 certifi-2023.5.7 cffi-1.15.1 chardet-5.1.0 charset-normalizer-3.1.0 click-8.1.3 comtypes-1.2.0 crcmod-1.7 cryptography-41.0.1 cssselect-1.2.0 exceptiongroup-1.1.1 fake-useragent-1.1.3 ftputil-5.0.4 ghp-import-2.1.0 gitdb-4.0.10 idna-3.4 importlib-metadata-6.7.0 importlib-resources-5.12.0 inflate64-0.3.1 iniconfig-2.0.0 jinja2-3.1.2 loguru-0.7.0 lxml-4.9.2 mergedeep-1.3.4 mkdocs-1.4.3 mkdocs-autorefs-0.4.1 mkdocstrings-0.22.0 multivolumefile-0.2.3 packaging-23.1 paramiko-3.2.0 parse-1.19.1 pluggy-1.2.0 psutil-5.9.5 py-1.11.0 py7zr-0.20.5 pyasn1-0.5.0 pybcj-1.0.1 pycparser-2.21 pycryptodomex-3.18.0 pyee-8.2.2 pymdown-extensions-10.0.1 pynacl-1.5.0 pyppeteer-1.0.2 pyppmd-1.0.0 pyquery-2.0.0 pytest-7.4.0 pytest-check-2.1.5 pytest-html-3.2.0 pytest-metadata-3.0.0 pytest-rerunfailures-11.1.2 python-dateutil-2.8.2 python-dotenv-1.0.0 python-i18n-0.3.9 pywinauto-0.6.6 pyyaml-env-tag-0.1 pyzstd-0.15.9 requests-2.31.0 requests-html-0.10.0 rsa-4.9 six-1.16.0 smmap-5.0.0 soupsieve-2.4.1 texttable-1.6.7 tomli-2.0.1 tqdm-4.65.0 typing-extensions-4.6.3 urllib3-1.26.16 w3lib-2.1.1 watchdog-3.0.0 websockets-10.4 xlrd-2.0.1 xlwt-1.3.0 zipp-3.15.0
```
use `pytest -k xxx`， report an error：`TypeError: argument of type 'int' is not iterable`

it seems a error in collecting testcase
```
==================================== ERRORS ====================================
_ ERROR collecting testcases/基线/代理策略/SOCKS二级代理迭代二/在线用户/在线用户更新/上线用户/test_socks_user_011.py _
/usr/local/lib/python3.8/site-packages/_pytest/runner.py:341: in from_call
    result: Optional[TResult] = func()
/usr/local/lib/python3.8/site-packages/_pytest/runner.py:372: in <lambda>
    call = CallInfo.from_call(lambda: list(collector.collect()), "collect")
/usr/local/lib/python3.8/site-packages/_pytest/python.py:531: in collect
    self._inject_setup_module_fixture()
/usr/local/lib/python3.8/site-packages/_pytest/python.py:545: in _inject_setup_module_fixture
    self.obj, ("setUpModule", "setup_module")
/usr/local/lib/python3.8/site-packages/_pytest/python.py:310: in obj
    self._obj = obj = self._getobj()
/usr/local/lib/python3.8/site-packages/_pytest/python.py:528: in _getobj
    return self._importtestmodule()
/usr/local/lib/python3.8/site-packages/_pytest/python.py:617: in _importtestmodule
    mod = import_path(self.path, mode=importmode, root=self.config.rootpath)
/usr/local/lib/python3.8/site-packages/_pytest/pathlib.py:565: in import_path
    importlib.import_module(module_name)
/usr/local/lib/python3.8/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
<frozen importlib._bootstrap>:1014: in _gcd_import
    ???
<frozen importlib._bootstrap>:991: in _find_and_load
    ???
<frozen importlib._bootstrap>:975: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:671: in _load_unlocked
    ???
/usr/local/lib/python3.8/site-packages/_pytest/assertion/rewrite.py:169: in exec_module
    source_stat, co = _rewrite_test(fn, self.config)
/usr/local/lib/python3.8/site-packages/_pytest/assertion/rewrite.py:352: in _rewrite_test
    rewrite_asserts(tree, source, strfn, config)
/usr/local/lib/python3.8/site-packages/_pytest/assertion/rewrite.py:413: in rewrite_asserts
    AssertionRewriter(module_path, config, source).run(mod)
/usr/local/lib/python3.8/site-packages/_pytest/assertion/rewrite.py:695: in run
    if self.is_rewrite_disabled(doc):
/usr/local/lib/python3.8/site-packages/_pytest/assertion/rewrite.py:760: in is_rewrite_disabled
    return "PYTEST_DONT_REWRITE" in docstring
E   TypeError: argument of type 'int' is not iterable
```

````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] testing/python/metafunc.py
  L420 TestMetafunc.test_idmaker_native_strings(self) -> None
    calls: ParameterSet.param
  L227 TestMetafunc.test_parametrize_ids_iterator_without_mark(self) -> None
  L1778 TestMarkersWithParametrization.test_xfail_passing_is_xpass(self, pytester: Pytester, strict: bool) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L958 TestMetafunc.test_parametrize_twoargs(self) -> None
  L385 TestMetafunc.test_idmaker_autoname(self) -> None
    calls: ParameterSet.param
  L1677 TestMarkersWithParametrization.test_select_based_on_mark(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L693 TestMetafunc.test_idmaker_with_ids_unique_names(self) -> None
  L967 TestMetafunc.test_parametrize_multiple_times(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L460 TestMetafunc.test_idmaker_non_printable_characters(self) -> None
    calls: ParameterSet.param
  L1656 TestMarkersWithParametrization.test_simple_mark(self, pytester: Pytester) -> None
  L1713 TestMarkersWithParametrization.test_simple_xfail_single_argname(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1155 TestMetafuncFunctional.test_parametrize_functional2(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1843 TestMarkersWithParametrization.test_parametrize_marked_value(self, pytester: Pytester, strict: bool) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1463 TestMetafuncFunctional.test_parametrize_misspelling(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1924 TestMarkersWithParametrization.test_parametrize_iterator(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L996 TestMetafunc.test_parametrize_class_scenarios(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L641 TestMetafunc.test_parametrize_ids_returns_non_string(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L525 TestMetafunc.test_idmaker_idfn_unique_names(self) -> None
    calls: ParameterSet.param
  L669 TestMetafunc.test_idmaker_with_ids(self) -> None
    calls: ParameterSet.param
  L1070 TestMetafuncFunctional.test_two_functions(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L502 TestMetafunc.test_idmaker_idfn(self) -> None
    calls: ParameterSet.param
  L705 TestMetafunc.test_parametrize_indirect(self) -> None
  L1516 TestMetafuncFunctionalAuto.test_parametrize_auto_scope_indirect(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1556 TestMetafuncFunctionalAuto.test_parametrize_all_indirects(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1618 TestMetafuncFunctionalAuto.test_parametrize_issue634(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L84 TestMetafunc.test_parametrize_error_iterator(self) -> None
  L1314 TestMetafuncFunctional.test_parametrized_ids_invalid_type(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1696 TestMarkersWithParametrization.test_simple_xfail(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1745 TestMarkersWithParametrization.test_xfail_with_kwarg(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1761 TestMarkersWithParametrization.test_xfail_with_arg_and_kwarg(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1729 TestMarkersWithParametrization.test_xfail_with_arg(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1415 TestMetafuncFunctional.test_generate_tests_only_done_in_subdir(self, pytester: Pytester) -> None
    calls: Testdir.runpytest, Pytester.runpytest
  L1241 TestMetafuncFunctional.test_parametrize_without_ids(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
[#2] testing/python/approx.py
  L218 TestApprox.test_error_messages_invalid_args(self, assert_approx_raises_regex)
    calls: approx
  L601 TestApprox.test_dict(self)
    calls: approx
  L890 TestApprox.test_generic_ordered_sequence(self)
    calls: approx
  L306 TestApprox.test_repr_complex_numbers(self)
    calls: approx
  L564 TestApprox.test_list(self)
    calls: approx
  L646 TestApprox.test_numpy_array(self)
    calls: approx
  L584 TestApprox.test_tuple(self)
    calls: approx
  L97 TestApprox.test_error_messages_native_dtypes(self, assert_approx_raises_regex)
  L349 TestApprox.test_exactly_equal(self)
    calls: approx
  L775 TestApprox.test_unicode_plus_minus(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L163 TestApprox.test_error_messages_numpy_dtypes(self, assert_approx_raises_regex)
  L868 TestApprox.test_numpy_array_with_scalar(self)
    calls: approx
  L879 TestApprox.test_numpy_scalar_with_array(self)
    calls: approx
  L467 TestApprox.test_relative_tolerance(self)
    calls: approx
  L473 TestApprox.test_absolute_tolerance(self)
    calls: approx
  L451 TestApprox.test_custom_tolerances(self)
    calls: approx
  L395 TestApprox.test_negative_tolerance_message(self)
    calls: approx
  L551 TestApprox.test_complex(self)
    calls: approx
  L427 TestApprox.test_reasonable_defaults(self)
    calls: approx
  L540 TestApprox.test_fraction(self)
    calls: approx
  L528 TestApprox.test_decimal(self)
    calls: approx
  L520 TestApprox.test_int(self)
    calls: approx
  L368 TestApprox.test_zero_tolerance(self)
    calls: approx
  L479 TestApprox.test_expecting_zero(self)
    calls: approx
  L613 TestApprox.test_dict_decimal(self)
    calls: approx
  L904 TestApprox.test_allow_ordered_sequences_only(self) -> None
    calls: approx
  L292 TestApprox.test_repr_string(self)
    calls: approx
[#3] testing/python/collect.py
  L560 TestFunction.test_multiple_parametrize(self, pytester: Pytester) -> None
    calls: Session.collect
  L576 TestFunction.test_issue751_multiple_parametrize_with_ids(self, pytester: Pytester) -> None
    calls: Session.collect
  L725 TestSorting.test_check_equality(self, pytester: Pytester) -> None
  L464 TestFunction.test_parametrize_overrides_indirect_dependency_fixture(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L670 TestFunction.test_parametrize_xfail_passed(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1481 test_package_ordering(pytester: Pytester) -> None
    calls: Testdir.runpytest, Pytester.runpytest
  L497 TestFunction.test_parametrize_with_mark(self, pytester: Pytester) -> None
[#4] testing/python/fixtures.py
  L2227 TestFixtureMarker.test_multiple_parametrization_issue_736(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L2977 TestFixtureMarker.test_parametrize_separated_lifecycle(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L2397 TestFixtureMarker.test_scope_module_and_finalizer(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L4452 test_fixture_arg_ordering(pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L2779 TestFixtureMarker.test_parametrize_separated_order_higher_scope_first(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L2611 TestFixtureMarker.test_module_parametrized_ordering(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L625 TestFillFixtures.test_fixture_excinfo_leak(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L3311 TestErrors.test_issue498_fixture_finalizer_failing(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L2590 TestFixtureMarker.test_parametrize_separated_order(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1983 TestAutouseManagement.test_funcarg_and_setup(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1464 TestFixtureUsages.test_fixture_parametrized_with_iterator(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L4209 TestScopeOrdering.test_multiple_packages(self, pytester: Pytester) -> None
    calls: Testdir.inline_run, Pytester.inline_run, HookRecorder.assertoutcome
  L3006 TestFixtureMarker.test_parametrize_function_scoped_finalizers_called(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L2108 TestAutouseManagement.test_scope_ordering(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L341 TestFillFixtures.test_override_non_parametrized_fixture_conftest_conftest(self, pytester: Pytester) -> None
    calls: Testdir.runpytest, Pytester.runpytest, LineMatcher.fnmatch_lines
  L385 TestFillFixtures.test_override_autouse_fixture_with_parametrized_fixture_conftest_conftest(self, pytester: Pytester) -> None
    calls: Testdir.runpytest, Pytester.runpytest, LineMatcher.fnmatch_lines
  L3812 TestParameterizedSubRequest.test_call_from_test(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L2719 TestFixtureMarker.test_class_ordering(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L308 TestFillFixtures.test_override_non_parametrized_fixture_conftest_module(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
[#5] doc/en/example/assertion/failure_demo.py
  L79 TestSpecialisedExplanations.test_in_list(self)
  L62 TestSpecialisedExplanations.test_eq_list(self)
  L65 TestSpecialisedExplanations.test_eq_list_long(self)
[#6] src/_pytest/python_api.py
  L525 approx(expected, rel=None, abs=None, nan_ok: bool=False) -> ApproxBase
    called by: TestApprox.test_error_messages_invalid_args, TestApprox.test_dict, TestApprox.test_generic_ordered_sequence
[#7] src/_pytest/assertion/rewrite.py  ◀ GOLD
  L660 AssertionRewriter.run(self, mod: ast.Module) -> None  ◀ GOLD
[#8] src/_pytest/compat.py
  L205 ascii_escaped(val: bytes | str) -> str
    called by: ParameterSet.param
[#9] src/_pytest/hookspec.py
  L210 pytest_collection(session: 'Session') -> Optional[object]
[#10] testing/python/raises.py
  L92 TestRaises.test_does_not_raise(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
[#11] src/_pytest/monkeypatch.py
  L345 MonkeyPatch.syspath_prepend(self, path) -> None
[#12] src/_pytest/_py/path.py
  L543 LocalPath._sortlist(self, res, sort)
[#13] src/_pytest/main.py
  L681 Session.collect(self) -> Iterator[Union[nodes.Item, nodes.Collector]]
    called by: TestFunction.test_multiple_parametrize, TestFunction.test_issue751_multiple_parametrize_with_ids
[#14] src/_pytest/_io/saferepr.py
  L30 _ellipsize(s: str, maxsize: int) -> str
[#15] src/_pytest/capture.py
  L163 EncodedFile.name(self) -> str
[#16] testing/python/integration.py
  L407 test_function_instance(pytester: Pytester) -> None
[#17] src/_pytest/legacypath.py
  [bridge] L122 Testdir.makepyfile(self, *args, **kwargs) -> LEGACY_PATH
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
  [bridge] L180 Testdir.runpytest(self, *args, **kwargs) -> RunResult
    called by: test_fixture_arg_ordering, TestMetafunc.test_parametrize_multiple_times, TestApprox.test_unicode_plus_minus
  [bridge] L170 Testdir.inline_run(self, *args, plugins=(), no_reraise_ctrlc: bool=False)
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
[#18] src/_pytest/pytester.py
  [bridge] L861 Pytester.makepyfile(self, *args, **kwargs) -> Path
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
  [bridge] L1200 Pytester.runpytest(self, *args: Union[str, 'os.PathLike[str]'], **kwargs: Any) -> RunResult
    called by: test_fixture_arg_ordering, TestMetafunc.test_parametrize_multiple_times, TestApprox.test_unicode_plus_minus
  [bridge] L1085 Pytester.inline_run(self, *args: Union[str, 'os.PathLike[str]'], plugins=(), no_reraise_ctrlc: bool=False) -> HookRecorder
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
  [bridge] L1635 LineMatcher.fnmatch_lines(self, lines2: Sequence[str], *, consecutive: bool=False) -> None
    called by: TestApprox.test_unicode_plus_minus, TestFixtureMarker.test_module_parametrized_ordering, TestMetafuncFunctional.test_parametrize_functional2
  [bridge] L446 HookRecorder.assertoutcome(self, passed: int=0, skipped: int=0, failed: int=0) -> None
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
[#19] src/_pytest/pytester_assertions.py
  [bridge] L16 assertoutcome(outcomes: Tuple[Sequence[TestReport], Sequence[Union[CollectReport, TestReport]], Sequence[Union[CollectReport, TestReport]]], passed: int=0, skipped: int=0, failed: int=0) -> None
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
[#20] src/_pytest/mark/structures.py
  [bridge] L81 ParameterSet.param(cls, *values: object, marks: Union['MarkDecorator', Collection[Union['MarkDecorator', 'Mark']]]=(), id: Optional[str]=None) -> 'ParameterSet'
    called by: TestMetafunc.test_idmaker_native_strings, TestMetafunc.test_idmaker_autoname, TestMetafunc.test_idmaker_non_printable_characters
```

## Pure 10k model response

```text
REASONING: The error occurs because the first expression in the file is a number, which is being mistakenly interpreted as a docstring. This happens in the `ParameterSet.param` function, which is used to define parameterized tests in pytest.

FILES:
testing/python/collect.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Rewrite fails when first expression of file is a number and mistaken as docstring 
<!--
Thanks for submitting an issue!

Quick check-list while reporting bugs:
-->

- [x] a detailed description of the bug or problem you are having
- [x] output of `pip list` from the virtual environment you are using
- [x] pytest and operating system versions
- [x] minimal example if possible
```
Installing collected packages: zipp, six, PyYAML, python-dateutil, MarkupSafe, importlib-metadata, watchdog, tomli, soupsieve, pyyaml-env-tag, pycparser, pluggy, packaging, mergedeep, Markdown, jinja2, iniconfig, ghp-import, exceptiongroup, click, websockets, urllib3, tqdm, smmap, pytest, pyee, mkdocs, lxml, importlib-resources, idna, cssselect, charset-normalizer, cffi, certifi, beautifulsoup4, attrs, appdirs, w3lib, typing-extensions, texttable, requests, pyzstd, pytest-metadata, pyquery, pyppmd, pyppeteer, pynacl, pymdown-extensions, pycryptodomex, pybcj, pyasn1, py, psutil, parse, multivolumefile, mkdocs-autorefs, inflate64, gitdb, fake-useragent, cryptography, comtypes, bs4, brotli, bcrypt, allure-python-commons, xlwt, xlrd, rsa, requests-html, pywinauto, python-i18n, python-dotenv, pytest-rerunfailures, pytest-html, pytest-check, PySocks, py7zr, paramiko, mkdocstrings, loguru, GitPython, ftputil, crcmod, chardet, brotlicffi, allure-pytest
Successfully installed GitPython-3.1.31 Markdown-3.3.7 MarkupSafe-2.1.3 PySocks-1.7.1 PyYAML-6.0 allure-pytest-2.13.2 allure-python-commons-2.13.2 appdirs-1.4.4 attrs-23.1.0 bcrypt-4.0.1 beautifulsoup4-4.12.2 brotli-1.0.9 brotlicffi-1.0.9.2 bs4-0.0.1 certifi-2023.5.7 cffi-1.15.1 chardet-5.1.0 charset-normalizer-3.1.0 click-8.1.3 comtypes-1.2.0 crcmod-1.7 cryptography-41.0.1 cssselect-1.2.0 exceptiongroup-1.1.1 fake-useragent-1.1.3 ftputil-5.0.4 ghp-import-2.1.0 gitdb-4.0.10 idna-3.4 importlib-metadata-6.7.0 importlib-resources-5.12.0 inflate64-0.3.1 iniconfig-2.0.0 jinja2-3.1.2 loguru-0.7.0 lxml-4.9.2 mergedeep-1.3.4 mkdocs-1.4.3 mkdocs-autorefs-0.4.1 mkdocstrings-0.22.0 multivolumefile-0.2.3 packaging-23.1 paramiko-3.2.0 parse-1.19.1 pluggy-1.2.0 psutil-5.9.5 py-1.11.0 py7zr-0.20.5 pyasn1-0.5.0 pybcj-1.0.1 pycparser-2.21 pycryptodomex-3.18.0 pyee-8.2.2 pymdown-extensions-10.0.1 pynacl-1.5.0 pyppeteer-1.0.2 pyppmd-1.0.0 pyquery-2.0.0 pytest-7.4.0 pytest-check-2.1.5 pytest-html-3.2.0 pytest-metadata-3.0.0 pytest-rerunfailures-11.1.2 python-dateutil-2.8.2 python-dotenv-1.0.0 python-i18n-0.3.9 pywinauto-0.6.6 pyyaml-env-tag-0.1 pyzstd-0.15.9 requests-2.31.0 requests-html-0.10.0 rsa-4.9 six-1.16.0 smmap-5.0.0 soupsieve-2.4.1 texttable-1.6.7 tomli-2.0.1 tqdm-4.65.0 typing-extensions-4.6.3 urllib3-1.26.16 w3lib-2.1.1 watchdog-3.0.0 websockets-10.4 xlrd-2.0.1 xlwt-1.3.0 zipp-3.15.0
```
use `pytest -k xxx`， report an error：`TypeError: argument of type 'int' is not iterable`

it seems a error in collecting testcase
```
==================================== ERRORS ====================================
_ ERROR collecting testcases/基线/代理策略/SOCKS二级代理迭代二/在线用户/在线用户更新/上线用户/test_socks_user_011.py _
/usr/local/lib/python3.8/site-packages/_pytest/runner.py:341: in from_call
    result: Optional[TResult] = func()
/usr/local/lib/python3.8/site-packages/_pytest/runner.py:372: in <lambda>
    call = CallInfo.from_call(lambda: list(collector.collect()), "collect")
/usr/local/lib/python3.8/site-packages/_pytest/python.py:531: in collect
    self._inject_setup_module_fixture()
/usr/local/lib/python3.8/site-packages/_pytest/python.py:545: in _inject_setup_module_fixture
    self.obj, ("setUpModule", "setup_module")
/usr/local/lib/python3.8/site-packages/_pytest/python.py:310: in obj
    self._obj = obj = self._getobj()
/usr/local/lib/python3.8/site-packages/_pytest/python.py:528: in _getobj
    return self._importtestmodule()
/usr/local/lib/python3.8/site-packages/_pytest/python.py:617: in _importtestmodule
    mod = import_path(self.path, mode=importmode, root=self.config.rootpath)
/usr/local/lib/python3.8/site-packages/_pytest/pathlib.py:565: in import_path
    importlib.import_module(module_name)
/usr/local/lib/python3.8/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
<frozen importlib._bootstrap>:1014: in _gcd_import
    ???
<frozen importlib._bootstrap>:991: in _find_and_load
    ???
<frozen importlib._bootstrap>:975: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:671: in _load_unlocked
    ???
/usr/local/lib/python3.8/site-packages/_pytest/assertion/rewrite.py:169: in exec_module
    source_stat, co = _rewrite_test(fn, self.config)
/usr/local/lib/python3.8/site-packages/_pytest/assertion/rewrite.py:352: in _rewrite_test
    rewrite_asserts(tree, source, strfn, config)
/usr/local/lib/python3.8/site-packages/_pytest/assertion/rewrite.py:413: in rewrite_asserts
    AssertionRewriter(module_path, config, source).run(mod)
/usr/local/lib/python3.8/site-packages/_pytest/assertion/rewrite.py:695: in run
    if self.is_rewrite_disabled(doc):
/usr/local/lib/python3.8/site-packages/_pytest/assertion/rewrite.py:760: in is_rewrite_disabled
    return "PYTEST_DONT_REWRITE" in docstring
E   TypeError: argument of type 'int' is not iterable
```

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
testing/python/metafunc.py
  L420 TestMetafunc.test_idmaker_native_strings(self) -> None
    calls: ParameterSet.param
  L227 TestMetafunc.test_parametrize_ids_iterator_without_mark(self) -> None
  L1778 TestMarkersWithParametrization.test_xfail_passing_is_xpass(self, pytester: Pytester, strict: bool) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L958 TestMetafunc.test_parametrize_twoargs(self) -> None
  L385 TestMetafunc.test_idmaker_autoname(self) -> None
    calls: ParameterSet.param
  L1677 TestMarkersWithParametrization.test_select_based_on_mark(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L693 TestMetafunc.test_idmaker_with_ids_unique_names(self) -> None
  L967 TestMetafunc.test_parametrize_multiple_times(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L460 TestMetafunc.test_idmaker_non_printable_characters(self) -> None
    calls: ParameterSet.param
  L1656 TestMarkersWithParametrization.test_simple_mark(self, pytester: Pytester) -> None
  L1713 TestMarkersWithParametrization.test_simple_xfail_single_argname(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1155 TestMetafuncFunctional.test_parametrize_functional2(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1843 TestMarkersWithParametrization.test_parametrize_marked_value(self, pytester: Pytester, strict: bool) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1463 TestMetafuncFunctional.test_parametrize_misspelling(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1924 TestMarkersWithParametrization.test_parametrize_iterator(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L996 TestMetafunc.test_parametrize_class_scenarios(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L641 TestMetafunc.test_parametrize_ids_returns_non_string(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L525 TestMetafunc.test_idmaker_idfn_unique_names(self) -> None
    calls: ParameterSet.param
  L669 TestMetafunc.test_idmaker_with_ids(self) -> None
    calls: ParameterSet.param
  L1070 TestMetafuncFunctional.test_two_functions(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L502 TestMetafunc.test_idmaker_idfn(self) -> None
    calls: ParameterSet.param
  L705 TestMetafunc.test_parametrize_indirect(self) -> None
  L1516 TestMetafuncFunctionalAuto.test_parametrize_auto_scope_indirect(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1556 TestMetafuncFunctionalAuto.test_parametrize_all_indirects(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1618 TestMetafuncFunctionalAuto.test_parametrize_issue634(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L84 TestMetafunc.test_parametrize_error_iterator(self) -> None
  L1314 TestMetafuncFunctional.test_parametrized_ids_invalid_type(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1696 TestMarkersWithParametrization.test_simple_xfail(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1745 TestMarkersWithParametrization.test_xfail_with_kwarg(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1761 TestMarkersWithParametrization.test_xfail_with_arg_and_kwarg(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1729 TestMarkersWithParametrization.test_xfail_with_arg(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1415 TestMetafuncFunctional.test_generate_tests_only_done_in_subdir(self, pytester: Pytester) -> None
    calls: Testdir.runpytest, Pytester.runpytest
  L1241 TestMetafuncFunctional.test_parametrize_without_ids(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
testing/python/approx.py
  L218 TestApprox.test_error_messages_invalid_args(self, assert_approx_raises_regex)
    calls: approx
  L601 TestApprox.test_dict(self)
    calls: approx
  L890 TestApprox.test_generic_ordered_sequence(self)
    calls: approx
  L306 TestApprox.test_repr_complex_numbers(self)
    calls: approx
  L564 TestApprox.test_list(self)
    calls: approx
  L646 TestApprox.test_numpy_array(self)
    calls: approx
  L584 TestApprox.test_tuple(self)
    calls: approx
  L97 TestApprox.test_error_messages_native_dtypes(self, assert_approx_raises_regex)
  L349 TestApprox.test_exactly_equal(self)
    calls: approx
  L775 TestApprox.test_unicode_plus_minus(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L163 TestApprox.test_error_messages_numpy_dtypes(self, assert_approx_raises_regex)
  L868 TestApprox.test_numpy_array_with_scalar(self)
    calls: approx
  L879 TestApprox.test_numpy_scalar_with_array(self)
    calls: approx
  L467 TestApprox.test_relative_tolerance(self)
    calls: approx
  L473 TestApprox.test_absolute_tolerance(self)
    calls: approx
  L451 TestApprox.test_custom_tolerances(self)
    calls: approx
  L395 TestApprox.test_negative_tolerance_message(self)
    calls: approx
  L551 TestApprox.test_complex(self)
    calls: approx
  L427 TestApprox.test_reasonable_defaults(self)
    calls: approx
  L540 TestApprox.test_fraction(self)
    calls: approx
  L528 TestApprox.test_decimal(self)
    calls: approx
  L520 TestApprox.test_int(self)
    calls: approx
  L368 TestApprox.test_zero_tolerance(self)
    calls: approx
  L479 TestApprox.test_expecting_zero(self)
    calls: approx
  L613 TestApprox.test_dict_decimal(self)
    calls: approx
  L904 TestApprox.test_allow_ordered_sequences_only(self) -> None
    calls: approx
  L292 TestApprox.test_repr_string(self)
    calls: approx
testing/python/collect.py
  L560 TestFunction.test_multiple_parametrize(self, pytester: Pytester) -> None
    calls: Session.collect
  L576 TestFunction.test_issue751_multiple_parametrize_with_ids(self, pytester: Pytester) -> None
    calls: Session.collect
  L725 TestSorting.test_check_equality(self, pytester: Pytester) -> None
  L464 TestFunction.test_parametrize_overrides_indirect_dependency_fixture(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L670 TestFunction.test_parametrize_xfail_passed(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1481 test_package_ordering(pytester: Pytester) -> None
    calls: Testdir.runpytest, Pytester.runpytest
  L497 TestFunction.test_parametrize_with_mark(self, pytester: Pytester) -> None
testing/python/fixtures.py
  L2227 TestFixtureMarker.test_multiple_parametrization_issue_736(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L2977 TestFixtureMarker.test_parametrize_separated_lifecycle(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L2397 TestFixtureMarker.test_scope_module_and_finalizer(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L4452 test_fixture_arg_ordering(pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L2779 TestFixtureMarker.test_parametrize_separated_order_higher_scope_first(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L2611 TestFixtureMarker.test_module_parametrized_ordering(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L625 TestFillFixtures.test_fixture_excinfo_leak(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L3311 TestErrors.test_issue498_fixture_finalizer_failing(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L2590 TestFixtureMarker.test_parametrize_separated_order(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1983 TestAutouseManagement.test_funcarg_and_setup(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1464 TestFixtureUsages.test_fixture_parametrized_with_iterator(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L4209 TestScopeOrdering.test_multiple_packages(self, pytester: Pytester) -> None
    calls: Testdir.inline_run, Pytester.inline_run, HookRecorder.assertoutcome
  L3006 TestFixtureMarker.test_parametrize_function_scoped_finalizers_called(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L2108 TestAutouseManagement.test_scope_ordering(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L341 TestFillFixtures.test_override_non_parametrized_fixture_conftest_conftest(self, pytester: Pytester) -> None
    calls: Testdir.runpytest, Pytester.runpytest, LineMatcher.fnmatch_lines
  L385 TestFillFixtures.test_override_autouse_fixture_with_parametrized_fixture_conftest_conftest(self, pytester: Pytester) -> None
    calls: Testdir.runpytest, Pytester.runpytest, LineMatcher.fnmatch_lines
  L3812 TestParameterizedSubRequest.test_call_from_test(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L2719 TestFixtureMarker.test_class_ordering(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L308 TestFillFixtures.test_override_non_parametrized_fixture_conftest_module(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
doc/en/example/assertion/failure_demo.py
  L79 TestSpecialisedExplanations.test_in_list(self)
  L62 TestSpecialisedExplanations.test_eq_list(self)
  L65 TestSpecialisedExplanations.test_eq_list_long(self)
src/_pytest/python_api.py
  L525 approx(expected, rel=None, abs=None, nan_ok: bool=False) -> ApproxBase
    called by: TestApprox.test_error_messages_invalid_args, TestApprox.test_dict, TestApprox.test_generic_ordered_sequence
src/_pytest/assertion/rewrite.py
  L660 AssertionRewriter.run(self, mod: ast.Module) -> None
src/_pytest/compat.py
  L205 ascii_escaped(val: bytes | str) -> str
    called by: ParameterSet.param
src/_pytest/hookspec.py
  L210 pytest_collection(session: 'Session') -> Optional[object]
testing/python/raises.py
  L92 TestRaises.test_does_not_raise(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
src/_pytest/monkeypatch.py
  L345 MonkeyPatch.syspath_prepend(self, path) -> None
src/_pytest/_py/path.py
  L543 LocalPath._sortlist(self, res, sort)
src/_pytest/main.py
  L681 Session.collect(self) -> Iterator[Union[nodes.Item, nodes.Collector]]
    called by: TestFunction.test_multiple_parametrize, TestFunction.test_issue751_multiple_parametrize_with_ids
src/_pytest/_io/saferepr.py
  L30 _ellipsize(s: str, maxsize: int) -> str
src/_pytest/capture.py
  L163 EncodedFile.name(self) -> str
testing/python/integration.py
  L407 test_function_instance(pytester: Pytester) -> None
src/_pytest/legacypath.py
  [bridge] L122 Testdir.makepyfile(self, *args, **kwargs) -> LEGACY_PATH
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
  [bridge] L180 Testdir.runpytest(self, *args, **kwargs) -> RunResult
    called by: test_fixture_arg_ordering, TestMetafunc.test_parametrize_multiple_times, TestApprox.test_unicode_plus_minus
  [bridge] L170 Testdir.inline_run(self, *args, plugins=(), no_reraise_ctrlc: bool=False)
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
src/_pytest/pytester.py
  [bridge] L861 Pytester.makepyfile(self, *args, **kwargs) -> Path
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
  [bridge] L1200 Pytester.runpytest(self, *args: Union[str, 'os.PathLike[str]'], **kwargs: Any) -> RunResult
    called by: test_fixture_arg_ordering, TestMetafunc.test_parametrize_multiple_times, TestApprox.test_unicode_plus_minus
  [bridge] L1085 Pytester.inline_run(self, *args: Union[str, 'os.PathLike[str]'], plugins=(), no_reraise_ctrlc: bool=False) -> HookRecorder
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
  [bridge] L1635 LineMatcher.fnmatch_lines(self, lines2: Sequence[str], *, consecutive: bool=False) -> None
    called by: TestApprox.test_unicode_plus_minus, TestFixtureMarker.test_module_parametrized_ordering, TestMetafuncFunctional.test_parametrize_functional2
  [bridge] L446 HookRecorder.assertoutcome(self, passed: int=0, skipped: int=0, failed: int=0) -> None
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
src/_pytest/pytester_assertions.py
  [bridge] L16 assertoutcome(outcomes: Tuple[Sequence[TestReport], Sequence[Union[CollectReport, TestReport]], Sequence[Union[CollectReport, TestReport]]], passed: int=0, skipped: int=0, failed: int=0) -> None
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
src/_pytest/mark/structures.py
  [bridge] L81 ParameterSet.param(cls, *values: object, marks: Union['MarkDecorator', Collection[Union['MarkDecorator', 'Mark']]]=(), id: Optional[str]=None) -> 'ParameterSet'
    called by: TestMetafunc.test_idmaker_native_strings, TestMetafunc.test_idmaker_autoname, TestMetafunc.test_idmaker_non_printable_characters
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
