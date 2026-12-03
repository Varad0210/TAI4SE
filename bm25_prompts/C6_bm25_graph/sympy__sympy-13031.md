# sympy__sympy-13031 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `sympy/matrices/sparse.py` |
| Gold in BM25 view | ✅ #12 of 41 files |
| View tokens | 3157 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `sympy/matrices/dense.py` |
| SWE-agent `none` | ❌ | submitted | 7 | `sympy/matrices/dense.py` |
| SWE-agent `mask` | ❌ | submitted | 7 | `sympy/matrices/dense.py` |
| SWE-agent `custom` | ❌ | submitted | 12 | `sympy/matrices/dense.py` |

## Issue

````text
Behavior of Matrix hstack and vstack changed in sympy 1.1
In sympy 1.0:
```
import sympy as sy
M1 = sy.Matrix.zeros(0, 0)
M2 = sy.Matrix.zeros(0, 1)
M3 = sy.Matrix.zeros(0, 2)
M4 = sy.Matrix.zeros(0, 3)
sy.Matrix.hstack(M1, M2, M3, M4).shape
```
returns 
`(0, 6)`

Now, same in sympy 1.1:
```
import sympy as sy
M1 = sy.Matrix.zeros(0, 0)
M2 = sy.Matrix.zeros(0, 1)
M3 = sy.Matrix.zeros(0, 2)
M4 = sy.Matrix.zeros(0, 3)
sy.Matrix.hstack(M1, M2, M3, M4).shape
```
returns
`(0, 3)
`
whereas:
```
import sympy as sy
M1 = sy.Matrix.zeros(1, 0)
M2 = sy.Matrix.zeros(1, 1)
M3 = sy.Matrix.zeros(1, 2)
M4 = sy.Matrix.zeros(1, 3)
sy.Matrix.hstack(M1, M2, M3, M4).shape
```
returns
`(1, 6)
`

````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] sympy/solvers/diophantine.py
  L2678 diop_general_pythagorean(eq, param=symbols('m', integer=True))
  L1403 cornacchia(a, b, m)
[#2] sympy/physics/quantum/cg.py
  L70 Wigner3j.__new__(cls, j1, m1, j2, m2, j3, m3)
  L144 Wigner3j.doit(self, **hints)
  L192 CG.doit(self, **hints)
    overrides: Wigner3j.doit
  L215 CG._latex(self, printer, *args)
    overrides: Wigner3j._latex
  L138 Wigner3j._latex(self, printer, *args)
[#3] sympy/tensor/tensor.py
  L700 _IndexStructure.from_indices(*indices)
    calls: _IndexStructure._free_dum_from_indices
  L127 TIDS.get_components_with_free_indices(self)
    calls: Plot.append, PygletPlot.append
  L3799 TensMul.get_free_indices(self)
  L200 TIDS.free_dum_from_indices(*indices)
    calls: Plot.append, PygletPlot.append
  L736 _IndexStructure._free_dum_from_indices(*indices)
    calls: Plot.append, PygletPlot.append
    called by: _IndexStructure.from_indices
  L3773 TensMul.get_indices(self)
  L3959 TensMul.canon_bp(self)
[#4] sympy/matrices/dense.py
  L431 MutableDenseMatrix.__setitem__(self, key, value)
    calls: MatrixBase._setitem
  L594 MutableDenseMatrix.copyin_matrix(self, key, value)
    called by: MatrixBase._setitem
  L1083 diag(*values, **kwargs)
    calls: MatrixSpecial.diag
    called by: smith_normal_form, MatrixEigen.diagonalize
  L1345 randMatrix(r, c=None, min=0, max=99, seed=None, symmetric=False, percent=100, prng=None)
    calls: zeros
  [bridge] L1452 zeros(*args, **kwargs)
    called by: smith_normal_form, MatrixBase.vech, LagrangesMethod.mass_matrix_full
  [bridge] L1068 eye(*args, **kwargs)
    called by: LagrangesMethod.mass_matrix_full, SparseMatrix._eval_inverse, TypeE.cartan_matrix
[#5] sympy/matrices/common.py
  L510 MatrixShaping.shape(self)
  L1304 MatrixProperties.is_symmetric(self, simplify=True)
    called by: SparseMatrix._eval_inverse, MatrixBase.dual, MatrixEigen.is_diagonalizable
  L1824 MatrixOperations.transpose(self)
    called by: MatrixBase.vech, MatrixEigen.left_eigenvects
  L1398 MatrixProperties.is_upper(self)
  L1221 MatrixProperties.is_lower(self)
  L417 MatrixShaping.row_insert(self, pos, other)
    called by: smith_normal_form, Formula._compute_basis, linear_eq_to_matrix
  L220 MatrixShaping.col_join(self, other)
    called by: _sympy_tensor_product, LagrangesMethod.mass_matrix_full, prde_no_cancel_b_large
  L457 MatrixShaping.row_join(self, other)
    called by: _sympy_tensor_product, LagrangesMethod.mass_matrix_full, Linearizer._form_permutation_matrices
  L182 MatrixShaping.col_insert(self, pos, other)
    called by: smith_normal_form, Formula._compute_basis, linear_eq_to_matrix
  L558 MatrixShaping.vec(self)
  L527 MatrixShaping.tolist(self)
    called by: Point3D.transform
  L655 MatrixSpecial.diag(kls, *args, **kwargs)
    calls: Dict.get
    called by: diag, MatrixEigen.diagonalize
  L1104 MatrixProperties.is_diagonal(self)
  L1526 MatrixOperations.applyfunc(self, f)
    called by: constant_system
  L1609 MatrixOperations.H(self)
  L1033 MatrixProperties.is_anti_symmetric(self, simplify=True)
  L383 MatrixShaping.reshape(self, rows, cols)
  L275 MatrixShaping.extract(self, rowsList, colsList)
[#6] sympy/physics/quantum/matrixutils.py
  L148 _sympy_tensor_product(*matrices)
    calls: MatrixShaping.col_join, MatrixShaping.row_join, NewMatrix.row_join
  L300 matrix_zeros(m, n, **options)
    calls: _scipy_sparse_zeros, zeros, Dict.get
  L288 _scipy_sparse_zeros(m, n, **options)
    calls: Dict.get, Transform.get
    called by: matrix_zeros
[#7] sympy/matrices/normalforms.py
  L8 smith_normal_form(m, domain=None)
    calls: MatrixShaping.row_insert, MatrixShaping.col_insert, diag
[#8] sympy/matrices/matrices.py
  L2063 MatrixBase._setitem(self, key, value)
    calls: MutableDenseMatrix.copyin_matrix
    called by: MutableDenseMatrix.__setitem__, MutableSparseMatrix.__setitem__
  L3917 MatrixBase.vech(self, diagonal=True, check_symmetry=True)
    calls: MatrixOperations.transpose, zeros
  L785 MatrixReductions.rank(self, iszerofunc=_iszero, simplify=False)
  L890 MatrixSubspaces.columnspace(self, simplify=False)
  L2271 MatrixBase.D(self)
  L3567 MatrixBase.print_nonzero(self, symb='X')
    calls: Plot.append, PygletPlot.append
  L2613 MatrixBase.inv_mod(self, m)
  L2403 MatrixBase.dual(self)
    calls: MatrixProperties.is_symmetric, zeros
  L1021 MatrixEigen.diagonalize(self, reals_only=False, sort=False, normalize=False)
    calls: diag, MatrixSpecial.diag, MatrixEigen.is_diagonalizable
  L3617 MatrixBase.QRdecomposition(self)
    calls: zeros
  L1465 MatrixEigen.left_eigenvects(self, **flags)
    calls: MatrixOperations.transpose
  L1195 MatrixEigen.is_diagonalizable(self, reals_only=False, **kwargs)
    calls: MatrixProperties.is_symmetric, Dict.get
    called by: MatrixEigen.diagonalize
[#9] sympy/physics/mechanics/lagrange.py
  L249 LagrangesMethod.mass_matrix_full(self)
    calls: MatrixShaping.col_join, MatrixShaping.row_join, zeros
[#10] sympy/combinatorics/permutations.py
  L2505 Permutation.get_precedence_matrix(self)
    calls: zeros
  L2576 Permutation.get_adjacency_matrix(self)
    calls: zeros
[#11] sympy/combinatorics/partitions.py
  L579 RGS_generalized(m)
    calls: zeros
[#12] sympy/matrices/sparse.py  ◀ GOLD
  L202 SparseMatrix._eval_inverse(self, **kwargs)  ◀ GOLD
    calls: MatrixProperties.is_symmetric, eye [sympy/matrices/dense.py], eye [sympy/matrices/densetools.py]  ◀ GOLD
  L852 MutableSparseMatrix.__setitem__(self, key, value)  ◀ GOLD
    calls: MatrixBase._setitem  ◀ GOLD
  L1094 MutableSparseMatrix.fill(self, value)  ◀ GOLD
  L759 SparseMatrix.scalar_multiply(self, scalar)  ◀ GOLD
    calls: zeros  ◀ GOLD
  L1009 MutableSparseMatrix.col_op(self, j, f)  ◀ GOLD
    calls: Dict.get, Transform.get  ◀ GOLD
  L1276 MutableSparseMatrix.zip_row_op(self, i, k, f)  ◀ GOLD
    calls: MutableSparseMatrix.row_op  ◀ GOLD
  L504 SparseMatrix.applyfunc(self, f)  ◀ GOLD
    called by: constant_system  ◀ GOLD
  L1215 MutableSparseMatrix.row_op(self, i, f)  ◀ GOLD
    calls: Dict.get, Transform.get  ◀ GOLD
    called by: MutableSparseMatrix.zip_row_op  ◀ GOLD
  L556 SparseMatrix.cholesky(self)  ◀ GOLD
    calls: MatrixProperties.is_symmetric  ◀ GOLD
  [bridge] L1159 MutableSparseMatrix.row_join(self, other)  ◀ GOLD
    called by: _sympy_tensor_product, LagrangesMethod.mass_matrix_full, MatrixShaping.row_join  ◀ GOLD
[#13] sympy/liealgebras/type_e.py
  L231 TypeE.cartan_matrix(self)
    calls: eye [sympy/matrices/dense.py], eye [sympy/matrices/densetools.py]
[#14] sympy/plotting/pygletplot/plot_rotation.py
  L31 get_sphere_mapping(x, y, width, height)
[#15] sympy/solvers/ode.py
  L3657 ode_2nd_power_series_regular(eq, func, order, match)
    calls: _frobenius, Plot.append, PygletPlot.append
  L3782 _frobenius(n, m, p0, q0, p, q, x0, x, c, check=None)
    calls: Plot.append, PygletPlot.append
    called by: ode_2nd_power_series_regular
  L5111 ode_separable(eq, func, order, match)
    calls: Dict.get, Transform.get
[#16] sympy/simplify/hyperexpand.py
  L684 Formula._compute_basis(self, closed_form)
    calls: MatrixShaping.row_insert, MatrixShaping.col_insert, zeros
  L1845 build_hypergeometric_formula(func)
    calls: zeros, Plot.append, PygletPlot.append
[#17] sympy/liealgebras/type_d.py
  L118 TypeD.cartan_matrix(self)
    calls: eye [sympy/matrices/dense.py], eye [sympy/matrices/densetools.py]
[#18] sympy/solvers/solvers.py
  L2461 inv_quick(M)
    calls: zeros
  L2442 det_quick(M, method=None)
[#19] sympy/physics/mechanics/linearize.py
  L108 Linearizer._form_permutation_matrices(self)
    calls: MatrixShaping.row_join, zeros, NewMatrix.row_join
  L172 Linearizer._form_block_matrices(self)
  L222 Linearizer.linearize(self, op_point=None, A_and_B=False, simplify=False)
    calls: MatrixShaping.col_join, MatrixShaping.row_join, zeros
[#20] sympy/polys/solvers.py
  L14 eqs_to_matrix(eqs, ring)
    calls: zeros
[#21] sympy/physics/quantum/spin.py
  L1855 _couple(tp, jcoupling_list)
    calls: Plot.append, PygletPlot.append
    called by: couple
  L1785 couple(expr, jcoupling_list=None)
    calls: _couple
[#22] sympy/solvers/solveset.py
  L1017 linear_eq_to_matrix(equations, *symbols)
    calls: MatrixShaping.row_insert, MatrixShaping.col_insert, Plot.append
[#23] sympy/functions/elementary/trigonometric.py
  L93 _peeloff_pi(arg)
[#24] sympy/plotting/pygletplot/util.py
  L80 billboard_matrix()
  L40 get_direction_vectors()
  L47 get_view_direction_vectors()
[#25] examples/advanced/qft.py
  L39 u(p, r)
    calls: zeros
    called by: main
  L55 v(p, r)
    calls: zeros
    called by: main
  L85 main()
    calls: u, v
[#26] sympy/ntheory/modular.py
  L133 solve_congruence(*remainder_modulus_pairs, **hint)
    calls: Dict.get, Transform.get
[#27] sympy/matrices/expressions/blockmatrix.py
  L437 blockcut(expr, rowsizes, colsizes)
[#28] sympy/polys/subresultants_qq_zz.py
  L224 sylvester(f, g, x, method=1)
    calls: zeros, Plot.append, PygletPlot.append
[#29] sympy/liealgebras/type_b.py
  L121 TypeB.cartan_matrix(self)
    calls: eye [sympy/matrices/dense.py], eye [sympy/matrices/densetools.py]
[#30] sympy/tensor/array/arrayop.py
  L67 tensorcontraction(array, *contraction_axes)
    calls: Plot.append, PygletPlot.append
[#31] sympy/liealgebras/type_a.py
  L118 TypeA.cartan_matrix(self)
    calls: eye [sympy/matrices/dense.py], eye [sympy/matrices/densetools.py]
[#32] sympy/integrals/prde.py
  L311 prde_no_cancel_b_large(b, Q, n, DE)
    calls: MatrixShaping.col_join, MatrixShaping.row_join, zeros
  L346 prde_no_cancel_b_small(b, Q, n, DE)
    calls: MatrixShaping.col_join, MatrixShaping.row_join, zeros
  [bridge] L217 constant_system(A, u, DE)
    calls: MatrixShaping.col_join, MatrixShaping.row_join, MatrixOperations.applyfunc
[#33] sympy/liealgebras/type_c.py
  L118 TypeC.cartan_matrix(self)
    calls: eye [sympy/matrices/dense.py], eye [sympy/matrices/densetools.py]
[#34] sympy/geometry/point.py
  L1262 Point3D.transform(self, matrix)
    calls: MatrixShaping.tolist
[#35] sympy/polys/densebasic.py
  L1780 dmp_apply_pairs(f, g, h, args, u, K)
    calls: Plot.append, PygletPlot.append
[#36] sympy/plotting/plot.py
  [bridge] L220 Plot.append(self, arg)
    called by: TIDS.get_components_with_free_indices, TIDS.free_dum_from_indices, _IndexStructure._free_dum_from_indices
[#37] sympy/plotting/pygletplot/plot.py
  [bridge] L350 PygletPlot.append(self, *args)
    called by: TIDS.get_components_with_free_indices, TIDS.free_dum_from_indices, _IndexStructure._free_dum_from_indices
[#38] sympy/matrices/densetools.py
  [bridge] L149 eye(n, K)
    called by: LagrangesMethod.mass_matrix_full, SparseMatrix._eval_inverse, TypeE.cartan_matrix
[#39] sympy/core/containers.py
  [bridge] L252 Dict.get(self, key, default=None)
    called by: matrix_zeros, SparseMatrix._eval_inverse, ode_2nd_power_series_regular
[#40] sympy/core/rules.py
  [bridge] L63 Transform.get(self, item, default=None)
    called by: matrix_zeros, SparseMatrix._eval_inverse, ode_2nd_power_series_regular
[#41] sympy/holonomic/linearsolver.py
  [bridge] L21 NewMatrix.row_join(self, rhs)
    called by: _sympy_tensor_product, LagrangesMethod.mass_matrix_full, MatrixShaping.row_join
```

## Pure 10k model response

```text
REASONING: The issue describes a change in behavior of `Matrix.hstack` and `Matrix.vstack` in SymPy 1.1 compared to 1.0. This suggests that the change might be related to how these functions handle zero matrices or how they handle the concatenation of matrices with different shapes.

FILES:
sympy/matrices/dense.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Behavior of Matrix hstack and vstack changed in sympy 1.1
In sympy 1.0:
```
import sympy as sy
M1 = sy.Matrix.zeros(0, 0)
M2 = sy.Matrix.zeros(0, 1)
M3 = sy.Matrix.zeros(0, 2)
M4 = sy.Matrix.zeros(0, 3)
sy.Matrix.hstack(M1, M2, M3, M4).shape
```
returns 
`(0, 6)`

Now, same in sympy 1.1:
```
import sympy as sy
M1 = sy.Matrix.zeros(0, 0)
M2 = sy.Matrix.zeros(0, 1)
M3 = sy.Matrix.zeros(0, 2)
M4 = sy.Matrix.zeros(0, 3)
sy.Matrix.hstack(M1, M2, M3, M4).shape
```
returns
`(0, 3)
`
whereas:
```
import sympy as sy
M1 = sy.Matrix.zeros(1, 0)
M2 = sy.Matrix.zeros(1, 1)
M3 = sy.Matrix.zeros(1, 2)
M4 = sy.Matrix.zeros(1, 3)
sy.Matrix.hstack(M1, M2, M3, M4).shape
```
returns
`(1, 6)
`

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
sympy/solvers/diophantine.py
  L2678 diop_general_pythagorean(eq, param=symbols('m', integer=True))
  L1403 cornacchia(a, b, m)
sympy/physics/quantum/cg.py
  L70 Wigner3j.__new__(cls, j1, m1, j2, m2, j3, m3)
  L144 Wigner3j.doit(self, **hints)
  L192 CG.doit(self, **hints)
    overrides: Wigner3j.doit
  L215 CG._latex(self, printer, *args)
    overrides: Wigner3j._latex
  L138 Wigner3j._latex(self, printer, *args)
sympy/tensor/tensor.py
  L700 _IndexStructure.from_indices(*indices)
    calls: _IndexStructure._free_dum_from_indices
  L127 TIDS.get_components_with_free_indices(self)
    calls: Plot.append, PygletPlot.append
  L3799 TensMul.get_free_indices(self)
  L200 TIDS.free_dum_from_indices(*indices)
    calls: Plot.append, PygletPlot.append
  L736 _IndexStructure._free_dum_from_indices(*indices)
    calls: Plot.append, PygletPlot.append
    called by: _IndexStructure.from_indices
  L3773 TensMul.get_indices(self)
  L3959 TensMul.canon_bp(self)
sympy/matrices/dense.py
  L431 MutableDenseMatrix.__setitem__(self, key, value)
    calls: MatrixBase._setitem
  L594 MutableDenseMatrix.copyin_matrix(self, key, value)
    called by: MatrixBase._setitem
  L1083 diag(*values, **kwargs)
    calls: MatrixSpecial.diag
    called by: smith_normal_form, MatrixEigen.diagonalize
  L1345 randMatrix(r, c=None, min=0, max=99, seed=None, symmetric=False, percent=100, prng=None)
    calls: zeros
  [bridge] L1452 zeros(*args, **kwargs)
    called by: smith_normal_form, MatrixBase.vech, LagrangesMethod.mass_matrix_full
  [bridge] L1068 eye(*args, **kwargs)
    called by: LagrangesMethod.mass_matrix_full, SparseMatrix._eval_inverse, TypeE.cartan_matrix
sympy/matrices/common.py
  L510 MatrixShaping.shape(self)
  L1304 MatrixProperties.is_symmetric(self, simplify=True)
    called by: SparseMatrix._eval_inverse, MatrixBase.dual, MatrixEigen.is_diagonalizable
  L1824 MatrixOperations.transpose(self)
    called by: MatrixBase.vech, MatrixEigen.left_eigenvects
  L1398 MatrixProperties.is_upper(self)
  L1221 MatrixProperties.is_lower(self)
  L417 MatrixShaping.row_insert(self, pos, other)
    called by: smith_normal_form, Formula._compute_basis, linear_eq_to_matrix
  L220 MatrixShaping.col_join(self, other)
    called by: _sympy_tensor_product, LagrangesMethod.mass_matrix_full, prde_no_cancel_b_large
  L457 MatrixShaping.row_join(self, other)
    called by: _sympy_tensor_product, LagrangesMethod.mass_matrix_full, Linearizer._form_permutation_matrices
  L182 MatrixShaping.col_insert(self, pos, other)
    called by: smith_normal_form, Formula._compute_basis, linear_eq_to_matrix
  L558 MatrixShaping.vec(self)
  L527 MatrixShaping.tolist(self)
    called by: Point3D.transform
  L655 MatrixSpecial.diag(kls, *args, **kwargs)
    calls: Dict.get
    called by: diag, MatrixEigen.diagonalize
  L1104 MatrixProperties.is_diagonal(self)
  L1526 MatrixOperations.applyfunc(self, f)
    called by: constant_system
  L1609 MatrixOperations.H(self)
  L1033 MatrixProperties.is_anti_symmetric(self, simplify=True)
  L383 MatrixShaping.reshape(self, rows, cols)
  L275 MatrixShaping.extract(self, rowsList, colsList)
sympy/physics/quantum/matrixutils.py
  L148 _sympy_tensor_product(*matrices)
    calls: MatrixShaping.col_join, MatrixShaping.row_join, NewMatrix.row_join
  L300 matrix_zeros(m, n, **options)
    calls: _scipy_sparse_zeros, zeros, Dict.get
  L288 _scipy_sparse_zeros(m, n, **options)
    calls: Dict.get, Transform.get
    called by: matrix_zeros
sympy/matrices/normalforms.py
  L8 smith_normal_form(m, domain=None)
    calls: MatrixShaping.row_insert, MatrixShaping.col_insert, diag
sympy/matrices/matrices.py
  L2063 MatrixBase._setitem(self, key, value)
    calls: MutableDenseMatrix.copyin_matrix
    called by: MutableDenseMatrix.__setitem__, MutableSparseMatrix.__setitem__
  L3917 MatrixBase.vech(self, diagonal=True, check_symmetry=True)
    calls: MatrixOperations.transpose, zeros
  L785 MatrixReductions.rank(self, iszerofunc=_iszero, simplify=False)
  L890 MatrixSubspaces.columnspace(self, simplify=False)
  L2271 MatrixBase.D(self)
  L3567 MatrixBase.print_nonzero(self, symb='X')
    calls: Plot.append, PygletPlot.append
  L2613 MatrixBase.inv_mod(self, m)
  L2403 MatrixBase.dual(self)
    calls: MatrixProperties.is_symmetric, zeros
  L1021 MatrixEigen.diagonalize(self, reals_only=False, sort=False, normalize=False)
    calls: diag, MatrixSpecial.diag, MatrixEigen.is_diagonalizable
  L3617 MatrixBase.QRdecomposition(self)
    calls: zeros
  L1465 MatrixEigen.left_eigenvects(self, **flags)
    calls: MatrixOperations.transpose
  L1195 MatrixEigen.is_diagonalizable(self, reals_only=False, **kwargs)
    calls: MatrixProperties.is_symmetric, Dict.get
    called by: MatrixEigen.diagonalize
sympy/physics/mechanics/lagrange.py
  L249 LagrangesMethod.mass_matrix_full(self)
    calls: MatrixShaping.col_join, MatrixShaping.row_join, zeros
sympy/combinatorics/permutations.py
  L2505 Permutation.get_precedence_matrix(self)
    calls: zeros
  L2576 Permutation.get_adjacency_matrix(self)
    calls: zeros
sympy/combinatorics/partitions.py
  L579 RGS_generalized(m)
    calls: zeros
sympy/matrices/sparse.py
  L202 SparseMatrix._eval_inverse(self, **kwargs)
    calls: MatrixProperties.is_symmetric, eye [sympy/matrices/dense.py], eye [sympy/matrices/densetools.py]
  L852 MutableSparseMatrix.__setitem__(self, key, value)
    calls: MatrixBase._setitem
  L1094 MutableSparseMatrix.fill(self, value)
  L759 SparseMatrix.scalar_multiply(self, scalar)
    calls: zeros
  L1009 MutableSparseMatrix.col_op(self, j, f)
    calls: Dict.get, Transform.get
  L1276 MutableSparseMatrix.zip_row_op(self, i, k, f)
    calls: MutableSparseMatrix.row_op
  L504 SparseMatrix.applyfunc(self, f)
    called by: constant_system
  L1215 MutableSparseMatrix.row_op(self, i, f)
    calls: Dict.get, Transform.get
    called by: MutableSparseMatrix.zip_row_op
  L556 SparseMatrix.cholesky(self)
    calls: MatrixProperties.is_symmetric
  [bridge] L1159 MutableSparseMatrix.row_join(self, other)
    called by: _sympy_tensor_product, LagrangesMethod.mass_matrix_full, MatrixShaping.row_join
sympy/liealgebras/type_e.py
  L231 TypeE.cartan_matrix(self)
    calls: eye [sympy/matrices/dense.py], eye [sympy/matrices/densetools.py]
sympy/plotting/pygletplot/plot_rotation.py
  L31 get_sphere_mapping(x, y, width, height)
sympy/solvers/ode.py
  L3657 ode_2nd_power_series_regular(eq, func, order, match)
    calls: _frobenius, Plot.append, PygletPlot.append
  L3782 _frobenius(n, m, p0, q0, p, q, x0, x, c, check=None)
    calls: Plot.append, PygletPlot.append
    called by: ode_2nd_power_series_regular
  L5111 ode_separable(eq, func, order, match)
    calls: Dict.get, Transform.get
sympy/simplify/hyperexpand.py
  L684 Formula._compute_basis(self, closed_form)
    calls: MatrixShaping.row_insert, MatrixShaping.col_insert, zeros
  L1845 build_hypergeometric_formula(func)
    calls: zeros, Plot.append, PygletPlot.append
sympy/liealgebras/type_d.py
  L118 TypeD.cartan_matrix(self)
    calls: eye [sympy/matrices/dense.py], eye [sympy/matrices/densetools.py]
sympy/solvers/solvers.py
  L2461 inv_quick(M)
    calls: zeros
  L2442 det_quick(M, method=None)
sympy/physics/mechanics/linearize.py
  L108 Linearizer._form_permutation_matrices(self)
    calls: MatrixShaping.row_join, zeros, NewMatrix.row_join
  L172 Linearizer._form_block_matrices(self)
  L222 Linearizer.linearize(self, op_point=None, A_and_B=False, simplify=False)
    calls: MatrixShaping.col_join, MatrixShaping.row_join, zeros
sympy/polys/solvers.py
  L14 eqs_to_matrix(eqs, ring)
    calls: zeros
sympy/physics/quantum/spin.py
  L1855 _couple(tp, jcoupling_list)
    calls: Plot.append, PygletPlot.append
    called by: couple
  L1785 couple(expr, jcoupling_list=None)
    calls: _couple
sympy/solvers/solveset.py
  L1017 linear_eq_to_matrix(equations, *symbols)
    calls: MatrixShaping.row_insert, MatrixShaping.col_insert, Plot.append
sympy/functions/elementary/trigonometric.py
  L93 _peeloff_pi(arg)
sympy/plotting/pygletplot/util.py
  L80 billboard_matrix()
  L40 get_direction_vectors()
  L47 get_view_direction_vectors()
examples/advanced/qft.py
  L39 u(p, r)
    calls: zeros
    called by: main
  L55 v(p, r)
    calls: zeros
    called by: main
  L85 main()
    calls: u, v
sympy/ntheory/modular.py
  L133 solve_congruence(*remainder_modulus_pairs, **hint)
    calls: Dict.get, Transform.get
sympy/matrices/expressions/blockmatrix.py
  L437 blockcut(expr, rowsizes, colsizes)
sympy/polys/subresultants_qq_zz.py
  L224 sylvester(f, g, x, method=1)
    calls: zeros, Plot.append, PygletPlot.append
sympy/liealgebras/type_b.py
  L121 TypeB.cartan_matrix(self)
    calls: eye [sympy/matrices/dense.py], eye [sympy/matrices/densetools.py]
sympy/tensor/array/arrayop.py
  L67 tensorcontraction(array, *contraction_axes)
    calls: Plot.append, PygletPlot.append
sympy/liealgebras/type_a.py
  L118 TypeA.cartan_matrix(self)
    calls: eye [sympy/matrices/dense.py], eye [sympy/matrices/densetools.py]
sympy/integrals/prde.py
  L311 prde_no_cancel_b_large(b, Q, n, DE)
    calls: MatrixShaping.col_join, MatrixShaping.row_join, zeros
  L346 prde_no_cancel_b_small(b, Q, n, DE)
    calls: MatrixShaping.col_join, MatrixShaping.row_join, zeros
  [bridge] L217 constant_system(A, u, DE)
    calls: MatrixShaping.col_join, MatrixShaping.row_join, MatrixOperations.applyfunc
sympy/liealgebras/type_c.py
  L118 TypeC.cartan_matrix(self)
    calls: eye [sympy/matrices/dense.py], eye [sympy/matrices/densetools.py]
sympy/geometry/point.py
  L1262 Point3D.transform(self, matrix)
    calls: MatrixShaping.tolist
sympy/polys/densebasic.py
  L1780 dmp_apply_pairs(f, g, h, args, u, K)
    calls: Plot.append, PygletPlot.append
sympy/plotting/plot.py
  [bridge] L220 Plot.append(self, arg)
    called by: TIDS.get_components_with_free_indices, TIDS.free_dum_from_indices, _IndexStructure._free_dum_from_indices
sympy/plotting/pygletplot/plot.py
  [bridge] L350 PygletPlot.append(self, *args)
    called by: TIDS.get_components_with_free_indices, TIDS.free_dum_from_indices, _IndexStructure._free_dum_from_indices
sympy/matrices/densetools.py
  [bridge] L149 eye(n, K)
    called by: LagrangesMethod.mass_matrix_full, SparseMatrix._eval_inverse, TypeE.cartan_matrix
sympy/core/containers.py
  [bridge] L252 Dict.get(self, key, default=None)
    called by: matrix_zeros, SparseMatrix._eval_inverse, ode_2nd_power_series_regular
sympy/core/rules.py
  [bridge] L63 Transform.get(self, item, default=None)
    called by: matrix_zeros, SparseMatrix._eval_inverse, ode_2nd_power_series_regular
sympy/holonomic/linearsolver.py
  [bridge] L21 NewMatrix.row_join(self, rhs)
    called by: _sympy_tensor_product, LagrangesMethod.mass_matrix_full, MatrixShaping.row_join
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
