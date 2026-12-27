---
id: L-JET-SEPARATION
status: proved
statement: "For any two different degree-d trees and any |x|≤1, their analytic height functions from L-TREE-GERMS differ by at least exp(−d⁴) somewhere on the complex disk of radius d⁻³ about x, for all sufficiently large d. Some Taylor coefficient of order at most d⁴ at x differs by at least exp(−2d⁴)."
requires: [L-TREE-GERMS, L-TREE-CONDITION, T-TREE-FACTORS]
---

# A quantitative separation of the height functions

[Structure](main-structure.md) · [L-TREE-GERMS](lem-tree-germs.md) · [L-TREE-CONDITION](lem-tree-conditioning.md) · [T-TREE-FACTORS](thm-tree-factors.md)

We give polynomial exponents for distinguishing two analytic
**functions**. The separation is simultaneous in their Taylor
coefficients. The zeroth coefficient alone is the comparison
needed at a specified center. The powers below are deliberately
loose. All implicit constants are absolute.

Fix $|x|\le1$. Use degree $d$, height $Y$, turn $c$,
inverse velocity coefficient $b$ and simple value $v$ as in
[L-TREE-GERMS](lem-tree-germs.md). At the center write $f,g$
for the two maps. Write $\chi$ for chordal distance on the
Riemann sphere, normalized to be at most one.

## Analytic neighborhoods

At real parameters in $[-1,1]$, $Y,c,b$ stay in fixed
compact positive intervals, with $c>3$. For $b$ use (1)
of L-TREE-GERMS and the uniform upper bound on $c$. Every real
mark $a$ moves with velocity $b(a^2-1)/(a-c)$. The turn moves
by

$$
c'=b\left(2c+(c^2-1)\sum_a\frac{e_a}{c-a}\right),\qquad
e_a=j_a-1-2j_a\,{\bf1}_{a\ \mathrm{pole}},
\tag{1}
$$

where $j_a$ is the local degree. In fact the derivative in $t$
is a nonzero constant times $(t-c)\prod_a(t-a)^{e_a}$ by
the critical count. Differentiating the equation $f_x'(c)=0$
using the velocity gives the constant term of the velocity
at $c$ plus its residue times $f_x'''(c)/(2f_x''(c))$,
which gives (1).

Use $b=1/\operatorname{Re}((z^2-1)/(z-c))$ and
$Y'=b\operatorname{Im}((z^2-1)/(z-c))$ with $z=x+iY$,
writing real and imaginary parts as rational expressions in
the real variables before complexifying. These equations
and (1) form a holomorphic differential system in a fixed
complex polydisk about each real state. Its size and maximum
row-sum derivative bound there are $O(d)$ by
$\sum |e_a|=O(d)$, shrinking the polydisk by a fixed factor
if necessary. Picard iteration in the supremum norm on a disk
of radius $c_1/d$ therefore gives bounded holomorphic solutions:
integration maps the polydisk of functions to itself and has
Lipschitz constant at most $1/2$ for a small absolute $c_1>0$.
In particular every $Y$ is uniformly bounded on the disk.

At the real center the distinct marked positions over the
three values, including infinity and $x\pm iY$, have mutual
chordal distances at least $e^{-C d}$. At zero use
[the triangle bound](lem-tree-conditioning.md#a-gap-from-every-triangle).
Along the real interval the positional velocity is uniformly
Lipschitz as a function of the mark in $[-1,1]$, so real
separation decreases by at most a constant factor. The two
nonreal marks stay in a compact set off the line.

## What very close functions imply near the turn

Assume the difference of the heights has modulus at most
$e^{-d^4}$ on the disk of radius $d^{-3}$. By Cauchy's
formula and (1) of L-TREE-GERMS the two $b,c$ functions
differ by at most $E=e^{-d^4/2}$ in the concentric disk
of half the radius. The inverse formulas have denominators
bounded away from zero there by the real bounds and the
differential system. In particular the turns agree to error
at most $E$.

Put $r=d^{-12}$ and let $c_0$ be the turn for $f$. For
$|t_0-c_0|\le 2r$ use
[the characteristic construction](lem-tree-germs.md#the-velocity-and-the-critical-involution)
for both functions. More explicitly on $|t-c_0|\le 5r$
equation (2) there has right side $O(r)$ within
$|X-x|\le C r^2$ for a sufficiently large fixed $C$, with
derivative in $X$ bounded by $O(d)$. This follows from (1)
and the bounds for $b,c$. Integrating from $t_0$ is again
a contraction there. The intersection equation $t=c(X(t))$
is a contraction with derivative $O(dr)$, taking the disk
into itself. Consequently the two values of $\sigma(t_0)$
differ by $O(E)$, by subtraction of these contraction equations.
Both have modulus of displacement $O(r^2)$ from $x$.

Along this small complex disk the critical values are
holomorphic with derivatives at most $\exp(Cd)$. For example
write the numerator as a scalar times the monic product of
its finite factors and the denominator as monic. The scalar
is fixed by evaluation at $z$ and hence is a quotient of
products of $O(d)$ factors separated from zero at the one-point.
Evaluation at $c$ stays away from all the real marks. These
bounds persist for complex displacements $O(d^{-3})$ by the
differential system, and one can use Cauchy's formula on half
that disk.

The nontrivial local involution of $f$ stays within $2r$ of
$c_0$ for $|t-c_0|\le r/2$. Indeed
$f'(t)/(t-c_0)$ varies by a relative $O(dr)$ in the $5r$
disk by its product formula. The normalized square root of
$f(t)-f(c_0)$, with derivative one after constant scaling,
therefore has derivative $1+O(dr)$ in the $2r$ disk.
The formula for $\sigma$ now gives

$$
\chi(g(t),g(\iota_f(t)))\le e^{-d^4/3}\qquad
                 (|t-c_0|\le r/2). \tag{2}
$$

For the projection $u=f(t)$, this estimate holds on a disk
in a single sheet of the ordered-pair cover whose radius is
comparable to its distance from the critical value $v$.
Take the square-root parameter on a disk of radius $r/32$
centered at distance $r/4$ from zero, orienting its image
above $v$ in the upper half-plane and choosing the ordered
pair with the upper central sheet first.
The distance in $u$ is comparable to $|f''(c_0)|r^2$ and is
between $e^{-Cd}$ and $o(1)$. Indeed the Wronskian formula
gives the lower bound since the numerator scalar is at least
$e^{-Cd}$. For the upper bound $f(t)/f(c_0)$ is bounded in
a disk of radius $c_2/d$ by the product ratios, so
$|f''(c_0)|=O(d^2)$.


## Interpolation on two ordinary fibers

Write $P_F,R_F$ for the numerator and monic denominator
of either $F=f,g$, also viewed as homogeneous forms of
degree $d$. At every unit homogeneous representative $Z$
we have
$$
 e^{-C d^2}\le\|(P_F(Z),R_F(Z))\|\le e^{C d}.                \tag{3}
$$
Indeed each form is a product of normalized linear forms
times a scalar of size $e^{O(d)}$, bounded below by
$e^{-O(d)}$ in absolute value. This follows from the
bounded real marks, the zero at infinity and the scale
determined at the nonreal one-point. The same applies to
$R_F-P_F$. At each $Z$ one of the two root sets for $P_F,R_F$
is at chordal distance $\ge e^{-C'd}$ by their separation.
The coefficient sums are at most $e^{C d}$.

Take $u=i$ and label by $z_0$ the inverse of $f$ on the
[upper central sheet](lem-tree-germs.md#a-transposition-generating-the-whole-monodromy).
For some other inverse $z_j$ we claim
$$
                \chi(g(z_0),g(z_j))\ge e^{-C_0d^2} .         \tag{4}
$$
The absolute $C_0$ may be taken sufficiently large. Suppose
all the distances are smaller. Use a unit row $(a,b)$
annihilating the column $(P_g(z_0),R_g(z_0))^t$.
At every inverse $z_j$ the affine polynomial
$L=aP_g+bR_g$ then satisfies
$$
                 |L(z_j)|\le e^{-C_0d^2+O(d^2)}.
$$
In fact the leading coefficient of $F_u=P_f-uR_f$
has modulus one and the other coefficients are bounded
by $e^{O(d)}$, so all its roots have modulus at most
$e^{O(d)}$. This accounts for the cost of passing to
affine representatives.

All roots are simple and $|F_u'(z_j)|\ge e^{-O(d^2)}$.
To see this, $f$ has only real critical values and its
inverse branches on $|w-i|<1/2$ each lie in one open
half-plane. Schwarz's lemma, mapping that half-plane to
the disk with $z_j$ sent to zero, bounds the inverse
derivative by $4|\operatorname{Im}z_j|$. Use
$F_u'(z_j)=f'(z_j)R_f(z_j)$ and (3), since
$|P_f(z_j)|=|R_f(z_j)|$. Subtract $A F_u$ from $L$ to
cancel its top coefficient. The remainder in degree less
than $d$ is
$$
        \sum_j L(z_j)\frac{F_u(z)}{(z-z_j)F_u'(z_j)} .
$$
Its coefficient sum is at most $e^{-C_0d^2+O(d^2)}$ by
the product bound on $F_u/(z-z_j)$. Also $L$ has norm at
least $e^{-O(d^2)}$ in coefficients: use unit evaluations
at the pole $-1$ and the zero $\infty$ of $g$ and (3).
Thus $|A|\ge e^{-O(d^2)}$ for sufficiently large $C_0$.

Divide by $A$, take complex conjugates of coefficients
to obtain the other fiber $u=-i$, and add and subtract.
Each of $P_f,R_f$ is now a linear combination of $P_g,R_g$
with coefficient error at most $e^{-C_0d^2+O(d^2)}$ and
multipliers bounded by $e^{O(d^2)}$. Evaluate at $\infty$
and $-1$ respectively to see that the two off-diagonal
multipliers are $O(e^{-C_0d^2+O(d^2)})$. Evaluate at the
nonreal one-point of $f$. The corresponding one-point of
$g$ differs by at most $e^{-d^4}$ by the initial assumption.
Using (3) and the coefficient bounds shows that the two
diagonal multipliers agree up to $e^{-C_0d^2+O(d^2)}$.
Consequently all three forms of $f$ differ by this little
from the three forms of $g$ times **one** scalar.

Take disjoint chordal circles of radius $e^{-C_1d}$ around
all marks of $f$, also smaller than a tenth of the minimum
separation of any two marks of $g$. On each circle the
corresponding form of $f$ on unit representatives has
absolute value at least $e^{-C_2d^2}$ by its product, with
$C_1,C_2$ independent of $C_0$. Choose $C_0$ larger than
these fixed costs. Rouché's theorem, in a finite or reciprocal
coordinate as appropriate, gives the same counts including
multiplicity for the marks of $g$. There is at most one
distinct mark of $g$ in each disk. This recovers all ordered
multiplicities, so the two trees coincide by
[T-TREE-FACTORS](thm-tree-factors.md). The contradiction
proves (4).

## Energy on the connected cover

Take the compact normalization of $C_f$ from L-TREE-GERMS,
with projections $t,s$. It is connected and outside
$0,1,\infty,v$ the map $u=f(t)=f(s)$ is a covering of degree
$d(d-1)$. Equivalently one can form the compact surface by
filling the punctures of that finite cover in local power
coordinates. On it use

$$
W=-\log\chi(g(t),g(s)),\qquad W_T=\min(W,T).
$$

The function is not identically infinite by (4). Its
distributional Laplacian has total variation $O(d^2)$.
Indeed in local lifts the logarithm is the difference
of a logarithm of an absolute determinant and the two log
Euclidean norms. The determinant term contributes only
point masses of one sign. The norm terms contribute spherical
area forms of the same sign, each with total mass a constant
times $\deg(g\circ t)=\deg(g\circ s)=d(d-1)$.
This follows already by differentiating
$\frac12\log(1+|z|^2)$ in a finite chart and changing variables.
The total signed mass is zero on the compact surface.
Consequently

$$
\int |\nabla W_T|^2\le C T d^2. \tag{5}
$$

For example integrate by parts against smooth approximations
to the truncation that are constant near all logarithmic
poles, then pass to the limit. For the exact truncation the
integrand on the left is $\nabla W\cdot\nabla W_T$.
The energy in (5) is conformally invariant.

## Connecting the two disks in only linearly many steps

At the pair in (4) take the disk of radius $1/4$ about
$i$ on that sheet. The mean of $W_T$ there is $O(d^2)$,
independently of $T$. In fact the two inverse branches have
holomorphic homogeneous lifts of norm between $1/\sqrt2$
and one on the disk of radius $1/2$. For a branch $z$ in
the upper or lower half-plane use $(z,1)/(z\pm i)$ with
the respective sign. In these lifts the determinant of the
two evaluations of the pair of forms for $g$ has modulus
$\ge e^{-O(d^2)}$ at the center by (3),(4) and homogeneity.
The submean inequality for the logarithm of its modulus
and the upper bound in (3) prove the claim.

We connect this disk to the small disk in (2) by a chain
of $O(d)$ lifted coordinate disks, with consecutive radii
comparable, a common subdisk of comparable radius and
bounded overlap. Choose the small disk in (2) over the upper
half-plane, with the first coordinate on the upper central
sheet: the two inverses that meet at the radial turn include
that sheet. Its radius and distance from $v$ are comparable
and at least $e^{-Cd}$. Enlarge the distance to $v$ in a
geometric progression, using small disks of a fixed fraction
of this distance. The remaining path to $i$ in the upper
half-plane uses boundedly many disks, since the branch
values $0,1,\infty,v$ are uniformly separated. The first
coordinate is still the central sheet $S$ there.

Use the loops about zero and one of
[L-TREE-GERMS](lem-tree-germs.md#a-transposition-generating-the-whole-monodromy).
Both preserve $S$ and **together act transitively on the
other sheets**. Indeed otherwise an orbit of these two
loops off $S$ would miss the other element of the
transposition at $v$. This orbit would be preserved by all
three generators, contradicting transitivity. Hence at
most $d-2$ of these two loops or their inverses connect the
second sheet to the one in (4), with no repeated pair at
the base point. For a bounded-overlap chain, fix bounded
chains of disks along the four oriented loops, with doubled
disks missing the branch values. Each can be used many times,
but at each fixed step for the same oriented loop different
starting pairs have different lifts by continuation, so
their disks are disjoint. This proves the claimed overlap
bound, also counting the single radial chain.

The Poincaré inequality on each disk bounds the difference
of its mean and the mean on the common subdisk by a constant
times the square root of its Dirichlet energy. This follows
also by integrating differences on line segments in the
disk of radius one, applying Cauchy–Schwarz and splitting
each segment at its midpoint. Sum over the chain, using
Cauchy–Schwarz again, bounded overlap and (5).
The difference of means is $O(d^{3/2}\sqrt T)$. For
$T=d^4/4$ the first mean is $T$ by (2) while the last is
$O(d^2)$, a contradiction for large $d$.

Finally on the radius $d^{-3}$ the Taylor tail above order
$d^4$ is $o(e^{-d^4})$ by the uniform bound at radius
$c_1/d$. If every preceding coefficient had modulus below
$e^{-2d^4}$ the separation would fail. This proves the
asserted coefficient bound.
