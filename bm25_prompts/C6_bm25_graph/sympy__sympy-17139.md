# sympy__sympy-17139 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `sympy/simplify/fu.py` |
| Gold in BM25 view | ✅ #2 of 47 files |
| View tokens | 3412 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `sympy/core/expr.py`, `sympy/simplify/fu.py` |
| SWE-agent `none` | ❌ | submitted | 6 | `sympy/simplify/trigsimp.py` |
| SWE-agent `mask` | ❌ | submitted | 6 | `sympy/simplify/trigsimp.py` |
| SWE-agent `custom` | ❌ | submitted | 10 | `sympy/simplify/trigsimp.py` |

## Issue

````text
simplify(cos(x)**I): Invalid comparison of complex I (fu.py)
```
>>> from sympy import *
>>> x = Symbol('x')
>>> print(simplify(cos(x)**I))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/e/se/sympy/simplify/simplify.py", line 587, in simplify
    expr = trigsimp(expr, deep=True)
  File "/home/e/se/sympy/simplify/trigsimp.py", line 508, in trigsimp
    return trigsimpfunc(expr)
  File "/home/e/se/sympy/simplify/trigsimp.py", line 501, in <lambda>
    'matching': (lambda x: futrig(x)),
  File "/home/e/se/sympy/simplify/trigsimp.py", line 1101, in futrig
    e = bottom_up(e, lambda x: _futrig(x, **kwargs))
  File "/home/e/se/sympy/simplify/simplify.py", line 1081, in bottom_up
    rv = F(rv)
  File "/home/e/se/sympy/simplify/trigsimp.py", line 1101, in <lambda>
    e = bottom_up(e, lambda x: _futrig(x, **kwargs))
  File "/home/e/se/sympy/simplify/trigsimp.py", line 1169, in _futrig
    e = greedy(tree, objective=Lops)(e)
  File "/home/e/se/sympy/strategies/core.py", line 115, in minrule
    return min([rule(expr) for rule in rules], key=objective)
  File "/home/e/se/sympy/strategies/core.py", line 115, in <listcomp>
    return min([rule(expr) for rule in rules], key=objective)
  File "/home/e/se/sympy/strategies/core.py", line 44, in chain_rl
    expr = rule(expr)
  File "/home/e/se/sympy/simplify/fu.py", line 566, in TR6
    return _TR56(rv, cos, sin, lambda x: 1 - x, max=max, pow=pow)
  File "/home/e/se/sympy/simplify/fu.py", line 524, in _TR56
    return bottom_up(rv, _f)
  File "/home/e/se/sympy/simplify/simplify.py", line 1081, in bottom_up
    rv = F(rv)
  File "/home/e/se/sympy/simplify/fu.py", line 504, in _f
    if (rv.exp < 0) == True:
  File "/home/e/se/sympy/core/expr.py", line 406, in __lt__
    raise TypeError("Invalid comparison of complex %s" % me)
TypeError: Invalid comparison of complex I
```

````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] sympy/simplify/trigsimp.py
  L1069 futrig(e, **kwargs)
    calls: _futrig
    called by: trigsimp, trigsimp_old
  L424 trigsimp(expr, **opts)
    calls: futrig, trigsimp_old
    called by: trigsimp_old
  L607 trigsimp_old(expr, **opts)
    calls: futrig, trigsimp
    called by: trigsimp
  L511 exptrigsimp(expr)
    calls: bottom_up [sympy/simplify/simplify.py], TR2i, bottom_up [sympy/strategies/traverse.py]
  L1113 _futrig(e, **kwargs)
    calls: TR16, TR15
    called by: futrig
  L1173 _is_Expr(e)
    called by: _eapply
  L1184 _eapply(func, e, cond=None)
    calls: _is_Expr, AppliedPredicate.func
    called by: _futrig
  L939 __trigsimp(expr, deep=False)
    calls: TR10i, Plot.append, PygletPlot.append
  L838 _replace_mul_fpowxgpow(expr, f, g, rexp, h, rexph)
    calls: OrderedSet.pop, Plot.append, PygletPlot.append
[#2] sympy/simplify/fu.py  ◀ GOLD
  L470 _TR56(rv, f, g, h, max, pow)  ◀ GOLD
    called by: TR16, TR15, TR22  ◀ GOLD
  L1500 TR16(rv, max=4, pow=False)  ◀ GOLD
    calls: _TR56, bottom_up [sympy/simplify/simplify.py]  ◀ GOLD
    called by: _futrig  ◀ GOLD
  L1471 TR15(rv, max=4, pow=False)  ◀ GOLD
    calls: _TR56, bottom_up [sympy/simplify/simplify.py]  ◀ GOLD
    called by: _futrig  ◀ GOLD
  L1561 TR22(rv, max=4, pow=False)  ◀ GOLD
    calls: _TR56, bottom_up [sympy/simplify/simplify.py]  ◀ GOLD
    called by: _futrig  ◀ GOLD
  L569 TR7(rv)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], cos  ◀ GOLD
  L548 TR6(rv, max=4, pow=False)  ◀ GOLD
    calls: _TR56  ◀ GOLD
    called by: _futrig  ◀ GOLD
  L230 TR1(rv)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]  ◀ GOLD
    called by: fu  ◀ GOLD
  L254 TR2(rv)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py]  ◀ GOLD
    called by: _futrig, fu  ◀ GOLD
  L527 TR5(rv, max=4, pow=False)  ◀ GOLD
    calls: _TR56  ◀ GOLD
    called by: _futrig  ◀ GOLD
  L1529 TR111(rv)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]  ◀ GOLD
  L1022 TR12(rv, first=True)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]  ◀ GOLD
    called by: _futrig  ◀ GOLD
  L2114 _osbornei(e, d)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]  ◀ GOLD
    called by: hyper_as_trig  ◀ GOLD
  L400 TR3(rv)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], signsimp  ◀ GOLD
  L2074 _osborne(e, d)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]  ◀ GOLD
    called by: hyper_as_trig  ◀ GOLD
  L1350 TR14(rv, first=True)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], as_f_sign_1  ◀ GOLD
  L1688 fu(rv, measure=lambda x: (L(x), x.count_ops()))  ◀ GOLD
    calls: TR1, TR2  ◀ GOLD
    called by: trigsimp  ◀ GOLD
  L762 TR10(rv, first=True)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], OrderedSet.pop  ◀ GOLD
  L284 TR2i(rv, half=False)  ◀ GOLD
    called by: exptrigsimp, _futrig, fu  ◀ GOLD
  L221 TR0(rv)  ◀ GOLD
  L1230 TRmorrie(rv)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]  ◀ GOLD
    called by: fu  ◀ GOLD
  L1636 L(rv)  ◀ GOLD
    called by: _futrig, fu  ◀ GOLD
  L942 TR11(rv, base=None)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], cos  ◀ GOLD
  L2153 hyper_as_trig(rv)  ◀ GOLD
    calls: _osbornei  ◀ GOLD
    called by: futrig, exptrigsimp  ◀ GOLD
  L1590 TRpower(rv)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]  ◀ GOLD
    called by: sincos_to_sum  ◀ GOLD
  L810 TR10i(rv)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]  ◀ GOLD
    called by: __trigsimp  ◀ GOLD
  L1183 TR13(rv)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], OrderedSet.pop  ◀ GOLD
  L668 TR9(rv)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], cos  ◀ GOLD
  L593 TR8(rv, first=True)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]  ◀ GOLD
    called by: fu  ◀ GOLD
  L2196 sincos_to_sum(expr)  ◀ GOLD
    calls: TRpower, TR8  ◀ GOLD
  L1058 TR12i(rv)  ◀ GOLD
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], as_f_sign_1  ◀ GOLD
  L442 TR4(rv)  ◀ GOLD
  L2017 as_f_sign_1(e)  ◀ GOLD
    called by: TR14, TR12i  ◀ GOLD
[#3] sympy/core/mul.py
  L1805 expand_2arg(e)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
[#4] sympy/simplify/simplify.py
  L1042 walk(e, *target)
    called by: SymPyDocTests.get_test_files
  L1013 inversecombine(expr)
    calls: bottom_up [sympy/simplify/simplify.py]
    called by: simplify
  L1070 bottom_up(rv, F, atoms=False, nonbasic=False)
    called by: futrig, _TR56, TR16
  L380 simplify(expr, ratio=1.7, measure=count_ops, rational=False, inverse=False)
    calls: trigsimp, exptrigsimp, inversecombine
  L318 signsimp(expr, evaluate=None)
    called by: TR3, hyper_as_trig, simplify
[#5] release/fabfile.py
  L446 compare_tar_against_git()
  L1136 save_token_file(token)
  L200 get_sympy_version(version_cache=[])
    calls: Plot.append, PygletPlot.append
[#6] sympy/core/power.py
  L1324 Pow.matches(self, expr, repl_dict={}, old=False)
  L1677 Pow.is_constant(self, *wrt, **flags)
[#7] sympy/logic/boolalg.py
  L675 And._eval_simplify(self, ratio, measure, rational, inverse)
    calls: OrderedSet.pop, Plot.append, PygletPlot.append
[#8] sympy/strategies/core.py
  L98 minimize(*rules, **kwargs)
  L48 debug(rule, file=None)
    called by: build_parser
[#9] sympy/utilities/_compilation/util.py
  L200 pyx_is_cplus(path)
[#10] sympy/assumptions/ask.py
  L1369 compute_known_facts(known_facts, known_facts_keys)
[#11] sympy/simplify/epathtools.py
  L284 epath(path, expr=None, func=None, args=None, kwargs=None)
    calls: EPath.apply, EPath.select
  L157 EPath.apply(self, expr, func, args=None, kwargs=None)
    calls: AppliedPredicate.func, Basic.func
    called by: epath
  L227 EPath.select(self, expr)
    calls: Plot.append, PygletPlot.append
    called by: epath
[#12] sympy/strategies/traverse.py
  L13 bottom_up(rule, fns=basic_fns)
    called by: futrig, _TR56, TR16
  L23 bottom_up_once(rule, fns=basic_fns)
    calls: bottom_up [sympy/strategies/traverse.py]
[#13] sympy/core/expr.py
  L3424 Expr.trigsimp(self, **args)
    calls: trigsimp
[#14] sympy/utilities/runtests.py
  L1363 SymPyDocTests.test_file(self, filename)
    calls: Basic.replace
  L321 test(*paths, **kwargs)
    calls: OrderedSet.pop
  L1456 SymPyDocTests.get_test_files(self, dir, pat='*.py', init_only=True)
    calls: walk
[#15] sympy/strategies/branch/core.py
  L30 debug(brule, file=None)
    called by: build_parser
[#16] sympy/printing/pretty/pretty.py
  L2011 PrettyPrinter._print_SetExpr(self, se)
[#17] sympy/stats/drv_types.py
  L321 Poisson(name, lamda)
  L401 YuleSimon(name, rho)
[#18] sympy/stats/rv_interface.py
  L35 variance(X, condition=None, **kwargs)
    called by: standard_deviation
  L60 standard_deviation(X, condition=None, **kwargs)
    calls: variance
[#19] sympy/simplify/cse_main.py
  L66 cse_separate(r, e)
[#20] sympy/core/basic.py
  L1286 Basic.replace(self, query, value, map=False, simultaneous=True, exact=None)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
    called by: SymPyDocTests.test_file
  [bridge] L702 Basic.func(self)
    called by: trigsimp, trigsimp_old, TR3
[#21] sympy/integrals/integrals.py
  L1527 line_integrate(field, curve, vars)
[#22] sympy/stats/crv_types.py
  L3558 Weibull(name, alpha, beta)
  L954 Erlang(name, k, l)
  L114 ContinuousRV(symbol, density, set=Interval(-oo, oo))
  L1685 Gompertz(name, b, eta)
[#23] sympy/geometry/ellipse.py
  L1234 Ellipse.tangent_lines(self, p)
    calls: simplify
  L868 Ellipse.normal_lines(self, p, prec=None)
    calls: Plot.append, PygletPlot.append
  L613 Ellipse.intersection(self, o)
[#24] sympy/strategies/tree.py
  L41 greedy(tree, objective=identity, **kwargs)
    called by: _futrig, fu
[#25] sympy/matrices/common.py
  L2061 MatrixOperations._eval_trigsimp(self, **opts)
    calls: trigsimp
[#26] sympy/parsing/latex/_build_latex_antlr.py
  L40 build_parser(output_dir=dir_latex_antlr)
    calls: debug [sympy/strategies/core.py], debug [sympy/strategies/branch/core.py]
[#27] sympy/physics/hep/gamma_matrices.py
  L197 _simplify_single_line(expression)
    called by: simplify_gamma_expression
  L72 simplify_gamma_expression(expression)
    calls: _simplify_single_line
[#28] sympy/core/relational.py
  L528 Equality._eval_simplify(self, ratio, measure, rational, inverse)
    calls: OrderedSet.pop, AppliedPredicate.func, Basic.func
[#29] bin/coverage_doctest.py
  L554 go(sympy_top, file, verbose=False, no_color=False, exact=True, sphinx=True)
[#30] sympy/functions/special/spherical_harmonics.py
  L185 Ynm._eval_rewrite_as_cos(self, n, m, theta, phi, **kwargs)
    calls: trigsimp, simplify, sin
[#31] sympy/integrals/manualintegrate.py
  L377 special_function_rule(integral)
    calls: cos, sin
[#32] sympy/printing/rcode.py
  L217 RCodePrinter._print_Piecewise(self, expr)
[#33] sympy/utilities/iterables.py
  L594 capture(func)
[#34] sympy/simplify/combsimp.py
  L59 _gamma_as_comb(expr)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
[#35] sympy/series/gruntz.py
  L457 calculate_series(e, x, logx=None)
[#36] sympy/matrices/expressions/hadamard.py
  L314 HadamardPower._eval_derivative_matrix_lines(self, x)
[#37] sympy/integrals/rubi/rubi.py
  L183 get_matching_rule_definition(expr, var)
[#38] sympy/printing/pretty/stringpict.py
  L251 stringPict.render(self, *args, **kwargs)
    calls: Plot.append, PygletPlot.append
[#39] sympy/integrals/rubi/utility_function.py
  L5681 RectifyCotangent(*args)
    calls: cos, sin
[#40] sympy/core/containers.py
  L123 Tuple.index(self, value, start=None, stop=None)
  [bridge] L294 OrderedSet.pop(self, last=True)
    called by: futrig, trigsimp, trigsimp_old
[#41] sympy/plotting/plot.py
  [bridge] L210 Plot.append(self, arg)
    called by: exptrigsimp, TR14, And._eval_simplify
[#42] sympy/plotting/pygletplot/plot.py
  [bridge] L351 PygletPlot.append(self, *args)
    called by: exptrigsimp, TR14, And._eval_simplify
[#43] sympy/plotting/intervalmath/lib_interval.py
  [bridge] L122 cos(x)
    called by: TR7, TR1, TR2
  [bridge] L93 sin(x)
    called by: TR1, TR2, _osborne
[#44] sympy/assumptions/assume.py
  [bridge] L93 AppliedPredicate.func(self)
    called by: trigsimp, trigsimp_old, TR3
[#45] sympy/core/function.py
  [bridge] L338 Application.func(self)
    called by: trigsimp, trigsimp_old, TR3
[#46] sympy/matrices/expressions/applyfunc.py
  [bridge] L71 ElementwiseApplyFunction.func(self)
    called by: trigsimp, trigsimp_old, TR3
[#47] sympy/parsing/latex/_antlr/latexparser.py
  [bridge] L1533 LaTeXParser.CompContext.func(self)
    called by: trigsimp, trigsimp_old, TR3
```

## Pure 10k model response

```text
REASONING: The error occurs because the `__lt__` method of the `Expr` class is being called with a complex number, which is not supported. This is happening in the `_futrig` function within the `fu.py` file, specifically when comparing the exponent of an expression.

FILES:
sympy/core/expr.py
sympy/simplify/fu.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
simplify(cos(x)**I): Invalid comparison of complex I (fu.py)
```
>>> from sympy import *
>>> x = Symbol('x')
>>> print(simplify(cos(x)**I))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/e/se/sympy/simplify/simplify.py", line 587, in simplify
    expr = trigsimp(expr, deep=True)
  File "/home/e/se/sympy/simplify/trigsimp.py", line 508, in trigsimp
    return trigsimpfunc(expr)
  File "/home/e/se/sympy/simplify/trigsimp.py", line 501, in <lambda>
    'matching': (lambda x: futrig(x)),
  File "/home/e/se/sympy/simplify/trigsimp.py", line 1101, in futrig
    e = bottom_up(e, lambda x: _futrig(x, **kwargs))
  File "/home/e/se/sympy/simplify/simplify.py", line 1081, in bottom_up
    rv = F(rv)
  File "/home/e/se/sympy/simplify/trigsimp.py", line 1101, in <lambda>
    e = bottom_up(e, lambda x: _futrig(x, **kwargs))
  File "/home/e/se/sympy/simplify/trigsimp.py", line 1169, in _futrig
    e = greedy(tree, objective=Lops)(e)
  File "/home/e/se/sympy/strategies/core.py", line 115, in minrule
    return min([rule(expr) for rule in rules], key=objective)
  File "/home/e/se/sympy/strategies/core.py", line 115, in <listcomp>
    return min([rule(expr) for rule in rules], key=objective)
  File "/home/e/se/sympy/strategies/core.py", line 44, in chain_rl
    expr = rule(expr)
  File "/home/e/se/sympy/simplify/fu.py", line 566, in TR6
    return _TR56(rv, cos, sin, lambda x: 1 - x, max=max, pow=pow)
  File "/home/e/se/sympy/simplify/fu.py", line 524, in _TR56
    return bottom_up(rv, _f)
  File "/home/e/se/sympy/simplify/simplify.py", line 1081, in bottom_up
    rv = F(rv)
  File "/home/e/se/sympy/simplify/fu.py", line 504, in _f
    if (rv.exp < 0) == True:
  File "/home/e/se/sympy/core/expr.py", line 406, in __lt__
    raise TypeError("Invalid comparison of complex %s" % me)
TypeError: Invalid comparison of complex I
```

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
sympy/simplify/trigsimp.py
  L1069 futrig(e, **kwargs)
    calls: _futrig
    called by: trigsimp, trigsimp_old
  L424 trigsimp(expr, **opts)
    calls: futrig, trigsimp_old
    called by: trigsimp_old
  L607 trigsimp_old(expr, **opts)
    calls: futrig, trigsimp
    called by: trigsimp
  L511 exptrigsimp(expr)
    calls: bottom_up [sympy/simplify/simplify.py], TR2i, bottom_up [sympy/strategies/traverse.py]
  L1113 _futrig(e, **kwargs)
    calls: TR16, TR15
    called by: futrig
  L1173 _is_Expr(e)
    called by: _eapply
  L1184 _eapply(func, e, cond=None)
    calls: _is_Expr, AppliedPredicate.func
    called by: _futrig
  L939 __trigsimp(expr, deep=False)
    calls: TR10i, Plot.append, PygletPlot.append
  L838 _replace_mul_fpowxgpow(expr, f, g, rexp, h, rexph)
    calls: OrderedSet.pop, Plot.append, PygletPlot.append
sympy/simplify/fu.py
  L470 _TR56(rv, f, g, h, max, pow)
    called by: TR16, TR15, TR22
  L1500 TR16(rv, max=4, pow=False)
    calls: _TR56, bottom_up [sympy/simplify/simplify.py]
    called by: _futrig
  L1471 TR15(rv, max=4, pow=False)
    calls: _TR56, bottom_up [sympy/simplify/simplify.py]
    called by: _futrig
  L1561 TR22(rv, max=4, pow=False)
    calls: _TR56, bottom_up [sympy/simplify/simplify.py]
    called by: _futrig
  L569 TR7(rv)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], cos
  L548 TR6(rv, max=4, pow=False)
    calls: _TR56
    called by: _futrig
  L230 TR1(rv)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
    called by: fu
  L254 TR2(rv)
    calls: bottom_up [sympy/simplify/simplify.py]
    called by: _futrig, fu
  L527 TR5(rv, max=4, pow=False)
    calls: _TR56
    called by: _futrig
  L1529 TR111(rv)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
  L1022 TR12(rv, first=True)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
    called by: _futrig
  L2114 _osbornei(e, d)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
    called by: hyper_as_trig
  L400 TR3(rv)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], signsimp
  L2074 _osborne(e, d)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
    called by: hyper_as_trig
  L1350 TR14(rv, first=True)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], as_f_sign_1
  L1688 fu(rv, measure=lambda x: (L(x), x.count_ops()))
    calls: TR1, TR2
    called by: trigsimp
  L762 TR10(rv, first=True)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], OrderedSet.pop
  L284 TR2i(rv, half=False)
    called by: exptrigsimp, _futrig, fu
  L221 TR0(rv)
  L1230 TRmorrie(rv)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
    called by: fu
  L1636 L(rv)
    called by: _futrig, fu
  L942 TR11(rv, base=None)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], cos
  L2153 hyper_as_trig(rv)
    calls: _osbornei
    called by: futrig, exptrigsimp
  L1590 TRpower(rv)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
    called by: sincos_to_sum
  L810 TR10i(rv)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
    called by: __trigsimp
  L1183 TR13(rv)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], OrderedSet.pop
  L668 TR9(rv)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], cos
  L593 TR8(rv, first=True)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
    called by: fu
  L2196 sincos_to_sum(expr)
    calls: TRpower, TR8
  L1058 TR12i(rv)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py], as_f_sign_1
  L442 TR4(rv)
  L2017 as_f_sign_1(e)
    called by: TR14, TR12i
sympy/core/mul.py
  L1805 expand_2arg(e)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
sympy/simplify/simplify.py
  L1042 walk(e, *target)
    called by: SymPyDocTests.get_test_files
  L1013 inversecombine(expr)
    calls: bottom_up [sympy/simplify/simplify.py]
    called by: simplify
  L1070 bottom_up(rv, F, atoms=False, nonbasic=False)
    called by: futrig, _TR56, TR16
  L380 simplify(expr, ratio=1.7, measure=count_ops, rational=False, inverse=False)
    calls: trigsimp, exptrigsimp, inversecombine
  L318 signsimp(expr, evaluate=None)
    called by: TR3, hyper_as_trig, simplify
release/fabfile.py
  L446 compare_tar_against_git()
  L1136 save_token_file(token)
  L200 get_sympy_version(version_cache=[])
    calls: Plot.append, PygletPlot.append
sympy/core/power.py
  L1324 Pow.matches(self, expr, repl_dict={}, old=False)
  L1677 Pow.is_constant(self, *wrt, **flags)
sympy/logic/boolalg.py
  L675 And._eval_simplify(self, ratio, measure, rational, inverse)
    calls: OrderedSet.pop, Plot.append, PygletPlot.append
sympy/strategies/core.py
  L98 minimize(*rules, **kwargs)
  L48 debug(rule, file=None)
    called by: build_parser
sympy/utilities/_compilation/util.py
  L200 pyx_is_cplus(path)
sympy/assumptions/ask.py
  L1369 compute_known_facts(known_facts, known_facts_keys)
sympy/simplify/epathtools.py
  L284 epath(path, expr=None, func=None, args=None, kwargs=None)
    calls: EPath.apply, EPath.select
  L157 EPath.apply(self, expr, func, args=None, kwargs=None)
    calls: AppliedPredicate.func, Basic.func
    called by: epath
  L227 EPath.select(self, expr)
    calls: Plot.append, PygletPlot.append
    called by: epath
sympy/strategies/traverse.py
  L13 bottom_up(rule, fns=basic_fns)
    called by: futrig, _TR56, TR16
  L23 bottom_up_once(rule, fns=basic_fns)
    calls: bottom_up [sympy/strategies/traverse.py]
sympy/core/expr.py
  L3424 Expr.trigsimp(self, **args)
    calls: trigsimp
sympy/utilities/runtests.py
  L1363 SymPyDocTests.test_file(self, filename)
    calls: Basic.replace
  L321 test(*paths, **kwargs)
    calls: OrderedSet.pop
  L1456 SymPyDocTests.get_test_files(self, dir, pat='*.py', init_only=True)
    calls: walk
sympy/strategies/branch/core.py
  L30 debug(brule, file=None)
    called by: build_parser
sympy/printing/pretty/pretty.py
  L2011 PrettyPrinter._print_SetExpr(self, se)
sympy/stats/drv_types.py
  L321 Poisson(name, lamda)
  L401 YuleSimon(name, rho)
sympy/stats/rv_interface.py
  L35 variance(X, condition=None, **kwargs)
    called by: standard_deviation
  L60 standard_deviation(X, condition=None, **kwargs)
    calls: variance
sympy/simplify/cse_main.py
  L66 cse_separate(r, e)
sympy/core/basic.py
  L1286 Basic.replace(self, query, value, map=False, simultaneous=True, exact=None)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
    called by: SymPyDocTests.test_file
  [bridge] L702 Basic.func(self)
    called by: trigsimp, trigsimp_old, TR3
sympy/integrals/integrals.py
  L1527 line_integrate(field, curve, vars)
sympy/stats/crv_types.py
  L3558 Weibull(name, alpha, beta)
  L954 Erlang(name, k, l)
  L114 ContinuousRV(symbol, density, set=Interval(-oo, oo))
  L1685 Gompertz(name, b, eta)
sympy/geometry/ellipse.py
  L1234 Ellipse.tangent_lines(self, p)
    calls: simplify
  L868 Ellipse.normal_lines(self, p, prec=None)
    calls: Plot.append, PygletPlot.append
  L613 Ellipse.intersection(self, o)
sympy/strategies/tree.py
  L41 greedy(tree, objective=identity, **kwargs)
    called by: _futrig, fu
sympy/matrices/common.py
  L2061 MatrixOperations._eval_trigsimp(self, **opts)
    calls: trigsimp
sympy/parsing/latex/_build_latex_antlr.py
  L40 build_parser(output_dir=dir_latex_antlr)
    calls: debug [sympy/strategies/core.py], debug [sympy/strategies/branch/core.py]
sympy/physics/hep/gamma_matrices.py
  L197 _simplify_single_line(expression)
    called by: simplify_gamma_expression
  L72 simplify_gamma_expression(expression)
    calls: _simplify_single_line
sympy/core/relational.py
  L528 Equality._eval_simplify(self, ratio, measure, rational, inverse)
    calls: OrderedSet.pop, AppliedPredicate.func, Basic.func
bin/coverage_doctest.py
  L554 go(sympy_top, file, verbose=False, no_color=False, exact=True, sphinx=True)
sympy/functions/special/spherical_harmonics.py
  L185 Ynm._eval_rewrite_as_cos(self, n, m, theta, phi, **kwargs)
    calls: trigsimp, simplify, sin
sympy/integrals/manualintegrate.py
  L377 special_function_rule(integral)
    calls: cos, sin
sympy/printing/rcode.py
  L217 RCodePrinter._print_Piecewise(self, expr)
sympy/utilities/iterables.py
  L594 capture(func)
sympy/simplify/combsimp.py
  L59 _gamma_as_comb(expr)
    calls: bottom_up [sympy/simplify/simplify.py], bottom_up [sympy/strategies/traverse.py]
sympy/series/gruntz.py
  L457 calculate_series(e, x, logx=None)
sympy/matrices/expressions/hadamard.py
  L314 HadamardPower._eval_derivative_matrix_lines(self, x)
sympy/integrals/rubi/rubi.py
  L183 get_matching_rule_definition(expr, var)
sympy/printing/pretty/stringpict.py
  L251 stringPict.render(self, *args, **kwargs)
    calls: Plot.append, PygletPlot.append
sympy/integrals/rubi/utility_function.py
  L5681 RectifyCotangent(*args)
    calls: cos, sin
sympy/core/containers.py
  L123 Tuple.index(self, value, start=None, stop=None)
  [bridge] L294 OrderedSet.pop(self, last=True)
    called by: futrig, trigsimp, trigsimp_old
sympy/plotting/plot.py
  [bridge] L210 Plot.append(self, arg)
    called by: exptrigsimp, TR14, And._eval_simplify
sympy/plotting/pygletplot/plot.py
  [bridge] L351 PygletPlot.append(self, *args)
    called by: exptrigsimp, TR14, And._eval_simplify
sympy/plotting/intervalmath/lib_interval.py
  [bridge] L122 cos(x)
    called by: TR7, TR1, TR2
  [bridge] L93 sin(x)
    called by: TR1, TR2, _osborne
sympy/assumptions/assume.py
  [bridge] L93 AppliedPredicate.func(self)
    called by: trigsimp, trigsimp_old, TR3
sympy/core/function.py
  [bridge] L338 Application.func(self)
    called by: trigsimp, trigsimp_old, TR3
sympy/matrices/expressions/applyfunc.py
  [bridge] L71 ElementwiseApplyFunction.func(self)
    called by: trigsimp, trigsimp_old, TR3
sympy/parsing/latex/_antlr/latexparser.py
  [bridge] L1533 LaTeXParser.CompContext.func(self)
    called by: trigsimp, trigsimp_old, TR3
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
