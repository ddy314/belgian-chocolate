---
id: L-ELEVEN-RANGES
status: computer-assisted
statement: "A positive primitive maximum at cap eleven must have one of five indicated polygon rows. The squared frequencies of all its nontrivial interior boundary factors and T=4δ² lie in the five rational boxes below, with the first squared frequency inverted in row 21."
requires: [T-TEN-TWELVE, T-TREE-FACTORS, L-SUPERLEVEL, L-MOVING, T-ODD-TREE, L-ONE-GAP, L-EAR-INSERTION]
---

# One-gap enclosures for the eleventh order

[Structure](main-structure.md) · [T-TEN-TWELVE](thm-ten-twelve.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [L-MOVING](lem-moving-root.md) · [T-ODD-TREE](thm-odd-tree.md) · [L-ONE-GAP](lem-one-gap.md) · [L-EAR-INSERTION](lem-ear-insertion.md)

Use $T=4\delta^2$ and $D=4-T$. Number the rows from zero
as in the [comparison tables](index-tree-boxes.md#centers-and-checks).
A primitive maximum must have $T\ge 4(\delta_{10}^*)^2$
by nesting. Its interior pencil maps are full degree, with
the same tree by [L-MOVING](lem-moving-root.md). Their
parameter is bounded by that tree's by [L-SUPERLEVEL](lem-superlevel-tree.md).
Thus only five rows of the six-leaf table survive.
They are precisely the five ways of splitting a leaf in
the winning five-leaf row 5.

## The boxes

In the polygon order of **decreasing** positive parameters
take only the interior letters of multiplicity $j>1$. Write
$a_0,a_1,\ldots$ for their squared frequencies in the odd
triple. They are strictly decreasing and positive. In row 21
the first box coordinate is $1/a_0$. In all other places
use $a_i$ itself. The lower end for $T$ is $3.798595531$
in every row. All decimals are rational.

| Row | Interior word | First | Second | Third | Upper end for $T$ |
|---:|---|---|---|---|---:|
| 21 | H1L2H3K2H1 | $[0,.392]$ | $[1,2.25]$ | $[.17,.86]$ | 3.814010 |
| 14 | L1H3K2H2K1 | $[.82,1.79]$ | $[.17,.70]$ | $[0,.45]$ | 3.813910 |
| 16 | L1H4L1K3H1 | $[.96,1.31]$ | $[.53,.76]$ | — | 3.802259 |
| 19 | L2K1H4K2H1 | $[1.30,2.56]$ | $[1.30,1.63]$ | $[.42,.65]$ | 3.800518 |
| 15 | L1H3K3L1H2 | $[1.24,1.36]$ | $[.49,.54]$ | $[.44,.54]$ | 3.798756 |

The bounds on $T$ follow from the enclosures for $D$ in
[T-TEN-TWELVE](thm-ten-twelve.md#applying-the-gap-test),
using one unit of slack in the last column of millionths.
The fixed factors at the two ends keep both endpoints marked.
At each indicated interior letter [T-ODD-TREE](thm-odd-tree.md)
gives $j-1$ fixed occurrences at a common location. Hence
[L-ONE-GAP](lem-one-gap.md) applies, even if the odd maximum
is at the preceding level.

## The two sources of the bounds

The old polygon including its corrected ends has letters
$K3,L1,H3,K2,H1,L5$. Write its positive interior parameters
as $P,Q,S,U$ in that order. The endpoint parameters are
$\infty,0$. Every one-gap problem used here is obtained
by splitting a multiplicity $j$ of the new polygon into
$l,j-l$ with $l=1$ or $j-1$, in decreasing parameter order.
Index its five interior letters by $k=1,\ldots,5$ **including**
singleton letters. Thus there are now six interior positions,
in the order obtained by replacing letter $k$ by two letters.

For the following eight triples $(\text{row},k,l)$ the
[ear insertion](lem-ear-insertion.md) supplies the two split
positions in the limit at the old threshold. In each case the
new singleton at the split leaf and one occurrence at its
neighbor disappear by cancellation at the other old vertex.

| Triple | Two positions | Triple | Two positions |
|---|---|---|---|
| $(21,2,1)$ | $\infty,P$ | $(14,4,1)$ | $U,0$ |
| $(16,2,3)$ | $Q,S$ | $(16,4,1)$ | $Q,S$ |
| $(19,1,1)$ | $P,Q$ | $(19,3,1)$ | $P,Q$ |
| $(15,3,2)$ | $S,U$ | $(15,5,1)$ | $S,U$ |

The other thirteen problems have full-degree solutions at
the old threshold. The six entries on each line below,
divided by $10^6$, are within $2\cdot10^{-6}$ of the
corresponding six ordered positions. For $j>2$ read only
the position with multiplicity $j-1$ in each of the two
solutions. For $j=2$ use both positions in the single
solution. For example in row 19, $k=3$, the old limit
gives $Q$ and the full solution gives $1.629100$ up to
the stated error. This recovers the second interval in that
row. The table and the eight limits give all the boxes.

~~~text
row k l     A1       A2       A3       A4      A5      A6
21  3 1  6510190  5519861  3887730  1005208  509224  429983
21  3 2  5773137  4753888  2242138   647603  464863  401355
21  4 1  5421183  4424168  1682297   852201  178996  178858
14  2 1  3561134  3152306   821816   388821  281896  256192
14  2 2  2830565  1782203   531480   357069  266638  243617
14  3 1  2605864  1353576   693966   177772  171865  166984
16  2 1  2638907  1801035   964076   720558  597622  464799
16  4 2  2523328  1192391   843674   755085  411128  396035
19  3 3  2290186  2092502  1629100  1046266  531073  445401
19  4 1  2236338  2031378  1466587   644464  424725  404925
15  2 1  2556828  1409593  1247542   516169  479905  465325
15  2 2  2556210  1352839  1198417   516117  479863  465287
15  3 1  2552310  1301240   554857   493173  472198  459692
~~~

## Simultaneous rational check of each line

Use the [monic rule](thm-tree-factors.md#the-rule), with
the split letters contributing separate factors. For each
line solve simultaneously for the old tree and the split
row with the **same** $D$. Use the coefficient vector below
the canceling leading term of

$$
(u-1)kK_0+\big(1+(D-2)u+u^2\big)H-L ,
$$

where $K_0$ is the monic product of finite $K$ factors and
$k$ in this display is its scale. Use ascending powers,
first six coefficients for the old word, then seven for the
new. The old four positions, old scale, $D$, new six positions
and new scale give thirteen unknowns. Denote the vector by $F$
and its Jacobian by $J$.

Use the following rational operations to reproduce the
certificate. Initialize the old positions by
$(2552191,1301081,534530,447542)/10^6$, the new positions by
the row in the table, and $D=201404/10^6$. For each scale
start with $H(0)/K_0(0)$ at the initial positions.
Repeat **five** times the update

$$
x\longleftarrow10^{-55}
\left\lfloor10^{55}\big(x-J(x)^{-1}F(x)\big)\right\rfloor
$$

componentwise. Use exact entries before flooring. Check
at the last center that every position differs from its
initial value by less than $10^{-6}$, $0.201404<D<0.201405$,
both scales are in $(1,50)$, and, in maximum norm,

$$
\|F(x)\|_\infty<10^{-45},\qquad
\|J(x)^{-1}\|_\infty<600 .
$$

For intermediate checks the ceilings of the inverse norms
in table order are

~~~text
537 226 31 123 40 56 56 18 34 16 278 241 98
~~~

For example form each derivative column by replacing one
factor $u+A$ by one and multiplying by its multiplicity,
or differentiate the scale or $D$ directly. Rational elimination
in dimension thirteen suffices throughout.

On the closed box of radius $10^{-25}$ about a last center,
all positions are between zero and seven. Each component has
sum of absolute second derivatives below $10^{12}$. Indeed
each of the three products has at most eight factors of
coefficient norm at most eight apart from a possible scale
bounded by 51, and taking two derivatives costs at most
$8^2$ choices, with differentiated factors of norm at most one.
The map $y\mapsto y-J(x)^{-1}F(y)$ therefore has Lipschitz
constant below $10^{-8}$ there and sends the center within
$600\cdot10^{-45}$ of itself. It contracts the box into
itself. The positions stay strictly positive and ordered
and the two scales are positive. The old solution is the
specified maximum by [T-TREE-FACTORS](thm-tree-factors.md).
The new one has full degree, since the colors stay disjoint.
[Uniqueness on the axis](lem-one-gap.md#taking-the-lower-level)
makes this an enclosure of the required limiting solution.
