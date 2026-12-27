---
id: L-FAN-POLARIZATION
status: proved
statement: "In a symmetric rectangle above a row of semicircles, replace paired left and right obstacles by their intersection on the left and union on the right, using reflection. Suppose the old harmonic payoff and new Green function are ordered left ≥ right on the three free edges, strictly for the Green function along the top. If the change is supported away from the free edges and adds an open piece to the left domain, the payoff strictly increases at the exterior pole."
requires: []
---

# A reflected comparison with an exterior pole

[Structure](main-structure.md)

Work in a planar domain, with a pole $o$ and a nonnegative
bounded harmonic payoff specified by boundary data. A local
conformal or anticonformal coordinate gives a rectangle
symmetric about a vertical line, away from the pole. Inside
it the domain is the region above a continuous graph of
finitely many semicircles, strictly below the top edge.
The payoff is zero on this lower boundary. The top and the
two vertical cuts are the artificial boundary $\Gamma$.
Use zero extensions below each graph. Assume the
Dirichlet problems are regular here and the Green functions
exist, as for the finite rows in [D-BALANCE](def-balance.md).

Reflect the right half onto the left. Replace the two domain
halves by their union on the left and their intersection on
the right, keeping the outside domain and data fixed.
Assume the result again has such a graph, with no change in
a neighborhood of $\Gamma$. Require the following pointwise
inequalities at paired points of $\Gamma$:

* the **old** payoff on the left is at least that on the right,
* the **new** positive Green function with pole $o$ on the left
  is at least that on the right, strictly on the open left top.

We take the old payoff strictly positive inside. Vertical cuts
can be made transverse to the graphs, away from arc endpoints.
If the left domain gains an open piece, the payoff at $o$
strictly increases.

## The Dirichlet problem in the rectangle

With the old payoff as data on $\Gamma$ solve on the new
rectangle domain, with zero data on its bottom. Let $u,v$
be the old left and reflected right payoffs, $U,V$ the new
solutions with these fixed data, likewise reflected.
Then throughout the left half, with zero extensions,
$$
 U\ge\max(u,v),\qquad U+V\ge u+v.                              \tag{1}
$$
Let $a$ be the supremum of $(\max(u,v)-U)_+$ and $b$ that
of $(u+v-U-V)_+$. On the domain of $u$, the difference $u-U$
is harmonic, nonpositive on the bottom and on the artificial
edges. On the reflection axis $u=v,\ U=V$, so it is at most
$b/2$. The same applies to $v-U$, by the ordering on the
artificial edges. Thus $a\le b/2$. The second difference
$u+v-U-V$ is harmonic on the common part. It is zero on
the free edges and at most $a$ on the bottom of the common
part, where at least one old value and $V$ vanish. It extends
evenly and harmonically across the axis in the open common
part, by summing the original harmonic functions with their
reflections. Off the common part the bound by $a$ already
holds. Hence $b\le a$, proving (1).

On a portion where the left domain grew, a former bottom arc
of positive length is now interior, with $U>0$. The strong
maximum principle on the connected original left half gives
$U>u$ inside. At every open left top point the inward derivative
of $U-u$ is strictly positive by the boundary point lemma.

## Putting the exterior back

On the artificial boundary inside the old domain, let $d$ be
the inward derivative of the new rectangle solution minus
the old one, with inward pointing into the rectangle. Extend
$d$ by zero off that domain. The traces in each position are
unchanged. Thus on the left, (1) gives $d_L\ge0$ and
$d_L+d_R\ge0$, with $d_L>0$ on the open top. If only the left
position belongs to the domain, just use the first inequality.
The reversed single-position case cannot occur by positivity
and the old ordering.

Glue the new rectangle solution to the old exterior payoff.
This function has the new boundary data, and its distributional
Laplacian on the new domain equals $d$ times arclength on
$\Gamma$. Consequently the new payoff minus the old payoff
at $o$ is
$$
 \frac{1}{2\pi}\int_\Gamma G_{\rm new}(o,z)\,d(z)\,|dz|
$$
for the logarithmic Green normalization. Derivative times
arclength is invariant under the chart. Equivalently apply
Green's formula on the two sides of the free edges. For the
interface term one only uses differences which vanish on
the edges and solve a homogeneous problem near them.
At a free-edge corner or transverse cut end the differences
are bounded with zero data along both adjacent sides, hence
have integrable normal derivative there. For instance
reflection or comparison with a slightly larger sector gives
$O(r^\beta)$ decay for some $\beta>0$, followed on the open
arcs by the reflected gradient bound $O(r^{\beta-1})$.
The support of the interface source stays away from bottom
cusps. The Green potential has zero boundary limits, also
at the cut ends by these bounds and the local logarithmic
majorant, so bounded Dirichlet uniqueness justifies the formula.

Pairing points in this integral gives the integrand
$(G_L-G_R)d_L+G_R(d_L+d_R)$. It is nonnegative and is
positive along the left top. This proves strict gain.
