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

## Passing through the optimal level

For each opposite pair let $D_{ij}$ be the parent midpoint
distance in units of $1/m$. For an opening $i$ take the smallest
of $d_{ij}(e_i+d_{ij})$ over closing steps $j$, where
$d_{ij}=D_{ij}/m$ and $e_i$ is the nearer end distance. Write
$r$ for the smallest of these minima and $S$ for their sum.
Opposite turns stay apart by at least a constant times the
corresponding term. T-LOCAL-ORDER and T-INCIDENT-ORDER apply
at squared loss at most $m^{-3}$. In particular
$S\gg h m^{-3/2+b}$ and $r\gg m^{-3/2+b}/\sqrt h$ for every
$0<b<59/255$.

Even at a repeated minimum, one may start in the first pair of
steps, raising the height to the true best by a small tilt.
Finish by reversing that construction at the other end. In between
the exact optimal level excludes reversals. The tilt has size
$O(m^2\epsilon)$ relative to the differential of opening and lasts
for a gain $O(m^{-2})$ at either end. In the root coordinate
use $1/|t_v-l|\le 1/\sqrt{|t_v-k||t_v-l|}+
|k-l|/(|t_v-k||t_v-l|)$. Absorbing half the positive term
costs $O(m^2\epsilon^2/r)$ in total, against a gain
$\gg S/m^2$. At the exterior cut the field costs only
$O(\epsilon)$.

The same turn separation also strengthens the exclusion of a
repeated minimum. Start the first-return argument at each minimum
in turn. The loss dominates $m^{-4}$ times the product of the sum
of the minima in this first excursion and the minimum of the first
opening in the following excursion. Sum using the inverse squares
from T-LOCAL-ORDER to remove dependence on the excursion sizes.

## Testing for another crossing

At fixed positions of the cuts in the rectangle differentiate
$Y_x=F(x,Y,c)$ in their two opening parameters. The common
$F_Y$ cancels in $\partial_x\log(Y_b/Y_a)$. The remaining
factor $F_c$ is negative and the difference in the two rates
of $c$ per unit height is negative for a right and left pair,
by the turn inequality. The derivative of the log ratio is
therefore positive and comparable to the distance of the
two turns. Integrate at every state on the same contour
chosen at the original center. This tests all other centers
without having to order the steps on any other contour.

In particular, for a pair tied at an optimal center with
ordered lists, the crossing is unique in the entire interval,
even with interlaced changes. A linear bound in the center
distance persists with near ties if one pays for the two
ends of the contour described above. This cannot decide on
which side of zero the crossing lies.

## Native verification and a longer chain

Timing a single tree separates the two quadratic loops from
the orchestration. On the 3180-vertex prefix the original
binary128 iteration took about three times as long as the
Arb certificate. Ordinary double precision solves the same
structured linear equations much faster, but its residual is
too large for the existence test.

Use iterative refinement with double linear solves and scaled
integer products and quotients for the residuals. Rebuild the
certificate from scratch at dyadic centers. For the strict
lower triangle one can bound the errors in the integer
quotients by verifying just one reciprocal per pair. The
logarithms, the diagonal checks and the output still use
Arb. Retain the direct computation as an independent verifier.

One comparison used the first 2389 splits followed by the new
splits of the size-7000 list sorted by first availability,
denominator and position. At 512, 1152, 2048, 3180 and 4041
vertices, the full arrays of integer bounds agreed on both
paths. The last case needed a less restrictive gap test with
a tighter inverse residual. A single-core timing put the speed
ratio between 16 and 21 on these five samples. This is a
measurement on one machine. The proof needs explicit error
bounds for every pair of vertices.

The default list gives loose charges near 2000 splits. In a
trial, the best upper bounds there use splits at indices over
2389 with many earlier omissions. Move these few splits
forward and recompute the affected bounds. Reordering is
permitted as long as all ancestors are still earlier.

## A longer comparison and a uniform prefix

Reorder the first 2600 entries of a list extending to $U_{7000}$
by frequency among the best legal upper-bound trees in the
range 1024 through 2047. Ties use the old order, so this
preserves the parent condition. The 4039 prefix tests and
1757 further enclosures then leave one winner from 88 through
4096. The earlier rows agree exactly with the smaller comparison.
An independent count, sorting the 2183 isolated vertices together
and reconstructing ancestors by modular inversion, keeps 2252
trees with cutoffs below the eventual winners, at most nine per
level. The closest comparison, at 3152, exchanges $76/87$ and
$15/56$ with log gap in $[7023,7594]$ times $10^{-16}$.

For any count of at least 2047 splits a tree missing an entry of
the first 1860 can be improved at that count. Delete the last
selected split, ordering the unlisted splits after all others,
and insert the first missing one. Both estimates follow from
supermodularity, with opposite directions. The lower bound on
the improvement is $130591815$ units, independent of the count.

## Reflecting a whole half for every count

The compulsory prefix includes a smaller tree suitable for
an explicit harmonic comparison. On a domain at tip $h$ use the
payoff $A+qB$ from the upper arc and the two slit banks.
At a tip between the old and new balancing tips the secant
coefficient $q$ can be bounded above using the compulsory
tree, the angular velocity of the radial turn and a tail
estimate summed from the end of the list. To compare the
payoffs by reflection, the new right-hand payoff must be at
least $q$ on the reflection of the slit in the imaginary axis.
For a small fixed reference tree this last test is a comparison
along a single seam in the rational map. Use a finite part
in the logarithm of the value followed by a strip at the pole.

The two-leaf tree at its own tip weights has equality along
this seam. In a check on a symmetric four-leaf tree the margin
is positive. The underlying conditional harmonic ratio can
be nonmonotone on the old lower semicircle, so pointwise
ordering of the data on that entire arc is not assumed.

## The number of possible ties

In a spatial subdivision, suppose two competitors use equal counts
on both sides of every cut, even in bands at geometrically decreasing
distances from those cuts. Their internal opposite-sign interactions
then dominate the sum of the interactions across different cells.
To see the scaling, for a band of width $\eta r$ at distance $r$
containing $a$ changes of each sign the internal sum is at least
$a^2/(\eta r)^2$. Against a band of width $\eta s$ at another cell
the off-diagonal kernel, normalized by these square roots, is at
most $4\eta^2 rs/d^2$ for a separation $d\ge r+s$. Its row sum
is $O(\eta)$ by integration over the disjoint bands. Both sides of
each cell are used separately. This controls a simultaneous
replacement by unions and intersections whenever the numbers of
changes can be signed to sum to zero. It does not control the
number of remaining cells if the few unbalanced counts carry
most of the interaction.

Instead use the existing path representation, improving the cost
of a state at a cut. The loss of a factor $p$ in the number of
height pieces comes from bounding a function between two lower arcs
by an escape probability. The datum is zero on both of these arcs.
One may reflect oddly any number of times. Each required reflection
decreases hyperbolic distance from the point above the cut and
belongs to the extended integral modular group. This permits a disk
with radius independent of the error tolerance at a given height,
even when the vertical line runs through a very thin cusp.

## Ordering inside a split

For a parent edge $[A,B]$ with primitive columns of denominators
$q<r$, consider the determinant $-1$ map interchanging the two
columns. It fixes the mediant and sends the smaller of the two
child intervals to the larger one. In a check on the trees
through cap 4096 the first child always contains the entire
reflection of the second child. This suggests testing the
whole family of integral reflections in the logarithmic plane.

Write their axes as $|c\zeta-a|=1$, with $a^2=1$ modulo $c$.
On the outside of an axis the reflected denominator of a rational
$x$ is multiplied by $|cx-a|$. The image of the lower central
triangle is the triangle of the split $a/c$. If the split is
missing, the reflected interior domain fits entirely under the
root arc. In this case direct folding is available at any order.
With the split present one cannot do that without checking the
unpaired region at the root. In particular the Green function
is zero on the old slit but need not be zero inside its image.

For an unbounded $c$ and both $a,c-a>1$, the scale of the
annulus about the axis is large compared with the mesh whenever
$a/c$ is present. Changes are confined to a bounded annulus by
the two mesh bounds. Outside it the original fields are ordered
at corresponding points by the smooth approximation and local
propagation to the bottom. If one of $a,c-a$ is one the reflection
is a vertical reflection on the fan of a global endpoint.

For fixed $c$ the relevant pointwise bias is
$|cx-a|^4 w(x)/w(\sigma x)$. The derivative estimates in
L-MIDPOINT-SLOPE actually bound the absolute logarithmic derivative
by $5.48$, by adding the derivatives at opposite points. This gives
strict bias even for $c=3$. Near a fixed interior vertex of the
reflection the error in the field comparison must be of smaller
order than the distance to that vertex. Linearize the reflection
in a real fractional linear chart and compare the two fans at the
same vertex. Their alignment differs by a constant translation
in inverted coordinates.

## An address for a split

Encode the choice of the smaller retained denominator as zero
and of the larger as one, with zero for the right child at the
root. From the second letter on, the bit says whether the
direction changes. On a side where the other denominator grows
by one unit of the retained denominator, reflection pairs
successive side trees. The first bit inside the side tree
changes to its complement, and the remaining bits agree.
Together with a preference for zero at each fork, this gives
both orientations of inclusion. In particular every zero can
be deleted from a split address.

Deletion and changing one to zero do not suffice. The address
00000010 (19/22) forces 11 (2/5) by a circle but has only
one turn. There is an additional rule 010 to 11. The two
cells here have adjacent indices. Tests with all words through
length ten found no circle comparison outside the closure
of these three rules. In the dual tree, project two paired
triangles onto the path joining the old root to its reflection.
If the attachments differ, the extra path has a turn after
the first divergent letter, including the departure from the
path. This gives the reduction even when both of the first
two required letters are one.

## Aligning two neighborhoods

A second comparison concerns distinct locations, including
different rows. For comparable scaled parent denominators
align the two endpoint columns. If the normalized denominators
agree up to a common dilation, the two rows have the same
local Farey grid in the limit. A strict price bias should
order all selections on this grid. Retest just the differences
in a large finite window. The unpaid interactions across the
window ends grow logarithmically at worst, and a second cut
through the sparse differences should make that error vanish.

For different limiting ratios the two poles in a common chart
differ. A possible additional test is to exchange a component
of the difference of the harmonic fields. The count is
preserved across the two rows if whole ideal triangles change
sides. Before invoking such a test one must control the ends
at both poles and justify the change of domains and energies.

## A threshold at each limiting denominator ratio

Write $E$ for an arbitrary split interval with parent denominators
$q,r$, mediant $x$ and
$\lambda=qr(q+r)^2/(w(x)R^4)$. On the ray $q/(q+r)\to t$
the two possible statuses give closed sets of limiting values of
$\lambda$. An absence at a strictly lower value than a presence
would give two limiting grids which agree after dilation. In
the common coordinate the costs per split are different.

Index the leaves of the stronger limit which the weaker one
subdivides. Their lengths are uniformly bounded. For long
leaves, pass along a diagonal to an incident vertex of vanishing
scaled denominator and apply L-ARM-PRECISION. The two terminal
positions would be ordered the wrong way. Thus whole refinements
can be tested on any finite set of indices with errors bounded by
the sum of inverse squared distances across its cut. Retesting
on [-L,L] first bounds the total number of disagreements there by
a logarithm. Averaging the radius from L to 2L then contradicts
even a single disagreement. Every radius here is taken only
after the limit to a common lattice.

At rational $t=a/(a+b)$ the lattice is periodic. A minimizer of
the one-period problem also minimizes against every finite
modification. To pass to longer periods sort all translates
in the split lattice by union and intersection, and to test a
finite change repeat it at widely spaced periods. Hence the
threshold is the ordinary transition price for a particular
split of the one-period problem, multiplied by $ab(a+b)^2$.
In particular the middle ratio uses the first transition,
from the unsplit cell to two equal halves. The law specifies
a common continuous boundary on which all opposite choices
of two tied winners must concentrate. It does not decide
rounding on the boundary.
