---
id: T-EVEN-TWENTY
status: computer-assisted
statement: "At each even cap through 20 the maximizing ordered tree is unique. The order-12 and order-20 winners are B and C of C-IMPROVEMENTS. In particular 0.9808727246213234<δ₂₀*<0.9808727246213235. At orders 10,14,16,18 the maximizing multiplicity lists agree with Charles–Boston Figure 1."
requires: [D-STABILIZATION, T-SMALL, T-TREE, T-TREE-FACTORS, L-TREE-BOX, C-IMPROVEMENTS, T-LIFT-EQUALITY]
---

# An exhaustive comparison through order twenty

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [T-SMALL](thm-small.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-TREE-BOX](lem-tree-box.md) · [C-IMPROVEMENTS](con-improvements.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

This is a finite computer-assisted supplement to the general
classification. It uses **all** ordered trees, including ones with
identical unordered multiplicities. The proof below specifies the
integer recurrence, error test and results so the comparison can
be repeated without numerical root-finding software or stored
starting data. The general theorem, asymptotic bounds and individual
improved witnesses are independent of this enumeration.

## Winning systems

Take the [ordered factors](thm-tree-factors.md#the-rule), listed
by decreasing positive parameter. A letter with a digit specifies
a factor and its multiplicity. The final column $q$ gives the power
of $u$ in $L$. For example the order-ten entry means
$H=(u+A_2)^3(u+A_4)$, $K=k(u+A_3)^2$, $L=u^5(u+A_1)$.
Use the unique solution with $\alpha\ge3$. This gives exact
algebraic selectors by [T-TREE-FACTORS](thm-tree-factors.md).

| Cap | Winning word | $q$ |
|---:|---|---:|
| 4 | H1 | 3 |
| 6 | H2K1 | 4 |
| 8 | L1H3K1 | 4 |
| 10 | L1H3K2H1 | 5 |
| 12 | H1L2H3K2H1 | 5 |
| 14 | H1L2H3K2H2K1 | 6 |
| 16 | H1L2H3K2H2K2H1 | 7 |
| 18 | L1H2L2H3K2H2K2H1 | 7 |
| 20 | L1H2L2H3K2H2K2H2K1 | 8 |

At cap two use [T-SMALL](thm-small.md). At the remaining caps
[T-TREE](thm-tree.md) proves that comparing the trees suffices.
Below $D=4(1-\delta^2)$, so the winner has **smallest** $D$.
[T-LIFT-EQUALITY](thm-lift-equality.md) then gives uniqueness of
the original relaxed optimum up to common scaling and reversal.

## Generating the centers

All operations use rationals, with floors toward $-\infty$.
Use the vertex ratios $R_i$, matrix $J$ and relative gaps of
[L-TREE-BOX](lem-tree-box.md). In particular $J_{ij}$ is the
derivative of $R_i$ in the $j$th relative gap variable, divided
by $R_i$. No logarithm has to be evaluated. For details of this
rational differentiation see [the small tables](index-tree-boxes.md#reproducing-a-row).

Put $N=10^{24}$, $T=10^{20}$ and $[v]_N=\lfloor Nv\rfloor/N$.
Use increasing leaf count $m=2,\ldots,10$. For each $m$ list
all full ordered trees by increasing left leaf count $1,\ldots,m-1$,
then by the left subtree in this same recursive order, then by the
right subtree. There is just one one-leaf tree. Start indices at zero.

For each tree take its polygon counts **before** the endpoint
corrections. The initial centers are obtained as follows.

1. For $m=2$ take the single entry $8/5$.
2. Otherwise remove the interior vertex of count one with largest
   sum of neighboring counts, choosing the leftmost in a tie.
   This removes an ear. Decrement both neighboring counts. The
   remaining triangulation with the same base is a tree of size
   $m-1$ already treated.
3. Take that tree's **final** center and insert an entry at the
   removed position. Between two entries use their arithmetic mean.
   At the far left use $3/2$ times the first entry, at the far right
   $2/3$ times the last. Apply $[\cdot]_N$ to the inserted entry.

At each center $A$ compute $D,R,J$ at zero relative displacement.
Use $g_i=A_i-A_{i+1}$ with $A_m=0$, and $E=\max_i|R_i-1|$.
Require all gaps and ratios positive. Form $S=\lfloor TJ\rfloor$
entry by entry. If $E<10^{-14}$, record this center and **stop**
for this tree. Otherwise solve the following integer-coefficient
system exactly for the rational vector $h$.

$$
Sh=b,\qquad b_i=\left\lfloor-2T\,\frac{R_i-1}{R_i+1}\right\rfloor.
$$

Use the simultaneous update

$$
\lambda=\max(1,2\|h\|_\infty),\qquad
g'_i=[g_i(1+h_i/\lambda)]_N,\qquad
A'_i=\sum_{j=i}^{m-1}g'_j .
$$

Repeat at $A'$. Report failure on any undefined operation, failed
sign test, singular system or need for more than 64 updates.
This recurrence just generates rational centers. The proof uses
no general convergence assumption about it.

## Checks at the stopping centers

Require $0<D<0.39$ and $\|(S/T)^{-1}\|_\infty<50$.
For example, the second check uses only integers via
$T\max_j\sum_i|\det S_{\hat i,\hat j}|<50|\det S|$, deleting row
$i$ and column $j$ and taking the empty determinant to be one.
Since $\|J-S/T\|_\infty\le9/T$, the geometric series for the inverse
gives $\|J^{-1}\|_\infty<51$. Hence the
[gap test](lem-tree-box.md) applies at radius $10^{-12}$.

Here are the finite arithmetic results. Every tree stops and passes
the checks. The two update columns count all updates at that size
and the largest number for a single tree. The last two columns are
the ceilings of the maximum of $10^{16}E$ and of
$\|(S/T)^{-1}\|_\infty$ at stopping centers.

| $m$ | Trees | Total | Largest | Error | Inverse |
|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 3 | 3 | 1 | 1 |
| 3 | 2 | 10 | 5 | 68 | 3 |
| 4 | 5 | 30 | 7 | 87 | 6 |
| 5 | 14 | 87 | 8 | 94 | 10 |
| 6 | 42 | 276 | 12 | 76 | 15 |
| 7 | 132 | 923 | 16 | 57 | 21 |
| 8 | 429 | 3156 | 19 | 98 | 28 |
| 9 | 1430 | 11019 | 30 | 99 | 36 |
| 10 | 4862 | 39066 | 44 | 100 | 45 |

The next table gives the two smallest values of
$F=\lfloor10^{12}D\rfloor$ at each size and the largest for
comparison. The indices refer to the tree order above.

| $m$ | First index | First $F$ | Second index | Second $F$ | Largest $F$ |
|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 381966011250 | — | — | 381966011250 |
| 3 | 0 | 290724640563 | 1 | 333333333333 | 333333333333 |
| 4 | 2 | 234162364063 | 0 | 257934186194 | 332608952409 |
| 5 | 5 | 201404467675 | 8 | 218221418251 | 332588609972 |
| 6 | 21 | 185991409815 | 14 | 186091599478 | 332588074358 |
| 7 | 61 | 171060791147 | 42 | 177580798851 | 332588060100 |
| 8 | 188 | 162801265805 | 222 | 164698154229 | 332588059721 |
| 9 | 701 | 156561103294 | 603 | 157713549341 | 332588059711 |
| 10 | 2291 | 151554792375 | 2305 | 151852214072 | 332588059711 |

For each row of the enumeration the true $10^{12}D$ lies in
$[F-9,F+10]$ by [L-TREE-BOX](lem-tree-box.md). All first and
second values are separated by more than 19 units. Thus every
winner is unique. At twelve and twenty these are precisely cases
B and C of [C-IMPROVEMENTS](con-improvements.md), whose sharper
intervals therefore enclose the global thresholds. At twenty the
[worked example](con-twenty.md) is the runner-up.

The [smaller comparison](thm-ten-twelve.md) gives all centers
explicitly at ten and twelve with a separate choice of rounding.
There is no optimality assertion here for caps above twenty or
odd caps above seven.
