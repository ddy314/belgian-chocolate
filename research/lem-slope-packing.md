---
id: L-SLOPE-PACKING
status: proved
statement: "For every η>0 and large Q, on a fixed closed interior interval one can choose ≫η Q^(2−η) reduced v=a/q with Q≤q≤2Q whose log λᵥ, for λᵥ=(π² w(v)/24)^(1/3)(Q/q)^(4/3), have mutual distances at least Q⁻²."
requires: [L-ARM-RATIOS, L-RESPONSE]
---

# Separating a large subfamily of slopes on a surface

[Structure](main-structure.md) · [L-ARM-RATIOS](lem-arm-ratios.md) · [L-RESPONSE](lem-boundary-response.md) · [Huang](../docs/REFERENCES.md#rational-points-near-a-surface)

We use the following consequence of
[Jing-Jing Huang, Theorem 1](https://arxiv.org/pdf/1711.01390v4).
For any fixed compact smooth surface patch $\mathcal S$
in $\mathbb R^3$ with Gaussian curvature bounded away from
zero, the number of rational points $\mathbf p/q$,
$1\le q\le 2Q$, at distance at most $C Q^{-2}$ from
$\mathcal S$ is $O_\eta(Q^{2+\eta})$ for every $\eta>0$.
Indeed take $\delta=2C/Q$ in (1.1) there and use (1.11).
A finite union of such patches is allowed. We count only
primitive common denominators below.

Put $F=(\pi^2 w/24)^{1/4}$ and $P=1/F$. By
[nonalgebraicity of the density](lem-arm-ratios.md#the-density-is-not-an-algebraic-function)
this positive real analytic $P$ cannot be affine on an
open subinterval. Fix a closed interval $I\subset(0,1)$
of positive length on a neighborhood of which $|P''|$ is
bounded below by a positive constant.

Let $\mathcal V$ consist of all reduced $a/q\in I$ with
$Q\le q\le2Q$. Its size is $\asymp Q^2$ by Möbius inversion
of the ordinary interval count. If $u=a/q,v=b/r$ are
in this set with
$$
                      |\log\lambda_u-\log\lambda_v|\le Q^{-2},
$$
then $\lambda_u^{-3/4}=qP(a/q)/Q$ and the analogous
identity for $v$ show that
$$
      |P(x)-zP(y/z)|\ll Q^{-2},\qquad
             (x,y,z)=(a/q,b/q,r/q).
$$

The surface $P(x)-zP(y/z)=0$ has nonzero Gaussian curvature
on the compact region $x,y/z\in I,\ 1/2\le z\le2$.
In fact use the coordinates $dx,\,dy-(y/z)dz,\,dz$
on tangent vectors in the ambient space. The differential
has coefficient $-P(y/z)\ne0$ in the last coordinate.
The Hessian quadratic form is
$$
        P''(x)\,dx^2
       -z^{-1} P''(y/z)\big(dy-(y/z)dz\big)^2 .
$$
On the tangent plane the first two coordinates are
independent, so the second fundamental form is nonsingular.
By compactness the bounds hold on finitely many slightly
enlarged patches. Holding $x,y/z$ fixed and solving for
$z$ shows the distance to these patches is $O(Q^{-2})$
for every pair in question. The triple of rationals
determines the pair uniquely since $a/q$ is already reduced.
Huang's bound now gives $O_\eta(Q^{2+\eta})$ ordered close
pairs, including the diagonal.

Finally, the graph joining different close slopes has
an independent set of size at least
$\sum_{v\in\mathcal V}1/(1+\deg v)$.
Take a uniformly random ordering and keep each vertex
that appears before all its neighbors. By Cauchy–Schwarz
the sum is $\gg_\eta Q^{2-\eta}$. This gives the claimed
subfamily. The selection is needed only for the count,
so no evaluation of $P$ is required in the algorithm.
