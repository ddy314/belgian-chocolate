---
id: T-TREE
status: proved
statement: "For m≥1, δ₂ₘ* is the maximum of sin(πs(P)) over Farey partitions P with m intervals. Each tree gives a segment map of degree m+1, and every positive maximizing map arises this way. Hence there are at most Catalan(m−1) positive maximizing maps."
requires: [D-FIBERS, L-CUSP, L-FACE, T-SEGMENT-MAX, D-BALANCE, T-SMALL, Q-SIX]
---

# A binary tree for each candidate

[Structure](main-structure.md) · [Order and accuracy](main-asymptotic.md) · [D-FIBERS](def-three-fibers.md) · [L-CUSP](lem-cusp.md) · [L-FACE](lem-face.md) · [T-SEGMENT-MAX](thm-segment-max.md) · [D-BALANCE](def-balance.md)

Label the intervals between the three special values $U=(0,1)$,
$V=(-\infty,0)$ and $W=(1,\infty)$. We use the
ideal triangle of [L-CUSP](lem-cusp.md) and the finite slit domains
of [D-BALANCE](def-balance.md). The argument below identifies the
finite domains forced by the degree constraint.

## The two central triangles

For a value $v$ in the upper half-plane use the coordinates

$$
\tau=G(v),\qquad \zeta=-1/\tau,\qquad w=-e^{\pi i\zeta}.
$$

The ideal triangle in $\zeta$ has vertices $0,\infty,-1$ over
$0,1,\infty$ respectively. Its image in $w$ is the region between
the real diameter and $C$ in the upper half-disk. The sides
$U,W,V$ become $(-1,0),(0,1),C$ respectively. Reflect across the
diameter to get the lower central triangle, over the lower value
half-plane. Its $\zeta$ vertices are $0,\infty,1$.

The inverse value maps on the two regions glue holomorphically
along both open radii by reflection. At their common vertex $w=0$
the value tends to one from both triangles by boundary continuity.
The singularity is removable and this one-point is simple, since
the glued map is injective near zero. A slit $[-1,-h]$ leaves the
portion $(-h,0)$ of the negative radius glued, and the other
portion with two separate banks.

## Reflecting the lower sides

The lower central triangle has one remaining side in $\zeta$, the
semicircle on $[0,1]$. Across it attach the reflected ideal triangle,
or leave that side exposed. Repeat on the two new exposed sides.
On a side with endpoints $a/b,c/d$ the new vertex is
$(a+c)/(b+d)$. Indeed the first reflection in the semicircle on
$[0,1]$ sends infinity to $1/2$. More generally

$$
z\longmapsto\frac{cz+a}{dz+b}
$$

has determinant one, takes $0,\infty$ to $a/b,c/d$ and takes
$1$ to the mediant. The old opposite vertex is the image of $-1$
(the difference of the endpoint columns), initially infinity.
Reflection across the imaginary axis swaps $-1$ and $1$.
The difference rule continues for each child by subtraction.

The two new semicircles have disjoint interiors of their half-disks
and lie under the old semicircle. Thus the attached triangles have
disjoint interiors and form exactly the region down to the current
exposed semicircles. Exponentiation is injective within this strip.
After $m-1$ attachments the lower boundary is $L_P$ for the resulting
$m$-interval partition. The inverse value maps extend over each
attachment by Schwarz reflection in the side, mapping each new
triangle bijectively to the opposite value half-plane. Hence we get
a holomorphic value map on $\Omega(P,h)$. On the interior seams the
values lie in the open intervals between the special values. Its
only interior point over $0,1,\infty$ is the simple one-point at zero.

## From a tree to a rational map

Take the balanced $h=h_P$ and map the lower half of the $t$-plane
conformally onto $\Omega(P,h)$. Prescribe the following boundary
correspondence, using the two copies of $-1$ after opening the slit.

| Source point | Target boundary point |
|---|---|
| $\infty$ | meeting of $C$ and the upper bank |
| $-1$ | meeting of $C$ and $L_P$ |
| $1$ | meeting of $L_P$ and the lower bank |

The cyclic orders agree, so this fixes the map uniquely.
The rays $(-\infty,-1)$ and $(1,\infty)$ correspond to $C$ and
the two banks. Their harmonic measures at the preimage of $w=0$
are equal. By the half-plane Poisson kernel this preimage is
$-i\alpha$, $\alpha>0$, and

$$
s(P)=\frac{\arctan\alpha}{\pi},\qquad
\delta=\frac{\alpha}{\sqrt{1+\alpha^2}}=\sin(\pi s(P)). \tag{1}
$$

Compose with the value map and reflect across the real $t$-axis.
The result is rational. In detail, along each open side the boundary
values are real. At every vertex they have a single limit in the
sphere, since finitely many triangles meet there and the incident
maps agree on common sides. The slit tip has the common value of
the two banks there. Reflection therefore extends meromorphically
even at the vertices, using the reciprocal near poles. The resulting
meromorphic function on the sphere is rational.

At $t=\infty$ only the upper central triangle is incident. The zero
there is simple since the function takes the lower half of a local
neighborhood to one value half-plane. A local power of order greater
than one would change the sign of the imaginary part inside it.
The sign on $t>1$ is positive. All remaining real points over the
three special values belong to $[-1,1]$ by the correspondence, and
the only nonreal ones are the simple one-points $\pm i\alpha$.
The degree equals the number $m+1$ of triangles in the lower
$t$-half-plane. Indeed each contributes one preimage of either
$i$ or $-i$, and reflection supplies the complementary preimages.
This is a map of [D-FIBERS](def-three-fibers.md).

## From a maximum to a tree

Conversely take a positive maximizing map. By
[T-SEGMENT-MAX](thm-segment-max.md) it has degree $m+1$, a pole
at $-1$, a zero at $1$, and just one critical point $c$ outside
the three fibers, with $c>1$ simple. Use the face decomposition in
[L-FACE](lem-face.md). Only its elementary face and boundary
arguments are needed here, valid also for $\alpha<4$.

The outer face borders the full negative ray $(-\infty,-1)$ over
$V$ and the ray $(c,\infty)$ over $(0,f(c))\subset U$. At $c$
the inverse over $(f(c),1)$ turns into the open half-plane by the
simple quadratic local form. It cannot return to the real boundary
over that interval, since this would require a second critical point
outside the fibers. The endpoint over one is $-i\alpha$ by
[L-FACE](lem-face.md) when $\alpha\ge4$.

At caps two and four all real one-points are simple or absent by
[T-SMALL](thm-small.md), so local inversion forbids an interior
arc ending there. At cap six the sole real one-point is double by
[Q-SIX](conj-six.md). It is a strict local maximum on the real
line since $1-f=Q(u)(u+A)^2/u^4$ near $u=-A$. Both nearby
preimages of a real value just below one are therefore real.
Again the interior arc over $(f(c),1)$ must end at $-i\alpha$.

With $-i\alpha$ on the outer face, the interior cut through it runs
from $c$ to $-1$. On the other side is the second central face.
Its $U$ boundary continues along $(1,c)$ by the local form at $c$.
Consequently its vertex over zero is $1$. The two central faces
give exactly the two regions above with $-h$ the image of $c$.
All other faces attach across the remaining $V$ side or its
descendants.

Indeed every other interior cut runs between two real boundary
vertices over neighboring special values. It has no critical point
in its interior, no other nonreal special point is available, and
its real endpoints must be critical points by local inversion.
Such an arc traverses the whole corresponding interval, since it
cannot turn or end over an interior value. These disjoint crosscuts
divide the half-plane with a tree as adjacency graph. Each cut
separates the half-plane, and no closed cut is possible since the
real-valued restriction would have an extremum away from a pole.
Thus on crossing each new side there are two further possible
sides, exactly the reflections already described.

Mapping each face by its value and the corresponding triangle chart
gives a conformal bijection to $\Omega(P,h)$. The charts glue by
reflection, and at $-i\alpha$ both the one-point and its model at
$w=0$ are simple. Counting preimages of $i,-i$ gives $m+1$ faces,
hence $m$ leaves. The prescribed locations of $\pm i\alpha$ force
balance by (1). Uniqueness of balance and the three boundary markings
recover the same map as in the construction.

## The maximum

The full ordered binary trees with $m$ leaves number
$\frac1m\binom{2m-2}{m-1}$ by the Catalan recurrence. The two
directions above give the claimed maximum formula and count.
