---
id: L-PRICE-SPLICE
status: proved
statement: "For μ=Φ′(s∞)/R⁴, Φ(s)=tan²(πs), put J_G(P)=(Φ(s∞)−Φ(s(P)))/μ+|P|. Between nested rows with the scaled mesh bounds and J_G within O(R⁻²) of its minimum, every intermediate count can be attained at J_G cost min J_G+Oη(R^(−16/51+η)) for every η>0. Test prefixes of the changed leaves in midpoint order and adjust one step each at distinct rational vertices."
requires: [L-PRICE-TRANSFER, L-CHANGE-WINDOW, L-PAIR-CHANGES, L-ARM-PRECISION, L-CONTACT-COST, T-SPLIT-INTERACTION, L-PINNED-ARMS]
---

# Prescribing the count by moving a single interface

[Order and accuracy](main-asymptotic.md) · [Fixed orders](main-fixed-order.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-CHANGE-WINDOW](lem-change-window.md) · [L-PAIR-CHANGES](lem-pair-changes.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [L-CONTACT-COST](lem-contact-cost.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-PINNED-ARMS](lem-pinned-arms.md)

Use $J_G,J_F,R$ of L-PRICE-TRANSFER. Let $P\subset Q$
in split sets satisfy the two scaled mesh bounds and
$J_G(P),J_G(Q)\le\min J_G+O(R^{-2})$. If
$|P|\le m\le |Q|$, we prove for every $\eta>0$ that one
of a polynomial list of trees $T$ of count $m$ satisfies
$$
 J_G(T)\le\min J_G+O_\eta(R^{-16/51+\eta}).                   \tag{1}
$$
Both endpoint counts are immediate. We may take $\eta$
arbitrarily small below.

## Finding a cut with few changes on all scales

Use the changed leaves, midpoints $x_i$, split counts $n_i$
of [L-CHANGE-WINDOW](lem-change-window.md) and events $E_i$ of [L-PAIR-CHANGES](lem-pair-changes.md).
For a real $t$ perform all the subdivisions of the changed
leaves with $x_i\le t$, obtaining a tree $S_t$. Performing
the remaining subdivisions alone gives a second tree $S'_t$.
Both are between $P,Q$ in split sets and use only their
leaves. Counts add to $|P|+|Q|$.

Put $X=R^{196/255}$ and take $t_0$ at a midpoint where
$|S_t|$ crosses $m$. Let $\nu=\sum_i n_i\delta_{x_i}$
be the measure of the changes. Every interval of length
$X$ has measure $O_\epsilon(R^{52/85+\epsilon})$ for any
fixed small $\epsilon>0$. Consequently there is
$t\in[t_0-X/2,t_0+X/2]$ such that
$$
 \nu([t-d,t+d])\ll_\epsilon d R^{-8/51+\epsilon}
                                  \quad\text{for every }d>0. \tag{2}
$$
For $d\ge X$ cover by intervals of length $X$. For the
smaller radii restrict the measure to $[t_0-2X,t_0+2X]$.
A subset of the possible cuts where (2) fails with
constant $C$ has length at most
$C'_\epsilon R^{52/85+\epsilon}/(C R^{-8/51+\epsilon})$.
Indeed enlarge each offending interval slightly to be
open with the same strict inequality. On any compact
subset take a finite subcover, select a longest remaining
interval and discard all those meeting it, and repeat.
The selected intervals are disjoint and their triples
cover the compact set. Sum their lengths using the
mass defining the violation. This proves the length
bound by inner regularity. Take $C$ sufficiently large.
The interval of cuts may extend outside the whole row.
Every cut there also satisfies
$$
 |m-|S_t||\ll_\epsilon R^{52/85+\epsilon}                     \tag{3}
$$
by the window estimate including the jump at $t_0$.

## The cost across the cut

The absolute change of the sum of the two fixed-tip costs
is at most
$$
 \sum_{x_i\le t<x_j}\operatorname{mass}(E_i\cap E_j).         \tag{4}
$$
Indeed an event hitting a final disk of $Q$ contributes
equally before and after. Off that event each changed leaf
can only lose its original hit. The difference of the
sums of union indicators is one exactly when a hit is
lost in each of the two groups. Apply the union bound to
the nonnegative final payoff. This keeps both complete
subrows on each changed interval.

Group the pairs by $d\le x_j-x_i<2d$ dyadically. The two
centers lie within $2d$ of $t$. By (2) and
[the joint estimate](lem-pair-changes.md#pairs-of-changes)
their total contribution at each scale is
$$
 O\big(\nu([t-2d,t+2d])^2/d^2\big)
             =O_\epsilon(R^{-16/51+2\epsilon}).
$$
Changed leaves have length bounded below since they split
in $Q$. Thus only $O(\log(2R))$ scales occur.
By [L-PRICE-TRANSFER](lem-price-transfer.md#a-difference-estimate)
the difference between (4)'s fixed-tip calculation and
the required comparison of $J_G$ costs is at most
$O((|Q|-|P|)/R^2)=O_\epsilon(R^{-20/39+\epsilon})$ using
the global count difference in L-CHANGE-WINDOW. The two
splice costs are both bounded below by $\min J_G$.
Consequently $S=S_t$ at this cut satisfies
$$
 J_G(S)-\min J_G\ll_\epsilon R^{-16/51+2\epsilon}\log(2R).
                                                               \tag{5}
$$

## Distributing the remaining integer error

Put $h=|m-|S||$. If positive, take the first $h$ distinct
reduced fractions strictly between zero and one in order
of increasing denominator, then increasing numerator.
Their largest denominator is $O(\sqrt h)$ by the totient
sum. By (3) they all have scaled denominator
$z=q/R=o(1)$. The tree $S$ contains these vertices by the
leaf bound. On the right branch at each, move the terminal
position one step forward to form $S^+$, or move each
one step back to form $S^-$. These moves are all legal and
independent: the [early stops](lem-pinned-arms.md#one-local-comparison)
are disjoint and past them all side intervals are leaves by
the two mesh bounds. Write $S_i^\pm$ for the individual
moves.

For any such move under the mesh bounds,
$$
 J_G(S_i^+)+J_G(S_i^-)-2J_G(S)\ll z^{4/3}.                 \tag{6}
$$
In fact the [strip interpolation](lem-arm-precision.md#interpolating-at-one-or-two-walls)
for $J_F$ divided by $N=z^{-4/3}$, up to a constant, is
uniformly bounded and holomorphic on a fixed neighborhood
of the wall position divided by $N$. This used only the
mesh bounds and an unchanged exterior. Thus Cauchy's
estimate bounds the centered difference after undoing
the scaling by $O(N/N^2)$. The count is affine.
Transfer the two unit increments at cost $O(R^{-2})$
by L-PRICE-TRANSFER, sufficient since $z\ge1/R$.

By [submodularity of $J_G$](thm-split-interaction.md),
the increment for all additions is at most the sum of the
individual increments based at $S$. The same holds for
all deletions: apply submodularity to two partial deletion
sets with disjoint deleted elements, whose union of
remaining splits is $S$. Hence
$$
 J_G(S^+)+J_G(S^-)-2J_G(S)
 \ll h(\sqrt h/R)^{4/3}
 \ll_\epsilon R^{-16/51+5\epsilon/3}.                        \tag{7}
$$
Both trials cost at least $\min J_G$. Equations (5),(7)
give (1) for the trial of count $m$, taking $\epsilon$
sufficiently small in terms of $\eta$.

The construction tests one deterministic choice of moves
for each prefix, omitting illegal trials. The existence
argument for a cut requires no real parameters in this
enumeration.
