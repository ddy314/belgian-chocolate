---
id: T-SIMPLEX
status: proved
statement: "Let m≥4, d=m+2, δ₂ₘ*<δ<δ(P) for a tree P with m+1 leaves. Its segment maps at δ with the prescribed runs and totals form a closed simplex up to homeomorphism. Its 2d−1 slots are the within-run gaps and two endpoint losses. Setting any slots to zero gives the corresponding face. At δ(P) only the tree remains. The whole closed superlevel component down to any cutoff strictly above δ₂ₘ* and below δ(P) is a cone on this simplex."
requires: [D-FIBERS, T-EIGHT, L-VARIATION, L-SUPERLEVEL, L-COMPONENT-DOMAIN, T-TREE, T-TREE-FACTORS]
---

# Simplex coordinates above the preceding even level

[Structure](main-structure.md) · [D-FIBERS](def-three-fibers.md) · [T-EIGHT](thm-eight.md) · [L-VARIATION](lem-variation.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [L-COMPONENT-DOMAIN](lem-component-domain.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md)

Use positive [segment maps](def-three-fibers.md) in monic
denominator coordinates. Put $\delta(P)=\sin(\pi s(P))$.
At a cutoff $\delta_0>\delta_{2m}^*$ the maps with the tree's
run data, if present, constitute just one compact component by
[L-SUPERLEVEL](lem-superlevel-tree.md). Indeed every such
component contains the same [unique tree](thm-tree-factors.md).
It has $d$ runs, with total multiplicity $3d-3$.
We describe **all** its members, allowing multiple marks and
both endpoints to move.

## Slots

In increasing real order, let $a,b$ be the first and last
marks, a pole and a zero. The two end coordinates are
$a+1$ and $1-b$. Put a further slot between any two successive
occurrences in the same run, counting repetitions. These give
$2d-3$ further coordinates. A coincident pair gives zero. In
an open gap there is exactly one simple critical point $k$
by the [critical count](lem-superlevel-tree.md#every-remaining-critical-point-is-real).
Use the coordinate

$$
L_k=|g(f(k))|,\qquad
g(v)=v,\ v-1,\ 1/v
$$

for a run of zeros, one-points, poles respectively. The
corresponding function $g\circ f$ is regular across the gap
and vanishes at its ends. Its absolute value has a strict
maximum at $k$. These coordinates are continuous including
at closing gaps, by uniform convergence in the relevant
value chart. Write $L$ for the whole nonnegative vector and
$|L|_1$ for its sum.

Only the tree can have $L=0$. In that case the endpoints
are marked, there is one mark per run, and the ordered system
of [T-TREE-FACTORS](thm-tree-factors.md) applies since
$\alpha>4$ by [T-EIGHT](thm-eight.md).

## The outside critical point

The remaining critical point $c$ on $(b,\infty)$ satisfies

$$
c\ge\sqrt{1+\alpha^2}-1>3. \tag{1}
$$

To see this, work in the image of the
[component embedding](lem-component-domain.md#why-no-tile-can-be-covered-twice)
from the lower half-plane. It contains the two open central
triangles, reflected in the real axis, and its entire upper
part is the upper triangle. The point zero is interior.
The ray $(b,\infty)$ covers the two banks of the negative
slit, turning at $c$, with $(c,\infty)$ on the upper bank.

Let $G$ be the Green function of this image with pole at zero.
In the upper triangle $G(\bar z)-G(z)$ is nonnegative by the
maximum principle. On the upper arc $G(z)$ is zero, on the
real part of the boundary the difference vanishes, and the
logarithmic singularities at zero cancel. The boundary values
here can also be obtained from the half-plane Green function
by the embedding. In approaching a boundary point the inverse
must leave compact subsets of the half-plane, which forces
that Green function to tend to zero. Taking inward derivatives
on the two open banks shows that the upper bank has at most
the harmonic measure of the lower one. Indeed the harmonic
measure densities there are the inward Green derivatives
divided by $2\pi$ in the logarithmic normalization, directly
by conformal change of the half-plane Poisson kernel.
Consequently, from the point $-i\alpha$,

$$
\frac{\pi}{2}-\arctan(c/\alpha)
\le\tfrac12\big(\pi/2-\arctan(b/\alpha)\big)
\le\tfrac12\big(\pi/2+\arctan(1/\alpha)\big).
$$

This gives (1) by the half-angle identity.

## Local coordinates and strict monotonicity

On the stratum with a prescribed set of positive slots let
$h$ count the open within-run gaps and $e$ the number of
marked endpoints. Then the remaining critical count is
$r=h+1$. By the [jet calculation](lem-variation.md#local-constraints)
the local dimension before imposing the two nonreal one-point
conditions or adjoining $\alpha$ is $h+3-e$.
Whenever there is at least one positive slot this is at
least two. The two nonreal conditions have full rank, so
with $\alpha$ variable the dimension is $h+2-e$, the number
of positive slots.

For a tangent vector write $V=\dot f/f'$, using $t$ for the
source coordinate. It is regular at every mark with value
minus the velocity of that mark. At $i\alpha$ its value is
$-i\dot\alpha$. Its only possible finite poles are simple
ones at $c$ and the $k$'s. At a gap the residue is

$$
\operatorname{Res}_k V=
\frac{\partial_\lambda (g\circ f_\lambda)(k)}
     {(g\circ f)''(k)}
=-\frac{\dot L_k}{|(g\circ f)''(k)|}.
$$

The derivative in the numerator is taken at the original
parameter. The motion of $k$ makes no contribution to
$\dot L_k$ because $k$ is critical. At infinity $V=O(t)$.

Use the sum of residues of

$$
\frac{(t-c)V(t)}{(t-a)(t-b)(t^2+\alpha^2)} . \tag{2}
$$

The residue at an open gap is a strictly negative multiple
of $\dot L_k$. At $a,b$ the residues are strictly negative
multiples of $\dot a,-\dot b$, respectively, by (1).
The conjugate pair contributes

$$
-\frac{c(\alpha^2-ab)-\alpha^2(a+b)}
        {\alpha(\alpha^2+a^2)(\alpha^2+b^2)}\,\dot\alpha .
$$

The numerator is positive since $\alpha>4$ and $c>3$.
There is no residue at infinity. Thus $\dot\alpha$ is a
strictly negative linear combination of the positive-slot
derivatives. If every such derivative is zero, (2) has
no poles and vanishes at infinity. Hence $V=0$, and the
variation is zero by coprimality and monic normalization.

It follows that the positive slots are smooth local coordinates.
Increasing any one with the others fixed strictly decreases
$\alpha$. In particular the unique maximum at the component
is the tree.

## Global coordinates

First note a local fact at the tree. The **ordinary real
distances** in all slots, including the end losses, are
coordinates near it in a nonnegative orthant. To verify this
without any smooth-root assumption, write the monic denominator
and the numerator as products over their real lists and require
their difference to be $(t^2+\alpha^2)$ times the monic product
over the third list. Specify all the distances. Each run is
now determined by one base mark, with the first and last runs
anchored by their end coordinates. The $d-2$ other base marks,
the numerator scale and $\alpha$ give $d$ variables, for $d$
coefficient equations below the canceling leading term. At
zero distances the Jacobian is invertible by the
[square-system argument](lem-variation.md#the-square-system)
with $c>1$. Indeed a kernel vector preserves every unsplit
multiplicity to first order, so the rational variation and
$\dot\alpha$ vanish. The products then determine the remaining
velocities. Apply the implicit function theorem and restrict
the distances to be nonnegative. All sufficiently small
distances give maps above $\delta_0$ when $\delta_0<\delta(P)$.
Conversely nearby maps have these ordered lists by continuity
of roots. In particular each prescribed pattern of open
slots has a connected punctured neighborhood at the tree
within its stratum.

Fix a nonempty set $I$ of open slots and set all others to
zero. Along a ray of strictly positive $I$-coordinates we
can continue a local inverse of $L$ toward zero, strictly
increasing $\alpha$. The continuation reaches arbitrarily
small positive radii. Indeed at any positive limiting radius
compactness gives a limit point in the same stratum, hence
a local inverse. One may take a convergent subsequence and
use that inverse to continue the whole final part of the
ray by local uniqueness. At radius zero every limit is the
tree.

For detail on uniqueness, choose a sufficiently small open
cube $(0,\epsilon)^I$. No preimage on the cutoff level can
lie over this cube, since $|L|_1$ has a positive minimum on
that compact level if it is nonempty. Over the cube the map
is a proper local diffeomorphism, by compactness and the slot
conditions. Its image is open and closed there, and nonempty
by the ordinary distance coordinates. It is therefore a
covering of the cube. Explicitly, each fiber is compact and
discrete, hence finite. Take disjoint inverse neighborhoods
of its points and shrink the target neighborhood until there
are no other preimages, using compactness. Since the cube is
simply connected, each connected sheet maps bijectively to
it. There can only be one sheet. Every point continues down
a ray into an arbitrarily small ordinary-distance box at the
tree. The positive $I$-part of one such box lies over the cube
and is connected. This proves uniqueness near zero and by
continuation along rays throughout the component.

Conversely, every direction with this support starts in the
cube. Continue outward until the level $\delta_0$ is reached.
The radius stays bounded by compactness. At a limiting point
above $\delta_0$ the same local inversion would continue it,
so it reaches the cutoff. It crosses each intermediate level
exactly once by strict monotonicity.

Thus at every level in $[\delta_0,\delta(P))$ the map

$$
f\longmapsto L/|L|_1
$$

is a continuous bijection onto the closed probability simplex
on the $2d-1$ slots, preserving zero coordinates. Compactness
gives a homeomorphism. Using the level as well and identifying
the whole top simplex to the tree gives the cone assertion
by the same compactness argument. In particular the maps
with both endpoints fixed form a face with $2d-3$ slots.
The proof gives no identification of different trees after
degree loss **at** the preceding even level.
