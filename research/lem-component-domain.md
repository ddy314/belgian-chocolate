---
id: L-COMPONENT-DOMAIN
status: proved
statement: "Every map in a component of L-SUPERLEVEL embeds the lower half-plane conformally into its tree domain Ω(P,h) for some 0<h<1, taking −iα to zero. The left ray covers the upper arc, the right ray covers the two slit banks, and each gap between different runs covers its own exterior lower side. These boundary intervals start at the extreme marks, which may be inside the segment."
requires: [L-SUPERLEVEL, L-CUSP, L-FACE, D-BALANCE, T-TREE]
---

# Developing all maps in a component

[Structure](main-structure.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [L-CUSP](lem-cusp.md) · [L-FACE](lem-face.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md)

Fix one of the connected components of
[L-SUPERLEVEL](lem-superlevel-tree.md) and its tree $P$,
allowing the [full-degree version at equality](lem-superlevel-tree.md#including-the-preceding-level-at-full-degree).
For a
member $f$ let $a,b$ be its first and last real marks. We prove
the embedding with the following boundary data, away from the
finitely many vertices and critical points.

| Interval | Boundary part |
|---|---|
| $(-\infty,a)$ | $C$ |
| $(b,\infty)$ | the two banks of $[-1,-h]$ |
| gaps between different runs | the successive exterior arcs of $L_P$ |

The gaps **within** runs need not map to the exterior boundary.
The embedding assertion only requires inclusion in the domain.

## Continuing the triangle chart

Write $\mathbb H_-$ for the open lower half-plane. Use exactly
the charts of [T-TREE](thm-tree.md#the-two-central-triangles),
starting near the negative real end of the $t$-axis in
$\mathbb H_-$. There $f$ is on the upper side of the negative
value ray. With $G$ as in [L-CUSP](lem-cusp.md#reflection-convention)
continue

$$
\tau=G(f(t)),\qquad \zeta=-1/\tau,\qquad w=-\exp(\pi i\zeta).
$$

This gives a single-valued holomorphic function $w=D_f(t)$ on
$\mathbb H_-$. Indeed the only puncture in this half-plane is
the simple one-point $-i\alpha$. The [cusp calculation](lem-cusp.md)
applies by the [Joukowski substitution](lem-face.md) since
$\alpha>4$. The cusp in $\tau$ is zero. The peripheral matrix
about the puncture is therefore
$\left(\begin{smallmatrix}1&0\\-2&1\end{smallmatrix}\right)$
up to inversion, giving translation by two up to sign in
$\zeta$. This proves single-valuedness off the puncture.
The exponential is bounded, and continuation to the cusp gives
$D_f(-i\alpha)=0$. Its order is one by the translation around
one loop. In particular the chart at a regular point of either
real value ray continues by reflection.

At fixed interior arguments away from the puncture, this chart
depends continuously on the coefficient pair, also for nearby
varying arguments. One may continue along a fixed path avoiding
the puncture using finitely many small value neighborhoods missing
the three special values, then vary the path endpoint locally.
The initial branch is fixed by the sign at infinity. The same
argument applies up to any real point outside the fibers by
local continuation of the chosen value chart there.

## Why no tile can be covered twice

By [L-SUPERLEVEL](lem-superlevel-tree.md#every-remaining-critical-point-is-real)
all critical points are real. Each component in $\mathbb H_-$
over either open value half-plane maps bijectively to that
half-plane by proper local inversion, as in [L-FACE](lem-face.md).
Call it a face. The faces number $d$, by counting the preimages
of $i$ and $-i$ together in $\mathbb H_-$. Each is mapped by the
continued chart onto a reflected open ideal triangle followed by
the exponential. The latter is injective on such triangles.
Indeed in the $\zeta$ plane the initial triangle has vertices
$-1,0,\infty$, and reflections produce triangles between consecutive
integers and infinity, or triangles inside a single unit strip.
This follows by reflecting the vertical sides, then applying the
[mediant construction](thm-tree.md#reflecting-the-lower-sides)
within each strip. Distinct open triangles after the exponential
are disjoint or identical, the period being two.

For a direct count, track the $d$ preimages of $i,-i$ in
$\mathbb H_-$. They are simple, so they vary locally continuously.
Each image under $D_f$ belongs to the countable set given by
finite words of triangle reflections applied to the chart at
that value. It is locally constant along a continuation in the
following precise sense. The unordered multiset of images is a
continuous function on the component into a countable metric
space, hence constant by connectedness. A connected metric space
with two distinct points already has uncountably many distances
from one point.

At the tree map this multiset has one entry in each of its $d$
distinct open triangles, by [T-TREE](thm-tree.md). Thus every
member covers exactly these same triangles, once each. The
holomorphic map $D_f$ is injective throughout $\mathbb H_-$.
Otherwise two disjoint neighborhoods would have overlapping open
images, contradicting the one-to-one count off the tile edges.
Here the preimages of edges cannot contribute an open image,
by the local charts on the real-value arcs. Equivalently one can
choose the overlap point outside the finite union of closed tile
edges. The open image lies inside the Jordan curve $C\cup L_P$
by the same argument.

## The exterior and the slit

Between consecutive runs the inverse of any fixed interior value
of the corresponding side is unique, simple and continuous on
the component. Its image by $D_f$ is constant by the same
countability argument. Thus these gaps map precisely to the
same exterior lower sides as in the tree, in the same order.
The left ray similarly covers $C$. On the right ray the branch
near infinity is that of the upper central triangle, by the
simple zero at infinity with positive coefficient. Along the
whole ray the value stays in $(0,1)$. The chart there is the
same inverse side chart followed forwards and backwards, also
across the simple turning point by local continuation. Thus
the image traces a negative radius from $-1$ to a tip $-h$
and back, with $0<h<1$.

No point of this slit can belong to the open image. A limiting
value of the injective chart at a real boundary point cannot be
an interior value, by continuity of its inverse there. Hence

$$
D_f:\mathbb H_-\longrightarrow\Omega(P,h)
$$

is a conformal inclusion with the asserted boundary data. The
two monotone parts on the right ray are on opposite banks by
orientation. Each exterior open lower side has only its indicated
gap as regular boundary preimage. Two regular preimages on the
same side would give overlapping interior images by reflection
in that side. Exceptional points in this argument form a finite
set.

## Comparing with a larger tree domain

For any $h'\ge h$, let $\psi:\Omega(P,h')\to\mathbb H_-$ use
the three boundary markings of [T-TREE](thm-tree.md#from-a-tree-to-a-rational-map).
The corresponding value map $F$ on $\mathbb H_-$ is real rational
of degree $d$ and

$$
f=F\circ\psi\circ D_f .
$$

Indeed gluing the value charts at the new slit and reflecting
is the same construction, with no balance required. The identity
holds first in the initial triangle, then by continuation.
The nonreal one-point of $F$ need not be purely imaginary.
The $d$ real marks with their tree multiplicities and the simple
tip on the real line account for all $2d-2$ critical points.
In particular all poles and all critical points of $F$ are real.
The real intervals between its marks in $[-1,1]$ correspond to
the same ordered lower sides independently of $h'$.
