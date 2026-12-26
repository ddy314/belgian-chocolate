---
id: F-REPORTED-OPTIMA
status: proved
statement: "No ordering of the reported Charles–Boston lists at degree 12 or of either preprint list at degree 20 is globally optimal at its cap. The improved lists [3,1,1],[2],[2] and [3,2,2,2],[2,2,1],[2,1] have strictly larger certified parameters than the respective reported witnesses."
requires: [Q-CONFIGURATION, T-LIFT-EQUALITY, T-TREE-FACTORS, F-TWENTY-ROW, C-TWENTY, C-IMPROVEMENTS]
---

# Excluding the reported configurations at twelve and twenty

[Table](index-candidates.md) · [Q-CONFIGURATION](conj-configuration.md) · [T-LIFT-EQUALITY](thm-lift-equality.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [F-TWENTY-ROW](fail-twenty-row.md) · [C-TWENTY](con-twenty.md) · [C-IMPROVEMENTS](con-improvements.md)

[Charles and Boston](../docs/REFERENCES.md#cb) report the best
configurations they found. They do not claim an upper bound for
these entries. We prove a strict improvement over **every** possible
optimum with the same lists, including permutations of the factors.

## Counting the triangles at the base

At an optimum the [classification](thm-lift-equality.md)
and [factor description](conj-configuration.md) apply.
A reversed maximum has numerator of full degree, so none of the
lists below can realize it. The listed parameters at an optimum
are positive and distinct, since there are exactly $m-1$ slots
at cap $2m$ and that many distinct interior fiber points are
necessary.

By the [polygon rule](thm-tree-factors.md) the two base vertices
have respective triangle counts

$$
a=m-\deg K-1,\qquad b=m-1-\sum_i\ell_i
$$

where $\ell_i$ are the listed multiplicities in $L$ away from zero.
Exactly $a+b-1$ triangles touch the base vertices. Indeed just the
base triangle meets both. The incident triangles are forced.
Starting with the split at $1/2$, take the successive splits at
$1/3,\ldots,1/(a+1)$ and at $2/3,\ldots,b/(b+1)$
on the two endpoint branches. A split away from an endpoint cannot
create any further side incident to that endpoint.

## Twelve

The reported lists $[3,2],[2,1],[1]$ give $a=2,b=4$.
This accounts for all five triangles. Reading the vertices in order
gives exactly case A of [C-IMPROVEMENTS](con-improvements.md).
This solution has $\delta>4/\sqrt{17}$ and is unique above that
cutoff by [T-TREE-FACTORS](thm-tree-factors.md).
Case B strictly beats it. Thus the original lists cannot maximize.
Case B uses the same construction with $a=b=3$.

## Twenty

The [Figure 1 lists](fail-twenty-row.md#the-table-row) have already
been excluded combinatorially. For the worked lists
$[4,2,2,1],[3,2],[2,1,1]$ we have $a=4,b=5$.
Eight of the nine triangles are forced. Before the last split,
the vertex $1/2$ has count three, and all other interior vertices
have count at most two. The required count four therefore forces
the split to touch $1/2$. Splitting $[1/3,1/2]$ would give a pole
of multiplicity three at vertex $1/3$, absent from the lists.
The only possibility is $[1/2,2/3]$, exactly the
[worked partition](fail-twenty-row.md#the-worked-list).

Its unique solution above the cutoff is the
[enclosed witness](con-twenty.md). Case C of
[C-IMPROVEMENTS](con-improvements.md), using $a=4,b=6$,
strictly beats this value. This excludes the second list as well.

The improved witnesses in B and C each have a unique ordering of
the polygon, since all triangles touch a base vertex. These
comparisons alone leave other multiplicities open. The
[computer-assisted comparison](thm-even-twenty.md) independently
selects B and C as the winners over all trees.
