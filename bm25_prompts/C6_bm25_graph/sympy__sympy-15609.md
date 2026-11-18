# sympy__sympy-15609 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `sympy/printing/latex.py` |
| Gold in BM25 view | ✅ #41 of 60 files |
| View tokens | 3497 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `sympy/printing/latex.py` |
| SWE-agent `none` | ❌ | submitted | 7 | `sympy/codegen/array_utils.py` |
| SWE-agent `mask` | ❌ | submitted | 6 | `sympy/codegen/array_utils.py` |
| SWE-agent `custom` | ❌ | submitted | 7 | `sympy/codegen/array_utils.py` |

## Issue

````text
Indexed matrix-expression LaTeX printer is not compilable
```python
i, j, k = symbols("i j k")
M = MatrixSymbol("M", k, k)
N = MatrixSymbol("N", k, k)
latex((M*N)[i, j])
```

The LaTeX string produced by the last command is:
```
\sum_{i_{1}=0}^{k - 1} M_{i, _i_1} N_{_i_1, j}
```
LaTeX complains about a double subscript `_`. This expression won't render in MathJax either.

````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] sympy/codegen/array_utils.py
  L765 parse_indexed_expression(expr, first_indices=[])
  L951 recognize_matrix_expression(expr)
  L220 CodegenArrayContraction.sort_args_by_name(self)
    calls: CodegenArrayContraction._get_contraction_tuples
  L257 CodegenArrayContraction._get_contraction_links(self)
  L154 CodegenArrayContraction._get_contraction_tuples(self)
    called by: CodegenArrayContraction.sort_args_by_name
  L426 CodegenArrayPermuteDims.nest_permutation(self)
[#2] sympy/solvers/solvers.py
  L2221 solve_linear_system(system, *symbols, **flags)
    calls: MutableDenseMatrix.col_swap, MutableSparseMatrix.row_del, inv_quick
  L2562 inv_quick(M)
    calls: zeros
    called by: solve_linear_system
[#3] sympy/polys/subresultants_qq_zz.py
  L224 sylvester(f, g, x, method=1)
    calls: Plot.append, PygletPlot.append, zeros
  L534 modified_subresultants_bezout(p, q, x)
    calls: MutableDenseMatrix.col_swap, bezout, Plot.append
  L338 bezout(p, q, x, method='bz')
    calls: zeros
    called by: modified_subresultants_bezout, subresultants_bezout
  L463 subresultants_bezout(p, q, x)
    calls: MutableDenseMatrix.col_swap, bezout, Plot.append
[#4] sympy/integrals/prde.py
  L168 prde_linear_constraints(a, b, G, DE)
    called by: param_rischDE
  L346 prde_no_cancel_b_small(b, Q, n, DE)
    calls: param_rischDE, constant_system
    called by: param_poly_rischDE
  L198 poly_linear_constraints(p, d)
    called by: param_poly_rischDE
  L311 prde_no_cancel_b_large(b, Q, n, DE)
    calls: constant_system, zeros
    called by: param_poly_rischDE
  L491 param_poly_rischDE(a, b, q, n, DE)
    calls: prde_no_cancel_b_small, poly_linear_constraints, prde_no_cancel_b_large
  L625 param_rischDE(fa, fd, G, DE)
    calls: prde_linear_constraints, param_poly_rischDE
    called by: prde_no_cancel_b_small
  L217 constant_system(A, u, DE)
    called by: prde_no_cancel_b_small, prde_no_cancel_b_large, param_poly_rischDE
  L1157 is_log_deriv_k_t_radical_in_field(fa, fd, DE, case='auto', z=None)
    calls: Basic.subs, MatrixOperations.subs, Dyadic.subs
  L1043 is_log_deriv_k_t_radical(fa, fd, DE, Df=True)
    calls: constant_system
  L929 is_deriv_k(fa, fd, DE)
    calls: constant_system, Plot.append, PygletPlot.append
  L752 limited_integrate_reduce(fa, fd, G, DE)
[#5] sympy/crypto/crypto.py
  L606 encipher_hill(msg, key, symbols=None, pad='Q')
  L691 decipher_hill(msg, key, symbols=None)
    calls: MatrixBase.inv_mod
  L899 bifid_square(key)
[#6] sympy/matrices/expressions/matexpr.py
  L400 MatrixExpr.from_index_summation(expr, first_index=None, last_index=None, dimensions=None)
    calls: Plot.append, PygletPlot.append
    called by: MatrixExpr._eval_derivative
  L199 MatrixExpr._eval_derivative(self, v)
    calls: MatrixExpr.from_index_summation
[#7] sympy/ntheory/multinomial.py
  L57 multinomial_coefficients(m, n)
[#8] sympy/matrices/matrices.py
  L2936 MatrixBase.inv_mod(self, m)
    called by: decipher_hill
  L2720 MatrixBase.dual(self)
    calls: zeros
  L3589 MatrixBase.LUdecompositionFF(self)
    calls: zeros
  L2045 MatrixBase._repr_latex_(self)
  L4213 MatrixBase.table(self, printer, rowstart='[', rowend=']', rowsep='\n', colsep=', ', align='right')
    calls: Plot.append, PygletPlot.append
[#9] sympy/solvers/recurr.py
  L71 rsolve_poly(coeffs, f, n, **hints)
    calls: Plot.append, PygletPlot.append
    called by: rsolve_hyper
  L460 rsolve_hyper(coeffs, f, n, **hints)
    calls: rsolve_poly, casoratian, product
[#10] sympy/holonomic/holonomic.py
  L1237 HolonomicFunction.to_sequence(self, lb=True)
    calls: HolonomicFunction._frobenius, Plot.append
    called by: HolonomicFunction.series
  L1428 HolonomicFunction._frobenius(self, lb=True)
    calls: Plot.append, PygletPlot.append
    called by: HolonomicFunction.to_sequence
  L1645 HolonomicFunction.series(self, n=6, coefficient=False, order=True, _recur=None)
    calls: HolonomicFunction.to_sequence, Plot.append, PygletPlot.append
[#11] sympy/solvers/ode.py
  L8026 _linear_neq_order1_type1(match_)
    calls: Plot.append, PygletPlot.append, zeros
[#12] sympy/tensor/indexed.py
  L473 IndexedBase.offset(self)
  L226 Indexed.rank(self)
[#13] sympy/series/acceleration.py
  L69 shanks(A, k, n, m=1)
    calls: Basic.subs, MatrixOperations.subs, Dyadic.subs
[#14] sympy/matrices/normalforms.py
  L34 invariant_factors(m, domain=None)
[#15] sympy/matrices/sparse.py
  L914 MutableSparseMatrix.col_del(self, k)
  L1128 MutableSparseMatrix.row_del(self, k)
    called by: solve_linear_system
  L1280 MutableSparseMatrix.zip_row_op(self, i, k, f)
  L504 SparseMatrix.applyfunc(self, f)
    called by: constant_system, metric_to_Christoffel_1st
[#16] sympy/matrices/dense.py
  L551 MutableDenseMatrix.col_swap(self, i, j)
    called by: solve_linear_system, modified_subresultants_bezout, subresultants_bezout
  L728 MutableDenseMatrix.row_swap(self, i, j)
  L1227 hessian(f, varlist, constraints=[])
    calls: zeros
  L1046 casoratian(seqs, n, zero=True)
    calls: Basic.subs, MatrixOperations.subs
    called by: rsolve_hyper
  L132 DenseMatrix._cholesky(self, hermitian=True)
    calls: zeros
  L294 DenseMatrix._LDLdecomposition(self, hermitian=True)
    calls: zeros
  L769 MutableDenseMatrix.zip_row_op(self, i, k, f)
  [bridge] L1478 zeros(*args, **kwargs)
    called by: sylvester, prde_no_cancel_b_small, prde_no_cancel_b_large
[#17] sympy/series/formal.py
  L29 rational_algorithm(f, x, k, order=4, full=False)
    calls: Plot.append, PygletPlot.append, Basic.subs
  L461 rsolve_hypergeometric(f, x, P, Q, k, m)
    calls: Plot.append, PygletPlot.append, Basic.subs
[#18] sympy/integrals/trigonometry.py
  L33 trigintegrate(f, x, conds='piecewise')
    calls: Basic.subs, MatrixOperations.subs, Dyadic.subs
[#19] sympy/polys/rootisolation.py
  L638 _real_isolate_and_disjoin(factors, K, eps=None, inf=None, sup=None, strict=False, basis=False, fast=False)
    calls: Plot.append, PygletPlot.append
[#20] sympy/series/sequences.py
  L299 SeqBase.find_linear_recurrence(self, n, d=None, gfvar=None)
    calls: Plot.append, PygletPlot.append
[#21] sympy/polys/densetools.py
  L44 dup_integrate(f, m, K)
    called by: dmp_integrate
  L76 dmp_integrate(f, m, u, K)
    calls: dup_integrate
[#22] sympy/utilities/iterables.py
  L964 multiset_combinations(m, n, g=None)
  L1185 multiset_partitions(multiset, m=None)
    calls: multiset_partitions_taocp, Plot.append, PygletPlot.append
  L1020 multiset_permutations(m, size=None, g=None)
[#23] sympy/physics/mechanics/kane.py
  L303 KanesMethod._form_frstar(self, bl)
    calls: zeros
[#24] sympy/interactive/printing.py
  L36 _init_ipython_printing(ip, stringify_func, use_latex, euler, forecolor, backcolor, fontsize, latex_mode, print_builtin, latex_printer, **settings)
    called by: init_printing
  L269 init_printing(pretty_print=True, order=None, use_unicode=None, use_latex=None, wrap_line=None, num_columns=None, no_global=False, ip=None, euler=False, forecolor='Black', backcolor='Transparent', fontsize='10pt', latex_mode='equation*', print_builtin=True, str_printer=None, pretty_printer=None, latex_printer=None, **settings)
    calls: _init_ipython_printing
[#25] sympy/utilities/enumerative.py
  L149 multiset_partitions_taocp(multiplicities)
    called by: multiset_partitions
[#26] sympy/concrete/delta.py
  L230 deltasummation(f, limit, no_piecewise=False)
    calls: Basic.subs, MatrixOperations.subs, Dyadic.subs
[#27] sympy/simplify/hyperexpand.py
  L1845 build_hypergeometric_formula(func)
    calls: Plot.append, PygletPlot.append, zeros
[#28] sympy/polys/factortools.py
  L841 dmp_zz_wang_hensel_lifting(f, H, LC, A, p, u, K)
    calls: dmp_zz_diophantine
  L773 dmp_zz_diophantine(F, c, A, d, p, u, K)
    calls: Plot.append, PygletPlot.append
    called by: dmp_zz_wang_hensel_lifting
[#29] sympy/tensor/array/ndim_array.py
  L300 NDimArray._repr_latex_(self)
[#30] sympy/concrete/products.py
  L473 product(*args, **kwargs)
    called by: rsolve_hyper
[#31] sympy/printing/julia.py
  L490 julia_code(expr, assign_to=None, **settings)
[#32] sympy/matrices/common.py
  L1905 MatrixArithmetic._eval_matrix_mul(self, other)
  [bridge] L1792 MatrixOperations.subs(self, *args, **kwargs)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
[#33] sympy/printing/octave.py
  L565 octave_code(expr, assign_to=None, **settings)
[#34] sympy/ntheory/residue_ntheory.py
  L875 jacobi_symbol(m, n)
  L479 _sqrt_mod1(a, p, n)
[#35] sympy/discrete/recurrences.py
  L9 linrec(coeffs, init, n)
[#36] sympy/functions/combinatorial/numbers.py
  L1858 nT(n, k=None)
    calls: nC
  L619 bell._bell_incomplete_poly(n, k, symbols)
  L1608 nC(n, k=None, replacement=False)
    called by: nT
[#37] sympy/parsing/latex/_parse_latex_antlr.py
  L37 MathErrorListener.syntaxError(self, recog, symbol, line, col, msg, e)
[#38] sympy/polys/fglmtools.py
  L8 matrix_fglm(F, ring, O_to)
    calls: Plot.append, PygletPlot.append
[#39] sympy/simplify/combsimp.py
  L60 _gamma_as_comb(expr)
[#40] sympy/polys/galoistools.py
  L1693 gf_Qbasis(Q, p, K)
    calls: Plot.append, PygletPlot.append
[#41] sympy/printing/latex.py  ◀ GOLD
  L718 LatexPrinter._print_Function(self, expr, exp=None)  ◀ GOLD
[#42] sympy/printing/jscode.py
  L207 jscode(expr, assign_to=None, **settings)
[#43] sympy/concrete/summations.py
  L621 Sum.euler_maclaurin(self, m=0, n=0, eps=0, eval_integral=True)
    calls: Basic.subs, MatrixOperations.subs, Dyadic.subs
[#44] sympy/physics/quantum/spin.py
  L853 WignerD._eval_wignerd(self)
[#45] sympy/polys/distributedmodules.py
  L595 sdm_groebner(G, NF, O, K, extended=False)
    calls: Plot.append, PygletPlot.append
[#46] sympy/polys/polyfuncs.py
  L268 rational_interpolate(data, degnum, X=symbols('x'))
[#47] sympy/liealgebras/type_b.py
  L76 TypeB.positive_roots(self)
[#48] sympy/polys/ring_series.py
  L642 rs_series_from_list(p, c, x, prec, concur=1)
    calls: Plot.append, PygletPlot.append
[#49] sympy/diffgeom/diffgeom.py
  L1469 metric_to_Christoffel_1st(expr)
    calls: SparseMatrix.applyfunc
[#50] sympy/series/approximants.py
  L10 approximants(l, X=Symbol('x'), simplify=False)
    calls: Plot.append, PygletPlot.append
[#51] sympy/liealgebras/type_c.py
  L73 TypeC.positive_roots(self)
[#52] sympy/solvers/diophantine.py
  L2782 _diop_general_sum_of_squares(var, k, limit=1)
[#53] sympy/plotting/plot.py
  [bridge] L220 Plot.append(self, arg)
    called by: sylvester, MatrixExpr.from_index_summation, rsolve_poly
[#54] sympy/plotting/pygletplot/plot.py
  [bridge] L350 PygletPlot.append(self, *args)
    called by: sylvester, MatrixExpr.from_index_summation, rsolve_poly
[#55] sympy/core/basic.py
  [bridge] L807 Basic.subs(self, *args, **kwargs)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
[#56] sympy/physics/vector/dyadic.py
  [bridge] L523 Dyadic.subs(self, *args, **kwargs)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
[#57] sympy/physics/vector/vector.py
  [bridge] L682 Vector.subs(self, *args, **kwargs)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
[#58] sympy/polys/fields.py
  [bridge] L599 FracElement.subs(f, x, a=None)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
[#59] sympy/polys/rings.py
  [bridge] L2323 PolyElement.subs(self, x, a=None)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
[#60] sympy/strategies/rl.py
  [bridge] L115 subs(a, b)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
```

## Pure 10k model response

```text
REASONING: The issue is related to the LaTeX printer for indexed matrix expressions in SymPy. The problem arises from the way the printer handles subscripts in the generated LaTeX code. Specifically, the double subscript `_` is causing issues with rendering in MathJax.

FILES:
sympy/printing/latex.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Indexed matrix-expression LaTeX printer is not compilable
```python
i, j, k = symbols("i j k")
M = MatrixSymbol("M", k, k)
N = MatrixSymbol("N", k, k)
latex((M*N)[i, j])
```

The LaTeX string produced by the last command is:
```
\sum_{i_{1}=0}^{k - 1} M_{i, _i_1} N_{_i_1, j}
```
LaTeX complains about a double subscript `_`. This expression won't render in MathJax either.

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
sympy/codegen/array_utils.py
  L765 parse_indexed_expression(expr, first_indices=[])
  L951 recognize_matrix_expression(expr)
  L220 CodegenArrayContraction.sort_args_by_name(self)
    calls: CodegenArrayContraction._get_contraction_tuples
  L257 CodegenArrayContraction._get_contraction_links(self)
  L154 CodegenArrayContraction._get_contraction_tuples(self)
    called by: CodegenArrayContraction.sort_args_by_name
  L426 CodegenArrayPermuteDims.nest_permutation(self)
sympy/solvers/solvers.py
  L2221 solve_linear_system(system, *symbols, **flags)
    calls: MutableDenseMatrix.col_swap, MutableSparseMatrix.row_del, inv_quick
  L2562 inv_quick(M)
    calls: zeros
    called by: solve_linear_system
sympy/polys/subresultants_qq_zz.py
  L224 sylvester(f, g, x, method=1)
    calls: Plot.append, PygletPlot.append, zeros
  L534 modified_subresultants_bezout(p, q, x)
    calls: MutableDenseMatrix.col_swap, bezout, Plot.append
  L338 bezout(p, q, x, method='bz')
    calls: zeros
    called by: modified_subresultants_bezout, subresultants_bezout
  L463 subresultants_bezout(p, q, x)
    calls: MutableDenseMatrix.col_swap, bezout, Plot.append
sympy/integrals/prde.py
  L168 prde_linear_constraints(a, b, G, DE)
    called by: param_rischDE
  L346 prde_no_cancel_b_small(b, Q, n, DE)
    calls: param_rischDE, constant_system
    called by: param_poly_rischDE
  L198 poly_linear_constraints(p, d)
    called by: param_poly_rischDE
  L311 prde_no_cancel_b_large(b, Q, n, DE)
    calls: constant_system, zeros
    called by: param_poly_rischDE
  L491 param_poly_rischDE(a, b, q, n, DE)
    calls: prde_no_cancel_b_small, poly_linear_constraints, prde_no_cancel_b_large
  L625 param_rischDE(fa, fd, G, DE)
    calls: prde_linear_constraints, param_poly_rischDE
    called by: prde_no_cancel_b_small
  L217 constant_system(A, u, DE)
    called by: prde_no_cancel_b_small, prde_no_cancel_b_large, param_poly_rischDE
  L1157 is_log_deriv_k_t_radical_in_field(fa, fd, DE, case='auto', z=None)
    calls: Basic.subs, MatrixOperations.subs, Dyadic.subs
  L1043 is_log_deriv_k_t_radical(fa, fd, DE, Df=True)
    calls: constant_system
  L929 is_deriv_k(fa, fd, DE)
    calls: constant_system, Plot.append, PygletPlot.append
  L752 limited_integrate_reduce(fa, fd, G, DE)
sympy/crypto/crypto.py
  L606 encipher_hill(msg, key, symbols=None, pad='Q')
  L691 decipher_hill(msg, key, symbols=None)
    calls: MatrixBase.inv_mod
  L899 bifid_square(key)
sympy/matrices/expressions/matexpr.py
  L400 MatrixExpr.from_index_summation(expr, first_index=None, last_index=None, dimensions=None)
    calls: Plot.append, PygletPlot.append
    called by: MatrixExpr._eval_derivative
  L199 MatrixExpr._eval_derivative(self, v)
    calls: MatrixExpr.from_index_summation
sympy/ntheory/multinomial.py
  L57 multinomial_coefficients(m, n)
sympy/matrices/matrices.py
  L2936 MatrixBase.inv_mod(self, m)
    called by: decipher_hill
  L2720 MatrixBase.dual(self)
    calls: zeros
  L3589 MatrixBase.LUdecompositionFF(self)
    calls: zeros
  L2045 MatrixBase._repr_latex_(self)
  L4213 MatrixBase.table(self, printer, rowstart='[', rowend=']', rowsep='\n', colsep=', ', align='right')
    calls: Plot.append, PygletPlot.append
sympy/solvers/recurr.py
  L71 rsolve_poly(coeffs, f, n, **hints)
    calls: Plot.append, PygletPlot.append
    called by: rsolve_hyper
  L460 rsolve_hyper(coeffs, f, n, **hints)
    calls: rsolve_poly, casoratian, product
sympy/holonomic/holonomic.py
  L1237 HolonomicFunction.to_sequence(self, lb=True)
    calls: HolonomicFunction._frobenius, Plot.append
    called by: HolonomicFunction.series
  L1428 HolonomicFunction._frobenius(self, lb=True)
    calls: Plot.append, PygletPlot.append
    called by: HolonomicFunction.to_sequence
  L1645 HolonomicFunction.series(self, n=6, coefficient=False, order=True, _recur=None)
    calls: HolonomicFunction.to_sequence, Plot.append, PygletPlot.append
sympy/solvers/ode.py
  L8026 _linear_neq_order1_type1(match_)
    calls: Plot.append, PygletPlot.append, zeros
sympy/tensor/indexed.py
  L473 IndexedBase.offset(self)
  L226 Indexed.rank(self)
sympy/series/acceleration.py
  L69 shanks(A, k, n, m=1)
    calls: Basic.subs, MatrixOperations.subs, Dyadic.subs
sympy/matrices/normalforms.py
  L34 invariant_factors(m, domain=None)
sympy/matrices/sparse.py
  L914 MutableSparseMatrix.col_del(self, k)
  L1128 MutableSparseMatrix.row_del(self, k)
    called by: solve_linear_system
  L1280 MutableSparseMatrix.zip_row_op(self, i, k, f)
  L504 SparseMatrix.applyfunc(self, f)
    called by: constant_system, metric_to_Christoffel_1st
sympy/matrices/dense.py
  L551 MutableDenseMatrix.col_swap(self, i, j)
    called by: solve_linear_system, modified_subresultants_bezout, subresultants_bezout
  L728 MutableDenseMatrix.row_swap(self, i, j)
  L1227 hessian(f, varlist, constraints=[])
    calls: zeros
  L1046 casoratian(seqs, n, zero=True)
    calls: Basic.subs, MatrixOperations.subs
    called by: rsolve_hyper
  L132 DenseMatrix._cholesky(self, hermitian=True)
    calls: zeros
  L294 DenseMatrix._LDLdecomposition(self, hermitian=True)
    calls: zeros
  L769 MutableDenseMatrix.zip_row_op(self, i, k, f)
  [bridge] L1478 zeros(*args, **kwargs)
    called by: sylvester, prde_no_cancel_b_small, prde_no_cancel_b_large
sympy/series/formal.py
  L29 rational_algorithm(f, x, k, order=4, full=False)
    calls: Plot.append, PygletPlot.append, Basic.subs
  L461 rsolve_hypergeometric(f, x, P, Q, k, m)
    calls: Plot.append, PygletPlot.append, Basic.subs
sympy/integrals/trigonometry.py
  L33 trigintegrate(f, x, conds='piecewise')
    calls: Basic.subs, MatrixOperations.subs, Dyadic.subs
sympy/polys/rootisolation.py
  L638 _real_isolate_and_disjoin(factors, K, eps=None, inf=None, sup=None, strict=False, basis=False, fast=False)
    calls: Plot.append, PygletPlot.append
sympy/series/sequences.py
  L299 SeqBase.find_linear_recurrence(self, n, d=None, gfvar=None)
    calls: Plot.append, PygletPlot.append
sympy/polys/densetools.py
  L44 dup_integrate(f, m, K)
    called by: dmp_integrate
  L76 dmp_integrate(f, m, u, K)
    calls: dup_integrate
sympy/utilities/iterables.py
  L964 multiset_combinations(m, n, g=None)
  L1185 multiset_partitions(multiset, m=None)
    calls: multiset_partitions_taocp, Plot.append, PygletPlot.append
  L1020 multiset_permutations(m, size=None, g=None)
sympy/physics/mechanics/kane.py
  L303 KanesMethod._form_frstar(self, bl)
    calls: zeros
sympy/interactive/printing.py
  L36 _init_ipython_printing(ip, stringify_func, use_latex, euler, forecolor, backcolor, fontsize, latex_mode, print_builtin, latex_printer, **settings)
    called by: init_printing
  L269 init_printing(pretty_print=True, order=None, use_unicode=None, use_latex=None, wrap_line=None, num_columns=None, no_global=False, ip=None, euler=False, forecolor='Black', backcolor='Transparent', fontsize='10pt', latex_mode='equation*', print_builtin=True, str_printer=None, pretty_printer=None, latex_printer=None, **settings)
    calls: _init_ipython_printing
sympy/utilities/enumerative.py
  L149 multiset_partitions_taocp(multiplicities)
    called by: multiset_partitions
sympy/concrete/delta.py
  L230 deltasummation(f, limit, no_piecewise=False)
    calls: Basic.subs, MatrixOperations.subs, Dyadic.subs
sympy/simplify/hyperexpand.py
  L1845 build_hypergeometric_formula(func)
    calls: Plot.append, PygletPlot.append, zeros
sympy/polys/factortools.py
  L841 dmp_zz_wang_hensel_lifting(f, H, LC, A, p, u, K)
    calls: dmp_zz_diophantine
  L773 dmp_zz_diophantine(F, c, A, d, p, u, K)
    calls: Plot.append, PygletPlot.append
    called by: dmp_zz_wang_hensel_lifting
sympy/tensor/array/ndim_array.py
  L300 NDimArray._repr_latex_(self)
sympy/concrete/products.py
  L473 product(*args, **kwargs)
    called by: rsolve_hyper
sympy/printing/julia.py
  L490 julia_code(expr, assign_to=None, **settings)
sympy/matrices/common.py
  L1905 MatrixArithmetic._eval_matrix_mul(self, other)
  [bridge] L1792 MatrixOperations.subs(self, *args, **kwargs)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
sympy/printing/octave.py
  L565 octave_code(expr, assign_to=None, **settings)
sympy/ntheory/residue_ntheory.py
  L875 jacobi_symbol(m, n)
  L479 _sqrt_mod1(a, p, n)
sympy/discrete/recurrences.py
  L9 linrec(coeffs, init, n)
sympy/functions/combinatorial/numbers.py
  L1858 nT(n, k=None)
    calls: nC
  L619 bell._bell_incomplete_poly(n, k, symbols)
  L1608 nC(n, k=None, replacement=False)
    called by: nT
sympy/parsing/latex/_parse_latex_antlr.py
  L37 MathErrorListener.syntaxError(self, recog, symbol, line, col, msg, e)
sympy/polys/fglmtools.py
  L8 matrix_fglm(F, ring, O_to)
    calls: Plot.append, PygletPlot.append
sympy/simplify/combsimp.py
  L60 _gamma_as_comb(expr)
sympy/polys/galoistools.py
  L1693 gf_Qbasis(Q, p, K)
    calls: Plot.append, PygletPlot.append
sympy/printing/latex.py
  L718 LatexPrinter._print_Function(self, expr, exp=None)
sympy/printing/jscode.py
  L207 jscode(expr, assign_to=None, **settings)
sympy/concrete/summations.py
  L621 Sum.euler_maclaurin(self, m=0, n=0, eps=0, eval_integral=True)
    calls: Basic.subs, MatrixOperations.subs, Dyadic.subs
sympy/physics/quantum/spin.py
  L853 WignerD._eval_wignerd(self)
sympy/polys/distributedmodules.py
  L595 sdm_groebner(G, NF, O, K, extended=False)
    calls: Plot.append, PygletPlot.append
sympy/polys/polyfuncs.py
  L268 rational_interpolate(data, degnum, X=symbols('x'))
sympy/liealgebras/type_b.py
  L76 TypeB.positive_roots(self)
sympy/polys/ring_series.py
  L642 rs_series_from_list(p, c, x, prec, concur=1)
    calls: Plot.append, PygletPlot.append
sympy/diffgeom/diffgeom.py
  L1469 metric_to_Christoffel_1st(expr)
    calls: SparseMatrix.applyfunc
sympy/series/approximants.py
  L10 approximants(l, X=Symbol('x'), simplify=False)
    calls: Plot.append, PygletPlot.append
sympy/liealgebras/type_c.py
  L73 TypeC.positive_roots(self)
sympy/solvers/diophantine.py
  L2782 _diop_general_sum_of_squares(var, k, limit=1)
sympy/plotting/plot.py
  [bridge] L220 Plot.append(self, arg)
    called by: sylvester, MatrixExpr.from_index_summation, rsolve_poly
sympy/plotting/pygletplot/plot.py
  [bridge] L350 PygletPlot.append(self, *args)
    called by: sylvester, MatrixExpr.from_index_summation, rsolve_poly
sympy/core/basic.py
  [bridge] L807 Basic.subs(self, *args, **kwargs)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
sympy/physics/vector/dyadic.py
  [bridge] L523 Dyadic.subs(self, *args, **kwargs)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
sympy/physics/vector/vector.py
  [bridge] L682 Vector.subs(self, *args, **kwargs)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
sympy/polys/fields.py
  [bridge] L599 FracElement.subs(f, x, a=None)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
sympy/polys/rings.py
  [bridge] L2323 PolyElement.subs(self, x, a=None)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
sympy/strategies/rl.py
  [bridge] L115 subs(a, b)
    called by: rsolve_poly, HolonomicFunction.to_sequence, _linear_neq_order1_type1
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
