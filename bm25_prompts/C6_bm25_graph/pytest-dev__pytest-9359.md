# pytest-dev__pytest-9359 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `src/_pytest/_code/source.py` |
| Gold in BM25 view | ✅ #5 of 15 files |
| View tokens | 3897 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `src/_pytest/_code/source.py`, `src/_pytest/assertion/util.py`, `src/_pytest/assertion/__init__.py` (+7) |
| SWE-agent `none` | ❌ | step_limit | 30 | — |
| SWE-agent `mask` | ❌ | step_limit | 30 | — |
| SWE-agent `custom` | ❌ | step_limit | 30 | — |

## Issue

````text
Error message prints extra code line when using assert in python3.9
<!--
Thanks for submitting an issue!

Quick check-list while reporting bugs:
-->

- [x] a detailed description of the bug or problem you are having
- [x] output of `pip list` from the virtual environment you are using
- [x] pytest and operating system versions
- [ ] minimal example if possible
### Description
I have a test like this:
```
from pytest import fixture


def t(foo):
    return foo


@fixture
def foo():
    return 1


def test_right_statement(foo):
    assert foo == (3 + 2) * (6 + 9)

    @t
    def inner():
        return 2

    assert 2 == inner


@t
def outer():
    return 2
```
The test "test_right_statement" fails at the first assertion,but print extra code (the "t" decorator) in error details, like this:

```
 ============================= test session starts =============================
platform win32 -- Python 3.9.6, pytest-6.2.5, py-1.10.0, pluggy-0.13.1 -- 
cachedir: .pytest_cache
rootdir: 
plugins: allure-pytest-2.9.45
collecting ... collected 1 item

test_statement.py::test_right_statement FAILED                           [100%]

================================== FAILURES ===================================
____________________________ test_right_statement _____________________________

foo = 1

    def test_right_statement(foo):
>       assert foo == (3 + 2) * (6 + 9)
    
        @t
E       assert 1 == 75
E         +1
E         -75

test_statement.py:14: AssertionError
=========================== short test summary info ===========================
FAILED test_statement.py::test_right_statement - assert 1 == 75
============================== 1 failed in 0.12s ==============================
```
And the same thing **did not** happen when using python3.7.10：
```
============================= test session starts =============================
platform win32 -- Python 3.7.10, pytest-6.2.5, py-1.11.0, pluggy-1.0.0 -- 
cachedir: .pytest_cache
rootdir: 
collecting ... collected 1 item

test_statement.py::test_right_statement FAILED                           [100%]

================================== FAILURES ===================================
____________________________ test_right_statement _____________________________

foo = 1

    def test_right_statement(foo):
>       assert foo == (3 + 2) * (6 + 9)
E       assert 1 == 75
E         +1
E         -75

test_statement.py:14: AssertionError
=========================== short test summary info ===========================
FAILED test_statement.py::test_right_statement - assert 1 == 75
============================== 1 failed in 0.03s ==============================
```
Is there some problems when calculate the statement lineno?

### pip list 
```
$ pip list
Package            Version
------------------ -------
atomicwrites       1.4.0
attrs              21.2.0
colorama           0.4.4
importlib-metadata 4.8.2
iniconfig          1.1.1
packaging          21.3
pip                21.3.1
pluggy             1.0.0
py                 1.11.0
pyparsing          3.0.6
pytest             6.2.5
setuptools         59.4.0
toml               0.10.2
typing_extensions  4.0.0
zipp               3.6.0

```
### pytest and operating system versions
pytest 6.2.5
Windows 10 
Seems to happen in python 3.9,not 3.7


````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] testing/python/fixtures.py
  L2208 TestFixtureMarker.test_multiple_parametrization_issue_736(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L2957 TestFixtureMarker.test_parametrize_separated_lifecycle(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L4422 test_fixture_arg_ordering(pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L209 TestFillFixtures.test_extend_fixture_plugin_plugin(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L2378 TestFixtureMarker.test_scope_module_and_finalizer(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L459 TestFillFixtures.test_override_parametrize_fixture_and_indirect(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L2760 TestFixtureMarker.test_parametrize_separated_order_higher_scope_first(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L3758 TestParameterizedSubRequest.test_call_from_fixture(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1284 TestFixtureUsages.test_parameters_without_eq_semantics(self, scope, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L3814 TestParameterizedSubRequest.test_external_fixture(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L495 TestFillFixtures.test_override_top_level_fixture_reusing_super_fixture_parametrization(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L429 TestFillFixtures.test_override_fixture_reusing_super_fixture_parametrization(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L3788 TestParameterizedSubRequest.test_call_from_test(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L178 TestFillFixtures.test_extend_fixture_conftest_plugin(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L2592 TestFixtureMarker.test_module_parametrized_ordering(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L3845 TestParameterizedSubRequest.test_non_relative_path(self, pytester: Pytester) -> None
    calls: Testdir.runpytest, Pytester.runpytest, LineMatcher.fnmatch_lines
  L2230 TestFixtureMarker.test_override_parametrized_fixture_issue_979(self, pytester: Pytester, param_args) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L3173 TestFixtureMarker.test_deterministic_fixture_collection(self, pytester: Pytester, monkeypatch) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile
  L3291 TestErrors.test_issue498_fixture_finalizer_failing(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1461 TestFixtureUsages.test_fixture_parametrized_with_iterator(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L3090 TestFixtureMarker.test_parametrize_setup_function(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L529 TestFillFixtures.test_override_parametrized_fixture_with_new_parametrized_fixture(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L3578 TestShowFixtures.test_show_fixtures_with_same_name(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1964 TestAutouseManagement.test_funcarg_and_setup(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
[#2] testing/python/approx.py
  L203 TestApprox.test_error_messages_invalid_args(self, assert_approx_raises_regex)
    calls: approx
  L586 TestApprox.test_dict(self)
    calls: approx
  L747 TestApprox.test_unicode_plus_minus(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L525 TestApprox.test_fraction(self)
    calls: approx
  L291 TestApprox.test_repr_complex_numbers(self)
    calls: approx
  L513 TestApprox.test_decimal(self)
    calls: approx
  L536 TestApprox.test_complex(self)
    calls: approx
  L505 TestApprox.test_int(self)
    calls: approx
  L417 TestApprox.test_default_tolerances(self)
    calls: approx
  L464 TestApprox.test_expecting_zero(self)
    calls: approx
  L458 TestApprox.test_absolute_tolerance(self)
    calls: approx
  L353 TestApprox.test_zero_tolerance(self)
    calls: approx
  L96 TestApprox.test_error_messages(self, assert_approx_raises_regex)
  L549 TestApprox.test_list(self)
    calls: approx
  L334 TestApprox.test_exactly_equal(self)
    calls: approx
  L618 TestApprox.test_numpy_array(self)
    calls: approx
  L569 TestApprox.test_tuple(self)
    calls: approx
  L452 TestApprox.test_relative_tolerance(self)
    calls: approx
  L436 TestApprox.test_custom_tolerances(self)
    calls: approx
  L328 TestApprox.test_operator_overloading(self)
    calls: approx
  L841 TestApprox.test_numpy_array_with_scalar(self)
    calls: approx
  L852 TestApprox.test_numpy_scalar_with_array(self)
    calls: approx
  L277 TestApprox.test_repr_string(self)
    calls: approx
  L598 TestApprox.test_dict_decimal(self)
    calls: approx
  L412 TestApprox.test_reasonable_defaults(self)
    calls: approx
  L380 TestApprox.test_negative_tolerance_message(self)
    calls: approx
[#3] testing/python/metafunc.py
  L395 TestMetafunc.test_idmaker_native_strings(self) -> None
  L229 TestMetafunc.test_parametrize_ids_iterator_without_mark(self) -> None
    calls: Metafunc.parametrize
  L430 TestMetafunc.test_idmaker_non_printable_characters(self) -> None
  L1412 TestMetafuncFunctional.test_parametrize_misspelling(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1626 TestMarkersWithParametrization.test_select_based_on_mark(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1727 TestMarkersWithParametrization.test_xfail_passing_is_xpass(self, pytester: Pytester, strict: bool) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L901 TestMetafunc.test_parametrize_multiple_times(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1605 TestMarkersWithParametrization.test_simple_mark(self, pytester: Pytester) -> None
  L1567 TestMetafuncFunctionalAuto.test_parametrize_issue634(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1792 TestMarkersWithParametrization.test_parametrize_marked_value(self, pytester: Pytester, strict: bool) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L376 TestMetafunc.test_idmaker_autoname(self) -> None
  L892 TestMetafunc.test_parametrize_twoargs(self) -> None
    calls: Metafunc.parametrize
  L930 TestMetafunc.test_parametrize_class_scenarios(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1025 TestMetafuncFunctional.test_two_functions(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1110 TestMetafuncFunctional.test_parametrize_functional2(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L479 TestMetafunc.test_idmaker_idfn_unique_names(self) -> None
  L1873 TestMarkersWithParametrization.test_parametrize_iterator(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L633 TestMetafunc.test_idmaker_with_ids_unique_names(self) -> None
  L460 TestMetafunc.test_idmaker_idfn(self) -> None
  L1269 TestMetafuncFunctional.test_parametrized_ids_invalid_type(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L86 TestMetafunc.test_parametrize_error_iterator(self) -> None
    calls: Metafunc.parametrize
  L293 TestMetafunc.test_unicode_idval(self) -> None
  L71 TestMetafunc.test_parametrize_error(self) -> None
    calls: Metafunc.parametrize
  L591 TestMetafunc.test_parametrize_ids_returns_non_string(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1662 TestMarkersWithParametrization.test_simple_xfail_single_argname(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1505 TestMetafuncFunctionalAuto.test_parametrize_all_indirects(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1465 TestMetafuncFunctionalAuto.test_parametrize_auto_scope_indirect(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L639 TestMetafunc.test_parametrize_indirect(self) -> None
    calls: Metafunc.parametrize
  L619 TestMetafunc.test_idmaker_with_ids(self) -> None
  L1125 TestMetafuncFunctional.test_parametrize_and_inner_getfixturevalue(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
[#4] src/_pytest/python_api.py
  L517 approx(expected, rel=None, abs=None, nan_ok: bool=False) -> ApproxBase
    called by: TestApprox.test_error_messages_invalid_args, TestApprox.test_dict, TestApprox.test_fraction
  L389 ApproxScalar.__repr__(self) -> str
[#5] src/_pytest/_code/source.py  ◀ GOLD
  L146 get_statement_startend2(lineno: int, node: ast.AST) -> Tuple[int, Optional[int]]  ◀ GOLD
[#6] testing/python/collect.py
  L559 TestFunction.test_multiple_parametrize(self, pytester: Pytester) -> None
  L496 TestFunction.test_parametrize_with_mark(self, pytester: Pytester) -> None
  L463 TestFunction.test_parametrize_overrides_indirect_dependency_fixture(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L575 TestFunction.test_issue751_multiple_parametrize_with_ids(self, pytester: Pytester) -> None
  L724 TestSorting.test_check_equality(self, pytester: Pytester) -> None
[#7] doc/en/example/assertion/failure_demo.py
  L79 TestSpecialisedExplanations.test_in_list(self)
  L110 TestSpecialisedExplanations.test_eq_attrs(self)
  L65 TestSpecialisedExplanations.test_eq_list_long(self)
  L98 TestSpecialisedExplanations.test_eq_dataclass(self)
  L62 TestSpecialisedExplanations.test_eq_list(self)
[#8] src/_pytest/assertion/util.py
  L318 _compare_eq_sequence(left: Sequence[Any], right: Sequence[Any], verbose: int=0) -> List[str]
  L138 assertrepr_compare(config, op: str, left: Any, right: Any) -> Optional[List[str]]
  L215 _diff_text(left: str, right: str, verbose: int=0) -> List[str]
[#9] src/_pytest/_code/code.py
  L224 TracebackEntry.statement(self) -> 'Source'
  L154 Frame.statement(self) -> 'Source'
[#10] testing/python/raises.py
  L82 TestRaises.test_does_not_raise(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
[#11] src/_pytest/hookspec.py
  L208 pytest_collection(session: 'Session') -> Optional[object]
[#12] src/_pytest/legacypath.py
  [bridge] L110 Testdir.makepyfile(self, *args, **kwargs) -> LEGACY_PATH
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestApprox.test_unicode_plus_minus, TestMetafuncFunctional.test_parametrize_misspelling
  [bridge] L172 Testdir.runpytest(self, *args, **kwargs) -> pytest.RunResult
    called by: TestApprox.test_unicode_plus_minus, TestMetafuncFunctional.test_parametrize_misspelling, TestMetafunc.test_parametrize_multiple_times
  [bridge] L162 Testdir.inline_run(self, *args, plugins=(), no_reraise_ctrlc: bool=False)
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestMarkersWithParametrization.test_select_based_on_mark, TestFixtureMarker.test_parametrize_separated_lifecycle
[#13] src/_pytest/pytester.py
  [bridge] L848 Pytester.makepyfile(self, *args, **kwargs) -> Path
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestApprox.test_unicode_plus_minus, TestMetafuncFunctional.test_parametrize_misspelling
  [bridge] L1165 Pytester.runpytest(self, *args: Union[str, 'os.PathLike[str]'], **kwargs: Any) -> RunResult
    called by: TestApprox.test_unicode_plus_minus, TestMetafuncFunctional.test_parametrize_misspelling, TestMetafunc.test_parametrize_multiple_times
  [bridge] L1592 LineMatcher.fnmatch_lines(self, lines2: Sequence[str], *, consecutive: bool=False) -> None
    called by: TestApprox.test_unicode_plus_minus, TestMetafuncFunctional.test_parametrize_misspelling, TestFillFixtures.test_override_parametrize_fixture_and_indirect
  [bridge] L1050 Pytester.inline_run(self, *args: Union[str, 'os.PathLike[str]'], plugins=(), no_reraise_ctrlc: bool=False) -> HookRecorder
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestMarkersWithParametrization.test_select_based_on_mark, TestFixtureMarker.test_parametrize_separated_lifecycle
  [bridge] L446 HookRecorder.assertoutcome(self, passed: int=0, skipped: int=0, failed: int=0) -> None
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
[#14] src/_pytest/pytester_assertions.py
  [bridge] L15 assertoutcome(outcomes: Tuple[Sequence[TestReport], Sequence[Union[CollectReport, TestReport]], Sequence[Union[CollectReport, TestReport]]], passed: int=0, skipped: int=0, failed: int=0) -> None
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
[#15] src/_pytest/python.py
  [bridge] L1023 Metafunc.parametrize(self, argnames: Union[str, List[str], Tuple[str, ...]], argvalues: Iterable[Union[ParameterSet, Sequence[object], object]], indirect: Union[bool, Sequence[str]]=False, ids: Optional[Union[Iterable[Union[None, str, float, int, bool]], Callable[[Any], Optional[object]]]]=None, scope: 'Optional[_ScopeName]'=None, *, _param_mark: Optional[Mark]=None) -> None
    called by: TestMetafunc.test_parametrize_ids_iterator_without_mark, TestMarkersWithParametrization.test_xfail_passing_is_xpass, TestMarkersWithParametrization.test_parametrize_marked_value
```

## Pure 10k model response

```text
REASONING: The issue seems to be related to how pytest calculates the statement line number, which might be different between Python 3.7 and 3.9. The error message includes extra code lines when using `assert` in Python 3.9, but not in Python 3.7. This suggests that there might be a difference in how the `assert` statement is being processed or interpreted in these two versions.

FILES:
src/_pytest/_code/source.py
src/_pytest/assertion/util.py
src/_pytest/assertion/__init__.py
src/_pytest/_code/code.py
src/_pytest/_code/__init__.py
src/_pytest/pytester.py
src/_pytest/pytester_assertions.py
src/_pytest/python.py
src/_pytest/python_api.py
src/_pytest/legacypath.py
src/_pytest/hookspec.py
src/_pytest/__init__.py
src/_pytest/config/__init__.py
src/_pytest/__main__.py
src/_pytest/__about__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py
src/_pytest/_code/__init__.py

```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Error message prints extra code line when using assert in python3.9
<!--
Thanks for submitting an issue!

Quick check-list while reporting bugs:
-->

- [x] a detailed description of the bug or problem you are having
- [x] output of `pip list` from the virtual environment you are using
- [x] pytest and operating system versions
- [ ] minimal example if possible
### Description
I have a test like this:
```
from pytest import fixture


def t(foo):
    return foo


@fixture
def foo():
    return 1


def test_right_statement(foo):
    assert foo == (3 + 2) * (6 + 9)

    @t
    def inner():
        return 2

    assert 2 == inner


@t
def outer():
    return 2
```
The test "test_right_statement" fails at the first assertion,but print extra code (the "t" decorator) in error details, like this:

```
 ============================= test session starts =============================
platform win32 -- Python 3.9.6, pytest-6.2.5, py-1.10.0, pluggy-0.13.1 -- 
cachedir: .pytest_cache
rootdir: 
plugins: allure-pytest-2.9.45
collecting ... collected 1 item

test_statement.py::test_right_statement FAILED                           [100%]

================================== FAILURES ===================================
____________________________ test_right_statement _____________________________

foo = 1

    def test_right_statement(foo):
>       assert foo == (3 + 2) * (6 + 9)
    
        @t
E       assert 1 == 75
E         +1
E         -75

test_statement.py:14: AssertionError
=========================== short test summary info ===========================
FAILED test_statement.py::test_right_statement - assert 1 == 75
============================== 1 failed in 0.12s ==============================
```
And the same thing **did not** happen when using python3.7.10：
```
============================= test session starts =============================
platform win32 -- Python 3.7.10, pytest-6.2.5, py-1.11.0, pluggy-1.0.0 -- 
cachedir: .pytest_cache
rootdir: 
collecting ... collected 1 item

test_statement.py::test_right_statement FAILED                           [100%]

================================== FAILURES ===================================
____________________________ test_right_statement _____________________________

foo = 1

    def test_right_statement(foo):
>       assert foo == (3 + 2) * (6 + 9)
E       assert 1 == 75
E         +1
E         -75

test_statement.py:14: AssertionError
=========================== short test summary info ===========================
FAILED test_statement.py::test_right_statement - assert 1 == 75
============================== 1 failed in 0.03s ==============================
```
Is there some problems when calculate the statement lineno?

### pip list 
```
$ pip list
Package            Version
------------------ -------
atomicwrites       1.4.0
attrs              21.2.0
colorama           0.4.4
importlib-metadata 4.8.2
iniconfig          1.1.1
packaging          21.3
pip                21.3.1
pluggy             1.0.0
py                 1.11.0
pyparsing          3.0.6
pytest             6.2.5
setuptools         59.4.0
toml               0.10.2
typing_extensions  4.0.0
zipp               3.6.0

```
### pytest and operating system versions
pytest 6.2.5
Windows 10 
Seems to happen in python 3.9,not 3.7


</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
testing/python/fixtures.py
  L2208 TestFixtureMarker.test_multiple_parametrization_issue_736(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L2957 TestFixtureMarker.test_parametrize_separated_lifecycle(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L4422 test_fixture_arg_ordering(pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L209 TestFillFixtures.test_extend_fixture_plugin_plugin(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L2378 TestFixtureMarker.test_scope_module_and_finalizer(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L459 TestFillFixtures.test_override_parametrize_fixture_and_indirect(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L2760 TestFixtureMarker.test_parametrize_separated_order_higher_scope_first(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L3758 TestParameterizedSubRequest.test_call_from_fixture(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1284 TestFixtureUsages.test_parameters_without_eq_semantics(self, scope, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L3814 TestParameterizedSubRequest.test_external_fixture(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L495 TestFillFixtures.test_override_top_level_fixture_reusing_super_fixture_parametrization(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L429 TestFillFixtures.test_override_fixture_reusing_super_fixture_parametrization(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L3788 TestParameterizedSubRequest.test_call_from_test(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L178 TestFillFixtures.test_extend_fixture_conftest_plugin(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L2592 TestFixtureMarker.test_module_parametrized_ordering(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L3845 TestParameterizedSubRequest.test_non_relative_path(self, pytester: Pytester) -> None
    calls: Testdir.runpytest, Pytester.runpytest, LineMatcher.fnmatch_lines
  L2230 TestFixtureMarker.test_override_parametrized_fixture_issue_979(self, pytester: Pytester, param_args) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L3173 TestFixtureMarker.test_deterministic_fixture_collection(self, pytester: Pytester, monkeypatch) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile
  L3291 TestErrors.test_issue498_fixture_finalizer_failing(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1461 TestFixtureUsages.test_fixture_parametrized_with_iterator(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L3090 TestFixtureMarker.test_parametrize_setup_function(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L529 TestFillFixtures.test_override_parametrized_fixture_with_new_parametrized_fixture(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L3578 TestShowFixtures.test_show_fixtures_with_same_name(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1964 TestAutouseManagement.test_funcarg_and_setup(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
testing/python/approx.py
  L203 TestApprox.test_error_messages_invalid_args(self, assert_approx_raises_regex)
    calls: approx
  L586 TestApprox.test_dict(self)
    calls: approx
  L747 TestApprox.test_unicode_plus_minus(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L525 TestApprox.test_fraction(self)
    calls: approx
  L291 TestApprox.test_repr_complex_numbers(self)
    calls: approx
  L513 TestApprox.test_decimal(self)
    calls: approx
  L536 TestApprox.test_complex(self)
    calls: approx
  L505 TestApprox.test_int(self)
    calls: approx
  L417 TestApprox.test_default_tolerances(self)
    calls: approx
  L464 TestApprox.test_expecting_zero(self)
    calls: approx
  L458 TestApprox.test_absolute_tolerance(self)
    calls: approx
  L353 TestApprox.test_zero_tolerance(self)
    calls: approx
  L96 TestApprox.test_error_messages(self, assert_approx_raises_regex)
  L549 TestApprox.test_list(self)
    calls: approx
  L334 TestApprox.test_exactly_equal(self)
    calls: approx
  L618 TestApprox.test_numpy_array(self)
    calls: approx
  L569 TestApprox.test_tuple(self)
    calls: approx
  L452 TestApprox.test_relative_tolerance(self)
    calls: approx
  L436 TestApprox.test_custom_tolerances(self)
    calls: approx
  L328 TestApprox.test_operator_overloading(self)
    calls: approx
  L841 TestApprox.test_numpy_array_with_scalar(self)
    calls: approx
  L852 TestApprox.test_numpy_scalar_with_array(self)
    calls: approx
  L277 TestApprox.test_repr_string(self)
    calls: approx
  L598 TestApprox.test_dict_decimal(self)
    calls: approx
  L412 TestApprox.test_reasonable_defaults(self)
    calls: approx
  L380 TestApprox.test_negative_tolerance_message(self)
    calls: approx
testing/python/metafunc.py
  L395 TestMetafunc.test_idmaker_native_strings(self) -> None
  L229 TestMetafunc.test_parametrize_ids_iterator_without_mark(self) -> None
    calls: Metafunc.parametrize
  L430 TestMetafunc.test_idmaker_non_printable_characters(self) -> None
  L1412 TestMetafuncFunctional.test_parametrize_misspelling(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1626 TestMarkersWithParametrization.test_select_based_on_mark(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1727 TestMarkersWithParametrization.test_xfail_passing_is_xpass(self, pytester: Pytester, strict: bool) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L901 TestMetafunc.test_parametrize_multiple_times(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1605 TestMarkersWithParametrization.test_simple_mark(self, pytester: Pytester) -> None
  L1567 TestMetafuncFunctionalAuto.test_parametrize_issue634(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1792 TestMarkersWithParametrization.test_parametrize_marked_value(self, pytester: Pytester, strict: bool) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L376 TestMetafunc.test_idmaker_autoname(self) -> None
  L892 TestMetafunc.test_parametrize_twoargs(self) -> None
    calls: Metafunc.parametrize
  L930 TestMetafunc.test_parametrize_class_scenarios(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1025 TestMetafuncFunctional.test_two_functions(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1110 TestMetafuncFunctional.test_parametrize_functional2(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L479 TestMetafunc.test_idmaker_idfn_unique_names(self) -> None
  L1873 TestMarkersWithParametrization.test_parametrize_iterator(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L633 TestMetafunc.test_idmaker_with_ids_unique_names(self) -> None
  L460 TestMetafunc.test_idmaker_idfn(self) -> None
  L1269 TestMetafuncFunctional.test_parametrized_ids_invalid_type(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L86 TestMetafunc.test_parametrize_error_iterator(self) -> None
    calls: Metafunc.parametrize
  L293 TestMetafunc.test_unicode_idval(self) -> None
  L71 TestMetafunc.test_parametrize_error(self) -> None
    calls: Metafunc.parametrize
  L591 TestMetafunc.test_parametrize_ids_returns_non_string(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1662 TestMarkersWithParametrization.test_simple_xfail_single_argname(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L1505 TestMetafuncFunctionalAuto.test_parametrize_all_indirects(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L1465 TestMetafuncFunctionalAuto.test_parametrize_auto_scope_indirect(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
  L639 TestMetafunc.test_parametrize_indirect(self) -> None
    calls: Metafunc.parametrize
  L619 TestMetafunc.test_idmaker_with_ids(self) -> None
  L1125 TestMetafuncFunctional.test_parametrize_and_inner_getfixturevalue(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
src/_pytest/python_api.py
  L517 approx(expected, rel=None, abs=None, nan_ok: bool=False) -> ApproxBase
    called by: TestApprox.test_error_messages_invalid_args, TestApprox.test_dict, TestApprox.test_fraction
  L389 ApproxScalar.__repr__(self) -> str
src/_pytest/_code/source.py
  L146 get_statement_startend2(lineno: int, node: ast.AST) -> Tuple[int, Optional[int]]
testing/python/collect.py
  L559 TestFunction.test_multiple_parametrize(self, pytester: Pytester) -> None
  L496 TestFunction.test_parametrize_with_mark(self, pytester: Pytester) -> None
  L463 TestFunction.test_parametrize_overrides_indirect_dependency_fixture(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.inline_run
  L575 TestFunction.test_issue751_multiple_parametrize_with_ids(self, pytester: Pytester) -> None
  L724 TestSorting.test_check_equality(self, pytester: Pytester) -> None
doc/en/example/assertion/failure_demo.py
  L79 TestSpecialisedExplanations.test_in_list(self)
  L110 TestSpecialisedExplanations.test_eq_attrs(self)
  L65 TestSpecialisedExplanations.test_eq_list_long(self)
  L98 TestSpecialisedExplanations.test_eq_dataclass(self)
  L62 TestSpecialisedExplanations.test_eq_list(self)
src/_pytest/assertion/util.py
  L318 _compare_eq_sequence(left: Sequence[Any], right: Sequence[Any], verbose: int=0) -> List[str]
  L138 assertrepr_compare(config, op: str, left: Any, right: Any) -> Optional[List[str]]
  L215 _diff_text(left: str, right: str, verbose: int=0) -> List[str]
src/_pytest/_code/code.py
  L224 TracebackEntry.statement(self) -> 'Source'
  L154 Frame.statement(self) -> 'Source'
testing/python/raises.py
  L82 TestRaises.test_does_not_raise(self, pytester: Pytester) -> None
    calls: Testdir.makepyfile, Pytester.makepyfile, Testdir.runpytest
src/_pytest/hookspec.py
  L208 pytest_collection(session: 'Session') -> Optional[object]
src/_pytest/legacypath.py
  [bridge] L110 Testdir.makepyfile(self, *args, **kwargs) -> LEGACY_PATH
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestApprox.test_unicode_plus_minus, TestMetafuncFunctional.test_parametrize_misspelling
  [bridge] L172 Testdir.runpytest(self, *args, **kwargs) -> pytest.RunResult
    called by: TestApprox.test_unicode_plus_minus, TestMetafuncFunctional.test_parametrize_misspelling, TestMetafunc.test_parametrize_multiple_times
  [bridge] L162 Testdir.inline_run(self, *args, plugins=(), no_reraise_ctrlc: bool=False)
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestMarkersWithParametrization.test_select_based_on_mark, TestFixtureMarker.test_parametrize_separated_lifecycle
src/_pytest/pytester.py
  [bridge] L848 Pytester.makepyfile(self, *args, **kwargs) -> Path
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestApprox.test_unicode_plus_minus, TestMetafuncFunctional.test_parametrize_misspelling
  [bridge] L1165 Pytester.runpytest(self, *args: Union[str, 'os.PathLike[str]'], **kwargs: Any) -> RunResult
    called by: TestApprox.test_unicode_plus_minus, TestMetafuncFunctional.test_parametrize_misspelling, TestMetafunc.test_parametrize_multiple_times
  [bridge] L1592 LineMatcher.fnmatch_lines(self, lines2: Sequence[str], *, consecutive: bool=False) -> None
    called by: TestApprox.test_unicode_plus_minus, TestMetafuncFunctional.test_parametrize_misspelling, TestFillFixtures.test_override_parametrize_fixture_and_indirect
  [bridge] L1050 Pytester.inline_run(self, *args: Union[str, 'os.PathLike[str]'], plugins=(), no_reraise_ctrlc: bool=False) -> HookRecorder
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestMarkersWithParametrization.test_select_based_on_mark, TestFixtureMarker.test_parametrize_separated_lifecycle
  [bridge] L446 HookRecorder.assertoutcome(self, passed: int=0, skipped: int=0, failed: int=0) -> None
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
src/_pytest/pytester_assertions.py
  [bridge] L15 assertoutcome(outcomes: Tuple[Sequence[TestReport], Sequence[Union[CollectReport, TestReport]], Sequence[Union[CollectReport, TestReport]]], passed: int=0, skipped: int=0, failed: int=0) -> None
    called by: TestFixtureMarker.test_multiple_parametrization_issue_736, TestFixtureMarker.test_parametrize_separated_lifecycle, TestMarkersWithParametrization.test_xfail_passing_is_xpass
src/_pytest/python.py
  [bridge] L1023 Metafunc.parametrize(self, argnames: Union[str, List[str], Tuple[str, ...]], argvalues: Iterable[Union[ParameterSet, Sequence[object], object]], indirect: Union[bool, Sequence[str]]=False, ids: Optional[Union[Iterable[Union[None, str, float, int, bool]], Callable[[Any], Optional[object]]]]=None, scope: 'Optional[_ScopeName]'=None, *, _param_mark: Optional[Mark]=None) -> None
    called by: TestMetafunc.test_parametrize_ids_iterator_without_mark, TestMarkersWithParametrization.test_xfail_passing_is_xpass, TestMarkersWithParametrization.test_parametrize_marked_value
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
