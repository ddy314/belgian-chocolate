# Extending the fixed-order solution

[Structure](../research/main-structure.md) · [Asymptotics](../research/main-asymptotic.md) · [Definition](../research/def-stabilization.md)

This is a working record for PR 1. Its targets are a common parity
theory, the leading asymptotic constant and a way around the
exponential tree comparison. Use the stable nodes for the existing
proofs. This draft is not a prerequisite.

## The leading constant

For the even thresholds start at [T-TREE](../research/thm-tree.md).
The earlier comparison [G-RATE](../research/goal-rate.md) loses the
constant in two places. The balanced tip moves, and the adjacent
lower semicircles interact on their own scale.

Use the logarithmic coordinate on the lower boundary. In the smooth
limiting domain compute the product of the exit density and the
inward derivative of a weighted harmonic measure. The weights come
from the two harmonic functions at the slit tip, in a square-root
coordinate. At each corner square a straightened coordinate. This
should give an upper bound of order length squared even at the ends.

For a leaf penalty $t^2$, use Farey blocks cut at denominator
$Q=\lfloor\eta/\sqrt{t}\rfloor$. Rescaling by $t$ leaves a flat
cell problem with unit leaf penalty and the half-plane capacity of
a union of semicircles. Retain interactions inside each cell.
To control interactions between cells, first add a cheap adaptive
mesh as in [L-FAREY-MESH](../research/lem-farey-mesh.md) and use
the squared-length tail beyond $Lt$. Then discard a buffer of
width $Rt$ around each block edge. Take the limits in the order
$t\to0$, $\eta\to0$, then $R,L$ large and the mesh penalty small.

Prove the distribution of neighboring denominators locally by
covering almost every point with Farey intervals whose two
denominators are nearly equal. On those intervals the global
coprime lattice count applies up to a small scale distortion.
Try to express the constant by a monotone integral of flat cell
costs independent of the original thresholds. Convert the penalty
asymptotic to a fixed-budget asymptotic by two secant inequalities.

## Common theory and computational cost

Investigate the rank and sign restrictions in
[T-ODD-STRUCTURE](../research/thm-odd-structure.md) and
[T-ODD-LIFT](../research/thm-odd-lift.md). An implicit polynomial
system alone does not establish a small running time. Distinguish
exact selectors, uniform approximation and the cost of any
remaining discrete search. In particular a cutoff for the
asymptotic problem may not decide the optimum at a fixed order.

## Paired projections and eventual ties

A positive segment map of degree $d=m+2$ above the preceding
even optimum lives in a compact superlevel component. At the
component maximum the variation applies just as at a global
maximum. Thus the component contains a tree. No two different
labels can collide without dropping the degree, so the runs
of labels throughout the component are its ordered vertices.

Continue the inverse-triangle chart along the component. The
images of the preimages of $\pm i$ stay in the same triangles.
Each face therefore maps to its own tile. All additional real
critical points are in repeated-label runs, corresponding to
incursions from vertices. An outer slit from the rightmost run
is still present.

At odd order take both the odd and the even projections and
the pencil between them. They belong to a single component.
The ratio of the two numerator projections is a Stieltjes sum
after changing coordinates. Its negative set has a fixed positive
length forced by the roots of the prescribed quadratic.

Embed both images into the tree domain at the shorter of the
two slits. The upper arc and slit measures change by at most a
constant times the adjacent difference of even optima. Reflection
of the smallest symmetric domain bounds the ratio of their changes.
The upper arc alone controls the derivative of the normalized
inclusions by Harnack. In disk coordinates a square root estimate
then makes the displacement $o(1/d)$ off a set of vanishing measure.
For a real rational map of the reference tree use a weak bound for
the logarithmic derivative of its derivative to exclude other
real-value curves within this distance. The two projections must
therefore land on the very same ordered edge almost everywhere.
Their numerator signs agree there. If all these implications hold,
large odd caps eventually tie the preceding even caps.

## Integration

Use separate nodes for the analytic localization, arithmetic
counting and the optimization argument. Record failed routes,
source scope and any precise complexity limitations. Recheck
dependencies, the latest base and other PRs at integration.
