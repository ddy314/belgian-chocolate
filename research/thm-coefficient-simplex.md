---
id: T-COEFFICIENT-SIMPLEX
status: proved
statement: "For a prescribed tree at any fixed level strictly between the preceding even threshold and its own value, the convex hull of the monic coefficient pairs is an affine simplex. Its vertices are exactly the single-slot maps of T-SIMPLEX. Either endpoint may be required marked, giving the corresponding face. In particular every linear extremum with both endpoints fixed is attained on one of 2d−3 one-gap maps."
requires: [D-FIBERS, T-SIMPLEX, L-VARIATION]
---

# The exact convex hull in coefficient space

[Structure](main-structure.md) · [D-FIBERS](def-three-fibers.md) · [T-SIMPLEX](thm-component-simplex.md) · [L-VARIATION](lem-variation.md)

Fix $m\ge4$, $d=m+2$, a tree with $m+1$ leaves and
$\delta_{2m}^*<\delta<\delta(P_{\rm tree})$. Write $f=P/R$
with $R$ monic as in [D-FIBERS](def-three-fibers.md).
There are $2d$ coefficients, counting the leading coefficient
of $P$ and omitting the fixed leading coefficient of $R$.
Keep both the ordered runs and their multiplicities.
We allow a choice of $e_0=0,1,2$ endpoints required to be
marked. The marking equations are $R(-1)=0$ on the left
and $P(1)=0$ on the right.

Call a slot active if its coordinate is positive in
[T-SIMPLEX](thm-component-simplex.md#slots). Put
$K=2d-1-e_0$, the number of available slots including any
allowed end losses. Write $\mathcal A$ for the resulting
set of pairs $(P,R)$, which is compact.

The topological simplex chart uses nonlinear coordinates.
Here the conclusion concerns the original coefficients.
For each available slot $i$ let $v_i$ be the unique pair
with just that slot active. We prove

$$
\operatorname{conv}\mathcal A
=\operatorname{conv}\{v_1,\ldots,v_K\},\qquad
v_1,\ldots,v_K\ \text{affinely independent}.
$$

In particular each member has **unique** barycentric
coordinates in this convex hull. We do not require every
convex combination to be a map in $\mathcal A$.

## A straight segment through every other point

Take a member with $h$ open within-run gaps and $e$
marked endpoints. The active count is $h+2-e$. Suppose
it is at least two. At fixed $\alpha$ there is a nonzero
variation $(U,V)$ of the coefficient pair preserving
the present groups and fixed endpoints to first order.
Indeed by [the jet test](lem-variation.md#local-constraints)
before the nonreal equations the dimension is
$2+(h+1)-e$, since the remaining critical count is
$h+1$. Imposing $(V-U)(i\alpha)=0$ removes two real
dimensions. In fact the rank is two since the jet
divisor and its product with $t$ are both available.

The **straight line**

$$
(P+\tau U,\ R+\tau V)
$$

lies in $\mathcal A$ for sufficiently small $\tau$ of
either sign. To see this apply the same argument to all
three entries $P,R,R-P$. At a real interior mark $a$
of multiplicity $j$, the changing entry has the exact
factor $(t-a)^{j-1}$ because the variation does. After
division the remaining root near $a$ is simple at
$\tau=0$, so stays real. It can move to either side of
the fixed copies. At a marked endpoint the entire factor
of multiplicity $j$ is retained. The nonreal roots are
fixed exactly by linearity. These account for every root.
The degrees, positive leading coefficient and coprimality
persist, as does the order between different runs. This
is why the straight line works even though it may leave
the original multiplicity stratum.

For any real linear functional choose among its maximizers
on $\mathcal A$ one of largest squared Euclidean norm.
A nontrivial straight segment through this point would
have both ends maximizing the functional, with at least
one end of larger squared norm. Hence just one slot is
active. Thus each linear functional attains its maximum
at a $v_i$. This gives the convex hull assertion, for
example by separating a point outside the finite hull
from it using the closest point.

## Dimension and faces

At a point with all $K$ available slots active every
interior mark is simple, every required endpoint has
one mark and no optional endpoint is marked. Such a
point exists by T-SIMPLEX. In the affine subspace of
the nonreal and required endpoint equations the conditions
are open there. The dimension is $2d-2-e_0=K-1$ by
the same rank count. Thus the $K$ vertices are affinely
independent.

Requiring one more endpoint removes precisely its loss
vertex from the list, hence gives the corresponding face
of the coefficient simplex after taking the hull. There
is also a rule for higher endpoint multiplicities. For
a polynomial $X$ of degree $l$ with positive leading
coefficient and roots in $[-1,1]$, all coefficients of
$X(1+t)$ and of $(-1)^l X(-1-t)$ are nonnegative.
Apply this to $P$ and $R$ at their respective ends.
A required order of vanishing forces zero weight at
every vertex of smaller order there. Conversely the span
by convex combinations of the remaining vertices has
all the specified vanishings. This proves the same face
rule for any endpoint multiplicities.

With both endpoints fixed there are $2d-3$ vertices.
Each has only one open gap and thus $d+1$ distinct real
marks. Linear bounds on normalized triples obtained by
a fixed linear transformation of the lists' polynomials
at this level can therefore be computed using these
vertices alone. The [phase test](lem-phase-hull.md)
also uses the two end losses to control an entire range
of levels at once.
