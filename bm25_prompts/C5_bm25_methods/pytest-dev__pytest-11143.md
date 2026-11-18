# pytest-dev__pytest-11143 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `src/_pytest/assertion/rewrite.py` |
| Gold in BM25 view | ✅ #7 of 16 files |
| View tokens | 2077 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `testing/python/metafunc.py` |
| SWE-agent `none` | ❌ | submitted | 16 | `testing/python/approx.py` |
| SWE-agent `mask` | ❌ | format_error | 1 | — |
| SWE-agent `custom` | ❌ | submitted | 15 | `testing/python/metafunc.py`, `testing/python/approx.py`, `testing/python/collect.py` (+7) |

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

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] testing/python/metafunc.py
  L420 TestMetafunc.test_idmaker_native_strings(self) -> None
  L227 TestMetafunc.test_parametrize_ids_iterator_without_mark(self) -> None
  L1778 TestMarkersWithParametrization.test_xfail_passing_is_xpass(self, pytester: Pytester, strict: bool) -> None
  L958 TestMetafunc.test_parametrize_twoargs(self) -> None
  L385 TestMetafunc.test_idmaker_autoname(self) -> None
  L1677 TestMarkersWithParametrization.test_select_based_on_mark(self, pytester: Pytester) -> None
  L693 TestMetafunc.test_idmaker_with_ids_unique_names(self) -> None
  L967 TestMetafunc.test_parametrize_multiple_times(self, pytester: Pytester) -> None
  L460 TestMetafunc.test_idmaker_non_printable_characters(self) -> None
  L1656 TestMarkersWithParametrization.test_simple_mark(self, pytester: Pytester) -> None
  L1713 TestMarkersWithParametrization.test_simple_xfail_single_argname(self, pytester: Pytester) -> None
  L1155 TestMetafuncFunctional.test_parametrize_functional2(self, pytester: Pytester) -> None
  L1843 TestMarkersWithParametrization.test_parametrize_marked_value(self, pytester: Pytester, strict: bool) -> None
  L1463 TestMetafuncFunctional.test_parametrize_misspelling(self, pytester: Pytester) -> None
  L1924 TestMarkersWithParametrization.test_parametrize_iterator(self, pytester: Pytester) -> None
  L996 TestMetafunc.test_parametrize_class_scenarios(self, pytester: Pytester) -> None
  L641 TestMetafunc.test_parametrize_ids_returns_non_string(self, pytester: Pytester) -> None
  L525 TestMetafunc.test_idmaker_idfn_unique_names(self) -> None
  L669 TestMetafunc.test_idmaker_with_ids(self) -> None
  L1070 TestMetafuncFunctional.test_two_functions(self, pytester: Pytester) -> None
  L502 TestMetafunc.test_idmaker_idfn(self) -> None
  L705 TestMetafunc.test_parametrize_indirect(self) -> None
  L1516 TestMetafuncFunctionalAuto.test_parametrize_auto_scope_indirect(self, pytester: Pytester) -> None
  L1556 TestMetafuncFunctionalAuto.test_parametrize_all_indirects(self, pytester: Pytester) -> None
  L1618 TestMetafuncFunctionalAuto.test_parametrize_issue634(self, pytester: Pytester) -> None
  L84 TestMetafunc.test_parametrize_error_iterator(self) -> None
  L1314 TestMetafuncFunctional.test_parametrized_ids_invalid_type(self, pytester: Pytester) -> None
  L1696 TestMarkersWithParametrization.test_simple_xfail(self, pytester: Pytester) -> None
  L1745 TestMarkersWithParametrization.test_xfail_with_kwarg(self, pytester: Pytester) -> None
  L1761 TestMarkersWithParametrization.test_xfail_with_arg_and_kwarg(self, pytester: Pytester) -> None
  L1729 TestMarkersWithParametrization.test_xfail_with_arg(self, pytester: Pytester) -> None
  L1415 TestMetafuncFunctional.test_generate_tests_only_done_in_subdir(self, pytester: Pytester) -> None
  L1241 TestMetafuncFunctional.test_parametrize_without_ids(self, pytester: Pytester) -> None
[#2] testing/python/approx.py
  L218 TestApprox.test_error_messages_invalid_args(self, assert_approx_raises_regex)
  L601 TestApprox.test_dict(self)
  L890 TestApprox.test_generic_ordered_sequence(self)
  L306 TestApprox.test_repr_complex_numbers(self)
  L564 TestApprox.test_list(self)
  L646 TestApprox.test_numpy_array(self)
  L584 TestApprox.test_tuple(self)
  L97 TestApprox.test_error_messages_native_dtypes(self, assert_approx_raises_regex)
  L349 TestApprox.test_exactly_equal(self)
  L775 TestApprox.test_unicode_plus_minus(self, pytester: Pytester) -> None
  L163 TestApprox.test_error_messages_numpy_dtypes(self, assert_approx_raises_regex)
  L868 TestApprox.test_numpy_array_with_scalar(self)
  L879 TestApprox.test_numpy_scalar_with_array(self)
  L467 TestApprox.test_relative_tolerance(self)
  L473 TestApprox.test_absolute_tolerance(self)
  L451 TestApprox.test_custom_tolerances(self)
  L395 TestApprox.test_negative_tolerance_message(self)
  L551 TestApprox.test_complex(self)
  L427 TestApprox.test_reasonable_defaults(self)
  L540 TestApprox.test_fraction(self)
  L528 TestApprox.test_decimal(self)
  L520 TestApprox.test_int(self)
  L368 TestApprox.test_zero_tolerance(self)
  L479 TestApprox.test_expecting_zero(self)
  L613 TestApprox.test_dict_decimal(self)
  L904 TestApprox.test_allow_ordered_sequences_only(self) -> None
  L292 TestApprox.test_repr_string(self)
[#3] testing/python/collect.py
  L560 TestFunction.test_multiple_parametrize(self, pytester: Pytester) -> None
  L576 TestFunction.test_issue751_multiple_parametrize_with_ids(self, pytester: Pytester) -> None
  L725 TestSorting.test_check_equality(self, pytester: Pytester) -> None
  L464 TestFunction.test_parametrize_overrides_indirect_dependency_fixture(self, pytester: Pytester) -> None
  L670 TestFunction.test_parametrize_xfail_passed(self, pytester: Pytester) -> None
  L1481 test_package_ordering(pytester: Pytester) -> None
  L497 TestFunction.test_parametrize_with_mark(self, pytester: Pytester) -> None
[#4] testing/python/fixtures.py
  L2227 TestFixtureMarker.test_multiple_parametrization_issue_736(self, pytester: Pytester) -> None
  L2977 TestFixtureMarker.test_parametrize_separated_lifecycle(self, pytester: Pytester) -> None
  L2397 TestFixtureMarker.test_scope_module_and_finalizer(self, pytester: Pytester) -> None
  L4452 test_fixture_arg_ordering(pytester: Pytester) -> None
  L2779 TestFixtureMarker.test_parametrize_separated_order_higher_scope_first(self, pytester: Pytester) -> None
  L2611 TestFixtureMarker.test_module_parametrized_ordering(self, pytester: Pytester) -> None
  L625 TestFillFixtures.test_fixture_excinfo_leak(self, pytester: Pytester) -> None
  L3311 TestErrors.test_issue498_fixture_finalizer_failing(self, pytester: Pytester) -> None
  L2590 TestFixtureMarker.test_parametrize_separated_order(self, pytester: Pytester) -> None
  L1983 TestAutouseManagement.test_funcarg_and_setup(self, pytester: Pytester) -> None
  L1464 TestFixtureUsages.test_fixture_parametrized_with_iterator(self, pytester: Pytester) -> None
  L4209 TestScopeOrdering.test_multiple_packages(self, pytester: Pytester) -> None
  L3006 TestFixtureMarker.test_parametrize_function_scoped_finalizers_called(self, pytester: Pytester) -> None
  L2108 TestAutouseManagement.test_scope_ordering(self, pytester: Pytester) -> None
  L341 TestFillFixtures.test_override_non_parametrized_fixture_conftest_conftest(self, pytester: Pytester) -> None
  L385 TestFillFixtures.test_override_autouse_fixture_with_parametrized_fixture_conftest_conftest(self, pytester: Pytester) -> None
  L3812 TestParameterizedSubRequest.test_call_from_test(self, pytester: Pytester) -> None
  L2719 TestFixtureMarker.test_class_ordering(self, pytester: Pytester) -> None
  L308 TestFillFixtures.test_override_non_parametrized_fixture_conftest_module(self, pytester: Pytester) -> None
[#5] doc/en/example/assertion/failure_demo.py
  L79 TestSpecialisedExplanations.test_in_list(self)
  L62 TestSpecialisedExplanations.test_eq_list(self)
  L65 TestSpecialisedExplanations.test_eq_list_long(self)
[#6] src/_pytest/python_api.py
  L525 approx(expected, rel=None, abs=None, nan_ok: bool=False) -> ApproxBase
[#7] src/_pytest/assertion/rewrite.py  ◀ GOLD
  L660 AssertionRewriter.run(self, mod: ast.Module) -> None  ◀ GOLD
[#8] src/_pytest/compat.py
  L205 ascii_escaped(val: bytes | str) -> str
[#9] src/_pytest/hookspec.py
  L210 pytest_collection(session: 'Session') -> Optional[object]
[#10] testing/python/raises.py
  L92 TestRaises.test_does_not_raise(self, pytester: Pytester) -> None
[#11] src/_pytest/monkeypatch.py
  L345 MonkeyPatch.syspath_prepend(self, path) -> None
[#12] src/_pytest/_py/path.py
  L543 LocalPath._sortlist(self, res, sort)
[#13] src/_pytest/main.py
  L681 Session.collect(self) -> Iterator[Union[nodes.Item, nodes.Collector]]
[#14] src/_pytest/_io/saferepr.py
  L30 _ellipsize(s: str, maxsize: int) -> str
[#15] src/_pytest/capture.py
  L163 EncodedFile.name(self) -> str
[#16] testing/python/integration.py
  L407 test_function_instance(pytester: Pytester) -> None
```

## Pure 10k model response

```text
REASONING: The error occurs when pytest attempts to collect tests, specifically when it encounters a file with a number as the first line. This is causing the `TypeError: argument of type 'int' is not iterable`, which suggests that pytest is trying to iterate over a non-iterable object.

FILES:
testing/python/metafunc.py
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
  L227 TestMetafunc.test_parametrize_ids_iterator_without_mark(self) -> None
  L1778 TestMarkersWithParametrization.test_xfail_passing_is_xpass(self, pytester: Pytester, strict: bool) -> None
  L958 TestMetafunc.test_parametrize_twoargs(self) -> None
  L385 TestMetafunc.test_idmaker_autoname(self) -> None
  L1677 TestMarkersWithParametrization.test_select_based_on_mark(self, pytester: Pytester) -> None
  L693 TestMetafunc.test_idmaker_with_ids_unique_names(self) -> None
  L967 TestMetafunc.test_parametrize_multiple_times(self, pytester: Pytester) -> None
  L460 TestMetafunc.test_idmaker_non_printable_characters(self) -> None
  L1656 TestMarkersWithParametrization.test_simple_mark(self, pytester: Pytester) -> None
  L1713 TestMarkersWithParametrization.test_simple_xfail_single_argname(self, pytester: Pytester) -> None
  L1155 TestMetafuncFunctional.test_parametrize_functional2(self, pytester: Pytester) -> None
  L1843 TestMarkersWithParametrization.test_parametrize_marked_value(self, pytester: Pytester, strict: bool) -> None
  L1463 TestMetafuncFunctional.test_parametrize_misspelling(self, pytester: Pytester) -> None
  L1924 TestMarkersWithParametrization.test_parametrize_iterator(self, pytester: Pytester) -> None
  L996 TestMetafunc.test_parametrize_class_scenarios(self, pytester: Pytester) -> None
  L641 TestMetafunc.test_parametrize_ids_returns_non_string(self, pytester: Pytester) -> None
  L525 TestMetafunc.test_idmaker_idfn_unique_names(self) -> None
  L669 TestMetafunc.test_idmaker_with_ids(self) -> None
  L1070 TestMetafuncFunctional.test_two_functions(self, pytester: Pytester) -> None
  L502 TestMetafunc.test_idmaker_idfn(self) -> None
  L705 TestMetafunc.test_parametrize_indirect(self) -> None
  L1516 TestMetafuncFunctionalAuto.test_parametrize_auto_scope_indirect(self, pytester: Pytester) -> None
  L1556 TestMetafuncFunctionalAuto.test_parametrize_all_indirects(self, pytester: Pytester) -> None
  L1618 TestMetafuncFunctionalAuto.test_parametrize_issue634(self, pytester: Pytester) -> None
  L84 TestMetafunc.test_parametrize_error_iterator(self) -> None
  L1314 TestMetafuncFunctional.test_parametrized_ids_invalid_type(self, pytester: Pytester) -> None
  L1696 TestMarkersWithParametrization.test_simple_xfail(self, pytester: Pytester) -> None
  L1745 TestMarkersWithParametrization.test_xfail_with_kwarg(self, pytester: Pytester) -> None
  L1761 TestMarkersWithParametrization.test_xfail_with_arg_and_kwarg(self, pytester: Pytester) -> None
  L1729 TestMarkersWithParametrization.test_xfail_with_arg(self, pytester: Pytester) -> None
  L1415 TestMetafuncFunctional.test_generate_tests_only_done_in_subdir(self, pytester: Pytester) -> None
  L1241 TestMetafuncFunctional.test_parametrize_without_ids(self, pytester: Pytester) -> None
testing/python/approx.py
  L218 TestApprox.test_error_messages_invalid_args(self, assert_approx_raises_regex)
  L601 TestApprox.test_dict(self)
  L890 TestApprox.test_generic_ordered_sequence(self)
  L306 TestApprox.test_repr_complex_numbers(self)
  L564 TestApprox.test_list(self)
  L646 TestApprox.test_numpy_array(self)
  L584 TestApprox.test_tuple(self)
  L97 TestApprox.test_error_messages_native_dtypes(self, assert_approx_raises_regex)
  L349 TestApprox.test_exactly_equal(self)
  L775 TestApprox.test_unicode_plus_minus(self, pytester: Pytester) -> None
  L163 TestApprox.test_error_messages_numpy_dtypes(self, assert_approx_raises_regex)
  L868 TestApprox.test_numpy_array_with_scalar(self)
  L879 TestApprox.test_numpy_scalar_with_array(self)
  L467 TestApprox.test_relative_tolerance(self)
  L473 TestApprox.test_absolute_tolerance(self)
  L451 TestApprox.test_custom_tolerances(self)
  L395 TestApprox.test_negative_tolerance_message(self)
  L551 TestApprox.test_complex(self)
  L427 TestApprox.test_reasonable_defaults(self)
  L540 TestApprox.test_fraction(self)
  L528 TestApprox.test_decimal(self)
  L520 TestApprox.test_int(self)
  L368 TestApprox.test_zero_tolerance(self)
  L479 TestApprox.test_expecting_zero(self)
  L613 TestApprox.test_dict_decimal(self)
  L904 TestApprox.test_allow_ordered_sequences_only(self) -> None
  L292 TestApprox.test_repr_string(self)
testing/python/collect.py
  L560 TestFunction.test_multiple_parametrize(self, pytester: Pytester) -> None
  L576 TestFunction.test_issue751_multiple_parametrize_with_ids(self, pytester: Pytester) -> None
  L725 TestSorting.test_check_equality(self, pytester: Pytester) -> None
  L464 TestFunction.test_parametrize_overrides_indirect_dependency_fixture(self, pytester: Pytester) -> None
  L670 TestFunction.test_parametrize_xfail_passed(self, pytester: Pytester) -> None
  L1481 test_package_ordering(pytester: Pytester) -> None
  L497 TestFunction.test_parametrize_with_mark(self, pytester: Pytester) -> None
testing/python/fixtures.py
  L2227 TestFixtureMarker.test_multiple_parametrization_issue_736(self, pytester: Pytester) -> None
  L2977 TestFixtureMarker.test_parametrize_separated_lifecycle(self, pytester: Pytester) -> None
  L2397 TestFixtureMarker.test_scope_module_and_finalizer(self, pytester: Pytester) -> None
  L4452 test_fixture_arg_ordering(pytester: Pytester) -> None
  L2779 TestFixtureMarker.test_parametrize_separated_order_higher_scope_first(self, pytester: Pytester) -> None
  L2611 TestFixtureMarker.test_module_parametrized_ordering(self, pytester: Pytester) -> None
  L625 TestFillFixtures.test_fixture_excinfo_leak(self, pytester: Pytester) -> None
  L3311 TestErrors.test_issue498_fixture_finalizer_failing(self, pytester: Pytester) -> None
  L2590 TestFixtureMarker.test_parametrize_separated_order(self, pytester: Pytester) -> None
  L1983 TestAutouseManagement.test_funcarg_and_setup(self, pytester: Pytester) -> None
  L1464 TestFixtureUsages.test_fixture_parametrized_with_iterator(self, pytester: Pytester) -> None
  L4209 TestScopeOrdering.test_multiple_packages(self, pytester: Pytester) -> None
  L3006 TestFixtureMarker.test_parametrize_function_scoped_finalizers_called(self, pytester: Pytester) -> None
  L2108 TestAutouseManagement.test_scope_ordering(self, pytester: Pytester) -> None
  L341 TestFillFixtures.test_override_non_parametrized_fixture_conftest_conftest(self, pytester: Pytester) -> None
  L385 TestFillFixtures.test_override_autouse_fixture_with_parametrized_fixture_conftest_conftest(self, pytester: Pytester) -> None
  L3812 TestParameterizedSubRequest.test_call_from_test(self, pytester: Pytester) -> None
  L2719 TestFixtureMarker.test_class_ordering(self, pytester: Pytester) -> None
  L308 TestFillFixtures.test_override_non_parametrized_fixture_conftest_module(self, pytester: Pytester) -> None
doc/en/example/assertion/failure_demo.py
  L79 TestSpecialisedExplanations.test_in_list(self)
  L62 TestSpecialisedExplanations.test_eq_list(self)
  L65 TestSpecialisedExplanations.test_eq_list_long(self)
src/_pytest/python_api.py
  L525 approx(expected, rel=None, abs=None, nan_ok: bool=False) -> ApproxBase
src/_pytest/assertion/rewrite.py
  L660 AssertionRewriter.run(self, mod: ast.Module) -> None
src/_pytest/compat.py
  L205 ascii_escaped(val: bytes | str) -> str
src/_pytest/hookspec.py
  L210 pytest_collection(session: 'Session') -> Optional[object]
testing/python/raises.py
  L92 TestRaises.test_does_not_raise(self, pytester: Pytester) -> None
src/_pytest/monkeypatch.py
  L345 MonkeyPatch.syspath_prepend(self, path) -> None
src/_pytest/_py/path.py
  L543 LocalPath._sortlist(self, res, sort)
src/_pytest/main.py
  L681 Session.collect(self) -> Iterator[Union[nodes.Item, nodes.Collector]]
src/_pytest/_io/saferepr.py
  L30 _ellipsize(s: str, maxsize: int) -> str
src/_pytest/capture.py
  L163 EncodedFile.name(self) -> str
testing/python/integration.py
  L407 test_function_instance(pytester: Pytester) -> None
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
