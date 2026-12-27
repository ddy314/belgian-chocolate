---
id: T-FAN-INTERLACE
status: proved
statement: "On either incident progression at a vertex of denominator q, let Pᵣ,Qᵣ be the side trees cut off at other denominator r in two rows under the mesh bounds and within ε=o(1) of the same J_G minimum. For K large and t=Kq/R≤C₀, the sum of missing splits |Qᵣ₊q ∖ Pᵣ| over K≤r/q≤2K is O(Kε). At a price switch Qᵣ₊q⊆Pᵣ for every r≥Cq. Orient all trees consistently, without reflection."
requires: [L-FAN-SHIFT, L-FAN-WINDOW, T-OPTIMAL-MESH, L-PRICE-TRANSFER, L-PRICE-GAP]
---

# Interlacing between two rows at one price

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-FAN-SHIFT](lem-fan-shift.md) · [L-FAN-WINDOW](lem-fan-window.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-PRICE-GAP](lem-price-gap.md)

In the notation and hypotheses of L-FAN-SHIFT let $j=r/q$
run by unit steps and write
$$
 d_j(T;P,Q)=\#\{\text{splits in }Q_{j+T}
                          \text{ absent from }P_j\}.
$$
Here the subscript denotes the position $j$ in the inverted
chart, and we use the same orientation throughout.
Assume $\epsilon=o(1)$ as $K\to\infty$. We prove
$$
 \sum_{K\le j\le2K} d_j(1;P,Q)\ll K\epsilon.                 \tag{1}
$$
In particular all these inclusions are exact whenever
$K\epsilon$ is sufficiently small. We do not assume the
two rows are nested, or even different.

## First use a longer translation

For $1\le T\le K/8$, index the missing subtrees and their
masses $n_i$ as in L-FAN-SHIFT. Let $j_i$ be the position
of the unit cell containing leaf $i$. For each $i$,
$$
 \sum_{l\ne i}\frac{n_l |j_i-j_l|}{|x_i-x_l|^2}
                  \ll \log(2K).                             \tag{2}
$$
Indeed each unit cell has mass $O(t^{-2})$ by
[the cell count](lem-fan-window.md) applied to the translated
tree. The distances in the scaled original coordinate
are comparable to the inverted distances times $t^{-2}$
throughout. Thus for unit separations $h\ge2$ the cost
is $O(t^2/h)$ per separation.

For adjacent cells use $n_l\ll l_l^2$ for the leaf length
$l_l$ as in [(5) of L-FAN-WINDOW](lem-fan-window.md#changes-near-the-base-vertex).
The hybrid mesh bounds apply. Every changed leaf has smaller
endpoint denominator $b_l\ll1$ in scaled units, since its
weight is bounded below in the hybrid tree. Its length is
$O(b_l^{-2/3})$. If this endpoint is also the smaller endpoint
of $i$ there is at most one such other leaf and the bound
is constant by disjointness. For each dyadic class
$B\le b_l<2B$ with distinct indicated endpoints from that
of $i$, their separation is at least $1/(4B^2)$ and their
distance from the indicated endpoint of $i$ is $\gg1/B$,
by the Farey determinant. Each occurs at most twice.
Midpoint distances are at least half the distances of
these endpoints by disjointness. Summing inverse squares
outward and multiplying by $O(B^{-4/3})$ gives
$O(B^{2/3}+B^{8/3})$, summable. This proves (2).

Choose two independent cuts between unit cells, uniformly
in the two ranges $[K,5K/4]$, $[7K/4,2K]$. In (1) of
[L-FAN-SHIFT](lem-fan-shift.md) use all indexed leaves
between the cuts. The probability that $i$ is tested and
$l$ is not is at most $C|j_i-j_l|/K$. Summing (2) gives
$$
 \sum_{5K/4\le j\le7K/4} d_j(T;P,Q)
 \ll K\epsilon/T+
       \frac{\log(2K)}T\sum_{K/2\le j\le3K}d_j(T;P,Q).       \tag{3}
$$
One can choose the cuts outside the closed middle range,
using the positions $j$ of whole cells. A fixed enlargement
of the original band is harmless: cover it by finitely many
middle ranges in (3), each time using a fixed multiple of
$K$. In a fixed number of repetitions, the enlargements
stay in a fixed compact range of ratios to $K$. The
hypotheses hold with a larger fixed $C_0$, provided $T=o(K)$.

Set
$$
 T_0=\left\lceil \sqrt{K(\epsilon+K^{-1/2})}\right\rceil.
$$
For either $T=T_0$ or $T_0-1$, apply (3) eight times,
ending with the trivial $O(Kt^{-2})$ bound.
Since $K(\log(2K)/T)^8=O(1)$, this gives in every fixed
enlargement
$$
 \sum_j d_j(T;P,Q)\ll t^{-2}+K\epsilon/T.                   \tag{4}
$$
All constants are independent of $\epsilon$.

## A sparse set of defects for translation by one

For a split set $U$ use $\# U$ for its size. At $T=T_0$,
$$
 \begin{aligned}
 d_j(1;P,Q)
 &\le d_{j+1-T}(T;P,Q)+\#(P_{j+1-T}\setminus P_j)\\
 &=d_{j+1-T}(T;P,Q)+\#P_{j+1-T}-\#P_j+
                        d_{j+1-T}(T-1;P,P).
 \end{aligned}
$$
The signed count differences telescope up to $O(Tt^{-2})$
at the ends. In the band $K/2\le j\le3K$, (4) therefore
gives
$$
 H:=\sum_j d_j(1;P,Q)\ll T_0t^{-2}+K\epsilon/T_0
                                 =o(\sqrt K\,t^{-2}).        \tag{5}
$$
This uses $t\le C_0$, with no lower bound on $t$.

Now use the indexed leaves for **translation by one**.
In the original scaled horizontal coordinate place mass
$n_i$ at the midpoint $x_i$ of each. Their total mass is $H$.
In either of the two cut ranges in (3) there is an interval
of length $\gg Kt^{-2}$ in this coordinate. Choose a cut
in each, a fixed fraction away from the extremes, so that
for every $r>0$ the total mass within $r$ of the cut is
at most $D r$, where
$$
 D=C H t^2/K=o(K^{-1/2}).
$$
Indeed the union of intervals violating the test has length
$O(H/D)$ by the one-dimensional covering inequality: from
any finite subcover greedily take disjoint intervals in
decreasing length and then triple them to cover the rest.
Use compact subsets of the open exceptional set and take
$C$ sufficiently large. The zero mass case needs no test.

A midpoint must be at least $1/D$ away from such a cut.
For any $i$ on one side, summing $n_l/|x_i-x_l|^2$ over
the other side costs $O(D^2)$: use dyadic distances of
$x_l$ from the cut starting at $1/D$. Retest now all
indexed leaves whose **midpoints** are between the two
cuts. The permission to choose arbitrary leaves in
[L-FAN-SHIFT](lem-fan-shift.md) is important here.
Writing $a$ for their total mass, that lemma with $T=1$
gives
$$
 a/K\ll\epsilon+D^2 a.
$$
Absorb the second term by (5). This proves (1) on the
middle range and hence on the entire band by a bounded
cover. Equivalently there are fixed thresholds for large
$K$ and small $\epsilon$ making (1) valid uniformly.

## Applications at one price

At an exact switch every active row obeys the two mesh
bounds by [T-OPTIMAL-MESH](thm-optimal-mesh.md) and
[the price scale](lem-price-transfer.md). Take $\epsilon=0$
in (1). For a sufficiently large fixed $C$, any two
such rows satisfy, in the original denomination notation,
$$
 Q_{r+q}\subseteq P_r,\qquad P_{r+q}\subseteq Q_r
 \qquad(r\ge Cq).
$$
Both comparisons concern side trees where the indicated
indices exist. A later side tree with initial denominator
above $C_0 R$ is a leaf for $C_0$ large, so that case is
automatic. The result includes $P=Q$. Both comparisons
also hold at neighboring grid entries of
[L-PRICE-GAP](lem-price-gap.md) with returned sizes
comparable to the scale $M$ of that list, since the common
scaled excess is $O(M^{-7})$ and $K=O(\sqrt M)$ on every
nontrivial comparison.

For any consecutive run of common cells of other denominators
in $[t,2t]$ in scaled units, $p\le t\le C_0$, two such rows
differ in at most $O(t^{-2})$ splits inside these cells.
Indeed apply (1) when $K$ is large. At each position except
the last, both trees contain both side trees of the next
position. The intersection size at one position thus
dominates the union size at the next. The differences of
union and intersection sizes telescope to at most the first
union size, $O(t^{-2})$. Bounded $K$ follows by direct
counting. With general small excess the same argument costs
$O(t^{-2}+K\epsilon)$ by (1) applied to the four ordered
pairs. These counts omit changes to the terminal incident
leaf itself.
