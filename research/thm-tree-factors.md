---
id: T-TREE-FACTORS
status: proved
statement: "Each m-leaf tree determines an ordered multiplicity pattern for the Charles–Boston equations. For m≥2 and distinct positive parameters in that order the pattern has exactly one monic solution with α≥3. These systems contain every oriented maximum at cap 2m."
requires: [D-FIBERS, L-VARIATION, L-FACE, D-BALANCE, T-TREE, T-SMALL, T-LIFT-EQUALITY]
---

# Reading the polynomial factors from a tree

[Structure](main-structure.md) · [D-FIBERS](def-three-fibers.md) · [L-VARIATION](lem-variation.md) · [L-FACE](lem-face.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md) · [T-SMALL](thm-small.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

This gives a finite algebraic use of the [tree formula](thm-tree.md).
One can specify all the systems without evaluating a conformal map.
For $m=1$ the sole tree has $H=K=1$ and $L=u^2$ by direct
comparison at $4\delta^2-2=1$. For the polygon construction take
$m\ge2$ and list the partition vertices from zero to one.

## The rule

Draw a polygon with these $m+1$ vertices and base from zero to one.
For each split draw the triangle joining the endpoints of the interval
and its mediant. This triangulates the polygon. Color vertex zero by
$0$ and vertex one by $\infty$. Give each mediant the third color in
$\{0,1,\infty\}$ missing at its two parents. At each vertex count the
incident polygon triangles. Add **one** at vertex zero and **two** at
vertex one. Denote the resulting numbers by $j_v$.

For each interior vertex introduce one number $A_v>0$, strictly
**decreasing** from left to right. Use the following factors.

| Vertex | Contribution |
|---|---|
| Interior, color $1$ | $(u+A_v)^{j_v}$ in $H$ |
| Interior, color $0$ | $(u+A_v)^{j_v}$ in $K$ |
| Interior, color $\infty$ | $(u+A_v)^{j_v}$ in $L$ |
| Vertex one | $u^{j_1}$ in $L$ |
| Vertex zero | No finite factor, $\deg K=m-j_0$ |

Take $H,L$ monic and include a positive scalar in $K$. Solve
$L=(u^2-(4\delta^2-2)u+1)H+(u-1)K$.
For example $0,1/3,1/2,2/3,1$ gives
$L=u^4(u+A_{1/3})$, $H=(u+A_{1/2})^3$ and
$K=k(u+A_{2/3})$, the [eighth-order pattern](thm-eight.md).

## Proof of the rule

In the construction the vertex colors are the values of the map,
since reflection across a side preserves its endpoint colors and
repeats the opposite color. A boundary point of local degree $j$
has exactly $j$ incident half-plane sectors, as follows in a real
local coordinate from the power map $z\mapsto z^j$. These are the
incident triangles. At vertex zero only the lower central triangle
is added because the slit separates the upper copy. At vertex one
both central triangles are added. The lower boundary is traversed
from vertex one to vertex zero as $t$ increases from $-1$ to $1$.
Thus in the vertex order $t$ decreases, and so does
$A_v=-u=(1+t)/(1-t)$. The two endpoint rules follow from
[D-FIBERS](def-three-fibers.md). Each polygon triangle contributes
once to each color. This gives $\deg H=m-1$, $\deg L=m+1$ and
the claimed degree of $K$.

## Why there is exactly one solution above the cutoff

Every tree for $m\ge2$ refines the two-leaf partition. By
[balance](def-balance.md#balance-and-comparison), [T-TREE](thm-tree.md)
and [T-SMALL](thm-small.md), its parameter is at least
$\cos(\pi/10)>3/\sqrt{10}$, hence $\alpha>3$.

Conversely the distinct factors preclude cancellation. The fiber
points on the segment number $m+1$ without multiplicity. As in the
[critical count](lem-variation.md#local-constraints), the degree
$m+1$ therefore leaves exactly one critical point outside the three
fibers. It lies on $(1,\infty)$ since the map is positive there
and vanishes at both ends. Thus on $(-\infty,-1)$ the derivative
never vanishes and the map decreases from zero to $-\infty$.
When $\alpha\ge3$, [L-FACE](lem-face.md) therefore puts the
nonreal one-point on the outer face.
The reconstruction in [T-TREE](thm-tree.md#from-a-maximum-to-a-tree)
uses just these properties, so it applies to this solution as well.

The ordered triangle counts recover the polygon triangulation.
Indeed, after removing the endpoint corrections, a vertex incident
to just one triangle forces the triangle joining it to its two
neighbors. Such a vertex exists by taking a leaf in the dual tree
of a triangulation. Remove it and decrement the counts at the
neighbors. Induction down to a single triangle proves uniqueness.
The base determines the root of the tree, and each third vertex
then determines the split. Thus the balanced tree construction
recovers a unique rational map. Coprimality and monic normalization
recover a unique triple.

All maximizing maps are included by [T-TREE](thm-tree.md), and
[T-LIFT-EQUALITY](thm-lift-equality.md) recovers every oriented
maximum. The rule supplies an exhaustive list of systems. The
[finite comparison](thm-even-twenty.md) carries this out through
order twenty.
