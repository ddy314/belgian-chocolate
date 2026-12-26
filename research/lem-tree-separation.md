---
id: L-TREE-SEPARATION
status: proved
statement: "The squared threshold of any ordered m-leaf tree satisfies an integer polynomial of degree and coefficient bit size 2^O(m). An explicit bound separates any two unequal squared tree values by at least 2^(−2^O(m)). The separating precision can be computed from m alone."
requires: [T-TREE-FACTORS, D-FIBERS, L-VARIATION]
---

# An algebraic separation bound for trees

[Fixed orders](main-fixed-order.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [D-FIBERS](def-three-fibers.md) · [L-VARIATION](lem-variation.md)

A direct product over roots in a coefficient identity gives
high total degree. Instead we represent the **logarithmic
derivative** using the different multiplicities. This makes
both the degree and the number of variables small enough for
an elementary height estimate.

## A square quadratic system

For a tree with $m\ge2$ leaves use the
[ordered factors](thm-tree-factors.md#the-rule). Write
$K=kK_0$, $L=u^qL_0$, with $H,K_0,L_0$ monic, and put
$T=\delta^2$. For each of the three monic polynomials $P$
use one monic polynomial $A_j$ per multiplicity $j$ in that
color, the product of $u+a$ over the **distinct** parameters
of that multiplicity. Empty products equal one. Write
$r_j=\deg A_j$, $d=\deg P=\sum j r_j$. The goal is
$P=\prod A_j^j$.

Compute the following polynomials from high to low indices,
starting above the largest multiplicity with $C=1,E=0$.

$$
C_j=A_j C_{j+1},\qquad
E_j=j A_j' C_{j+1}+A_j E_{j+1}.
$$

Here $C_j$ is monic of degree $c_j=\sum_{l\ge j}r_l$ and
$\deg E_j<c_j$. Include the coefficients below the monic top
of $C_j$ and all $c_j$ slots of $E_j$ as auxiliary variables,
with the two displayed equations as definitions. This costs
$2\sum_j c_j=2d$ variables. Add the $d$ coefficients of $P$
below its top. In

$$
C_1P'-E_1 P
$$

set to zero the coefficients in powers $d+c_1-2$ down to
$c_1-1$, inclusive. The top term in degree $d+c_1-1$ already
vanishes. These $d$ equations determine $P$ successively,
since the coefficient multiplying the next unknown of degree
$d-l$ is $-l$. They recover the desired product, which
satisfies the identity by logarithmic differentiation. For
$d=0$ simply take $P=1$ with no variables.

The principal variables are the $m-1$ coefficients of the
groups $A_j$ across all colors, together with $T,k$. Use the
$m+1$ coefficient equations below the canceling leading term in

$$
u^qL_0=(u^2+(2-4T)u+1)H+(u-1)kK_0.
$$

We have obtained $N$ equations in $N$ variables with

$$
N\le 10m+5=:n_0,\qquad \deg f_i\le2,\qquad
\|f_i\|_1\le H_0:=100(m+2)^4 .
$$

The norm sums absolute integer coefficients in the unknowns.
Indeed the three $d$'s total at most $3m$ and each convolution
has at most $m+2$ terms with multipliers bounded by $(m+2)^2$.

## Simplicity of the selected point

The auxiliary equations are triangular with nonzero diagonal.
At the selected solution the changes of variables between
distinct positions and coefficients of the $A_j$ are locally
invertible by simple roots. A null vector for the remaining
linearization gives an infinitesimal variation of the segment
map preserving all marked multiplicities, the two endpoints
and the one-points $\pm i\alpha$ with $\alpha$ allowed to vary.
Indeed form the three transformed entries of
[D-FIBERS](def-three-fibers.md) and differentiate the identity,
normalizing the denominator to stay monic.

The [square-system argument](lem-variation.md#the-square-system)
kills this variation since the tree has just one extra critical
point $c>1$. Thus $\dot\alpha=0$ and the monic pair does not
change. Each marked position then has zero velocity by its
first nonvanishing jet. The map $T\mapsto\alpha$ has nonzero
derivative, and $k$ is determined with nonzero linear coefficient
by the identity at zero. This proves nonsingularity of the whole
system. The argument applies to all trees independently of
whether their value is globally optimal.

## A univariate bound without assumptions on other solutions

Enumerate the unknowns as $X_1=T,X_2,\ldots,X_N$. Deform the
system to $f_i(X)+\epsilon X_i^3=0$. A solution approaching the
selected point exists for small real $\epsilon$ by the implicit
function theorem. Use $w=1/\epsilon$ and the $3^N$ monomials
with each exponent at most two. For each such monomial $M$
reduce $T M$ by replacing a factor $X_i^3$ by $-w f_i(X)$
whenever needed, choosing the least possible index each time.
Each replacement lowers total $X$ degree by at least one.

Take the reduced coefficients as a row of a matrix $A(w)$.
At any deformed solution the column of evaluated monomials
is nonzero and satisfies $A(w)v=T v$. Thus
$\det(z\,\mathrm{Id}-A(w))$ vanishes there at $z=T$.
The determinant is a nonzero polynomial since it is monic in
$z$. Take its coefficient of the highest occurring power of
$w$ as $P_*(z)$. Dividing by that power and passing to the
limit proves $P_*(T)=0$ at the original solution.
This argument needs neither a count of the other solutions
nor uniqueness of polynomial reductions.

Put

$$
D=3^{n_0},\qquad V=H_0^{2n_0+1},\qquad
H_*=D!(1+V)^D .
$$

The starting degree of a reduction is at most $2N+1$.
By induction the sum of absolute coefficients of each reduced
row including powers of $w$ is at most $V$. The determinant
expansion gives $\deg P_*\le D$ and $\|P_*\|_1\le H_*$.
In particular both degree and **bit length** are bounded by
$2^{O(m)}$. If the polynomial itself is requested, its
construction takes $2^{O(m)}$ bit operations. The reductions
involve only monomials of degree at most $2N+1$, at most
$\binom{3N+1}{N}$ choices, and can reuse previously computed
rows. For the determinant use integer evaluations and rational
interpolation in $z,w$ with degree bounds $D,D(2n_0+1)$.
The integer nodes from zero to those bounds and the determinant
bound keep intermediate bit lengths singly exponential, by
minor bounds for fraction-free elimination and the univariate
interpolation formula applied twice.

## A uniform comparison precision

For two such polynomials $P_*,Q_*$ the resultant in $z$ of
$P_*(z),Q_*(z+v)$ is a nonzero integer polynomial in $v$.
Its roots include the difference of the two selected values.
It is nonzero since only finitely many translations can give
a common root. The Sylvester determinant bounds its coefficient
sum by

$$
R=(2D)!\,(2^D H_*)^{2D}.
$$

After removing any power of $v$, the constant term has absolute
value at least one. Every nonzero root of magnitude at most one
thus has magnitude at least $1/R$, by comparing the other terms
to the constant term. This includes the comparison of any two
distinct roots of the same polynomial. At $m=1$ one may use
$4T-3$ directly.

It suffices to approximate each squared value to error less
than $1/(8R)$ and compare the approximations using the cutoff
$1/(2R)$. Below the cutoff there is equality, above it the
sign is correct. Only $2^{O(m)}$ bits are needed. For example,
the upper bound on the number of bits follows directly by
replacing each factorial $j!$ by $j^j$ in $R$ and $H_*$
and rounding logarithms upward by integer bit lengths.
The resulting **number of required bits** can itself be
specified with $O(m+\log(m+1))$ bits. No matrix, conjugate
root or resultant has to be generated when using this bound.
