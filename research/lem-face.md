---
id: L-FACE
status: proved
statement: "For a segment map with α≥4 and at most one critical point outside the three fibers counted with multiplicity, the face next to infinity in the lower half-plane touches −iα. The same conclusion holds for α≥3 if f decreases from 0 to −∞ on (−∞,−1) without a critical point. In particular the map cannot decrease from 1 to 0 on (1,∞) with f(1)=1."
requires: [D-FIBERS, L-CUSP]
---

# Which side of the outer face reaches one?

[Structure](main-structure.md) · [D-FIBERS](def-three-fibers.md) · [L-CUSP](lem-cusp.md)

Use the three labels $U=(0,1)$, $V=(-\infty,0)$,
$W=(1,\infty)$ in the **value** plane. We prove a local consequence
of the cusp test for real rational maps.

## Faces and crossings

All critical points are real. Indeed the nonreal one-points are
simple, and any critical point outside the fibers is real and simple
by conjugacy and the multiplicity bound. In the open lower half of
the $t$-plane, cut along the curves where $f$ is real. Each component
of the complement, called a face, maps bijectively to one open
half-plane. The restriction is a proper local homeomorphism because
there is no critical point inside and every boundary point maps to
the real circle. It is a covering of a simply connected half-plane.

The inverse of each face map extends continuously to the real circle.
At any boundary value its cluster set is connected, by taking nested
closures of images of connected half-neighborhoods on the sphere.
This set is a subset of a finite fiber and hence a singleton.
The extended inverse is injective since composition with $f$ is
the identity, and its image is the whole closed face.

In the open lower half-plane each cut is smooth and has two adjacent
faces, one over each half-plane. These are the same two faces along
a connected cut, including through the regular point $-i\alpha$.
There are finitely many faces since each contains a preimage of $i$
or $-i$. One can pass between any two by a path crossing cuts
transversely away from $-i\alpha$. For instance a generic polygonal
path has finitely many crossings since the cuts are real algebraic.

**One crossing per label on a given face.** For any one of $U,V,W$,
the part of its inverse boundary interval lying in the open lower
half-plane is connected or empty. To pass from an interior portion
to a real portion requires a critical point on the real axis, by
local inversion and reality. Within the interval there is at most
one such point. A simple real critical point has local real analytic
form $v_0\pm z^2$ in a real coordinate, hence an inverse crossing
there has a real portion on one side and a nonreal portion on the
other. Two separated interior portions are impossible. In particular
two different neighbors of a face cannot be reached across the same
label.

## The shortest path

Let $T$ be the face next to $t=\infty$ in the lower half-plane.
It maps to the upper half-plane by the positive sign in
[D-FIBERS](def-three-fibers.md). Suppose its closure misses $-i\alpha$.
Take a shortest path of adjacent faces from $T$ to a face touching
$-i\alpha$. Let the successive crossing labels be $s_1,\ldots,s_k$,
where $k>0$. There are no equal consecutive labels by the preceding
paragraph. The last label must be $V$. Indeed both the $U$ and $W$
portions incident to $-i\alpha$ lead to the other face touching this
same point, since $f$ is regular there. By connectedness these are
the only interior portions of these labels on the final face.
Crossing one of them last would contradict shortest length.

To apply [L-CUSP](lem-cusp.md), set

$$
F(w)=f\left(\frac{w+w^{-1}}2\right),\qquad
\rho=\sqrt{1+\alpha^2}-\alpha.
$$

The Joukowski map sends the upper half-disk bijectively to the lower
half-plane, with $i\rho$ going to $-i\alpha$. Indeed the two inverse
roots are reciprocal, the unit circle maps to the segment, and
the imaginary part changes sign inside the disk. The fibers give
exactly the zero and one-points of the cusp lemma, with $F'(0)>0$
and $\rho\le\sqrt{17}-4$ for $\alpha\ge4$. For $\alpha\ge3$
one has $\rho\le\sqrt{10}-3$.

Start just above a small negative real base point in the $w$-plane.
This starts in $T$. Follow the chosen path of faces and approach
the upper one-point inside the last face. Such a simple tail can be
drawn since the faces on the path are distinct and the face inverses
extend to their boundaries. By reflection its cusp is

$$
R_{s_1}\cdots R_{s_k}(0).
$$

This cannot be zero. Reading from the right, $R_V(0)=2$. Each
subsequent reflection differs from the preceding one, so the image
lies strictly in $(-\infty,0)$ after $R_U$, in $(1,\infty)$ after
$R_V$, or in $(0,1)$ after $R_W$, by the three formulas in
[L-CUSP](lem-cusp.md). For $\alpha\ge4$ this contradicts that lemma.

For $\alpha\ge3$ under the additional ray hypothesis, the entire
$V$ side of $T$ is on the real line by local inversion along
$(-\infty,-1)$. Thus the first crossing cannot be $V$.
The product then belongs to $(-\infty,0)$ or $(0,1)$, excluding
both $0$ and $2$ in the [two-cusp bound](lem-cusp.md#the-two-cusp-bound).

Thus $-i\alpha$ is the unique boundary point of $T$ over one.
In particular if $f(1)=1$ and $f$ decreases from one to zero on
$(1,\infty)$ with no critical point there, the whole ray borders
$T$ by local inversion. Its endpoint would give a different boundary
point over one. This proves the obstruction.
