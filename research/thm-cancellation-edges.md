---
id: T-CANCELLATION-EDGES
status: proved
statement: "A tree component above the preceding even optimum has degree loss in its monic closure at that optimum exactly when the tree splits a leaf of an old winner. Each such leaf gives the segment obtained by multiplying the old pair by t−b with b in the closed old leaf interval in t. Its ends are the two ear-insertion limits. The limiting coefficient hull remains a nondegenerate simplex, with these segments as disjoint edges."
requires: [D-FIBERS, T-TREE, T-TREE-FACTORS, L-SUPERLEVEL, L-VARIATION, T-SIMPLEX, L-EAR-INSERTION, T-COEFFICIENT-SIMPLEX]
---

# Which components reach degree loss?

[Structure](main-structure.md) · [D-FIBERS](def-three-fibers.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [L-VARIATION](lem-variation.md) · [T-SIMPLEX](thm-component-simplex.md) · [L-EAR-INSERTION](lem-ear-insertion.md) · [T-COEFFICIENT-SIMPLEX](thm-coefficient-simplex.md)

Let $m\ge4$ and $d=m+2$. Use a tree with $m+1$ leaves
whose value is strictly greater than $\delta_{2m}^*$.
Take the closure of its component over the strictly higher
levels, in monic coefficient pairs $(P,R)$ **before**
cancellation. This closure is compact. Indeed the root
and coefficient bounds in [L-SUPERLEVEL](lem-superlevel-tree.md#compactness-and-the-run-list)
still hold at the lower cutoff, though coprimality can
now fail. The levels converge with the lists, using the
unique nonreal pair. We describe the entire part of this
closure where degree is lost.

## A rigidity of polygon counts

For a triangulated polygon with numbered vertices the
triangle incidences at all but two prescribed vertices
determine the triangulation. Use the counts **before**
the endpoint corrections. Write $N$ for the number of
vertices. The Farey columns $v_i=(a_i,b_i)^t$ of the
ordered vertices $a_i/b_i$ can be extended by
$v_{i+N}=-v_i$. Then for the incidence counts $q_i$

$$
v_{i+1}=q_i v_i-v_{i-1}.
$$

This holds for the first triangle and is preserved when
inserting the sum column and increasing the two neighboring
counts by one. Consecutive determinants have constant
absolute value one, with constant sign, and no two
vertices have proportional columns.

Suppose the unknown counts are at $i,j$ in cyclic order
$i<j<i+N$. Match $v_i,v_{i+1}$ of two realizations by
a linear change of coordinates. They then agree through
$v_j$. Changing $q_j$ by $e$ changes $v_{j+1}$ by $e v_j$.
Propagating the identical recurrences at the following
vertices gives a change in $v_k$, $j\le k\le i+N$, of

$$
e v_j\frac{\det(v_j,v_k)}{\det(v_j,v_{j+1})}.
$$

This formula has the required first two values and satisfies
the same recurrence. At $k=i+N$ the change must vanish,
so $e=0$. The remaining count agrees by the total count
$3(N-2)$. Now use [recovery by ears](thm-tree-factors.md#why-there-is-exactly-one-solution-above-the-cutoff).

## What a collision can look like

By [D-FIBERS](def-three-fibers.md) degree loss is possible
only at $\delta_{2m}^*$. The reduced map is an old maximizer
and has degree $d-1$ by [T-TREE](thm-tree.md). Thus the
unreduced pair must be

$$
((t-b)P_0,(t-b)R_0),\qquad -1\le b\le1, \tag{1}
$$

for an old winning pair. Each of the three real lists has
one extra entry at $b$. In the limiting order there are
$d$ runs of colors, counting positions from different
runs as separate even at a common location. The old map
has $d-1$ runs with a single location for each.

If $b$ lies strictly between old neighboring positions of
colors $A,B$, the three extra letters at $b$ are distinct.
Exactly two mergers with neighboring runs must occur to
increase the total number of runs by just one. The extra
letters must occur as $A,C,B$, with $C$ the third color.
This is exactly the operation of refining that leaf.

Now let $b$ be an old mark of color $A$ and multiplicity
$j$. Its entire local word consists of $j+1$ letters
$A$ and one of each other color. If there are $l$ local
runs and $s$ mergers with the outside neighbors, then
$l-s=2$. As $l\ge3$ there is at least one merger.
Two mergers would require the two singletons at the ends,
leaving just three local runs, impossible. Hence there is
one merger and the $A$ letters are contiguous.

Read toward this position from the merging neighbor $B$.
If the local word is $B,C,A^{j+1}$ we again have the
claimed refinement. The only alternative is
$B,A^{j+1},C$. There must be a further old neighbor
since the end colors of the whole word are unchanged.
That neighbor must be of color $B$ as the final $C$
did not merge. In the new polygon this $C$ is an
interior ear. Removing it recovers the old colors and the
old counts except that one unit has been transferred from
the further $B$ neighbor to the first $B$ neighbor.
Endpoint corrections cancel in this comparison. The
two-count rigidity just proved excludes this alternative.

Thus every loss in (1) belongs to a refinement of a
winning leaf, and $b$ lies in its closed interval in the
segment coordinate.

## All points of the segment occur

For $b$ strictly inside such an interval, use
[the degree-adding variation](lem-variation.md#adding-one-degree)
at (1), preserving all old groups including both fixed
endpoints. For each sufficiently small increase of
$\alpha$ we obtain full-degree maps with the three
extra simple marks near $b$. By L-SUPERLEVEL their
run count is $d$, so the argument above forces precisely
the required order and incidences. This proves inclusion
in the specified component. The two ends follow by
closure, or directly by [L-EAR-INSERTION](lem-ear-insertion.md).
The pair (1) is affine in $b$, so this is a literal
segment in coefficient space. In its interior the two
slots separating the added $A,B$ from their old groups
are open in the approximants.

## Limiting vertices

Consider any [single-slot vertex](thm-coefficient-simplex.md)
as the level decreases to the preceding optimum. If a
subsequence tends to a full-degree map, no mark of a
different color can meet another. The slot must stay
open since closing it would give the tree, at a strictly
higher value. The jet calculation of
[L-VARIATION](lem-variation.md#moving-the-nonreal-pair)
gives a continuous branch through this map to all nearby
higher levels with the same groups and marked endpoints.
By uniqueness in T-SIMPLEX this is the vertex in question,
proving convergence.

If a subsequence instead loses degree, an interior $b$
in a leaf would require two open slots in the lists
already before the limit. An end of the leaf requires
one open slot separating a singleton from the old group
at the **opposite** end, by the forced word above. This
rules out loss on the two end-loss vertices. For the
required split vertex the branch of L-EAR-INSERTION
exists at all sufficiently close higher levels, again
giving convergence by uniqueness.

Hence all $2d-1$ limits are determined. A vertex with
no possible ear limit can be found as the unique ordered
solution at the lower level with the given active slot,
since any such solution continues upward. The convex
hull at the lower level in this closure is the hull of
these limits. Indeed take limits of the barycentric
coefficients from [T-COEFFICIENT-SIMPLEX](thm-coefficient-simplex.md)
along subsequences for one inclusion, and use the
limiting vertices themselves for the other.

## Independence and the edges

The limiting convex hull still has dimension $2d-2$.
Start with either end-loss vertex at the lower level,
which has full degree. Keeping this level fixed, open
all other slots slightly, using ordinary distances. To
justify this, take the list equations with the original
groups and $\alpha$ fixed. The one active slot gives a
square nonsingular system. Indeed there are $d-1$ free
group positions and one scale, and the fixed-level jet
kernel in [T-COEFFICIENT-SIMPLEX](thm-coefficient-simplex.md#a-straight-segment-through-every-other-point)
has dimension zero. The products determine the group
velocities once the coefficient velocities vanish.
Prescribe small positive distances between successive
copies of each group and move the marked end slightly
inward. Use the member at the marked end as the anchor
of its group and a single free position for each of the
other groups. The implicit function theorem gives a
solution with all marks simple and interior. In particular
the original end loss stays positive.

Such solutions fill a relatively open set in the affine
plane of the two nonreal equations. All lie in this
closure by local upward continuation. This proves the
dimension and hence affine independence of the $2d-1$
limiting vertices. The endpoint face rule of
[T-COEFFICIENT-SIMPLEX](thm-coefficient-simplex.md#dimension-and-faces)
passes to the limit by taking the same subset of vertices
at each level for the closure of a specified face.

Both ends of each segment (1) are vertices by
L-EAR-INSERTION. Thus it is a whole edge of this simplex.
Distinct such edges are disjoint. If two points agree,
the common factor recovers $b$ and cancellation recovers
the old pair. The old tree is determined by the pair,
and the new tree determines which of its leaves was split.
