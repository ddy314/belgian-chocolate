# Question and scope

In the [structure problem](../research/main-structure.md), is the
maximizing ordered Farey partition unique for every $m$?
Here $n=2m$ is a cap, $m$ counts leaves and $m-1$ counts splits.
[T-TREE](../research/thm-tree.md),
[T-TREE-FACTORS](../research/thm-tree-factors.md) and
[T-LIFT-EQUALITY](../research/thm-lift-equality.md) give the
equivalence with uniqueness of the relaxed extremizer up to scale
and reversal for the full proper class.

## Derivations and tentative claims

Use $g(P)=\log(\alpha(P)/\sqrt3)$. For any parent-first listing
the successive increments of $g$ give simultaneous upper charges
on subsets by [T-SPLIT-INTERACTION](../research/thm-split-interaction.md).
For a target size the cutoff may use a feasible tree of that size.
Several listings may be combined. Keep the original center fixed.

## Proof in progress

The first uncovered cap in [T-CHAIN-TIES](../research/thm-chain-ties.md)
is 88. An all-order argument must exclude every crossing at zero
that can support two maxima, including an exchange of one split.
[T-ONE-CROSSING](../research/thm-one-crossing.md) only determines
the direction of a crossing in the separated case.

## Computations

Use separate scratch experiments to test the proposed implications.
Only bounds with explicit coverage and outward error control can be
used for an exact comparison.

## Failed routes and counterexamples

The price argument misses a positive proportion of sizes by
[T-SKIPPED-ORDERS](../research/thm-skipped-orders.md).
[F-GREEDY](../research/fail-greedy.md) rules out assumptions that
one optimal chain passes through every size.

## Proposed integration

Record uniform implications and finite checks separately. Check the
equality cases, the structure map, the threshold index and the handover.

## A conditional bound and a check at 981 more sizes

For each later split choose a few earlier nonancestors. If some of
these are absent, remove them with their descendants from the base
for its charge. This base still contains the actual preceding set.
The bound is therefore valid with all omitted interactions, and
splits in different connected components of the resulting graph
can be optimized by count. All unlisted splits can be charged on
the union of the actual base with the whole height chain. This
allows use of the high split estimate whatever the initial height.
There is no odd-order or price-attainment assumption.

With 1110 listed splits treated conditionally, the 2389-prefix
replay and an additional 856 interval evaluations isolate one
winner at every even cap from 88 through 2048. From the same
intervals a second search built parents by modular inversion
and counted the 937 singleton components separately by sorting.
Using a cutoff 500000 units below the final winning lower bound,
this search returned 1107 trees, at most eight per size.
The first search uses a trial lower bound, keeps 1133 trees and
has the same winner throughout.

At 1224 the first two trees differ only in the choice of
$19/35$ over $4/35$. The log-height gap lies between
$468236$ and $468806$ units of $10^{-16}$. This is an example
of the outstanding single exchange problem at the original
center. No prefix assumption is valid over the entire range.
At 164, exactly the pair of exchanges in F-GREEDY gives the
winning tree. At 1138 the preceding winner loses three splits
and gains four.

## Limits of these arguments

A common height need not force equality of all marked positions
by the invertible Jacobian of an individual tree. Even with a
simple transverse zero, the exceptional set for the moving
center may contain zero. A general argument is still needed at
fixed center. The finite proof uses no separation conjecture.

## The gap containing an extremal cyclic cut

Write a plus for a split only in $Q$ and a minus for one only in
$P$. At a minimum rotate to nonnegative prefixes. Follow a level
from $Q$ to $P$ in this order, closing plus steps and opening minus
steps. In the physical coordinate the opening turn $k$ need not
be smaller than the closing turn $l$. For an original interior
mark $t_v$ in the cut gap, the inverse velocity (2) in T-ONE-CROSSING
gives a change in $\operatorname{arctanh} t_v$ with sign
$$
                 \operatorname{sign}
                 \frac{l-k}{(t_v-k)(t_v-l)}=+1 .
$$
Both numerator and denominator change sign precisely when the pair
wraps. At the maximum reverse the two trees. At the exterior gap
use $\log p$, with $f(t)\sim p/t$, in place of the mark.

For quantitative stability, spend the entire level discrepancy
only on the opening steps whose midpoints are at least $m^b$ in
scaled distance from every closing step. For $0<b<59/255$ these
include all but $o(h)$ of the $h$ opening steps by T-LOCAL-ORDER.
At any such pair the separation in $t$ is at least a constant times
$m^{-3/2+b}$. The tilt of the path is controlled by using just
the increments on these steps with the closing group absent.
This avoids any assertion about a uniform upper bound for one
mark velocity when an adjacent cut is nearly closed.

The comparison has value even at a transverse tie. It distinguishes
the positive parameters and orders them at certain common vertices.
It does not by itself contradict coincidence of the heights.
