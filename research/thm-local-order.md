---
id: T-LOCAL-ORDER
status: proved
statement: "In any interval of scaled length m^γ, γ<4/51, the split sets of all m-leaf trees within m⁻³ of the optimal squared height form a chain after restriction by parent midpoint, for all sufficiently large m. For these trees the interlacing by one side interval is exact at every vertex with m^(19/510+η)≤q and other denominator r≥Cq."
requires: [T-LOCAL-PRICE, T-TWO-SPLIT-SIZE, T-PRICE-DEFECT, T-OPTIMAL-MESH, T-FAN-INTERLACE, L-FAN-SHIFT, T-FAN-ORDER]
---

# Local order in the full family of competing trees

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [T-LOCAL-PRICE](thm-local-price.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-PRICE-DEFECT](thm-price-defect.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-FAN-INTERLACE](thm-fan-interlace.md) · [L-FAN-SHIFT](lem-fan-shift.md) · [T-FAN-ORDER](thm-fan-order.md)

Write $\mathcal A_m$ for all trees of size $m$ with
$G=\alpha^2\ge G_m-m^{-3}$. This includes every tie for
first place. Use a support price or the first bracketing
price of [T-PRICE-DEFECT](thm-price-defect.md), with
$R\asymp\sqrt m$ its scale. All these trees have the two
mesh bounds. Indeed [T-OPTIMAL-MESH](thm-optimal-mesh.md)
uses optimality only in comparing a single insertion and
a terminal deletion, and the errors here are $o(m^{-2})$.

## A separation in the position of opposite changes

For any $P,Q\in\mathcal A_m$, put $h=\#(P\setminus Q)$
in split sets, also equal to $\#(Q\setminus P)$. Denote by
$x_i$ the midpoint of the interval at split $i$, in units
of $R^{-2}$. For every $\eta>0$ and distinct rows,
$$
 \sum_{i\in P\setminus Q,\ j\in Q\setminus P}
          \frac1{|x_i-x_j|^2}
 \ll_\eta\min\{m^{-8/51+\eta},h m^{-118/255+\eta}\}.            \tag{1}
$$
By [T-TWO-SPLIT-SIZE](thm-two-split-size.md), the sum is
comparable to the decrease of the sum of the two $J_G$
costs on replacing the trees by their union and intersection.
The two old costs have excess $O_\eta(m^{-8/51+\eta})$
by T-PRICE-DEFECT, including the $O(m^{-1})$ excess from
the allowed error. This proves the first bound. The second
uses [T-LOCAL-PRICE](thm-local-price.md) applied to both
new sizes $m\pm h$, costing at most $O_\eta(h m^{-118/255+\eta})$
by the same argument.

In particular for any $\gamma<4/51$ the restrictions of
all these split sets to **any interval of length $m^\gamma$**
form a chain under inclusion, for all sufficiently large $m$.
Otherwise one pair $i,j$ in (1) gives a contradiction on
taking $\eta<8/51-2\gamma$. For $h=O(1)$ one can instead
use any $\gamma<59/255$. For example a pair of tied single
refinements of one parent must be separated by more than
$m^{-196/255-\eta}$ in the original coordinate, for every
$\eta>0$ and sufficiently large $m$.

## A whole interval of denominators

There is also a directed comparison covering many different
subtrees. Use $p=q/R$ and the notation of
[T-FAN-INTERLACE](thm-fan-interlace.md) on an incident
progression at a vertex of denominator $q$. Across any
two rows of $\mathcal A_m$ we have
$$
 Q_{r+q}\subseteq P_r
 \quad\text{whenever } q\ge m^{19/510+\eta},\quad r\ge Cq,     \tag{2}
$$
with both side intervals present, for each $\eta>0$ and
$m$ sufficiently large. Here $C$ can be taken a fixed
sufficiently large constant. Both intervals have the
same orientation, without reflection. By
[T-FAN-ORDER](thm-fan-order.md) a reflected comparison
is also available within a single exact winner.

To verify (2) use [the shifted comparison](lem-fan-shift.md#retests-at-the-two-rows).
In its last two retests the error term $\epsilon$ can be
replaced by $C_{\eta'} a m^{-118/255+\eta'}$ by T-LOCAL-PRICE,
with $a$ the number of retested splits. The original
$O(m^{-1})$ scaled error is absorbed when $a\ge1$.
The full price excess used for the field estimates is
still $o(1)$. For $K$ a fixed multiple of $r/q$ one may
assume $r/R$ bounded, since larger later side intervals
in denominator order have trivial trees by the split
bound. Thus $K\ll m^{118/255-\eta}$, so this new error is
$o(a/K)$ with $\eta'<\eta$. It is absorbed on the left
of (1) in L-FAN-SHIFT. The entire proof of
T-FAN-INTERLACE can now be run with zero additive error.
This includes its finitely many fixed enlargements and
the comparisons of a row with itself. It proves (2).

The first conclusion orders the restrictions of all
competing rows in each short interval. It does not fix
which restriction is largest from one interval to the
next. The second conclusion permits distinct choices in
the very same unit cell.
