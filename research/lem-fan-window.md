---
id: L-FAN-WINDOW
status: proved
statement: "On one fan of scaled base denominator p→0, two nested mesh-bounded rows within O(1) of the J_F minimum differ by O((t⁻²+(pt)^(−1/2)) log(2/p)) splits on any consecutive run of common side intervals with other denominators in [t,2t], p≤t≤C₀. The weighted exterior field at the vertex is O(p^(3/2) log(2/p)) as in (5)."
requires: [L-PRICE-TRANSFER, L-HIT-CONTRACTION, L-CONTACT-COST, L-PHYSICAL-PRICE, D-CELL, L-SHIELD, L-DISK-CHANGE]
---

# Counting by translating a whole run of side intervals

[Order and accuracy](main-asymptotic.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-HIT-CONTRACTION](lem-hit-contraction.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-PHYSICAL-PRICE](lem-physical-price.md) · [D-CELL](def-cell-energy.md) · [L-SHIELD](lem-shielding.md) · [L-DISK-CHANGE](lem-disk-change.md)

Use the scaled lengths and denominators of L-PRICE-TRANSFER.
Let $P\subset Q$ be nested rows satisfying the two mesh bounds
with $J_F$ at most $O(1)$ above its minimum. Take
$1/R\le p=o(1)$. On one
side of a vertex $v$ of scaled denominator $p$ use positive
distance from the vertex, with reflection if needed.
The branch retaining $p$ cuts off successive side intervals
with endpoints at scaled distances
$$
 \frac{1}{p(u+p)},\qquad \frac{1}{pu},
$$
where $u$ advances by $p$ at each step. Their endpoint
denominators are $u,u+p$.

Consider a consecutive run of these intervals present in
both trees, with $t\le u\le 2t$ and $p\le t\le C_0$.
We prove the following bound on its count difference:
$$
 O\big((t^{-2}+(pt)^{-1/2})\log(2/p)\big).                   \tag{1}
$$
It only charges splits **within** the common side intervals.

The count per interval in either tree is $O(t^{-2})$.
Indeed splits with both denominators above a fixed small
constant have bounded further depth by the split bound.
At each vertex of denominator $s$ below this constant the
two progressions retaining it have $O(s^{-4/3})$ steps.
For each dyadic class $[s,2s)$ with $s\ge t/2$ there are
$O(1+t^{-2}s^2)$ such vertices in the interval by determinant
separation. Sum the products and include the bounded trees
where both denominators first exceed the cutoff.

Thus (1) holds directly if $t\le C_1 p$, for any fixed
$C_1$. Choose a sufficiently small fixed $\xi>0$ and then
take $C_1$ sufficiently large in terms of $\xi$. Divide
$[t,2t]$ geometrically into a bounded number of bands
$t'\le u<(1+\xi)t'$. Relabel $t'$ as $t$. In such a
band $p/t$ is as small as required and the number $n$ of
side intervals is $O(t/p)$.

## Choosing common cuts inside side intervals

We shall retain a subrun, choosing each of its ends inside
a side interval in such a way that the cost of nearby interactions across the
cut is at most
$$
 E=C\log(2/p).                                               \tag{2}
$$
The same rule for the cut must work after a shift of side
intervals in the band. We describe it before proving (2).

For $t$ bounded below by a small fixed constant use the
whole interval up to its endpoint. For smaller $t$ take a
vertex inside a side interval as follows. Start with the two
bounding columns, insert their sum, then repeatedly insert
the sum of the last two successive columns. Stop at the
first denominator exceeding a small fixed $c_1>0$,
using the same number of additions in the shifted interval.
In this description the two initial columns are regarded
as the first two successive columns. Each adjacent pair in
the sequence is a Farey edge and the new vertex is their
mediant. This is an alternating path of the binary tree.
Choose the fixed threshold for small $t$ so the initial
denominators are less than $c_1/4$. The last denominator
is between $c_1$ and $2c_1$. After a shift within the band
it is comparable to $c_1$ by positivity of column addition.
All the required splits occur in both trees by the leaf
bound if $c_1$ is small enough. This rule uses Fibonacci
coefficients on the initial columns.

Here is the separation property of the resulting cut $x_0$.
For $1\le d\ll t^{-2}$ every vertex other than $v$ at
distance at most $4d$ from $x_0$ has scaled denominator
at least $c_2/\sqrt d$, with an absolute constant for the
given mesh bounds. To see this, the nested intervals of
the construction have two comparable denominators of
order $s$ and length comparable to $1/s^2$. The ratio
between consecutive scales is bounded. If at least two
further insertions are made after the pair, the final
vertex has distance at least $c_3/s^2$ from either end:
after these two insertions it is in the closed interval
between the two new points and both new points have this
property, by the determinant formula. Select a pair with
$s$ a sufficiently small multiple of $d^{-1/2}$, well
before the last two insertions. Then the $4d$ neighborhood
lies inside that interval and all vertices there have
denominators $\gg s$. If the desired scale falls below
the initial one then $d\gg t^{-2}$ with a fixed constant.
For this case, and also for larger $d\le c_4/(pt)$,
every vertex in the neighborhood has denominator $\gg t$
by its distance $O(1/(pt))$ from $v$ and determinant
separation. Choose $c_4$ small so that $v$ is excluded.
The latter argument covers the case of an endpoint cut
at $t$ bounded below as well.

For any cut chosen this way, consider pairs of disks across
it with the larger of the two midpoint distances between
$d$ and $2d$. The bases are contained within $4d$ of the
cut. When $d\le1$ the squared lengths on either side
sum to $O(d^2)$ by disjointness. For
$1\le d\le c_4/(pt)$ they sum to $O(d)$ by the separation
just proved and the
[interval mass bound](lem-physical-price.md#rows-used-in-the-comparison)
$O(d+(d^{-1/2})^{-4/3})$. Since the two centers have
distance at least $d$, the
[pair estimate](lem-contact-cost.md#contacts-and-all-the-other-disks)
costs $O(\log(2/p))$ over all these near dyadic scales.
This proves (2). For later use, at larger scales
$d\ge c_4/(pt)$ all exterior disks at midpoint distance
at most $2d$ from the cut are within $O(d)$ of $v$. By the
[mass estimate there](lem-contact-cost.md#contacts-and-all-the-other-disks)
their squared lengths sum to
$O(d+(pd)^{4/3}+p^{-4/3})$, including the incident disks.
After division by $d^2$ the sum over these dyadic scales is
$$
 O(pt+p^2t^{2/3}+p^{2/3}t^2)=o(\sqrt{pt}),                  \tag{3}
$$
uniformly since $t\le 2C_0$.

## A shifted comparison of two rows

Use the integer shift $T=\lceil\sqrt{t^3/p}\rceil$ sending interval $u$ to $u+Tp$.
It sends the positions $y$ in scaled distance coordinates to
$$
 \mathcal T(y)=\frac{y}{1+T p^2y}.
$$
This holds for every descendant by the linear action on
columns and for disks by the orthogonality of the circles.
Put $\delta=Tp/t$. We only use a nonempty overlap $n>T$.
Thus $\delta\le \xi+O(p/t)$, small as required below.

All disks in the band lie within $O(\xi b)$ of the point
at physical distance $b=1/(ptR^2)$ from $v$ for $C_1$ large.
This point is at distance at least a constant times
$1/(Rt)$ from either global end: the neighboring endpoints
have this bound by their denominators $O(Rt)$ and are
different from the global ends, and moving to the specified
point costs $O(\xi b)$ where $b\le 1/(Rt)$. In particular
$b\le 1/C_1$, sufficiently small for the last assertion of
the first paragraph following formula (1) in L-HIT-CONTRACTION. In physical coordinates the map has parameter
$T p^2R^2$ in [L-HIT-CONTRACTION](lem-hit-contraction.md).
Fix $\xi$ sufficiently small in its hypotheses, using a
fixed multiple of $\xi$ as the support parameter. Then for
any nested pair of subrows $B_1\subset B_0$ in this band,
$$
 F(\mathcal T B_0)-F(\mathcal T B_1)
      \le(1-c_5\delta)(F(B_0)-F(B_1)),                     \tag{4}
$$
where $F=R^4D$. This compares actual physical losses at the
common circular tip.

If $n-T\ge3$ use the first $n-T$ intervals, trimming at
the chosen cuts in the first and last of these intervals.
The part between the cuts is a union of common tree cells.
Write $A$ for $P$ on this part and $B$ for the pullback of
$Q$ on the shifted part. These are forests on the very same
cells, since all ancestors of either cut along the designated
path occur in both rows. We may take the union and intersection
of their split sets. Let
$$
 a=|A\vee B|-|A|=|B|-|A\wedge B|,\qquad
 \Delta=F(A)-F(A\vee B).
$$
By the hit interpretation, as in
[the flat submodularity argument](def-cell-energy.md#finite-minimization),
$0\le F(A\wedge B)-F(B)\le\Delta$. Indeed a path hitting
the larger disks of the coarser forest but none in $B$
must hit an original disk of $A$ and none of $A\vee B$.

Retest $P$ by $A\vee B$ with exterior fixed. Its drop in
the isolated loss can exceed the actual drop only by hits
meeting the exterior. The part from nearby pairs costs
$O(E)$ by (2). For the far part it suffices to count a
hit **lost** on a changed leaf of $A$ and a hit on an
exterior disk. We claim the cost is $o(a\sqrt{pt})$.

Indeed the changed leaves have $W$ bounded above and below:
the lower bound follows from their split in the pulled-back
row, since the column map changes denominators by bounded
factors on the overlap. A bounded changed leaf pays at most
$C l_j^2/d^2$ for an exterior disk of length $l_j$ at
midpoint distance comparable to $d$. On a sufficiently long
leaf of length $l_i$ the extra $a_i$ splits in the union
must retain the small endpoint, as the other subintervals
are too short. Losing its hit requires missing the shorter
incident disk. The fractional change is $O(a_i/l_i^2)$
by the mesh bounds, since its other denominator increases
by the smaller one on each step. All inside lengths are
$O(1+t^{-2/3})$ and $d\gg1/(pt)$ is much larger. Apply
[the two orders of hitting](lem-disk-change.md#a-changed-hit-and-another-distant-hit)
to this long disk and the far exterior disk. This gives
$O(a_i l_j^2/d^2)$ in both cases, using $a_i\ge1$.
The potential estimate also applies if the changed
endpoint is the endpoint of the retained part. Sum over
exterior disks and scales by (3), then use $\sum_i a_i=a$.
This proves the claim.

Retest $Q$ by the shifted $A\wedge B$. Its actual loss
increase is at most the isolated increase. By the two
near optimalities and (4), with $\delta=Tp/t\ge\sqrt{pt}$,
$$
 \Delta\le a+O(E)+o(a\delta),\qquad
 a\le(1-c_5\delta)\Delta+O(1).
$$
Consequently $a\ll E t/(pT)$. The count difference on the
whole band is at most $a+O((T+2)t^{-2})$ since
$|B|-|A|\le a$ and at most $T+2$ intervals per row are
omitted or trimmed. The same final bound holds trivially
when $n\le T+2$. Substitution of the shift proves (1).

## Changes near the base vertex

A useful consequence concerns the field of all the other
changes at the base vertex $v$. Index the leaves of $P$
which split in $Q$ by $i$, let $n_i$ be the number of
new splits in that leaf and $d_i$ its scaled midpoint
distance from $v$. Then, omitting both leaves incident to
$v$, or the single such leaf at a global endpoint,
$$
 \sum_{i\ {\rm nonincident}} n_i/d_i^2
      \ll p^{3/2}\log(2/p).                                 \tag{5}
$$
For such a leaf $n_i\ll l_i^2$, where $l_i$ is its length.
In fact a splitting leaf with denominators bounded away
from zero has length bounded below and bounded further
depth. At a small denominator $z$ only $O(z^{-4/3})$
steps retaining that endpoint are possible,
and $l_i\asymp z^{-2/3}$.

First, beyond a small fixed multiple of $p^{-2}$, the
[dyadic squared lengths](lem-contact-cost.md#contacts-and-all-the-other-disks)
about $v$ give $O(p^2)$ after division by squared distance
and summation. Closer to $v$, the two initial cells of
the fan have lengths at least $p^{-2}$, since their other
denominators at its creation are at most $p$. The same
is true of the one initial cell at a global end. Thus the
nonincident changes here occur in common side intervals.
Those from $u<p$ are at distances $\gg p^{-2}$ and already
covered by the first bound with a smaller fixed multiple.
For $u$ above a fixed large constant, no side interval
can split. On each intervening dyadic band the factor
$d_i^{-2}$ is $O((pt)^2)$. The total split count in the
band is its count difference by nesting. Multiply (1)
by this factor and sum to obtain
$O(p^2\log^2(2/p)+p^{3/2}\log(2/p))$, proving (5).
