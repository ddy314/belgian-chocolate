---
id: L-FAN-SHIFT
status: proved
statement: "Take any two mesh-bounded rows within 0≤ε≤1 of the J_G minimum. On an inverted fan at K=t/p large, translate the later row back by T unit intervals, 1≤T≤K/8. The total number a of missing splits tested in any collection of earlier leaves in [K,2K] satisfies Ta/K ≪ ε plus the pair interaction with the untested missing splits in [K/2,3K]."
requires: [T-FAN-ORDER, L-PRICE-TRANSFER, L-FAN-WINDOW, L-PAIR-CHANGES, L-PINNED-ARMS, L-SHIELD, L-CONTACT-COST, T-SPLIT-INTERACTION, L-HIT-CONTRACTION]
---

# Comparing translated regions in two different trees

[Structure](main-structure.md) · [T-FAN-ORDER](thm-fan-order.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-FAN-WINDOW](lem-fan-window.md) · [L-PAIR-CHANGES](lem-pair-changes.md) · [L-PINNED-ARMS](lem-pinned-arms.md) · [L-SHIELD](lem-shielding.md) · [L-CONTACT-COST](lem-contact-cost.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-HIT-CONTRACTION](lem-hit-contraction.md)

Use the price $J_G$ of L-PRICE-TRANSFER. Suppose $P,Q$ have
the two mesh bounds and excess at most $\epsilon\le1$ at this
price. They need not be nested. Take one side of a vertex of
denominator $q$, and use the inverted coordinate of
[T-FAN-ORDER](thm-fan-order.md#the-coordinate-and-the-reflected-change)
with
$$
 p=q/R,\qquad K=t/p,\qquad t\le C_0,\qquad K\to\infty .
$$
Write $j$ for a left endpoint of a unit cell in the inverted
coordinate, so $jp$ is its initial other denominator in scaled
units. All unit cells for $K/3\le j\le4K$ occur in both
trees for $K$ sufficiently large. All estimates here are
uniform for each fixed $C_0$ and the given mesh constants.

For an integer $1\le T\le K/8$, compare $P_j$ and $Q_{j+T}$
on $K/2\le j\le3K$, translating the second tree back by $T$.
In this band index by $i$ the leaves of $P$ which split
in the translated $Q$. Write $n_i$ for the number of splits
of the translated tree inside that leaf and $x_i$ for the
midpoint in the original coordinate scaled by $R^2$.
These numbers refer to **all** the missing splits, including
descendants. For any subcollection $S$ of these indices
in cells with $K\le j\le2K$ we claim
$$
 \frac{T}{K}\sum_{i\in S}n_i
 \ \ll\ \epsilon+
 \sum_{\substack{i\in S\\ l\notin S}}\frac{n_i n_l}{|x_i-x_l|^2}.
                                                               \tag{1}
$$
Here $l$ runs only over the other indexed leaves in the
comparison band. This localization permits very sparse
choices of $S$. In particular the exterior term contains
no interactions with unchanged disks.

## Comparing the two fields at a small height

Work at the fixed circular tip and use either the fixed
weighted harmonic payoff or the Green function from the
original pole. Denote this field by $U_A$ on a row $A$,
and its smooth value by $U_0$, all in the inverted coordinate.
For $Y=K/(C_1\log K)$ with any fixed large $C_1$, we have
$$
 U_P(x+iY)\ \ge\ (1+cT/K)U_Q(x+T+iY)
 \qquad (2K/3\le x\le 8K/3).                                \tag{2}
$$
First the [smooth estimates (2)](thm-fan-order.md#three-fields-above-the-row)
hold, including the uniform negative derivative bound
$\partial_x U_0\le-c_2 U_0/K$. Throughout this band enlarged
by a fixed small fraction of $K$, for $0<y\le2Y$, one has
$U_0\asymp A y$ for a common positive $A$, using $A(K)$
there and adding the two positively weighted estimates in
the payoff case. For any row under the mesh bounds,
on a $Y/4$ neighborhood of the segment in (2) including
its shift, the fractional cost of all disks is at most
$$
 C(\log K)^2(p+p^{2/3}t^2).
$$
Indeed in the argument for (3) there the scaled distance
to a midpoint at distance $d$ from the vertex is now at
least $c_3(d+1/(pt))/\log K$. The displayed bound is
$o(1/\log K)$ since $p\le C_0/K$. The interior derivative
bound on a $Y/4$ disk gives
$\partial_x U_P\le -c_4 U_P/K$ on the needed segment.

For two rows at the **same** point of this segment, the
relative difference is $o(1/K)$. Pass to their intersection
and union, still under both mesh bounds and with $J_G$
excess at most two by
[supermodularity](thm-split-interaction.md). The two new
$J_F$ excesses are bounded by L-PRICE-TRANSFER. For a
leaf of the intersection changing by $n$ splits, with
scaled length $l$ and midpoint distance $d$ to the vertex,
the contribution relative to $U_0$ is at most
$$
 C(\log K)^2 n/(d+1/(pt))^2 .                              \tag{3}
$$
For bounded $l$ use [the single disk estimate](lem-shielding.md#one-obstacle).
For large $l$, at a small scaled denominator $b$, only
steps retaining that endpoint are possible. The outer disk
is shortened by a fraction $\rho\ll n/l^2$. At a first
hit its remaining field on the finer row is bounded by
$\rho$ times a constant times the smooth upper bound on
that disk used in L-SHIELD. For the weighted payoff this
is the [annulus estimate](lem-shielding.md#the-smaller-child-enters-linearly)
using the retained disk with fraction $1-\rho$. For the
Green function the pole is outside the lower collar and
all boundary data there vanish. One must travel a distance
comparable to the physical length before reaching the pole.
An inner tangent disk and the annulus to twice its radius
give probability $O(\rho)$ as in the same estimate. At
that distance the smooth Green function is still at most
a constant times the same upper bound, by the squared
corner coordinates. This proves (3) by stopping first on
the old disk. In this use all disk lengths are small
compared with the distance to the high point, as follows
also from the preceding fractional cost bound.

Nonincident terms in (3) sum to
$O((\log K)^2 p^{3/2}\log(2/p))$ by
[(5) of L-FAN-WINDOW](lem-fan-window.md#changes-near-the-base-vertex).
There are $O(p^{-2/3})$ incident changes by
[bounded displacement](lem-pinned-arms.md#summation-without-a-cost-for-every-tested-vertex),
using $k=1/(p^2 l)$ for the terminal coordinate and
$l\asymp p^{-2/3}$. Thus their cost is
$O((\log K)^2 p^{4/3}t^2)$. Both are $o(1/K)$. Integrating
the derivative and using this comparison at the shifted
position proves (2).

## Propagating the inequality through a region of inclusion

Let $P^+$ be any refinement of $P$ and $Q^-$ any coarsening
of $Q$ satisfying both mesh bounds with fixed constants.
Assume the translated domain of $Q^-$ lies inside that of
$P^+$ throughout the comparison band, up to height $Y$.
Then
$$
 U_{P^+}(z)\ge (1+c_5 T/K)U_{Q^-}(z+T)
 \qquad(K\le\operatorname{Re}z\le2K+1,\ 0<y\le Y)             \tag{4}
$$
on the translated domain. We verify this assertion also
arbitrarily close to its bottom, so it gives a normal
derivative comparison on common arcs.

Write $V=U_{Q^-}(z+T)$. By monotonicity (2) persists for
these two rows on top. On the translated domain in the
rectangle of (2), $W=(1+cT/K)V-U_{P^+}$ is nonpositive
on top and on the bottom. Its positive part on the two
vertical sides is bounded by $C A y$. A harmonic majorant
from either side is
$$
 C A Y e^{-\pi d/(2Y)}\sin(\pi y/(2Y)),
$$
where $d$ is horizontal distance from that side. Add both
majorants. Thus $W\le C A y K^{-4}$ at distance at least
$K/10$ from the vertical sides, choosing $C_1$ large.

To compare with $V$ down to height zero, choose vertical
lines near $5K/6$ and $7K/3$, each through the center of
a bottom disk of the translated domain of radius
$h\asymp t^{4/3}$. All surrounding bottom heights are
$O(h)$ by the [cut estimates](thm-fan-order.md#boundary-order-down-to-the-two-cuts),
since the scaled initial denominators are comparable
to $t$. On each of these lines
$$
 V\gg A(y-h),\qquad W\le C A (y-h)K^{-4}\quad (h<y\le Y).
$$
Indeed the rectangular barrier there gives $V\gg A y$ above
twice the surrounding maximum height, since $V\gg A Y$
on the top by the mesh bounds. Along the central vertical
line down to $3h/2$ a bounded Harnack chain at scale $h$
suffices. From $3h/2$ to $h$ use Harnack in the disk of
radius $h/2$ tangent above the central arc. The estimate
for $W$ only needs a correction for $y<3h/2$. In the
annulus about the bottom disk with radii $h,2h$, on the
part above the graph, compare with the radial logarithm
having values $0,C A h K^{-4}$. This yields the stated
linear bound. Subtracting $(cT/(2K))V$ from $W$ therefore
makes it nonpositive on both selected lines. The maximum
principle gives (4), with $c_5=c/2$.

## Retests at the two rows

For a subset of indexed leaves, adding it to $P$ means
doing all the indicated splits in those leaves, and
subtracting it from $Q$ means restoring the unsplit leaves
in their shifted positions. Both operations are legal since
each leaf is a node of the translated tree. Write $E$ for
the complement of $S$ among the indices. Compare the
following two refinements:
$$
 P+E\ \longrightarrow\ P+E+S,\qquad
 Q-S\ \longrightarrow\ Q .
$$
In both before and after pairs the upper domain in the
first row contains the translated one in the second,
throughout the comparison band. Indeed on a tested leaf
the rows agree there, and elsewhere the first row contains
the union of the split sets. The mesh bounds hold in
each hybrid since all denominators change by bounded
factors under the translation.

Let $F$ denote scaled fixed-tip loss. Apply (4) to the
two Green functions **before** refinement, then to the
weighted harmonic payoffs **after** refinement. On each
tested old arc the first comparison holds for inward
normal derivatives, by division by distance at a common
zero boundary. Integrating the second comparison against
these exit densities gives
$$
 F(P+E)-F(P+E+S)\ge
 (1+c_5 T/K)^2\big(F(Q-S)-F(Q)\big).
$$
This is the [two-factor stopping identity](lem-hit-contraction.md#multiplying-the-two-factors):
the gain is the new payoff at first hit of the old arc.
Derivative times arclength is invariant under the charts.
All altered arcs lie in the range of (4).

The first gain exceeds $F(P)-F(P+S)$ by at most a constant
times the pair sum in (1). Indeed an extra path must lose
its hit at both a tested and an untested leaf. Use the
[pair estimate (1)](lem-pair-changes.md#pairs-of-changes),
whose proof uses only the mesh bounds for the two rows
$P,P+E+S$. With $a=\sum_{i\in S}n_i$, the price comparisons
at the original $P,Q$ give
$$
 F(P)-F(P+S)\le a+\epsilon+O(a/R^2),\qquad
 F(Q-S)-F(Q)\ge a-\epsilon-O(a/R^2)
$$
by [the transfer estimate](lem-price-transfer.md#a-difference-estimate).
Since $K\le C_0 R$, combining these inequalities and
absorbing $O(a/R^2)$ proves (1).
