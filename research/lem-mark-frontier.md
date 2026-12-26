---
id: L-MARK-FRONTIER
status: proved
statement: "On a closed superlevel of T-SIMPLEX with both endpoints marked, choose nonadjacent runs and in each take the last occurrence in a common direction. Omit the fixed final endpoint. Every vector of these signed positions is weakly dominated on the cutoff face spanned by the nearest slots preceding the chosen occurrences. For two runs this face is a strictly decreasing curve in the two positions."
requires: [T-SIMPLEX, L-ONE-GAP, T-TREE-FACTORS, L-VARIATION]
---

# A face controlling several marks

[Structure](main-structure.md) · [T-SIMPLEX](thm-component-simplex.md) · [L-ONE-GAP](lem-one-gap.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-VARIATION](lem-variation.md)

Fix a tree $P$ with $m+1$ leaves, $m\ge4$. Require both
endpoints marked and use the whole superlevel
$\delta\ge b$ for $\delta_{2m}^*<b<\delta(P)$.
Choose a direction $\sigma=\pm1$ and read in increasing order
of $x=\sigma t$. In each of a nonempty set of pairwise
nonadjacent runs take the **last** occurrence as target,
omitting the run ending at $x=1$. Assume at least one target
remains. We maximize these $x$ coordinates together.

Designate for each target the last formal within-run slot
before it. If the run has multiplicity at least two, this is
the slot separating its last occurrence. For a singleton,
use the last slot in the preceding run. Indeed both endpoint
multiplicities exceed one, and two adjacent interior
singletons would be adjacent ears in a polygon with more
than three vertices. Each would force the triangle through
it and its two neighbors to be the triangle at their common
edge, which is impossible. This uses the
[corrected incidences](thm-tree-factors.md#the-rule).
Designated slots are therefore distinct. They alternate
with the targets, beginning with a slot.

We claim that for **any** map on this superlevel there is
a map at $b$ with no other open slots and with each target
coordinate at least as large. The cases of one and two
targets will give simple bounds even for high-dimensional
components.

## Comparing motions

First use $x=t$. Write $L_k$ for the critical-value
coordinate of an open gap with critical point $k$.
In a stratum, vary just $L_k$ and take $\log\delta$ as
parameter, possible by [strict monotonicity](thm-component-simplex.md#local-coordinates-and-strict-monotonicity).
The velocity of a mark at $x$ is

$$
v_x(k)=\frac{1-x^2}{c-x}
\left(\alpha^2+cx+\frac{c(\alpha^2+x^2)}{k-x}\right)
$$

with $c>3$ the outside critical point. This is the
[one-gap formula](lem-one-gap.md#excluding-other-gaps)
also when there are other open gaps. In fact the rational
velocity $-\dot f/f'$ is regular at all their critical
points since their critical values are stationary. Its
values at the fixed endpoints and at $i\alpha$, the growth
at infinity and the two possible simple poles still
determine it uniquely.

At an interior mark $v_x(k)$ has the sign of $k-x$ and
is strictly decreasing in $k$ on each side of $x$.
At the endpoints the velocity is zero. In the reversed
coordinate replace the field by $-v_{-x}(-k)$, which
has exactly the same properties.

We can also start opening a closed slot and use these
signs by continuity. For precision, take a slightly lower
cutoff still above $\delta_{2m}^*$. In the nonnegative
orthant the [global chart](thm-component-simplex.md#global-coordinates)
consists of radii from zero to a positive continuous
function of the direction, obtained from the lower cutoff
simplex. Thus all points of interest have relatively open
neighborhoods in the orthant. Varying just one slot is
strictly decreasing in level as that coordinate increases,
including from zero by continuity. To transfer from an open
slot $k$ to a different slot $z$ at the same level, first
allow a small decrease of $L_k$. For each sufficiently small
increase of $L_z$ there is a unique such compensating
decrease by the intermediate value theorem and strict
monotonicity. It depends continuously on the increase
and smoothly once both slots are open. Along the transfer
the velocity of a mark is a positive multiple of

$$
v_x(k)-v_x(z).
$$

Indeed the opposite contributions to $d\log\delta$ have
equal magnitude. The critical points here vary along the
path, staying in their respective slots.

## Dominance

Among the maps weakly improving all the given target
coordinates, maximize the **sum of the designated slot
coordinates**. This is a compact problem. Above the cutoff
we could increase the first designated slot alone. Its
critical point would be to the left of every target in
the reading order, so each target would move weakly to
the right as $\log\delta$ decreases. This contradicts
maximality of the sum, even if some targets are fixed at
the initial endpoint.

At the cutoff suppose a nondesignated slot $k$ is open.
If it has a target to its right, take the first such
target and its designated slot $z$. Then $k<z$ with no
target in between. The transfer to $z$ weakly increases
all target coordinates by the decreasing property on
each side. If $k$ comes after the last target, transfer
instead to the first designated slot. Now all the targets
are between $z$ and $k$ and the signs give the same
conclusion. In both cases the designated sum increases,
a contradiction. This proves the claim.

## A two-mark bound

For one target its axis gives the upper bound. For two
targets the cutoff face is an edge by T-SIMPLEX. On its
open part both targets are interior marks, including the
one in the initial run if selected, since its designated
slot is open. In reading order the first target lies
between the two open slots and the second follows both.
A transfer from the first slot to the second strictly
decreases the first target and strictly increases the
second. This is a global ordering on the edge, since the
fraction of the total slot sum in the second slot
increases locally and parametrizes the edge. Continuity
extends the strict ordering to its endpoints.

Write the two signed coordinates in either order as
$X,Y$, with separate upper bounds $U,V$. For any point
$(a,b')$ of this edge the whole superlevel satisfies

$$
X\le a\quad\text{or}\quad Y\le b'.
$$

Indeed the edge weakly dominates it, and no edge point
strictly improves both coordinates of another. For
samples $(a_j,b_j)$ ordered by increasing $a_j$ we get

$$
X+Y\le\max_{0\le j\le h}(a_{j+1}+b_j),
\qquad b_0=V,\quad a_{h+1}=U . \tag{1}
$$

Use the first $a_j$ at least $X$, or $U$ if none exists.

## Limiting samples

The individual axis bounds have limits as
$b\downarrow\delta_{2m}^*$ by nesting. A full-degree
ordered solution at that lower level, with precisely the
specified one or two gaps, supplies a limiting axis point
or an edge sample respectively. To see this, preserve all
the groups and both endpoints. With at least one open gap
the [jet calculation](lem-variation.md#moving-the-nonreal-pair)
permits a local increase of $\alpha$. At the resulting
levels these maps lie on the required face by T-SIMPLEX.
For an edge the chosen coordinate need only converge to the
specified value. There is no need to keep it fixed during
continuation. The finitely many disjunctions therefore
pass to the limit, as do the bounds (1). An axis with
degree loss may instead be identified by an
[ear insertion](lem-ear-insertion.md).

These inequalities hold throughout the union of the
strictly higher levels, and by continuity also at every
full-degree map with the same runs and fixed endpoints at
$\delta_{2m}^*$. Indeed such a map must have an open gap,
since the unsplit tree has larger value, and the same
local continuation applies. They also hold for limits
of its ordered lists, even if the limiting polynomials
have a common factor.
