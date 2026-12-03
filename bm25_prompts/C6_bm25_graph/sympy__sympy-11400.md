# sympy__sympy-11400 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `sympy/printing/ccode.py` |
| Gold in BM25 view | ✅ #20 of 57 files |
| View tokens | 3109 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `sympy/functions/elementary/trigonometric.py`, `sympy/printing/ccode.py` |
| SWE-agent `none` | ❌ | context_overflow | 23 | — |
| SWE-agent `mask` | ❌ | step_limit | 30 | — |
| SWE-agent `custom` | ❌ | step_limit | 30 | — |

## Issue

````text
ccode(sinc(x)) doesn't work
```
In [30]: ccode(sinc(x))
Out[30]: '// Not supported in C:\n// sinc\nsinc(x)'
```

I don't think `math.h` has `sinc`, but it could print

```
In [38]: ccode(Piecewise((sin(theta)/theta, Ne(theta, 0)), (1, True)))
Out[38]: '((Ne(theta, 0)) ? (\n   sin(theta)/theta\n)\n: (\n   1\n))'
```


````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] sympy/functions/special/spherical_harmonics.py
  L145 Ynm.eval(cls, n, m, theta, phi)
  L195 Ynm._eval_rewrite_as_cos(self, n, m, theta, phi)
    calls: sin
  L161 Ynm._eval_expand_func(self, **hints)
    calls: sin, cos, Basic.subs
  L241 Ynm_c(n, m, theta, phi)
    called by: Znm.eval
  L192 Ynm._eval_rewrite_as_sin(self, n, m, theta, phi)
  L168 Ynm.fdiff(self, argindex=4)
  L210 Ynm.as_real_imag(self, deep=True, **hints)
    calls: sin, cos
  L301 Znm.eval(cls, n, m, theta, phi)
    calls: Ynm_c
  L205 Ynm._eval_conjugate(self)
  L187 Ynm._eval_rewrite_as_polynomial(self, n, m, theta, phi)
  L219 Ynm._eval_evalf(self, prec)
[#2] examples/intermediate/partial_differential_eqs.py
  L12 main()
    calls: sin, cos
[#3] examples/advanced/curvilinear_coordinates.py
  L77 main()
    calls: sin, cos
[#4] sympy/polys/polyquinticconst.py
  L180 PolyQuintic.uv(self, theta, d)
    called by: roots_quintic
  L163 PolyQuintic.T(self, theta, d)
    called by: roots_quintic
  L174 PolyQuintic.order(self, theta, d)
    called by: roots_quintic
  L157 PolyQuintic.l0(self, theta)
    called by: roots_quintic
[#5] sympy/integrals/manualintegrate.py
  L731 trig_substitution_rule(integral)
    calls: sin, cos, Basic.subs
  L1111 eval_trigsubstitution(theta, func, rewritten, substep, restriction, integrand, symbol)
    calls: sin, cos, Basic.subs
[#6] sympy/stats/crv_types.py
  L1093 Gamma(name, k, theta)
  L1085 GammaDistribution.pdf(self, x)
  L1081 GammaDistribution.check(k, theta)
  L1089 GammaDistribution.sample(self)
[#7] sympy/sets/fancysets.py
  L1120 ComplexRegion.__new__(cls, sets, polar=False)
    calls: normalize_theta_set, sin, cos
  L955 normalize_theta_set(theta)
    calls: Plot.append, PygletPlot.append
    called by: ComplexRegion.__new__
  L1364 ComplexRegion._intersect(self, other)
    calls: Plot.append, PygletPlot.append
  L1293 ComplexRegion.polar(self)
  L1334 ComplexRegion._contains(self, other)
[#8] sympy/vector/orienters.py
  L330 QuaternionOrienter.__init__(self, angle1, angle2, angle3, rot_order)
  L69 AxisOrienter.rotation_matrix(self, system)
    calls: sin, cos
[#9] sympy/functions/elementary/trigonometric.py
  L1691 sinc._eval_nseries(self, x, n, logx)
    calls: sin
  L1660 sinc.fdiff(self, argindex=1)
    calls: sin, cos
  L1699 sinc._eval_rewrite_as_sin(self, arg)
    calls: sin
  L1668 sinc.eval(cls, arg)
[#10] sympy/matrices/dense.py
  L1157 rot_axis1(theta)
    calls: sin, cos
  L1071 rot_axis3(theta)
    calls: sin, cos
  L1114 rot_axis2(theta)
    calls: sin, cos
  L1403 jordan_cell(eigenval, n)
  L1428 hessian(f, varlist, constraints=[])
[#11] sympy/polys/numberfields.py
  L1033 to_number_field(extension, theta=None, **args)
  L394 _minpoly_sin(ex, x)
    calls: cos
    called by: _minpoly_cos
  L432 _minpoly_cos(ex, x)
    calls: _minpoly_sin, Basic.subs, MatrixBase.subs
[#12] sympy/printing/latex.py
  L1202 LatexPrinter._print_Ynm(self, expr, exp=None)
  L1209 LatexPrinter._print_Znm(self, expr, exp=None)
  L1446 LatexPrinter._print_Heaviside(self, expr, exp=None)
[#13] sympy/integrals/meijerint.py
  L1270 _check_antecedents_inversion(g, x)
  L930 _check_antecedents(g1, g2, x)
    calls: sin, cos
  L63 _create_lookup_table(table)
    calls: sin, cos, Plot.append
[#14] sympy/physics/vector/frame.py
  L608 ReferenceFrame.orientnew(self, newname, rot_type, amounts, rot_order='', variables=None, indices=None, latexs=None)
    calls: ReferenceFrame.orient
  L417 ReferenceFrame.orient(self, parent, rot_type, amounts, rot_order='')
    calls: sin, cos
    called by: ReferenceFrame.orientnew
[#15] sympy/vector/coordsysrect.py
  L643 CoordSysCartesian.orient_new_quaternion(self, name, q0, q1, q2, q3, location=None, vector_names=None, variable_names=None)
[#16] sympy/functions/special/error_functions.py
  L1700 Si._eval_rewrite_as_sinc(self, z)
[#17] sympy/physics/wigner.py
  L712 dot_rot_grad_Ynm(j, p, l, m, theta, phi)
[#18] sympy/integrals/prde.py
  L476 parametric_log_deriv_heu(fa, fd, wa, wd, DE, c1=None)
[#19] sympy/printing/octave.py
  L395 OctaveCodePrinter._print_sinc(self, expr)
[#20] sympy/printing/ccode.py  ◀ GOLD
  L283 ccode(expr, assign_to=None, **settings)  ◀ GOLD
    called by: CCodeGen._call_printer  ◀ GOLD
  L184 CCodePrinter._print_Piecewise(self, expr)  ◀ GOLD
    calls: Plot.append, PygletPlot.append  ◀ GOLD
  L240 CCodePrinter._print_For(self, expr)  ◀ GOLD
  L254 CCodePrinter.indent_code(self, code)  ◀ GOLD
    calls: Plot.append, PygletPlot.append  ◀ GOLD
[#21] sympy/diffgeom/diffgeom.py
  L1397 vectors_in_basis(expr, to_sys)
    calls: MatrixBase.jacobian, Plot.append, PygletPlot.append
[#22] sympy/polys/polyroots.py
  L502 roots_quintic(f)
    calls: PolyQuintic.uv, PolyQuintic.T, PolyQuintic.order
[#23] sympy/parsing/sympy_parser.py
  L480 implicit_multiplication_application(result, local_dict, global_dict)
[#24] sympy/functions/elementary/piecewise.py
  L525 piecewise_fold(expr)
    calls: Plot.append, PygletPlot.append
[#25] sympy/plotting/plot.py
  L1097 flat(x, y, z, eps=0.001)
  [bridge] L220 Plot.append(self, arg)
    called by: ComplexRegion.__new__, normalize_theta_set, ComplexRegion._intersect
[#26] sympy/integrals/trigonometry.py
  L33 trigintegrate(f, x, conds='piecewise')
    calls: _sin_pow_integrate, _cos_pow_integrate
    called by: _sin_pow_integrate
  L232 _sin_pow_integrate(n, x)
    calls: trigintegrate, sin
    called by: trigintegrate
  L277 _cos_pow_integrate(n, x)
    calls: trigintegrate, sin
    called by: trigintegrate
[#27] release/fabfile.py
  L515 size(file='*', print_=True)
  L493 md5(file='*', print_=True)
[#28] sympy/plotting/pygletplot/plot_rotation.py
  L51 get_spherical_rotatation(p1, p2, width, height, theta_multiplier)
[#29] sympy/physics/quantum/shor.py
  L129 period_find(a, N)
  L63 CMod._apply_operator_Qubit(self, qubits, **options)
    calls: Plot.append, PygletPlot.append
[#30] sympy/interactive/session.py
  L312 init_session(ipython=None, pretty_print=True, order=None, use_unicode=None, use_latex=None, quiet=False, auto_symbols=False, auto_int_to_Integer=False, str_printer=None, pretty_printer=None, latex_printer=None, argv=[])
[#31] sympy/core/expr.py
  L1462 Expr.as_independent(self, *deps, **hint)
    calls: Plot.append, PygletPlot.append
    called by: rational_independent
  L2607 Expr.lseries(self, x=None, x0=0, dir='+', logx=None)
  L2656 Expr.nseries(self, x=None, x0=0, n=6, dir='+', logx=None)
    called by: Function._eval_nseries
[#32] sympy/simplify/fu.py
  L665 TR9(rv)
    calls: trig_split, sin, cos
  L283 TR2i(rv, half=False)
    calls: sin, cos, Plot.append
  L1783 trig_split(a, b, two=False)
    called by: TR9
[#33] sympy/simplify/trigsimp.py
  L28 trigsimp_groebner(expr, hints=[], quick=False, order='grlex', polynomial=False)
    calls: sin, cos, Plot.append
[#34] sympy/core/function.py
  L589 Function._eval_nseries(self, x, n, logx)
    calls: Expr.nseries, Plot.append, PygletPlot.append
[#35] sympy/solvers/ode.py
  L7638 _linear_neq_order1_type1(match_)
    calls: sin, cos, Plot.append
  L7779 _nonlinear_2eq_order1_type1(x, y, t, eq)
    calls: Plot.append, PygletPlot.append, Basic.subs
  L7824 _nonlinear_2eq_order1_type2(x, y, t, eq)
    calls: Plot.append, PygletPlot.append, Basic.subs
[#36] sympy/integrals/risch.py
  L425 DifferentialExtension._exp_part(self, exps, dummy=True)
    calls: Plot.append, PygletPlot.append, Basic.subs
[#37] sympy/integrals/transforms.py
  L354 _rewrite_sin(m_n, s, a, b)
[#38] examples/advanced/pidigits.py
  L39 calculateit(func, base, n, tofile)
[#39] sympy/physics/vector/vector.py
  L68 Vector.__and__(self, other)
  [bridge] L656 Vector.subs(self, *args, **kwargs)
    called by: Ynm._eval_expand_func, trig_substitution_rule, eval_trigsubstitution
[#40] sympy/series/formal.py
  L153 rational_independent(terms, x)
    calls: Expr.as_independent, Plot.append, PygletPlot.append
[#41] examples/beginner/print_pretty.py
  L11 main()
    calls: sin, cos
[#42] sympy/matrices/matrices.py
  L1540 MatrixBase.jacobian(self, X)
    called by: vectors_in_basis
  [bridge] L1181 MatrixBase.subs(self, *args, **kwargs)
    called by: Ynm._eval_expand_func, trig_substitution_rule, eval_trigsubstitution
[#43] sympy/utilities/codegen.py
  L823 CCodeGen._call_printer(self, routine)
    calls: ccode, Plot.append, PygletPlot.append
[#44] sympy/printing/jscode.py
  L130 JavascriptCodePrinter._print_Piecewise(self, expr)
    calls: Plot.append, PygletPlot.append
[#45] sympy/polys/polytools.py
  L6208 nroots(f, n=15, maxsteps=50, cleanup=True)
[#46] sympy/combinatorics/generators.py
  L107 rubik_cube_generators()
[#47] sympy/tensor/array/arrayop.py
  L168 derive_by_array(expr, dx)
[#48] sympy/ntheory/factor_.py
  L155 trailing(n)
[#49] sympy/concrete/gosper.py
  L83 gosper_term(f, n)
    calls: Basic.subs, MatrixBase.subs, Dyadic.subs
[#50] sympy/polys/ring_series.py
  L1381 rs_sin(p, x, prec)
    calls: sin, cos, Plot.append
[#51] sympy/solvers/solveset.py
  L33 _invert(f_x, y, x, domain=S.Complexes)
[#52] sympy/plotting/intervalmath/lib_interval.py
  [bridge] L93 sin(x)
    called by: main [examples/intermediate/partial_differential_eqs.py], Ynm._eval_rewrite_as_cos, Ynm._eval_expand_func
  [bridge] L122 cos(x)
    called by: main [examples/intermediate/partial_differential_eqs.py], Ynm._eval_expand_func, main [examples/advanced/curvilinear_coordinates.py]
[#53] sympy/plotting/pygletplot/plot.py
  [bridge] L350 PygletPlot.append(self, *args)
    called by: ComplexRegion.__new__, normalize_theta_set, ComplexRegion._intersect
[#54] sympy/core/basic.py
  [bridge] L716 Basic.subs(self, *args, **kwargs)
    called by: Ynm._eval_expand_func, trig_substitution_rule, eval_trigsubstitution
[#55] sympy/physics/vector/dyadic.py
  [bridge] L503 Dyadic.subs(self, *args, **kwargs)
    called by: Ynm._eval_expand_func, trig_substitution_rule, eval_trigsubstitution
[#56] sympy/polys/fields.py
  [bridge] L584 FracElement.subs(f, x, a=None)
    called by: Ynm._eval_expand_func, trig_substitution_rule, eval_trigsubstitution
[#57] sympy/polys/rings.py
  [bridge] L2296 PolyElement.subs(self, x, a=None)
    called by: Ynm._eval_expand_func, trig_substitution_rule, eval_trigsubstitution
```

## Pure 10k model response

```text
REASONING: The issue reports that `ccode(sinc(x))` does not work as expected, returning a string instead of a valid C code snippet. This suggests that the `ccode` function in SymPy's `printing.ccode` module is not correctly handling the `sinc` function. The `sinc` function is defined in `sympy/functions/elementary/trigonometric.py`, so we need to check if there is a problem with how `sinc` is being handled in the `ccode` function.

FILES:
sympy/functions/elementary/trigonometric.py
sympy/printing/ccode.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
ccode(sinc(x)) doesn't work
```
In [30]: ccode(sinc(x))
Out[30]: '// Not supported in C:\n// sinc\nsinc(x)'
```

I don't think `math.h` has `sinc`, but it could print

```
In [38]: ccode(Piecewise((sin(theta)/theta, Ne(theta, 0)), (1, True)))
Out[38]: '((Ne(theta, 0)) ? (\n   sin(theta)/theta\n)\n: (\n   1\n))'
```


</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
sympy/functions/special/spherical_harmonics.py
  L145 Ynm.eval(cls, n, m, theta, phi)
  L195 Ynm._eval_rewrite_as_cos(self, n, m, theta, phi)
    calls: sin
  L161 Ynm._eval_expand_func(self, **hints)
    calls: sin, cos, Basic.subs
  L241 Ynm_c(n, m, theta, phi)
    called by: Znm.eval
  L192 Ynm._eval_rewrite_as_sin(self, n, m, theta, phi)
  L168 Ynm.fdiff(self, argindex=4)
  L210 Ynm.as_real_imag(self, deep=True, **hints)
    calls: sin, cos
  L301 Znm.eval(cls, n, m, theta, phi)
    calls: Ynm_c
  L205 Ynm._eval_conjugate(self)
  L187 Ynm._eval_rewrite_as_polynomial(self, n, m, theta, phi)
  L219 Ynm._eval_evalf(self, prec)
examples/intermediate/partial_differential_eqs.py
  L12 main()
    calls: sin, cos
examples/advanced/curvilinear_coordinates.py
  L77 main()
    calls: sin, cos
sympy/polys/polyquinticconst.py
  L180 PolyQuintic.uv(self, theta, d)
    called by: roots_quintic
  L163 PolyQuintic.T(self, theta, d)
    called by: roots_quintic
  L174 PolyQuintic.order(self, theta, d)
    called by: roots_quintic
  L157 PolyQuintic.l0(self, theta)
    called by: roots_quintic
sympy/integrals/manualintegrate.py
  L731 trig_substitution_rule(integral)
    calls: sin, cos, Basic.subs
  L1111 eval_trigsubstitution(theta, func, rewritten, substep, restriction, integrand, symbol)
    calls: sin, cos, Basic.subs
sympy/stats/crv_types.py
  L1093 Gamma(name, k, theta)
  L1085 GammaDistribution.pdf(self, x)
  L1081 GammaDistribution.check(k, theta)
  L1089 GammaDistribution.sample(self)
sympy/sets/fancysets.py
  L1120 ComplexRegion.__new__(cls, sets, polar=False)
    calls: normalize_theta_set, sin, cos
  L955 normalize_theta_set(theta)
    calls: Plot.append, PygletPlot.append
    called by: ComplexRegion.__new__
  L1364 ComplexRegion._intersect(self, other)
    calls: Plot.append, PygletPlot.append
  L1293 ComplexRegion.polar(self)
  L1334 ComplexRegion._contains(self, other)
sympy/vector/orienters.py
  L330 QuaternionOrienter.__init__(self, angle1, angle2, angle3, rot_order)
  L69 AxisOrienter.rotation_matrix(self, system)
    calls: sin, cos
sympy/functions/elementary/trigonometric.py
  L1691 sinc._eval_nseries(self, x, n, logx)
    calls: sin
  L1660 sinc.fdiff(self, argindex=1)
    calls: sin, cos
  L1699 sinc._eval_rewrite_as_sin(self, arg)
    calls: sin
  L1668 sinc.eval(cls, arg)
sympy/matrices/dense.py
  L1157 rot_axis1(theta)
    calls: sin, cos
  L1071 rot_axis3(theta)
    calls: sin, cos
  L1114 rot_axis2(theta)
    calls: sin, cos
  L1403 jordan_cell(eigenval, n)
  L1428 hessian(f, varlist, constraints=[])
sympy/polys/numberfields.py
  L1033 to_number_field(extension, theta=None, **args)
  L394 _minpoly_sin(ex, x)
    calls: cos
    called by: _minpoly_cos
  L432 _minpoly_cos(ex, x)
    calls: _minpoly_sin, Basic.subs, MatrixBase.subs
sympy/printing/latex.py
  L1202 LatexPrinter._print_Ynm(self, expr, exp=None)
  L1209 LatexPrinter._print_Znm(self, expr, exp=None)
  L1446 LatexPrinter._print_Heaviside(self, expr, exp=None)
sympy/integrals/meijerint.py
  L1270 _check_antecedents_inversion(g, x)
  L930 _check_antecedents(g1, g2, x)
    calls: sin, cos
  L63 _create_lookup_table(table)
    calls: sin, cos, Plot.append
sympy/physics/vector/frame.py
  L608 ReferenceFrame.orientnew(self, newname, rot_type, amounts, rot_order='', variables=None, indices=None, latexs=None)
    calls: ReferenceFrame.orient
  L417 ReferenceFrame.orient(self, parent, rot_type, amounts, rot_order='')
    calls: sin, cos
    called by: ReferenceFrame.orientnew
sympy/vector/coordsysrect.py
  L643 CoordSysCartesian.orient_new_quaternion(self, name, q0, q1, q2, q3, location=None, vector_names=None, variable_names=None)
sympy/functions/special/error_functions.py
  L1700 Si._eval_rewrite_as_sinc(self, z)
sympy/physics/wigner.py
  L712 dot_rot_grad_Ynm(j, p, l, m, theta, phi)
sympy/integrals/prde.py
  L476 parametric_log_deriv_heu(fa, fd, wa, wd, DE, c1=None)
sympy/printing/octave.py
  L395 OctaveCodePrinter._print_sinc(self, expr)
sympy/printing/ccode.py
  L283 ccode(expr, assign_to=None, **settings)
    called by: CCodeGen._call_printer
  L184 CCodePrinter._print_Piecewise(self, expr)
    calls: Plot.append, PygletPlot.append
  L240 CCodePrinter._print_For(self, expr)
  L254 CCodePrinter.indent_code(self, code)
    calls: Plot.append, PygletPlot.append
sympy/diffgeom/diffgeom.py
  L1397 vectors_in_basis(expr, to_sys)
    calls: MatrixBase.jacobian, Plot.append, PygletPlot.append
sympy/polys/polyroots.py
  L502 roots_quintic(f)
    calls: PolyQuintic.uv, PolyQuintic.T, PolyQuintic.order
sympy/parsing/sympy_parser.py
  L480 implicit_multiplication_application(result, local_dict, global_dict)
sympy/functions/elementary/piecewise.py
  L525 piecewise_fold(expr)
    calls: Plot.append, PygletPlot.append
sympy/plotting/plot.py
  L1097 flat(x, y, z, eps=0.001)
  [bridge] L220 Plot.append(self, arg)
    called by: ComplexRegion.__new__, normalize_theta_set, ComplexRegion._intersect
sympy/integrals/trigonometry.py
  L33 trigintegrate(f, x, conds='piecewise')
    calls: _sin_pow_integrate, _cos_pow_integrate
    called by: _sin_pow_integrate
  L232 _sin_pow_integrate(n, x)
    calls: trigintegrate, sin
    called by: trigintegrate
  L277 _cos_pow_integrate(n, x)
    calls: trigintegrate, sin
    called by: trigintegrate
release/fabfile.py
  L515 size(file='*', print_=True)
  L493 md5(file='*', print_=True)
sympy/plotting/pygletplot/plot_rotation.py
  L51 get_spherical_rotatation(p1, p2, width, height, theta_multiplier)
sympy/physics/quantum/shor.py
  L129 period_find(a, N)
  L63 CMod._apply_operator_Qubit(self, qubits, **options)
    calls: Plot.append, PygletPlot.append
sympy/interactive/session.py
  L312 init_session(ipython=None, pretty_print=True, order=None, use_unicode=None, use_latex=None, quiet=False, auto_symbols=False, auto_int_to_Integer=False, str_printer=None, pretty_printer=None, latex_printer=None, argv=[])
sympy/core/expr.py
  L1462 Expr.as_independent(self, *deps, **hint)
    calls: Plot.append, PygletPlot.append
    called by: rational_independent
  L2607 Expr.lseries(self, x=None, x0=0, dir='+', logx=None)
  L2656 Expr.nseries(self, x=None, x0=0, n=6, dir='+', logx=None)
    called by: Function._eval_nseries
sympy/simplify/fu.py
  L665 TR9(rv)
    calls: trig_split, sin, cos
  L283 TR2i(rv, half=False)
    calls: sin, cos, Plot.append
  L1783 trig_split(a, b, two=False)
    called by: TR9
sympy/simplify/trigsimp.py
  L28 trigsimp_groebner(expr, hints=[], quick=False, order='grlex', polynomial=False)
    calls: sin, cos, Plot.append
sympy/core/function.py
  L589 Function._eval_nseries(self, x, n, logx)
    calls: Expr.nseries, Plot.append, PygletPlot.append
sympy/solvers/ode.py
  L7638 _linear_neq_order1_type1(match_)
    calls: sin, cos, Plot.append
  L7779 _nonlinear_2eq_order1_type1(x, y, t, eq)
    calls: Plot.append, PygletPlot.append, Basic.subs
  L7824 _nonlinear_2eq_order1_type2(x, y, t, eq)
    calls: Plot.append, PygletPlot.append, Basic.subs
sympy/integrals/risch.py
  L425 DifferentialExtension._exp_part(self, exps, dummy=True)
    calls: Plot.append, PygletPlot.append, Basic.subs
sympy/integrals/transforms.py
  L354 _rewrite_sin(m_n, s, a, b)
examples/advanced/pidigits.py
  L39 calculateit(func, base, n, tofile)
sympy/physics/vector/vector.py
  L68 Vector.__and__(self, other)
  [bridge] L656 Vector.subs(self, *args, **kwargs)
    called by: Ynm._eval_expand_func, trig_substitution_rule, eval_trigsubstitution
sympy/series/formal.py
  L153 rational_independent(terms, x)
    calls: Expr.as_independent, Plot.append, PygletPlot.append
examples/beginner/print_pretty.py
  L11 main()
    calls: sin, cos
sympy/matrices/matrices.py
  L1540 MatrixBase.jacobian(self, X)
    called by: vectors_in_basis
  [bridge] L1181 MatrixBase.subs(self, *args, **kwargs)
    called by: Ynm._eval_expand_func, trig_substitution_rule, eval_trigsubstitution
sympy/utilities/codegen.py
  L823 CCodeGen._call_printer(self, routine)
    calls: ccode, Plot.append, PygletPlot.append
sympy/printing/jscode.py
  L130 JavascriptCodePrinter._print_Piecewise(self, expr)
    calls: Plot.append, PygletPlot.append
sympy/polys/polytools.py
  L6208 nroots(f, n=15, maxsteps=50, cleanup=True)
sympy/combinatorics/generators.py
  L107 rubik_cube_generators()
sympy/tensor/array/arrayop.py
  L168 derive_by_array(expr, dx)
sympy/ntheory/factor_.py
  L155 trailing(n)
sympy/concrete/gosper.py
  L83 gosper_term(f, n)
    calls: Basic.subs, MatrixBase.subs, Dyadic.subs
sympy/polys/ring_series.py
  L1381 rs_sin(p, x, prec)
    calls: sin, cos, Plot.append
sympy/solvers/solveset.py
  L33 _invert(f_x, y, x, domain=S.Complexes)
sympy/plotting/intervalmath/lib_interval.py
  [bridge] L93 sin(x)
    called by: main [examples/intermediate/partial_differential_eqs.py], Ynm._eval_rewrite_as_cos, Ynm._eval_expand_func
  [bridge] L122 cos(x)
    called by: main [examples/intermediate/partial_differential_eqs.py], Ynm._eval_expand_func, main [examples/advanced/curvilinear_coordinates.py]
sympy/plotting/pygletplot/plot.py
  [bridge] L350 PygletPlot.append(self, *args)
    called by: ComplexRegion.__new__, normalize_theta_set, ComplexRegion._intersect
sympy/core/basic.py
  [bridge] L716 Basic.subs(self, *args, **kwargs)
    called by: Ynm._eval_expand_func, trig_substitution_rule, eval_trigsubstitution
sympy/physics/vector/dyadic.py
  [bridge] L503 Dyadic.subs(self, *args, **kwargs)
    called by: Ynm._eval_expand_func, trig_substitution_rule, eval_trigsubstitution
sympy/polys/fields.py
  [bridge] L584 FracElement.subs(f, x, a=None)
    called by: Ynm._eval_expand_func, trig_substitution_rule, eval_trigsubstitution
sympy/polys/rings.py
  [bridge] L2296 PolyElement.subs(self, x, a=None)
    called by: Ynm._eval_expand_func, trig_substitution_rule, eval_trigsubstitution
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
