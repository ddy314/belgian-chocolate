---
id: L-FAN-MATCH
status: proved
statement: "Take two interior vertices v,v′, possibly the same, on rows under the mesh bounds and within O(1) of minimum of their respective J_G. Put p=q/R, p′=q′/R′ and β=p/w(v)^(1/4), β′=p′/w(v′)^(1/4). When p′≍p→0, either of their inverted fans, aligned by a translation of size ≤1 in the respective outward coordinates, differs from the other over K≤x≤2K in O((pK)⁻²(√K+K|log(β′/β)|)) splits, for K large and pK bounded."
requires: [T-FAN-ORDER, L-FAN-SHIFT, T-FAN-INTERLACE, L-PRICE-TRANSFER, L-RESPONSE, L-PAIR-CHANGES]
---

# Comparing different vertices, also comparing the two sides of one

[Structure](main-structure.md) · [T-FAN-ORDER](thm-fan-order.md) · [L-FAN-SHIFT](lem-fan-shift.md) · [T-FAN-INTERLACE](thm-fan-interlace.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-RESPONSE](lem-boundary-response.md) · [L-PAIR-CHANGES](lem-pair-changes.md)

Take rows $P,Q$ under the mesh bounds with excess $O(1)$
in $J_G$ at scales $R,R'$, respectively. Choose one
**interior** vertex $v=a/q$ in $P$ and one $v'=a'/q'$
in $Q$. The rows or the vertices may be the same. Take
one side of each vertex and use the coordinates inverted
as in [T-FAN-ORDER](thm-fan-order.md#the-coordinate-and-the-reflected-change),
always orienting the unit grid in increasing inverted
distance from the central gap. More precisely the coordinate
increases along the chosen wing towards its terminal wall.
Either choice of side is allowed independently.

Let
$$
 p=q/R,\quad p'=q'/R',\quad
 \beta=p w(v)^{-1/4},\quad \beta'=p' w(v')^{-1/4},\quad
 \Delta=|\log(\beta'/\beta)|.
$$
Suppose $p'\asymp p\to0$, with $K$ sufficiently large
and $t=pK\le C_0$ for a fixed constant. For a unit grid
of $P$ with positions $j$ let $j+\theta$ be the matching
grid for $Q$, $|\theta|\le1$. Denote their trees by
$P_j,Q_{j+\theta}$. Then
$$
 \sum_{K\le j\le2K}\#(P_j\triangle Q_{j+\theta})
          \ll t^{-2}(\sqrt K+K\Delta).                      \tag{1}
$$
All comparisons of trees are in split sets in the indicated
orientation. Uniform constants are allowed for compact
ranges of $p'/p$. By the cell count used in
[T-FAN-INTERLACE](thm-fan-interlace.md) the sum is trivially
$O(K t^{-2})$, so we may assume $\Delta$ sufficiently small.

## A translation longer than the height error

In [L-FAN-SHIFT](lem-fan-shift.md) replace the translation
by $T+\theta$, where $T$ is an integer satisfying
$$
 C(\sqrt K+K\Delta)\le T\le K/8 .
$$
We explain the changes needed for (1) of that lemma. Use
the individual fixed-tip weighted payoffs and Green functions
for each row. Their smooth normal slopes at their respective
vertices will be denoted by $a_P^U,a_P^G$ and $a_Q^U,a_Q^G$,
in the original logarithmic coordinate. Divide each field
by $a_P^U/q^2$, $a_P^G/q^2$ or the corresponding primed
quantity. At the top height $Y=K/(C_1\log K)$ of L-FAN-SHIFT,
each of the four normalized fields equals
$$
 \frac{Y}{x^2+Y^2}
   \left(1+O\left(K^{-1}+K^{-2/3}\log^2 K\right)\right)
$$
in its own coordinate for $x\asymp K$ in the required band.
This is the interior case of
[(2) in T-FAN-ORDER](thm-fan-order.md#three-fields-above-the-row)
and the all-disk bound in L-FAN-SHIFT. Thus each normalized
field on the first row dominates the corresponding translated
one by a factor $\ge 1+cT/K$. This uses only the individual
bounds, with no common exterior.

Use the [same propagation through an included region](lem-fan-shift.md#propagating-the-inequality-through-a-region-of-inclusion)
for the normalized fields. In the two retests, the product
of the two normalizing factors for the first row, including
its loss scaling, is
$$
 R^4 a_P^U a_P^G/q^4 = 2 w(v)/p^4=2\beta^{-4}
$$
by [the density identity](lem-boundary-response.md#the-density).
For the other row it is $2(\beta')^{-4}$. The quotient
therefore costs at most $e^{4\Delta}$. Choosing $C$ large
leaves a factor at least $1+c'T/K$ in the comparison of
the two scaled gains. The hybrid mesh bounds still hold
since corresponding denominators are comparable by positivity
of the columns. Each price retest is in its own row with
unit cost per leaf. Their transfer errors per split are
$O(R^{-2}+(R')^{-2})=O(K^{-2})$.
Thus with the very same indexed leaves the conclusion
of L-FAN-SHIFT holds, with the additive term now $O(1)$.
It holds also when $P=Q$ as the two trials are separate.

## Returning to the prescribed alignment

Set $d_j(T)=\#(Q_{j+\theta+T}\setminus P_j)$.
Apply the averaging of (2),(3) of
[T-FAN-INTERLACE](thm-fan-interlace.md#first-use-a-longer-translation)
four times. Use a single integer $T$ of size
$C_2(\sqrt K+K\Delta)$ with the constant large enough
for the finitely many enlarged ranges. Then take
$\Delta$ sufficiently small and $K$ large to ensure
the upper translation bound on all of them. The pair
cost in the first row is the same estimate of
[L-PAIR-CHANGES](lem-pair-changes.md) used there. We obtain
$$
 \sum_j d_j(T)\ll t^{-2}+K/T
$$
on the desired range and fixed enlargements. This follows
from $K(\log(2K)/T)^4=O(1)$ and the geometric sum of the
additive bounds $O(K/T)$. We also have this bound for
$P$ compared with itself at shift $T$ and offset zero.
Now
$$
 \#(Q_{j+\theta}\setminus P_j)
 \le d_{j-T}(T)+\#P_{j-T}-\#P_j+\#(P_j\setminus P_{j-T}).
$$
The middle terms telescope at cost $O(Tt^{-2})$. The
other two terms have the bound just proved. Since
$K/T\ll T$ this proves one direction of (1). Interchange
the two rows and reverse the offset to prove the other,
enlarging the range by a bounded factor if needed.
