---
id: T-SPLIT-UNIVERSE
status: computer-assisted
statement: "If m≥43 and a primitive relaxed maximum exists at cap 2m+1, then m≤2389 and its tree uses only the 2389 splits of height_chain.txt. Its log height exceeds that of every (m−1)-split tree by more than 1/(260(m+2))."
requires: [T-HEIGHT-GAP, T-TREE, D-BALANCE, L-SPLIT-PRICE, L-HIGH-SPLIT, L-STRUCTURED-BOX]
---

# A finite set of splits for the remaining orders

[Structure](main-structure.md) · [T-HEIGHT-GAP](thm-height-gap.md) · [T-TREE](thm-tree.md) · [D-BALANCE](def-balance.md) · [L-SPLIT-PRICE](lem-split-price.md) · [L-HIGH-SPLIT](lem-high-split.md) · [L-STRUCTURED-BOX](lem-structured-box.md)

Let $S$ be the tree of a putative primitive maximum. It has
$m$ splits. Write $g(S)=\log(\alpha(S)/\sqrt3)$ and
$\lambda_m=1/(260(m+2))$. By [T-HEIGHT-GAP](thm-height-gap.md)
and [T-TREE](thm-tree.md), with $\beta=\alpha_{2m}$,

$$
g(S)>\log(\beta/\sqrt3)+\lambda_m .
$$

Removing **any** terminal split gives an $(m-1)$-split tree
of height at most $\beta$. Thus every terminal split of $S$
must have log gain greater than $\lambda_m$ at its actual
location. We bound the number of available splits, counting
every possible ancestor as well.

## Bounding the conversion to log height

Let $P_j$ be the partition after the first $j$ insertions in
[the list](../scripts/height_chain.txt), $N=2389$.
The [replay](../scripts/check_uniform.py) checks that every
insertion is a mediant and proves, with the ordered boxes of
[L-STRUCTURED-BOX](lem-structured-box.md),

$$
s(P_{42})>0.446,\qquad
s(P_N)+4\sum_{I\in P_N}|I|^2<\frac1\pi\arctan(34/5).
$$

For reference the two computed sides are above $0.4462694$
and below $0.4520367$, respectively.
The first bound applies to the preceding even optimum since
$m-1\ge42$. For the second, the decrease of the sum of squares
at any split is $2W$ in the notation of
[L-SPLIT-PRICE](lem-split-price.md). Its gain in $s$ is at
most $8W$. Telescope along a refinement of $P_N$ and use
the common refinement with an arbitrary finite partition.
By [D-BALANCE](def-balance.md) the second bound therefore
applies to **all** finite tree values. No optimality of any
prefix has been assumed.

In particular $\sqrt3\le\alpha<34/5$ and
$dg/ds=\pi(\alpha+1/\alpha)<22$. The least $W$ among
the $m$ splits occurs at a terminal split and is at most
$\pi^2/(4m^2)$ by [the area count](lem-split-price.md#counting-possible-prices).
It follows that

$$
\frac1{260(m+2)}<\frac{44\pi^2}{m^2}.
$$

This fails for $m\ge120000$, since $m^2/(m+2)>m-2$.

## Counting the remaining sizes

For a split $v$ of the interval $[a,b]$ with denominators
$q,r$ let $p_v$ be a rational upper bound on its gain in $s$
if the value after the split is at least $0.446$.
Use $8W$ for $qr<50$. Otherwise use the smaller of $8W$
and the estimate of [L-HIGH-SPLIT](lem-high-split.md).
An interior estimate is evaluated by enclosing (3) there
and its derivative. In the notation of that proof the factor
$(R^2-C_0)/W$ equals

$$
\frac{1/4-(\pi u(1-u))^2(1/6+\cot^2(\pi u)/4)}{u(1-u)},
\qquad u=\min(q,r)/(q+r).
$$

The [price code](../scripts/split_prices.py) takes $D$
from a complex ball enclosing the rectangle of half-widths
$R$ about $o$. It checks the square root branch and finite
division, uses 128-bit Arb balls, and rounds the multiplier
of $W$ up to a multiple of $10^{-6}$.

A necessary condition to be terminal is
$22\cdot260(m+2)p_v>1$. Thus the first possible integer is

$$
b_v=\left\lfloor\frac1{22\cdot260\,p_v}\right\rfloor-1 .
$$

For a vertex that need only occur in the tree, take the
minimum $b_v$ over itself and its descendants. Indeed each
selected vertex has a selected terminal descendant, possibly
itself. Only the terminal split uses the price hypothesis.
Set $M=119999$ and stop the traversal whenever

$$
qr(q+r)^2\ge8\cdot22\cdot260(M+2),
$$

since the left side increases down both branches. All
discarded subtrees have first possible size greater than $M$.

If $U_m$ is the set with the resulting minimum at most $m$,
the exact count gives

$$
\min_{2400\le m\le119999}(m-|U_m|)=11,\qquad
U_{2400}=P_N\ \text{as split sets}.
$$

The second check compares the full sets of fractions.
These sets are nested by construction. A case below 2400
therefore has at most 2389 splits and lies entirely in the
list. A case at or above 2400 is impossible. The count can
be replayed separately by `python scripts/split_prices.py`.
The endpoint boxes and set equality are checked together by
`python run.py uniform`.
