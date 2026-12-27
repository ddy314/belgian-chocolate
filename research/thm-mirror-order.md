---
id: T-MIRROR-ORDER
status: proved
statement: "For all large m, every m-leaf tree with squared height at least Gₘ−m⁻³ has every split left of 1/2 also present in reflection on the right. The right half has Ω(m) more splits. Even comparing any two such trees, left splits occur in reflection on the other right half whenever their mediants are at distance at least m^(−σ) from 1/2, for each 0<σ<118/255."
requires: [L-MIDPOINT-SLOPE, L-MIRROR-FIELDS, T-INCIDENT-ORDER, T-LOCAL-PRICE, T-PRICE-DEFECT, L-PRICE-TRANSFER, L-PAIR-CHANGES, L-HIT-CONTRACTION, T-TWO-SPLIT-SIZE, L-ARM-PRECISION, L-FAREY-SAMPLING, T-ONE-STEP]
---

# The left half of an optimal tree fits in the right half

[Structure](main-structure.md) · [L-MIDPOINT-SLOPE](lem-midpoint-slope.md) · [L-MIRROR-FIELDS](lem-mirror-fields.md) · [T-INCIDENT-ORDER](thm-incident-order.md) · [T-LOCAL-PRICE](thm-local-price.md) · [T-PRICE-DEFECT](thm-price-defect.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-PAIR-CHANGES](lem-pair-changes.md) · [L-HIT-CONTRACTION](lem-hit-contraction.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [L-FAREY-SAMPLING](lem-farey-sampling.md) · [T-ONE-STEP](thm-one-step.md)

Write $\mathcal A_m$ for the $m$-leaf trees with
$G=\alpha^2\ge G_m-m^{-3}$ and write $P_L,P_R$ for the
subtrees after the root split. Use reflection $*$ of
ordered trees, interchanging left and right at each node.
We will prove, for all sufficiently large $m$,
$$
                    P_L^*\subseteq P_R,\qquad
                 |P_R|-|P_L|\gg m\qquad(P\in\mathcal A_m),    \tag{1}
$$
where inclusion is in split sets. The two halves are
compared by **physical reflection** $x\mapsto1-x$.
They have the same Farey grids after this reflection.

For any two $P,Q\in\mathcal A_m$ and fixed
$0<\sigma<118/255$ we will also show
$$
        v\in Q,\quad v\le 1/2-m^{-\sigma}
                            \quad\Longrightarrow\quad 1-v\in P     \tag{2}
$$
for all sufficiently large $m$. In (2) splits are labeled
by their mediants. The center is the original one throughout.

## The places where we compare a full change

Use a supporting price and its scale $R\asymp\sqrt m$ as
in [T-PRICE-DEFECT](thm-price-defect.md). All our competing
trees have both mesh bounds and bounded $J_G$ excess, by
[T-ONE-STEP](thm-one-step.md#fixed-count-winners). The
terminal neighbor denominator at $1$ of $P$ is strictly
larger than the one at $0$ of $Q$ by [L-ARM-PRECISION](lem-arm-precision.md)
and $w(1)>w(0)$ from [L-MIDPOINT-SLOPE](lem-midpoint-slope.md).
Thus no left split incident to zero can be missing in
reflection. For $P=Q$ the same is true for left splits
incident to $1/2$ by [T-INCIDENT-ORDER](thm-incident-order.md).

On the right take all leaves of $P$ which split under
reflection of the left part of $Q$. For each such leaf
record **all** the further splits from the latter.
In comparing different trees omit the leaves incident to
$1/2$. Any changes thus omitted are supported at distances
$O(R^{-4/3})$ from $1/2$ by the mesh bound for $P$.
For any retained leaf $i$ let $l_i$ be its scaled length,
$x_i$ its physical midpoint, $D_i=x_i-1/2$, and $n_i$
the number of recorded splits. Then
$$
              \min(D_i,1-x_i)\gg1/R,\qquad
              1\le n_i\ll l_i,\qquad l_i\gg1 .               \tag{3}
$$
For the first bound follow either the endpoint $1$ or the
vertex $1/2$ along its incident branch until a side cell
is cut off containing the split. This cell has both
integer denominators differing by at most two and must
itself split. Thus both are $O(R)$ by the split lower
weight bound. Its distance from the vertex is $\gg1/R$
by the determinant identity. For the last two bounds,
the weight of $i$ is bounded above and below, being a
leaf and a reflected split. When its smaller scaled
denominator $p$ is bounded below the number of further
splits is bounded. Otherwise $l_i\asymp p^{-2/3}$ and
all further splits retain the small endpoint $u$ of $i$.
Its predicted terminal position in $P$ is at least the
one at $1-u$ in $Q$, by (4) of L-MIDPOINT-SLOPE.
At either point the error in the position is $O(p^{-2/3})$
by the bounded displacement in L-ARM-PRECISION.
This proves (3).

## A lower bound for a reflected gain

Use the loss $F=R^4D$ at the fixed smooth tip. We compare
two groups of refinements of the same recorded leaves,
one on the right and one reflected to the left. Before the
refinements let the rows be $A,B$ respectively, and after
them let the rows be $A',B'$. Suppose the four rows are
between the intersection and union of $P,Q,P^*,Q^*$.
On the tested leaves $i\in S$ the two refinements coincide
under reflection. Suppose the right domain contains the
reflected left domain throughout the lower bands of
[L-MIRROR-FIELDS](lem-mirror-fields.md) at $x_i$, both
before and after the refinements. Then
$$
      F(A)-F(A')\ \ge\ F(B)-F(B')+c_1\sum_{i\in S} n_i D_i .   \tag{4}
$$

Indeed apply L-MIRROR-FIELDS to the Green functions before,
for their inward derivatives on each corresponding old
arc, and to the payoffs after, for their values on that
arc. The whole arc fits in the smaller band since the
physical diameter is $O(R^{-4/3})$ and (3) holds. The
[two-factor identity](lem-hit-contraction.md#multiplying-the-two-factors)
computes the gain as the integral of the new payoff at
first hit of these old arcs, using the old Green derivative
divided by $2\pi$. Boundary density times arclength is
preserved in the chart. By the product of the smooth
normal slopes, the ratio of integrands on arc $i$ is
bounded below in the comparison by
$$
       (1-\epsilon D_i)^2 w(x_i)/w(1-x_i)\ \ge\ 1+c_2 D_i .
$$
Here take $\epsilon>0$ sufficiently small and integrate
(4) of L-MIDPOINT-SLOPE from $1/2$ to $x_i$.

The left gain on a given arc is at least its gain if only
that leaf is refined, since this leaves the old hit measure
unchanged and can only reduce the new payoff. This latter
gain in $F$ is $\gg n_i$. In fact each unit step has
$W\asymp1$ and both mesh bounds, so the
[full step estimate](thm-two-split-size.md#integrating-the-derivative)
gives a gain $\gg1$ in scaled squared height, also in $F$
by [L-PRICE-TRANSFER](lem-price-transfer.md#a-difference-estimate).
This proves (4).

## Sorting a single row

Take $P=Q$ and use all recorded leaves for $S$.
Let $C$ have the old right half and the intersection of
the two halves on the left, reflecting the right half
for the intersection. Compare two refinements starting
at this **same** $C$. On the left they restore $P$.
On the right they give $P'$ with the union on the right
and intersection on the left. Before and after, the
required inclusion holds on the entire half, with no
exception. Hence
$$
         F(P)-F(P')\gg\sum_{i\in S} n_i D_i
                             \gg R^{-1}\sum_{i\in S} n_i .
$$
Passing through $C$ costs $O(R^{-2}\sum n_i)$ by transfer.
The count is unchanged, so even one missing split would
give an improvement in $G$ of order at least $R^{-5}$.
This contradicts the allowed error $m^{-3}$ and proves
the first assertion of (1).


## The surplus on the right

Take reduced $v$ in $[2/3,3/4]$ with denominators in
$[\delta R,2\delta R]$ for small fixed $\delta>0$.
There are $\gg\delta^2 R^2$ of them by
[Farey counting](lem-farey-sampling.md), for instance by
Möbius inversion on the numerator. Both $v$ and $1-v$
are forced by the leaf bound. The rightward terminal
position at $v$ exceeds the leftward one at $1-v$ by
$\gg\delta^{-4/3}$, since the density ratio is bounded
away from one on this interval and the errors are
$O(\delta^{-2/3})$. The two grids match. Count the last
of these extra steps. Its other integer denominator is
$\gg\delta^{-1/3} R>2\delta R$, so different $v$ count
different splits, all absent under reflection on the
left. Together with inclusion this proves (1).

## Comparing any two rows

Let $S$ now be any subset of the recorded leaves, $T$
its complement among the recorded ones. Write $P+S$
for performing the recorded refinements on the right,
$Q-S$ for undoing them on the left. Use in (4)
$$
    A=P+T,\qquad A'=P+T+S,\qquad B=Q-S,\qquad B'=Q.
$$
In both comparisons the right domain contains the
reflected left everywhere in the bands in question.
Outside the tested leaves one has taken the union
on the right, except possibly in the omitted central
leaf, which is disjoint from the bands by (3).
On the tested leaves there is equality of the two graphs.
All hybrids are legal by the tree intersection rule.

In the right gain, replacing $P+T$ by $P$ as the starting
row costs at most a constant times
$$
 \sum_{i\in S,\,j\in T}\frac{n_i n_j}{R^4 |x_i-x_j|^2}.
$$
This is the [two-change estimate](lem-pair-changes.md#pairs-of-changes)
for losing hits on both groups. Each of the two retests
$P\to P+S$, $Q\to Q-S$ can improve $J_G$ by at most
$C m^{-\sigma'}\sum_{i\in S} n_i$, where
$\sigma<\sigma'<118/255$, by
[T-LOCAL-PRICE](thm-local-price.md). The two count
terms cancel. Transfer and (4) thus imply
$$
 \sum_{i\in S} n_i D_i\ll
       m^{-\sigma'}\sum_{i\in S}n_i+
       \sum_{i\in S,\,j\in T}\frac{n_i n_j}{R^4 |x_i-x_j|^2}.
                                                               \tag{5}
$$
Put $f(t)=\sum_{D_i\ge t}n_i$. For $t$ at least any
fixed positive multiple of $m^{-\sigma}$, use
$S=\{i:D_i\ge y\}$ with $y$ uniform on $[t/2,t]$.
The first term on the right is absorbed for all large
$m$. A pair is cut with probability at most
$2|x_i-x_j|/t$. For each fixed $i$,
$$
       \sum_{j\ne i}\frac{n_j}{R^2|x_i-x_j|}\ll \log R.
$$
In fact in scaled distances $[L,2L]$, $j\ne i$, the
disjoint leaves $j$ have length at most $4L$ and total
length $O(L)$. Use (3) and sum from a constant to $R^2$.
Consequently
$$
                f(t)\ll\frac{\log R}{R^2 t^2}\,f(t/2).
$$
Since $2\sigma<1$, a fixed number of iterations from
$t=m^{-\sigma}/2$ makes the right side $o(1)$, using
$f\le m$ and the same absorption for all those smaller
arguments. Thus the integer $f(t)$ vanishes. An omitted
central change or a change inside a leaf with smaller
$D_i$ cannot reach distance $m^{-\sigma}$ since the
leaf lengths are $O(R^{-4/3})$. This proves (2).

This gives an entire half-tree comparison at each size,
without assuming that winners at consecutive sizes are
nested. It allows two candidates to have distinct extra
splits on the right.
