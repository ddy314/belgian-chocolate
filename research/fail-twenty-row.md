---
id: F-TWENTY-ROW
status: proved
statement: "At cap 20 the Figure 1 lists [4,2,2,1],[3,2],[2,2,1] of Charles–Boston arXiv v1 cannot be optimal. Their worked §5 lists [4,2,2,1],[3,2],[2,1,1] do arise from a balanced tree above 4/√17."
requires: [Q-CONFIGURATION, T-TREE, T-TREE-FACTORS, C-TWENTY]
---

# Two different degree-twenty lists in the preprint

[Table](index-candidates.md) · [Q-CONFIGURATION](conj-configuration.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [C-TWENTY](con-twenty.md)

The [worked example on p. 8](https://arxiv.org/pdf/1708.08114v1#page=8)
has $s^{14}$ and quadratic multiplicities $2,1,1$ in $z$.
The [last row on p. 10](https://arxiv.org/pdf/1708.08114v1#page=10)
has $2,2,1$, which would require $s^{12}$. This difference has
a combinatorial consequence independent of numerical rounding.

## The table row

At a maximum the parameters in the lists must be distinct and
positive by [Q-CONFIGURATION](conj-configuration.md). More explicitly,
an optimal triple in the displayed family has positive gain because
$K(0)=H(0)>0$ in the positive orientation, whereas a reversed
optimum has numerator degree $20$ and vanishing constant term.
The number of distinct interior points must be nine. Thus no
coalescence among the nine listed parameters is possible.

Apply the [polygon rule](thm-tree-factors.md) with $m=10$.
The two base vertices must each be incident to four polygon
triangles. At vertex zero the count is $10-(3+2)-1=4$.
At vertex one it is $11-(2+2+1)-2=4$.
There are exactly two vertices of count one in the polygon, from
the first and third lists. Thus the dual tree of triangles has
exactly two leaves and is a path. Here a leaf is a triangle with
two boundary edges, equivalent to an ear vertex of count one.

The triangle on the base has a neighbor on each of its two other
sides since both base vertices have count four. Each neighbor must
continue along the corresponding base vertex, since that vertex
still needs two more triangles. Neither neighbor can also continue
along the third vertex of the base triangle, since the dual tree
has no branch. Consequently that third vertex has count exactly
three. Its color is $1$, but $[4,2,2,1]$ contains no three.
This rules out optimality.

## The worked list

Instead take the partition with vertices

$$
0,\quad 1/5,\quad 1/4,\quad 1/3,\quad 1/2,\quad 3/5,\quad
2/3,\quad 3/4,\quad 4/5,\quad 5/6,\quad 1.
$$

The polygon counts in order, before the endpoint corrections, are
$4,1,2,2,4,1,3,2,2,1,5$. The colors are
$0,\infty,1,\infty,1,\infty,0,1,0,1,\infty$.
Thus the [tree construction](thm-tree.md) realizes exactly the
worked lists, with $s^{14}$ in $z$. To identify the parameter,
the factors of the [enclosed witness](con-twenty.md) are ordered

$$
C_3>A_2>C_1>A_1>C_2>B_1>A_3>B_2>A_4>0.
$$

This is exactly the order above. The witness exceeds $4/\sqrt{17}$,
so [T-TREE-FACTORS](thm-tree-factors.md) identifies it with the
balanced tree. A [different configuration](con-improvements.md)
strictly improves its parameter. The separate
[finite comparison](thm-even-twenty.md) places this worked example
second among all degree-twenty trees.
