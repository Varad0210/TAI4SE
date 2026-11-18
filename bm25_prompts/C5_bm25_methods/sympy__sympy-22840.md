# sympy__sympy-22840 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `sympy/simplify/cse_main.py` |
| Gold in BM25 view | ✅ #4 of 48 files |
| View tokens | 2237 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `sympy/simplify/cse_main.py` |
| SWE-agent `none` | ✅ | submitted | 5 | `sympy/simplify/cse_main.py` |
| SWE-agent `mask` | ✅ | submitted | 5 | `sympy/simplify/cse_main.py` |
| SWE-agent `custom` | ✅ | submitted | 5 | `sympy/simplify/cse_main.py` |

## Issue

````text
cse() has strange behaviour for MatrixSymbol indexing
Example: 
```python
import sympy as sp
from pprint import pprint


def sub_in_matrixsymbols(exp, matrices):
    for matrix in matrices:
        for i in range(matrix.shape[0]):
            for j in range(matrix.shape[1]):
                name = "%s_%d_%d" % (matrix.name, i, j)
                sym = sp.symbols(name)
                exp = exp.subs(sym, matrix[i, j])
    return exp


def t44(name):
    return sp.Matrix(4, 4, lambda i, j: sp.symbols('%s_%d_%d' % (name, i, j)))


# Construct matrices of symbols that work with our
# expressions. (MatrixSymbols does not.)
a = t44("a")
b = t44("b")

# Set up expression. This is a just a simple example.
e = a * b

# Put in matrixsymbols. (Gives array-input in codegen.)
e2 = sub_in_matrixsymbols(e, [sp.MatrixSymbol("a", 4, 4), sp.MatrixSymbol("b", 4, 4)])
cse_subs, cse_reduced = sp.cse(e2)
pprint((cse_subs, cse_reduced))

# Codegen, etc..
print "\nccode:"
for sym, expr in cse_subs:
    constants, not_c, c_expr = sympy.printing.ccode(
        expr,
        human=False,
        assign_to=sympy.printing.ccode(sym),
    )
    assert not constants, constants
    assert not not_c, not_c
    print "%s\n" % c_expr

```

This gives the following output:

```
([(x0, a),
  (x1, x0[0, 0]),
  (x2, b),
  (x3, x2[0, 0]),
  (x4, x0[0, 1]),
  (x5, x2[1, 0]),
  (x6, x0[0, 2]),
  (x7, x2[2, 0]),
  (x8, x0[0, 3]),
  (x9, x2[3, 0]),
  (x10, x2[0, 1]),
  (x11, x2[1, 1]),
  (x12, x2[2, 1]),
  (x13, x2[3, 1]),
  (x14, x2[0, 2]),
  (x15, x2[1, 2]),
  (x16, x2[2, 2]),
  (x17, x2[3, 2]),
  (x18, x2[0, 3]),
  (x19, x2[1, 3]),
  (x20, x2[2, 3]),
  (x21, x2[3, 3]),
  (x22, x0[1, 0]),
  (x23, x0[1, 1]),
  (x24, x0[1, 2]),
  (x25, x0[1, 3]),
  (x26, x0[2, 0]),
  (x27, x0[2, 1]),
  (x28, x0[2, 2]),
  (x29, x0[2, 3]),
  (x30, x0[3, 0]),
  (x31, x0[3, 1]),
  (x32, x0[3, 2]),
  (x33, x0[3, 3])],
 [Matrix([
[    x1*x3 + x4*x5 + x6*x7 + x8*x9,     x1*x10 + x11*x4 + x12*x6 + x13*x8,     x1*x14 + x15*x4 + x16*x6 + x17*x8,     x1*x18 + x19*x4 + x20*x6 + x21*x8],
[x22*x3 + x23*x5 + x24*x7 + x25*x9, x10*x22 + x11*x23 + x12*x24 + x13*x25, x14*x22 + x15*x23 + x16*x24 + x17*x25, x18*x22 + x19*x23 + x20*x24 + x21*x25],
[x26*x3 + x27*x5 + x28*x7 + x29*x9, x10*x26 + x11*x27 + x12*x28 + x13*x29, x14*x26 + x15*x27 + x16*x28 + x17*x29, x18*x26 + x19*x27 + x20*x28 + x21*x29],
[x3*x30 + x31*x5 + x32*x7 + x33*x9, x10*x30 + x11*x31 + x12*x32 + x13*x33, x14*x30 + x15*x31 + x16*x32 + x17*x33, x18*x30 + x19*x31 + x20*x32 + x21*x33]])])

ccode:
x0[0] = a[0];
x0[1] = a[1];
x0[2] = a[2];
x0[3] = a[3];
x0[4] = a[4];
x0[5] = a[5];
x0[6] = a[6];
x0[7] = a[7];
x0[8] = a[8];
x0[9] = a[9];
x0[10] = a[10];
x0[11] = a[11];
x0[12] = a[12];
x0[13] = a[13];
x0[14] = a[14];
x0[15] = a[15];
x1 = x0[0];
x2[0] = b[0];
x2[1] = b[1];
x2[2] = b[2];
x2[3] = b[3];
x2[4] = b[4];
x2[5] = b[5];
x2[6] = b[6];
x2[7] = b[7];
x2[8] = b[8];
x2[9] = b[9];
x2[10] = b[10];
x2[11] = b[11];
x2[12] = b[12];
x2[13] = b[13];
x2[14] = b[14];
x2[15] = b[15];
x3 = x2[0];
x4 = x0[1];
x5 = x2[4];
x6 = x0[2];
x7 = x2[8];
x8 = x0[3];
x9 = x2[12];
x10 = x2[1];
x11 = x2[5];
x12 = x2[9];
x13 = x2[13];
x14 = x2[2];
x15 = x2[6];
x16 = x2[10];
x17 = x2[14];
x18 = x2[3];
x19 = x2[7];
x20 = x2[11];
x21 = x2[15];
x22 = x0[4];
x23 = x0[5];
x24 = x0[6];
x25 = x0[7];
x26 = x0[8];
x27 = x0[9];
x28 = x0[10];
x29 = x0[11];
x30 = x0[12];
x31 = x0[13];
x32 = x0[14];
x33 = x0[15];
```

`x0` and `x2` are just copies of the matrices `a` and `b`, respectively.

````

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] sympy/combinatorics/generators.py
  L98 rubik_cube_generators()
[#2] sympy/polys/benchmarks/bench_solvers.py
  L513 sol_10x8()
  L499 eqs_10x8()
  L460 sol_189x49()
  L267 eqs_189x49()
[#3] sympy/functions/elementary/trigonometric.py
  L763 cos._eval_rewrite_as_sqrt(self, arg, **kwargs)
  L3064 asec._eval_as_leading_term(self, x, logx=None, cdir=0)
  L2463 acos._eval_as_leading_term(self, x, logx=None, cdir=0)
  L2886 acot._eval_as_leading_term(self, x, logx=None, cdir=0)
  L3237 acsc._eval_as_leading_term(self, x, logx=None, cdir=0)
  L935 cos._eval_as_leading_term(self, x, logx=None, cdir=0)
  L2259 asin._eval_as_leading_term(self, x, logx=None, cdir=0)
  L2689 atan._eval_as_leading_term(self, x, logx=None, cdir=0)
[#4] sympy/simplify/cse_main.py  ◀ GOLD
  L90 cse_release_variables(r, e)  ◀ GOLD
  L64 cse_separate(r, e)  ◀ GOLD
  L695 cse(exprs, symbols=None, optimizations=None, postprocess=None, order='canonical', ignore=(), list=True)  ◀ GOLD
[#5] sympy/solvers/solvers.py
  L2771 nsolve(*args, dict=False, **kwargs)
[#6] sympy/vector/coordsysrect.py
  L380 CoordSys3D._calculate_lame_coeff(equations)
  L272 CoordSys3D._check_orthogonality(equations)
  L337 CoordSys3D._calculate_inv_trans_equations(self)
  L41 CoordSys3D.__new__(cls, name, transformation=None, parent=None, location=None, rotation_matrix=None, vector_names=None, variable_names=None)
[#7] sympy/geometry/polygon.py
  L346 Polygon.centroid(self)
  L381 Polygon.second_moment_of_area(self, point=None)
  L2659 Triangle.excenters(self)
  L162 Polygon.area(self)
[#8] sympy/series/series.py
  L4 series(expr, x=None, x0=0, n=6, dir='+')
[#9] sympy/stats/joint_rv_types.py
  L818 Multinomial(syms, n, *p)
  L891 NegativeMultinomial(syms, k0, *p)
[#10] sympy/combinatorics/polyhedron.py
  L600 _pgroup_calcs()
  L34 Polyhedron.__new__(cls, corners, faces=(), pgroup=())
[#11] sympy/integrals/rubi/rules/integrand_simplification.py
  L148 integrand_simplification()
[#12] sympy/core/symbol.py
  L562 symbols(names, *, cls=Symbol, **args)
[#13] sympy/ntheory/elliptic_curve.py
  L310 EllipticCurvePoint.__add__(self, p)
[#14] sympy/integrals/intpoly.py
  L316 polygon_integrate(facet, hp_param, index, facets, vertices, expr, degree)
  L1161 intersection(geom_1, geom_2, intersection_type)
  L653 left_integral3D(facets, index, expr, vertices, hp_param, degree)
  L556 integration_reduction_dynamic(facets, index, a, b, expr, degree, dims, x_index, y_index, max_index, x0, monomial_values, monom_index, vertices=None, hp_param=None)
  L499 left_integral2D(m, index, facets, x0, expr, gens)
  L398 lineseg_integrate(polygon, index, line_seg, expr, degree)
  L368 distance_to_side(point, line_seg, A)
[#15] sympy/calculus/finite_diff.py
  L30 finite_diff_weights(order, x_list, x0=S.One)
  L197 apply_finite_diff(order, x_list, y_list, x0=S.Zero)
  L284 _as_finite_diff(derivative, points=1, x0=None, wrt=None)
[#16] sympy/series/residues.py
  L13 residue(expr, x, x0)
[#17] sympy/solvers/diophantine/diophantine.py
  L3648 sum_of_three_squares(n)
  L1788 base_solution_linear(c, a, b, t=None)
[#18] sympy/functions/special/beta_functions.py
  L8 betainc_mpmath_fix(a, b, x1, x2, reg=0)
  L225 betainc.fdiff(self, argindex)
  L338 betainc_regularized.fdiff(self, argindex)
  L356 betainc_regularized._eval_rewrite_as_Integral(self, a, b, x1, x2, **kwargs)
  L363 betainc_regularized._eval_rewrite_as_hyper(self, a, b, x1, x2, **kwargs)
  L251 betainc._eval_rewrite_as_hyper(self, a, b, x1, x2, **kwargs)
  L332 betainc_regularized.__new__(cls, a, b, x1, x2)
  L246 betainc._eval_rewrite_as_Integral(self, a, b, x1, x2, **kwargs)
[#19] sympy/core/expr.py
  L2830 Expr.series(self, x=None, x0=0, n=6, dir='+', logx=None, cdir=0)
  L3295 Expr.nseries(self, x=None, x0=0, n=6, dir='+', logx=None, cdir=0)
[#20] sympy/solvers/ode/ode.py
  L710 solve_ics(sols, funcs, constants, ics)
  L2423 ode_2nd_power_series_regular(eq, func, order, match)
[#21] sympy/ntheory/generate.py
  L875 cycle_length(f, x0, nmax=None, values=False)
[#22] sympy/polys/matrices/sdm.py
  L733 SDM.hstack(A, *B)
  L770 SDM.vstack(A, *B)
[#23] sympy/holonomic/holonomic.py
  L2165 from_hyper(func, x0=0, evalf=False)
  L1653 HolonomicFunction.series(self, n=6, coefficient=False, order=True, _recur=None)
  L2239 from_meijerg(func, x0=0, evalf=False, initcond=True, domain=QQ)
  L2327 expr_to_holonomic(func, x=None, x0=0, y0=None, lenics=None, domain=None, initcond=True)
  L1785 HolonomicFunction.evalf(self, points, method='RK4', h=0.05, derivatives=False)
  L1891 HolonomicFunction.to_hyper(self, as_list=False, _recur=None)
[#24] sympy/integrals/rubi/utility_function.py
  L6821 _ExpandIntegrand()
  L5989 _FixSimplify()
[#25] sympy/combinatorics/pc_groups.py
  L179 Collector.subword_index(self, word, w)
  L269 Collector.collected_word(self, word)
  L82 Collector.minimal_uncollected_subword(self, word)
[#26] sympy/series/formal.py
  L1788 fps(f, x=None, x0=0, dir=1, hyper=True, order=4, rational=True, full=False)
  L1090 FormalPowerSeries.truncate(self, n=6)
[#27] sympy/polys/specialpolys.py
  L315 _f_4()
[#28] sympy/algebras/quaternion.py
  L683 Quaternion.to_rotation_matrix(self, v=None)
  L264 Quaternion.mul(self, other)
[#29] examples/advanced/gibbs_phenomenon.py
  L103 msolve(f, x)
[#30] examples/advanced/pyglet_plotting.py
  L16 main()
[#31] sympy/discrete/transforms.py
  L275 fwht(seq)
[#32] sympy/simplify/hyperexpand.py
  L387 add_meijerg_formulae(formulae)
[#33] sympy/simplify/sqrtdenest.py
  L464 sqrt_biquadratic_denest(expr, a, b, r, d2)
[#34] sympy/integrals/meijerint.py
  L990 _check_antecedents(g1, g2, x)
[#35] sympy/stats/crv_types.py
  L739 Cauchy(name, x0, gamma)
[#36] sympy/geometry/plane.py
  L145 Plane.arbitrary_point(self, u=None, v=None)
[#37] sympy/simplify/simplify.py
  L933 product_mul(self, other, method=0)
[#38] sympy/printing/glsl.py
  L346 glsl_code(expr, assign_to=None, **settings)
[#39] sympy/combinatorics/testutil.py
  L280 graph_certificate(gr)
[#40] sympy/holonomic/numerical.py
  L46 _euler(red, x0, x1, y0, a)
[#41] sympy/codegen/numpy_nodes.py
  L8 _logaddexp(x1, x2, *, evaluate=True)
  L24 _logaddexp2(x1, x2, *, evaluate=True)
  L56 logaddexp._eval_rewrite_as_log(self, x1, x2, **kwargs)
  L98 logaddexp2._eval_rewrite_as_log(self, x1, x2, **kwargs)
[#42] sympy/polys/polyquinticconst.py
  L94 PolyQuintic.o(self)
[#43] sympy/simplify/fu.py
  L1104 TRmorrie(rv)
[#44] sympy/parsing/latex/_antlr/latexparser.py
  L19 serializedATN()
[#45] sympy/functions/elementary/exponential.py
  L1045 log._eval_as_leading_term(self, x, logx=None, cdir=0)
[#46] sympy/parsing/autolev/_antlr/autolevparser.py
  L13 serializedATN()
[#47] sympy/polys/polyroots.py
  L184 _roots_quartic_euler(p, q, r, a)
[#48] sympy/utilities/iterables.py
  L132 reshape(seq, how)
```

## Pure 10k model response

```text
REASONING: The issue involves the `cse()` function in `sympy/simplify/cse_main.py`, which is responsible for common subexpression elimination. The problem arises when `cse()` processes `MatrixSymbol` objects, leading to unnecessary copies of the matrices being created. This is because `cse()` does not handle `MatrixSymbol` indexing correctly, resulting in redundant substitutions.

FILES:
sympy/simplify/cse_main.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
cse() has strange behaviour for MatrixSymbol indexing
Example: 
```python
import sympy as sp
from pprint import pprint


def sub_in_matrixsymbols(exp, matrices):
    for matrix in matrices:
        for i in range(matrix.shape[0]):
            for j in range(matrix.shape[1]):
                name = "%s_%d_%d" % (matrix.name, i, j)
                sym = sp.symbols(name)
                exp = exp.subs(sym, matrix[i, j])
    return exp


def t44(name):
    return sp.Matrix(4, 4, lambda i, j: sp.symbols('%s_%d_%d' % (name, i, j)))


# Construct matrices of symbols that work with our
# expressions. (MatrixSymbols does not.)
a = t44("a")
b = t44("b")

# Set up expression. This is a just a simple example.
e = a * b

# Put in matrixsymbols. (Gives array-input in codegen.)
e2 = sub_in_matrixsymbols(e, [sp.MatrixSymbol("a", 4, 4), sp.MatrixSymbol("b", 4, 4)])
cse_subs, cse_reduced = sp.cse(e2)
pprint((cse_subs, cse_reduced))

# Codegen, etc..
print "\nccode:"
for sym, expr in cse_subs:
    constants, not_c, c_expr = sympy.printing.ccode(
        expr,
        human=False,
        assign_to=sympy.printing.ccode(sym),
    )
    assert not constants, constants
    assert not not_c, not_c
    print "%s\n" % c_expr

```

This gives the following output:

```
([(x0, a),
  (x1, x0[0, 0]),
  (x2, b),
  (x3, x2[0, 0]),
  (x4, x0[0, 1]),
  (x5, x2[1, 0]),
  (x6, x0[0, 2]),
  (x7, x2[2, 0]),
  (x8, x0[0, 3]),
  (x9, x2[3, 0]),
  (x10, x2[0, 1]),
  (x11, x2[1, 1]),
  (x12, x2[2, 1]),
  (x13, x2[3, 1]),
  (x14, x2[0, 2]),
  (x15, x2[1, 2]),
  (x16, x2[2, 2]),
  (x17, x2[3, 2]),
  (x18, x2[0, 3]),
  (x19, x2[1, 3]),
  (x20, x2[2, 3]),
  (x21, x2[3, 3]),
  (x22, x0[1, 0]),
  (x23, x0[1, 1]),
  (x24, x0[1, 2]),
  (x25, x0[1, 3]),
  (x26, x0[2, 0]),
  (x27, x0[2, 1]),
  (x28, x0[2, 2]),
  (x29, x0[2, 3]),
  (x30, x0[3, 0]),
  (x31, x0[3, 1]),
  (x32, x0[3, 2]),
  (x33, x0[3, 3])],
 [Matrix([
[    x1*x3 + x4*x5 + x6*x7 + x8*x9,     x1*x10 + x11*x4 + x12*x6 + x13*x8,     x1*x14 + x15*x4 + x16*x6 + x17*x8,     x1*x18 + x19*x4 + x20*x6 + x21*x8],
[x22*x3 + x23*x5 + x24*x7 + x25*x9, x10*x22 + x11*x23 + x12*x24 + x13*x25, x14*x22 + x15*x23 + x16*x24 + x17*x25, x18*x22 + x19*x23 + x20*x24 + x21*x25],
[x26*x3 + x27*x5 + x28*x7 + x29*x9, x10*x26 + x11*x27 + x12*x28 + x13*x29, x14*x26 + x15*x27 + x16*x28 + x17*x29, x18*x26 + x19*x27 + x20*x28 + x21*x29],
[x3*x30 + x31*x5 + x32*x7 + x33*x9, x10*x30 + x11*x31 + x12*x32 + x13*x33, x14*x30 + x15*x31 + x16*x32 + x17*x33, x18*x30 + x19*x31 + x20*x32 + x21*x33]])])

ccode:
x0[0] = a[0];
x0[1] = a[1];
x0[2] = a[2];
x0[3] = a[3];
x0[4] = a[4];
x0[5] = a[5];
x0[6] = a[6];
x0[7] = a[7];
x0[8] = a[8];
x0[9] = a[9];
x0[10] = a[10];
x0[11] = a[11];
x0[12] = a[12];
x0[13] = a[13];
x0[14] = a[14];
x0[15] = a[15];
x1 = x0[0];
x2[0] = b[0];
x2[1] = b[1];
x2[2] = b[2];
x2[3] = b[3];
x2[4] = b[4];
x2[5] = b[5];
x2[6] = b[6];
x2[7] = b[7];
x2[8] = b[8];
x2[9] = b[9];
x2[10] = b[10];
x2[11] = b[11];
x2[12] = b[12];
x2[13] = b[13];
x2[14] = b[14];
x2[15] = b[15];
x3 = x2[0];
x4 = x0[1];
x5 = x2[4];
x6 = x0[2];
x7 = x2[8];
x8 = x0[3];
x9 = x2[12];
x10 = x2[1];
x11 = x2[5];
x12 = x2[9];
x13 = x2[13];
x14 = x2[2];
x15 = x2[6];
x16 = x2[10];
x17 = x2[14];
x18 = x2[3];
x19 = x2[7];
x20 = x2[11];
x21 = x2[15];
x22 = x0[4];
x23 = x0[5];
x24 = x0[6];
x25 = x0[7];
x26 = x0[8];
x27 = x0[9];
x28 = x0[10];
x29 = x0[11];
x30 = x0[12];
x31 = x0[13];
x32 = x0[14];
x33 = x0[15];
```

`x0` and `x2` are just copies of the matrices `a` and `b`, respectively.

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
sympy/combinatorics/generators.py
  L98 rubik_cube_generators()
sympy/polys/benchmarks/bench_solvers.py
  L513 sol_10x8()
  L499 eqs_10x8()
  L460 sol_189x49()
  L267 eqs_189x49()
sympy/functions/elementary/trigonometric.py
  L763 cos._eval_rewrite_as_sqrt(self, arg, **kwargs)
  L3064 asec._eval_as_leading_term(self, x, logx=None, cdir=0)
  L2463 acos._eval_as_leading_term(self, x, logx=None, cdir=0)
  L2886 acot._eval_as_leading_term(self, x, logx=None, cdir=0)
  L3237 acsc._eval_as_leading_term(self, x, logx=None, cdir=0)
  L935 cos._eval_as_leading_term(self, x, logx=None, cdir=0)
  L2259 asin._eval_as_leading_term(self, x, logx=None, cdir=0)
  L2689 atan._eval_as_leading_term(self, x, logx=None, cdir=0)
sympy/simplify/cse_main.py
  L90 cse_release_variables(r, e)
  L64 cse_separate(r, e)
  L695 cse(exprs, symbols=None, optimizations=None, postprocess=None, order='canonical', ignore=(), list=True)
sympy/solvers/solvers.py
  L2771 nsolve(*args, dict=False, **kwargs)
sympy/vector/coordsysrect.py
  L380 CoordSys3D._calculate_lame_coeff(equations)
  L272 CoordSys3D._check_orthogonality(equations)
  L337 CoordSys3D._calculate_inv_trans_equations(self)
  L41 CoordSys3D.__new__(cls, name, transformation=None, parent=None, location=None, rotation_matrix=None, vector_names=None, variable_names=None)
sympy/geometry/polygon.py
  L346 Polygon.centroid(self)
  L381 Polygon.second_moment_of_area(self, point=None)
  L2659 Triangle.excenters(self)
  L162 Polygon.area(self)
sympy/series/series.py
  L4 series(expr, x=None, x0=0, n=6, dir='+')
sympy/stats/joint_rv_types.py
  L818 Multinomial(syms, n, *p)
  L891 NegativeMultinomial(syms, k0, *p)
sympy/combinatorics/polyhedron.py
  L600 _pgroup_calcs()
  L34 Polyhedron.__new__(cls, corners, faces=(), pgroup=())
sympy/integrals/rubi/rules/integrand_simplification.py
  L148 integrand_simplification()
sympy/core/symbol.py
  L562 symbols(names, *, cls=Symbol, **args)
sympy/ntheory/elliptic_curve.py
  L310 EllipticCurvePoint.__add__(self, p)
sympy/integrals/intpoly.py
  L316 polygon_integrate(facet, hp_param, index, facets, vertices, expr, degree)
  L1161 intersection(geom_1, geom_2, intersection_type)
  L653 left_integral3D(facets, index, expr, vertices, hp_param, degree)
  L556 integration_reduction_dynamic(facets, index, a, b, expr, degree, dims, x_index, y_index, max_index, x0, monomial_values, monom_index, vertices=None, hp_param=None)
  L499 left_integral2D(m, index, facets, x0, expr, gens)
  L398 lineseg_integrate(polygon, index, line_seg, expr, degree)
  L368 distance_to_side(point, line_seg, A)
sympy/calculus/finite_diff.py
  L30 finite_diff_weights(order, x_list, x0=S.One)
  L197 apply_finite_diff(order, x_list, y_list, x0=S.Zero)
  L284 _as_finite_diff(derivative, points=1, x0=None, wrt=None)
sympy/series/residues.py
  L13 residue(expr, x, x0)
sympy/solvers/diophantine/diophantine.py
  L3648 sum_of_three_squares(n)
  L1788 base_solution_linear(c, a, b, t=None)
sympy/functions/special/beta_functions.py
  L8 betainc_mpmath_fix(a, b, x1, x2, reg=0)
  L225 betainc.fdiff(self, argindex)
  L338 betainc_regularized.fdiff(self, argindex)
  L356 betainc_regularized._eval_rewrite_as_Integral(self, a, b, x1, x2, **kwargs)
  L363 betainc_regularized._eval_rewrite_as_hyper(self, a, b, x1, x2, **kwargs)
  L251 betainc._eval_rewrite_as_hyper(self, a, b, x1, x2, **kwargs)
  L332 betainc_regularized.__new__(cls, a, b, x1, x2)
  L246 betainc._eval_rewrite_as_Integral(self, a, b, x1, x2, **kwargs)
sympy/core/expr.py
  L2830 Expr.series(self, x=None, x0=0, n=6, dir='+', logx=None, cdir=0)
  L3295 Expr.nseries(self, x=None, x0=0, n=6, dir='+', logx=None, cdir=0)
sympy/solvers/ode/ode.py
  L710 solve_ics(sols, funcs, constants, ics)
  L2423 ode_2nd_power_series_regular(eq, func, order, match)
sympy/ntheory/generate.py
  L875 cycle_length(f, x0, nmax=None, values=False)
sympy/polys/matrices/sdm.py
  L733 SDM.hstack(A, *B)
  L770 SDM.vstack(A, *B)
sympy/holonomic/holonomic.py
  L2165 from_hyper(func, x0=0, evalf=False)
  L1653 HolonomicFunction.series(self, n=6, coefficient=False, order=True, _recur=None)
  L2239 from_meijerg(func, x0=0, evalf=False, initcond=True, domain=QQ)
  L2327 expr_to_holonomic(func, x=None, x0=0, y0=None, lenics=None, domain=None, initcond=True)
  L1785 HolonomicFunction.evalf(self, points, method='RK4', h=0.05, derivatives=False)
  L1891 HolonomicFunction.to_hyper(self, as_list=False, _recur=None)
sympy/integrals/rubi/utility_function.py
  L6821 _ExpandIntegrand()
  L5989 _FixSimplify()
sympy/combinatorics/pc_groups.py
  L179 Collector.subword_index(self, word, w)
  L269 Collector.collected_word(self, word)
  L82 Collector.minimal_uncollected_subword(self, word)
sympy/series/formal.py
  L1788 fps(f, x=None, x0=0, dir=1, hyper=True, order=4, rational=True, full=False)
  L1090 FormalPowerSeries.truncate(self, n=6)
sympy/polys/specialpolys.py
  L315 _f_4()
sympy/algebras/quaternion.py
  L683 Quaternion.to_rotation_matrix(self, v=None)
  L264 Quaternion.mul(self, other)
examples/advanced/gibbs_phenomenon.py
  L103 msolve(f, x)
examples/advanced/pyglet_plotting.py
  L16 main()
sympy/discrete/transforms.py
  L275 fwht(seq)
sympy/simplify/hyperexpand.py
  L387 add_meijerg_formulae(formulae)
sympy/simplify/sqrtdenest.py
  L464 sqrt_biquadratic_denest(expr, a, b, r, d2)
sympy/integrals/meijerint.py
  L990 _check_antecedents(g1, g2, x)
sympy/stats/crv_types.py
  L739 Cauchy(name, x0, gamma)
sympy/geometry/plane.py
  L145 Plane.arbitrary_point(self, u=None, v=None)
sympy/simplify/simplify.py
  L933 product_mul(self, other, method=0)
sympy/printing/glsl.py
  L346 glsl_code(expr, assign_to=None, **settings)
sympy/combinatorics/testutil.py
  L280 graph_certificate(gr)
sympy/holonomic/numerical.py
  L46 _euler(red, x0, x1, y0, a)
sympy/codegen/numpy_nodes.py
  L8 _logaddexp(x1, x2, *, evaluate=True)
  L24 _logaddexp2(x1, x2, *, evaluate=True)
  L56 logaddexp._eval_rewrite_as_log(self, x1, x2, **kwargs)
  L98 logaddexp2._eval_rewrite_as_log(self, x1, x2, **kwargs)
sympy/polys/polyquinticconst.py
  L94 PolyQuintic.o(self)
sympy/simplify/fu.py
  L1104 TRmorrie(rv)
sympy/parsing/latex/_antlr/latexparser.py
  L19 serializedATN()
sympy/functions/elementary/exponential.py
  L1045 log._eval_as_leading_term(self, x, logx=None, cdir=0)
sympy/parsing/autolev/_antlr/autolevparser.py
  L13 serializedATN()
sympy/polys/polyroots.py
  L184 _roots_quartic_euler(p, q, r, a)
sympy/utilities/iterables.py
  L132 reshape(seq, how)
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
