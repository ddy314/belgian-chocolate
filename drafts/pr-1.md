# The last odd improvement

Work on [the odd problem](../research/main-structure.md) under
[D-STABILIZATION](../research/def-stabilization.md). Start from
the [handover](../docs/HANDOVER.md) on the open proof branch.
The first unknown cap is 21. Use the preceding level at cap 20
and all ordered trees at cap 22. A general argument must cover
all larger caps, including primitive ties.

## Derivations and tentative claims

At a fixed height, the changes in the sums of the real mark
angles for K and L are equal, by evaluation at the nonreal
one-point. The change for H needs the correction from the
motion of the derivative at this point. Compare adjacent
vertices first and retain unreduced lists at both ends.

## Proof in progress

Check the single-slot reduction and the extreme sectors against
the cancelled edges. Seek a bound in terms of the preceding
tree that avoids enumerating all higher orders.

## Computations

Reconstruct the even comparison from the ordered polygons.
Use the [relative gap test](../research/lem-tree-box.md) on
every tree used to bound a threshold. Separate the search for
centers from the final rational tests. Test the whole vertex
list, including both end losses, before reducing it.

## Failed routes and counterexamples

A failure of the phase test alone does not yield a controller.

## Proposed integration

Add a proof and independent replay. Update the guides, threshold
index and verification instructions. Retire this note after
integration.

## Progress on the phase test

The full 21/22 replay passed. For the general orders the
two active slots give an exact derivative with respect
to the log scale. The difficult case is an intervening
pair of colors K and L. Both endpoints are marked here,
and the first pole still has multiplicity at least two.
Compare the images of the two central triangles with
disks of radii 1/5 and 1 slit along the same radius.
This gives the upper bound c < 5α/2. Use the coefficient
inequality on H to control the contribution of its real
roots after the two nonreal one-points are included.
This proves monotonicity of the L angle itself, including
the transfer involving an end loss.

A different idea is to multiply the odd solution by a
quadratic and arrange two common real factors in its
projection. Interpolation of a positive increasing
fractional function of the squared frequency can leave
an extra root at a negative squared frequency in K.
For example (v+c) E(-v) - a v B(-v), a,c>0, is positive
at v=-c for a positive odd part B. It becomes negative
on the far negative ray when E has degree one higher
than B and both have positive leading coefficients.
Such a root cannot be kept in the segment lists.

## Interacting refinements

Compare a split in two nested trees by cutting the new triangles
along part of their old sides. The natural parameter along a cut
is its critical value in a real chart, independent of the other
cuts. At a fixed radial tip it is easy to compare exit events.
At a balanced tip a derivative of the exterior critical point
enters. The square root opening the radial cut is univalent in
the plane cut along the other marks. Its second coefficient
controls this derivative. The sign is for log height and hence
height squared. Do not infer that each prescribed budget has
a nested optimum. Try a comparison along a chain that is not
required to be optimal.

## Pricing the rest of the tree

A chain needs a bound on the splits outside it. Use the Green
function on the old arc and the larger-domain probability of
reaching either label after shrinking the old circle to the
larger child. Near the left endpoint use the half-plane cut
along the vertical slit, near the right use the half-plane
outside the adjacent disk. This removes the large constant
in the corner estimate. At an interior interval a Joukowski
map gives an integral of a first sine coefficient. At an
endpoint invert at the shared end. For competitors compare
log heights only up to the prescribed threshold, so no
numerical approximation to the unrestricted threshold enters.

## From an ear to its parent

A single cut works all the way to the value of the pruned
tree, even if that value is below the preceding optimum.
Follow every ordered mark on the cut and bound it between
the two endpoint lists. At the preceding level scale both
lists with that same level's height. Subtract the actual
angle sum of the top tree separately for K and L. This avoids
a choice of winding and allows the better of the two colors
in each direction. The end losses themselves move the angle
inward from the extrema, by the velocity formula with
the formal turn at the lost endpoint. Only a small number
of individual axes need a sharper enclosure.

A test using just the sum of all full angular distances
can fail already at the twelve-leaf prefix. In particular
replacing all denominators in the arctangents by their
respective tree heights loses a nonnegligible term.

## Chain comparison

Checked the phase comparison for m from 10 through 42 inclusive.
A 194-split chain excludes the entire unlisted complement via
two upper bounds per interval at a price chosen separately
for each m. It does not assume a nested sequence of optima.
The largest unlisted-branch bound at 42 comes within
0.00000163 in log height of the cutoff after rounding.
The next level requires another exclusion argument or more
chain terms. The finite method gives a baseline for a
uniform argument and leaves m from 43 onward to address.

## Necessary cost of a primitive pencil

Use the inclusion of each projection in the same polygon at
its own radial tip. The displacement splits into an affine
part and a Cauchy transform of mass at most 1.03 times the
log-height deficit. Moving the radial tip to balance only
changes the positions used by the common collar estimate.
In the collar test, use the logarithm of the ratio of the
two colors at the ends of the relevant interval. A change
less than pi along the short straight link retains the
inverse branch over the slit plane. This avoids estimating
the whole derivative of the rational map.

For m at least 38, an odd primitive maximum therefore
requires a log-height advantage of more than 1/(260(m+2)).
Combining even very coarse height and price bounds already
gives an effective polynomial-size endpoint. Improve the
price by working in the circular domain at an upper tip.
After opening the slit and mapping the half-disk onto the
half-plane, compare the upper arc with the semicircle on
[0,2]. The left and right ends of the lower arc are then
at -2 and 0. For the two new disks of a split one can use
the exact mapping obtained by inversion at their tangency,
followed by a cosine. The first sine coefficient evaluates
the average remaining height.

## Grouping the intermediate orders

The chain charges and the positive minimum excess at each size
give both a mandatory subtree and a possible supertree. For a
specified vertex its position is monotone under all refinements
on either side, in opposite senses. Extremal positions can
therefore be computed by two sweeps. For an ear use also the
largest possible pruned position of the endpoint in the
desired direction. All further vertices move by at most that
endpoint's displacement or by an integrated velocity bound.
Branch only on those optional splits whose treatment as
simultaneously available makes the angular sum too large.
A pressure bound can also charge those optional incidences
against the permitted loss of the near-optimal tree.

For larger systems the Jacobian in the positions with
the two scales fixed has a rank-two commutator with the
diagonal of the marks. The inverse has the same property.
Check a proposed inverse using just two products with column
vectors and its diagonal residual, then solve for the two
scale corrections from the endpoint equations. This should
permit a quadratic rather than cubic cost per certified box.
The grouping and the accelerated solver still need rigorous
replays.
