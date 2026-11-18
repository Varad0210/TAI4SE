# sympy__sympy-15609 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `sympy/printing/latex.py` |
| Gold in BM25 view | ✅ #41 of 52 files |
| View tokens | 2145 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `sympy/codegen/array_utils.py` |
| SWE-agent `none` | ❌ | submitted | 9 | `sympy/codegen/array_utils.py` |
| SWE-agent `mask` | ❌ | submitted | 10 | `sympy/codegen/array_utils.py` |
| SWE-agent `custom` | ❌ | submitted | 12 | `sympy/codegen/array_utils.py` |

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

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] sympy/codegen/array_utils.py
  L765 parse_indexed_expression(expr, first_indices=[])
  L951 recognize_matrix_expression(expr)
  L220 CodegenArrayContraction.sort_args_by_name(self)
  L257 CodegenArrayContraction._get_contraction_links(self)
  L154 CodegenArrayContraction._get_contraction_tuples(self)
  L426 CodegenArrayPermuteDims.nest_permutation(self)
[#2] sympy/solvers/solvers.py
  L2221 solve_linear_system(system, *symbols, **flags)
  L2562 inv_quick(M)
[#3] sympy/polys/subresultants_qq_zz.py
  L224 sylvester(f, g, x, method=1)
  L534 modified_subresultants_bezout(p, q, x)
  L338 bezout(p, q, x, method='bz')
  L463 subresultants_bezout(p, q, x)
[#4] sympy/integrals/prde.py
  L168 prde_linear_constraints(a, b, G, DE)
  L346 prde_no_cancel_b_small(b, Q, n, DE)
  L198 poly_linear_constraints(p, d)
  L311 prde_no_cancel_b_large(b, Q, n, DE)
  L491 param_poly_rischDE(a, b, q, n, DE)
  L625 param_rischDE(fa, fd, G, DE)
  L217 constant_system(A, u, DE)
  L1157 is_log_deriv_k_t_radical_in_field(fa, fd, DE, case='auto', z=None)
  L1043 is_log_deriv_k_t_radical(fa, fd, DE, Df=True)
  L929 is_deriv_k(fa, fd, DE)
  L752 limited_integrate_reduce(fa, fd, G, DE)
[#5] sympy/crypto/crypto.py
  L606 encipher_hill(msg, key, symbols=None, pad='Q')
  L691 decipher_hill(msg, key, symbols=None)
  L899 bifid_square(key)
[#6] sympy/matrices/expressions/matexpr.py
  L400 MatrixExpr.from_index_summation(expr, first_index=None, last_index=None, dimensions=None)
  L199 MatrixExpr._eval_derivative(self, v)
[#7] sympy/ntheory/multinomial.py
  L57 multinomial_coefficients(m, n)
[#8] sympy/matrices/matrices.py
  L2936 MatrixBase.inv_mod(self, m)
  L2720 MatrixBase.dual(self)
  L3589 MatrixBase.LUdecompositionFF(self)
  L2045 MatrixBase._repr_latex_(self)
  L4213 MatrixBase.table(self, printer, rowstart='[', rowend=']', rowsep='\n', colsep=', ', align='right')
[#9] sympy/solvers/recurr.py
  L71 rsolve_poly(coeffs, f, n, **hints)
  L460 rsolve_hyper(coeffs, f, n, **hints)
[#10] sympy/holonomic/holonomic.py
  L1237 HolonomicFunction.to_sequence(self, lb=True)
  L1428 HolonomicFunction._frobenius(self, lb=True)
  L1645 HolonomicFunction.series(self, n=6, coefficient=False, order=True, _recur=None)
[#11] sympy/solvers/ode.py
  L8026 _linear_neq_order1_type1(match_)
[#12] sympy/tensor/indexed.py
  L473 IndexedBase.offset(self)
  L226 Indexed.rank(self)
[#13] sympy/series/acceleration.py
  L69 shanks(A, k, n, m=1)
[#14] sympy/matrices/normalforms.py
  L34 invariant_factors(m, domain=None)
[#15] sympy/matrices/sparse.py
  L914 MutableSparseMatrix.col_del(self, k)
  L1128 MutableSparseMatrix.row_del(self, k)
  L1280 MutableSparseMatrix.zip_row_op(self, i, k, f)
  L504 SparseMatrix.applyfunc(self, f)
[#16] sympy/matrices/dense.py
  L551 MutableDenseMatrix.col_swap(self, i, j)
  L728 MutableDenseMatrix.row_swap(self, i, j)
  L1227 hessian(f, varlist, constraints=[])
  L1046 casoratian(seqs, n, zero=True)
  L132 DenseMatrix._cholesky(self, hermitian=True)
  L294 DenseMatrix._LDLdecomposition(self, hermitian=True)
  L769 MutableDenseMatrix.zip_row_op(self, i, k, f)
[#17] sympy/series/formal.py
  L29 rational_algorithm(f, x, k, order=4, full=False)
  L461 rsolve_hypergeometric(f, x, P, Q, k, m)
[#18] sympy/integrals/trigonometry.py
  L33 trigintegrate(f, x, conds='piecewise')
[#19] sympy/polys/rootisolation.py
  L638 _real_isolate_and_disjoin(factors, K, eps=None, inf=None, sup=None, strict=False, basis=False, fast=False)
[#20] sympy/series/sequences.py
  L299 SeqBase.find_linear_recurrence(self, n, d=None, gfvar=None)
[#21] sympy/polys/densetools.py
  L44 dup_integrate(f, m, K)
  L76 dmp_integrate(f, m, u, K)
[#22] sympy/utilities/iterables.py
  L964 multiset_combinations(m, n, g=None)
  L1185 multiset_partitions(multiset, m=None)
  L1020 multiset_permutations(m, size=None, g=None)
[#23] sympy/physics/mechanics/kane.py
  L303 KanesMethod._form_frstar(self, bl)
[#24] sympy/interactive/printing.py
  L36 _init_ipython_printing(ip, stringify_func, use_latex, euler, forecolor, backcolor, fontsize, latex_mode, print_builtin, latex_printer, **settings)
  L269 init_printing(pretty_print=True, order=None, use_unicode=None, use_latex=None, wrap_line=None, num_columns=None, no_global=False, ip=None, euler=False, forecolor='Black', backcolor='Transparent', fontsize='10pt', latex_mode='equation*', print_builtin=True, str_printer=None, pretty_printer=None, latex_printer=None, **settings)
[#25] sympy/utilities/enumerative.py
  L149 multiset_partitions_taocp(multiplicities)
[#26] sympy/concrete/delta.py
  L230 deltasummation(f, limit, no_piecewise=False)
[#27] sympy/simplify/hyperexpand.py
  L1845 build_hypergeometric_formula(func)
[#28] sympy/polys/factortools.py
  L841 dmp_zz_wang_hensel_lifting(f, H, LC, A, p, u, K)
  L773 dmp_zz_diophantine(F, c, A, d, p, u, K)
[#29] sympy/tensor/array/ndim_array.py
  L300 NDimArray._repr_latex_(self)
[#30] sympy/concrete/products.py
  L473 product(*args, **kwargs)
[#31] sympy/printing/julia.py
  L490 julia_code(expr, assign_to=None, **settings)
[#32] sympy/matrices/common.py
  L1905 MatrixArithmetic._eval_matrix_mul(self, other)
[#33] sympy/printing/octave.py
  L565 octave_code(expr, assign_to=None, **settings)
[#34] sympy/ntheory/residue_ntheory.py
  L875 jacobi_symbol(m, n)
  L479 _sqrt_mod1(a, p, n)
[#35] sympy/discrete/recurrences.py
  L9 linrec(coeffs, init, n)
[#36] sympy/functions/combinatorial/numbers.py
  L1858 nT(n, k=None)
  L619 bell._bell_incomplete_poly(n, k, symbols)
  L1608 nC(n, k=None, replacement=False)
[#37] sympy/parsing/latex/_parse_latex_antlr.py
  L37 MathErrorListener.syntaxError(self, recog, symbol, line, col, msg, e)
[#38] sympy/polys/fglmtools.py
  L8 matrix_fglm(F, ring, O_to)
[#39] sympy/simplify/combsimp.py
  L60 _gamma_as_comb(expr)
[#40] sympy/polys/galoistools.py
  L1693 gf_Qbasis(Q, p, K)
[#41] sympy/printing/latex.py  ◀ GOLD
  L718 LatexPrinter._print_Function(self, expr, exp=None)  ◀ GOLD
[#42] sympy/printing/jscode.py
  L207 jscode(expr, assign_to=None, **settings)
[#43] sympy/concrete/summations.py
  L621 Sum.euler_maclaurin(self, m=0, n=0, eps=0, eval_integral=True)
[#44] sympy/physics/quantum/spin.py
  L853 WignerD._eval_wignerd(self)
[#45] sympy/polys/distributedmodules.py
  L595 sdm_groebner(G, NF, O, K, extended=False)
[#46] sympy/polys/polyfuncs.py
  L268 rational_interpolate(data, degnum, X=symbols('x'))
[#47] sympy/liealgebras/type_b.py
  L76 TypeB.positive_roots(self)
[#48] sympy/polys/ring_series.py
  L642 rs_series_from_list(p, c, x, prec, concur=1)
[#49] sympy/diffgeom/diffgeom.py
  L1469 metric_to_Christoffel_1st(expr)
[#50] sympy/series/approximants.py
  L10 approximants(l, X=Symbol('x'), simplify=False)
[#51] sympy/liealgebras/type_c.py
  L73 TypeC.positive_roots(self)
[#52] sympy/solvers/diophantine.py
  L2782 _diop_general_sum_of_squares(var, k, limit=1)
```

## Pure 10k model response

```text
REASONING: The issue involves the LaTeX printer for indexed matrix expressions in SymPy, specifically with the handling of subscripts. The error occurs because the printer generates a double subscript, which LaTeX does not support. The `CodegenArrayContraction` class in `sympy/codegen/array_utils.py` is responsible for handling contractions of matrices, which might be related to the issue. The `parse_indexed_expression` function in the same file is where the expression is parsed, and it might need adjustments to handle subscripts correctly.

FILES:
sympy/codegen/array_utils.py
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
  L257 CodegenArrayContraction._get_contraction_links(self)
  L154 CodegenArrayContraction._get_contraction_tuples(self)
  L426 CodegenArrayPermuteDims.nest_permutation(self)
sympy/solvers/solvers.py
  L2221 solve_linear_system(system, *symbols, **flags)
  L2562 inv_quick(M)
sympy/polys/subresultants_qq_zz.py
  L224 sylvester(f, g, x, method=1)
  L534 modified_subresultants_bezout(p, q, x)
  L338 bezout(p, q, x, method='bz')
  L463 subresultants_bezout(p, q, x)
sympy/integrals/prde.py
  L168 prde_linear_constraints(a, b, G, DE)
  L346 prde_no_cancel_b_small(b, Q, n, DE)
  L198 poly_linear_constraints(p, d)
  L311 prde_no_cancel_b_large(b, Q, n, DE)
  L491 param_poly_rischDE(a, b, q, n, DE)
  L625 param_rischDE(fa, fd, G, DE)
  L217 constant_system(A, u, DE)
  L1157 is_log_deriv_k_t_radical_in_field(fa, fd, DE, case='auto', z=None)
  L1043 is_log_deriv_k_t_radical(fa, fd, DE, Df=True)
  L929 is_deriv_k(fa, fd, DE)
  L752 limited_integrate_reduce(fa, fd, G, DE)
sympy/crypto/crypto.py
  L606 encipher_hill(msg, key, symbols=None, pad='Q')
  L691 decipher_hill(msg, key, symbols=None)
  L899 bifid_square(key)
sympy/matrices/expressions/matexpr.py
  L400 MatrixExpr.from_index_summation(expr, first_index=None, last_index=None, dimensions=None)
  L199 MatrixExpr._eval_derivative(self, v)
sympy/ntheory/multinomial.py
  L57 multinomial_coefficients(m, n)
sympy/matrices/matrices.py
  L2936 MatrixBase.inv_mod(self, m)
  L2720 MatrixBase.dual(self)
  L3589 MatrixBase.LUdecompositionFF(self)
  L2045 MatrixBase._repr_latex_(self)
  L4213 MatrixBase.table(self, printer, rowstart='[', rowend=']', rowsep='\n', colsep=', ', align='right')
sympy/solvers/recurr.py
  L71 rsolve_poly(coeffs, f, n, **hints)
  L460 rsolve_hyper(coeffs, f, n, **hints)
sympy/holonomic/holonomic.py
  L1237 HolonomicFunction.to_sequence(self, lb=True)
  L1428 HolonomicFunction._frobenius(self, lb=True)
  L1645 HolonomicFunction.series(self, n=6, coefficient=False, order=True, _recur=None)
sympy/solvers/ode.py
  L8026 _linear_neq_order1_type1(match_)
sympy/tensor/indexed.py
  L473 IndexedBase.offset(self)
  L226 Indexed.rank(self)
sympy/series/acceleration.py
  L69 shanks(A, k, n, m=1)
sympy/matrices/normalforms.py
  L34 invariant_factors(m, domain=None)
sympy/matrices/sparse.py
  L914 MutableSparseMatrix.col_del(self, k)
  L1128 MutableSparseMatrix.row_del(self, k)
  L1280 MutableSparseMatrix.zip_row_op(self, i, k, f)
  L504 SparseMatrix.applyfunc(self, f)
sympy/matrices/dense.py
  L551 MutableDenseMatrix.col_swap(self, i, j)
  L728 MutableDenseMatrix.row_swap(self, i, j)
  L1227 hessian(f, varlist, constraints=[])
  L1046 casoratian(seqs, n, zero=True)
  L132 DenseMatrix._cholesky(self, hermitian=True)
  L294 DenseMatrix._LDLdecomposition(self, hermitian=True)
  L769 MutableDenseMatrix.zip_row_op(self, i, k, f)
sympy/series/formal.py
  L29 rational_algorithm(f, x, k, order=4, full=False)
  L461 rsolve_hypergeometric(f, x, P, Q, k, m)
sympy/integrals/trigonometry.py
  L33 trigintegrate(f, x, conds='piecewise')
sympy/polys/rootisolation.py
  L638 _real_isolate_and_disjoin(factors, K, eps=None, inf=None, sup=None, strict=False, basis=False, fast=False)
sympy/series/sequences.py
  L299 SeqBase.find_linear_recurrence(self, n, d=None, gfvar=None)
sympy/polys/densetools.py
  L44 dup_integrate(f, m, K)
  L76 dmp_integrate(f, m, u, K)
sympy/utilities/iterables.py
  L964 multiset_combinations(m, n, g=None)
  L1185 multiset_partitions(multiset, m=None)
  L1020 multiset_permutations(m, size=None, g=None)
sympy/physics/mechanics/kane.py
  L303 KanesMethod._form_frstar(self, bl)
sympy/interactive/printing.py
  L36 _init_ipython_printing(ip, stringify_func, use_latex, euler, forecolor, backcolor, fontsize, latex_mode, print_builtin, latex_printer, **settings)
  L269 init_printing(pretty_print=True, order=None, use_unicode=None, use_latex=None, wrap_line=None, num_columns=None, no_global=False, ip=None, euler=False, forecolor='Black', backcolor='Transparent', fontsize='10pt', latex_mode='equation*', print_builtin=True, str_printer=None, pretty_printer=None, latex_printer=None, **settings)
sympy/utilities/enumerative.py
  L149 multiset_partitions_taocp(multiplicities)
sympy/concrete/delta.py
  L230 deltasummation(f, limit, no_piecewise=False)
sympy/simplify/hyperexpand.py
  L1845 build_hypergeometric_formula(func)
sympy/polys/factortools.py
  L841 dmp_zz_wang_hensel_lifting(f, H, LC, A, p, u, K)
  L773 dmp_zz_diophantine(F, c, A, d, p, u, K)
sympy/tensor/array/ndim_array.py
  L300 NDimArray._repr_latex_(self)
sympy/concrete/products.py
  L473 product(*args, **kwargs)
sympy/printing/julia.py
  L490 julia_code(expr, assign_to=None, **settings)
sympy/matrices/common.py
  L1905 MatrixArithmetic._eval_matrix_mul(self, other)
sympy/printing/octave.py
  L565 octave_code(expr, assign_to=None, **settings)
sympy/ntheory/residue_ntheory.py
  L875 jacobi_symbol(m, n)
  L479 _sqrt_mod1(a, p, n)
sympy/discrete/recurrences.py
  L9 linrec(coeffs, init, n)
sympy/functions/combinatorial/numbers.py
  L1858 nT(n, k=None)
  L619 bell._bell_incomplete_poly(n, k, symbols)
  L1608 nC(n, k=None, replacement=False)
sympy/parsing/latex/_parse_latex_antlr.py
  L37 MathErrorListener.syntaxError(self, recog, symbol, line, col, msg, e)
sympy/polys/fglmtools.py
  L8 matrix_fglm(F, ring, O_to)
sympy/simplify/combsimp.py
  L60 _gamma_as_comb(expr)
sympy/polys/galoistools.py
  L1693 gf_Qbasis(Q, p, K)
sympy/printing/latex.py
  L718 LatexPrinter._print_Function(self, expr, exp=None)
sympy/printing/jscode.py
  L207 jscode(expr, assign_to=None, **settings)
sympy/concrete/summations.py
  L621 Sum.euler_maclaurin(self, m=0, n=0, eps=0, eval_integral=True)
sympy/physics/quantum/spin.py
  L853 WignerD._eval_wignerd(self)
sympy/polys/distributedmodules.py
  L595 sdm_groebner(G, NF, O, K, extended=False)
sympy/polys/polyfuncs.py
  L268 rational_interpolate(data, degnum, X=symbols('x'))
sympy/liealgebras/type_b.py
  L76 TypeB.positive_roots(self)
sympy/polys/ring_series.py
  L642 rs_series_from_list(p, c, x, prec, concur=1)
sympy/diffgeom/diffgeom.py
  L1469 metric_to_Christoffel_1st(expr)
sympy/series/approximants.py
  L10 approximants(l, X=Symbol('x'), simplify=False)
sympy/liealgebras/type_c.py
  L73 TypeC.positive_roots(self)
sympy/solvers/diophantine.py
  L2782 _diop_general_sum_of_squares(var, k, limit=1)
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
