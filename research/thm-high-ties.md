---
id: T-HIGH-TIES
status: computer-assisted
statement: "For every m≥43 one has δ₂ₘ₊₁*=δ₂ₘ*. Every relaxed maximizer at cap 2m+1 is a preceding even maximizer times a common nonzero quasi-stable polynomial of degree at most one, up to scaling and reversal."
requires: [T-SPLIT-UNIVERSE, T-SPLIT-INTERACTION, L-STRUCTURED-BOX, L-ANGLE-ENVELOPES, T-TREE, T-ODD-STRUCTURE, T-LIFT-EQUALITY]
---

# Excluding primitive maxima at all odd caps from 87

[Structure](main-structure.md) · [T-SPLIT-UNIVERSE](thm-split-universe.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-STRUCTURED-BOX](lem-structured-box.md) · [L-ANGLE-ENVELOPES](lem-angle-envelopes.md) · [T-TREE](thm-tree.md) · [T-ODD-STRUCTURE](thm-odd-structure.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Suppose that there is a primitive maximum at cap $2m+1$,
$m\ge43$. By [T-SPLIT-UNIVERSE](thm-split-universe.md)
the corresponding tree is an ancestor-closed subset of a
fixed list of 2389 splits. The point of using this list is
to bound **all** subsets by evaluating a chain of prefixes.
We will need no winning tree or exact preceding threshold
at these orders.

## A budget for departing from a prefix

Write $P_i$ for the first $i$ splits of
[the list](../scripts/height_chain.txt), $g=\log(\alpha/\sqrt3)$.
The [driver](../scripts/height_boxes.py) encloses $g(P_i)$
for every $i\ge1$ by [L-STRUCTURED-BOX](lem-structured-box.md).
Use zero at $i=0$. Give the $i$th split a charge $w_i$ equal
to the upper endpoint at $i$ minus the lower endpoint at
$i-1$. Both endpoints have already been rounded outwards
to the grid $10^{-16}$. Give the base vertices 0 and 1
charge zero and include them in every vertex set.

By [supermodularity](thm-split-interaction.md#a-bound-from-any-chain),
$g(S)\le\sum_{v\in S}w_v$ for the candidate $S$.
Use $G$ equal to the lower endpoint at $m-1$. With
$\beta=\alpha_{2m}$ and $A$ the candidate tree height,
[T-TREE](thm-tree.md) and T-SPLIT-UNIVERSE imply

$$
\sum_{v\in S}w_v-G\ \ge\ \log(A/\beta)\
 >\lambda_m=\frac1{260(m+2)}. \tag{1}
$$

Take any ancestor-closed lower and upper sets
$L_0\subseteq S\subseteq U_0$. Initially they are the two base
vertices and the entire list with those vertices. Sort the
optional vertices $U_0\setminus L_0$ by nonincreasing charge,
writing their charges as $a_1,\ldots,a_l$. Let
$k=m+2-|L_0|$. Discard impossible sizes. Set

$$
\tau=\sum_{v\in L_0}w_v+\sum_{i=1}^k a_i-G,\qquad
s=\tau-10^{-16}\lfloor10^{16}\lambda_m\rfloor .
$$

This $\tau$ is an upper bound on $\log(A/\beta)$. If $s<0$
there is no candidate. Otherwise $s$ bounds the loss in total
charge compared with the best unconstrained selection of
$k$ optional vertices.

If $k=0$ or $k=l$ the set is determined. Otherwise use both
of the following implications.

* Every optional vertex of charge greater than $a_{k+1}+s$
  is mandatory, since omitting it costs more than $s$.
  Add it and its ancestors to the lower set.
* To use $v$, the sum of $(a_k-w_j)_+$ over its optional
  ancestors, including itself, cannot exceed $s$. Indeed every
  selected entry below $a_k$ displaces a charge at least $a_k$.
  Remove all failures from the upper set.

Both tests use the sets before the change. They preserve
closure since ancestral costs are nonnegative. If the sets
cross or sizes become impossible, discard the case.

## Grouped bounds and refinements

The [integer comparison](../scripts/angle_bounds.py) applies
these tests for every $43\le m\le2389$. In each batch of
survivors intersect the lower sets, unite the upper sets and
take the largest $\tau$ and largest $m$ separately. Check
$\tau<1/500$. For every possible terminal split and both signs
use [L-ANGLE-ENVELOPES](lem-angle-envelopes.md) with this
common range. For the surviving triangle sum first include
every vertex of the upper set except the base vertices,
the deleted split and its descendants. Every charge is
nonnegative. Passing the strict test eliminates this direction
for the entire batch.

Otherwise separate the sizes. Require the ear and its
ancestors and forbid its proper descendants. Apply the
budget test again, then compute the three neighboring
lower positions and the pruned upper position in this
smaller range. Bounds for other top positions from the
group remain valid. Sum the charges of (2) in L-ANGLE-ENVELOPES
using the following additional relaxation if needed.

After shrinking, sort the optional vertices again.
For $0<k<l$ choose $p$ between $a_{k+1}$ and $a_k$ by
rounding the midpoint down on the charge grid. For any
selection its loss from the best $k$ optional charges is

$$
\sum_{\text{omitted from first }k}(w_i-p)
 +\sum_{\text{added beyond }k}(p-w_i).
$$

All terms are nonnegative, and the loss is at most the
previous $s$ since shrinking can only reduce the best sum.
Count all positional charges from required vertices and
the first $k$ optional ones, then allow further positional
charges with costs $p-w_i$ up to $s$. Allow fractions of
items. Taking the free ones first and the rest in decreasing
ratio of positional charge to cost maximizes this last sum,
by exchanging equal amounts of cost. Use exact cross products
to compare ratios.

If still inconclusive, branch on the optional fraction
nearest the receiving parent. Require it with all its
ancestors or forbid it with all its descendants. Repeat
on both branches. Every split reduces the optional set.
An inconclusive direction with no remaining optional
vertices would fail the certificate.

## Arithmetic and conclusion

All positions are rounded outwards on the $10^{-11}$ grid by
L-STRUCTURED-BOX. Every division in an upper bound for a
displacement, a fractional charge or the scale term is
rounded up to this grid. The test for a signed change
multiplied by $\beta$ is strict comparison with $12/25$.
The code tests the two colors separately and takes the
smaller upper bound for each direction.

## Replay totals

Of the 2347 sizes tested, 704 survive the first budget test.
The first two columns give the smallest and largest surviving
sizes in each batch. There can be gaps. Directions count both
signs for all possible ears of the batch. Refined directions
need separate sizes. Boxes count distinct trees used for
position bounds within the batch. Tests count successful
angular comparisons after all refinements. The last two
columns are the largest accepted bound in units of $10^{-11}$
and the greatest depth of refinement, starting at zero for
the batch and one for the first individual test.

| First $m$ | Last $m$ | Sizes | Directions | Refined | Boxes | Tests | Largest | Depth |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 43 | 50 | 8 | 146 | 68 | 1275 | 844 | 47993831739 | 11 |
| 51 | 65 | 15 | 186 | 94 | 2079 | 1413 | 47985581581 | 8 |
| 66 | 92 | 27 | 314 | 137 | 3942 | 3177 | 47968623173 | 10 |
| 93 | 130 | 38 | 328 | 100 | 3900 | 2966 | 47993666077 | 2 |
| 131 | 180 | 50 | 394 | 14 | 923 | 883 | 47956957739 | 1 |
| 181 | 250 | 70 | 530 | 1 | 392 | 531 | 45754844167 | 1 |
| 251 | 400 | 150 | 736 | 0 | 534 | 736 | 34958352024 | 0 |
| 401 | 600 | 200 | 918 | 0 | 697 | 918 | 22316229733 | 0 |
| 601 | 779 | 139 | 908 | 0 | 744 | 908 | 15573384353 | 0 |
| 780 | 1005 | 7 | 846 | 0 | 748 | 846 | 10378438259 | 0 |

Across the batches the 13222 accepted bounds are all at most
$0.47993831739<0.48$. The count of position boxes summed
over batches is 15234, in addition to the 2389 prefix boxes.

[Replay instructions](../docs/RUNNING.md) · [Complete check](../scripts/check_uniform.py)

By (1) and the angular comparison, no candidate supports a
primitive maximum, even in a tie. A relaxed maximum exists
and the nonprimitive alternatives are exactly the preceding
even maxima with a common factor of degree at most one by
[T-ODD-STRUCTURE](thm-odd-structure.md#the-corrected-specification)
and [T-LIFT-EQUALITY](thm-lift-equality.md). Conversely
every such product is admissible in the relaxed class.
