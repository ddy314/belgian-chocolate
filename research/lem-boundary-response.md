---
id: L-RESPONSE
status: proved
statement: "The fixed-tip loss is submodular in the removed sets. A small row over a compact interior part of the lower arc costs (w(x)+o(1)) times its half-plane capacity, uniformly in the row, with w positive and continuous on the closed arc. A single interval costs O(length²) even at the corners."
requires: [D-FLAT, L-TIP, L-EXIT-COST]
---

# Response to a short row of obstacles

[Order and accuracy](main-asymptotic.md) · [D-FLAT](def-flat-capacity.md) · [L-TIP](lem-tip-weights.md) · [L-EXIT-COST](lem-exit-cost.md)

Use the circular domain $\Omega$, map $\phi$ and weights of
[L-TIP](lem-tip-weights.md). Use $\zeta=x+iy$ in the lower collar
with $z=-\exp(\pi i\zeta)$. We identify an obstacle $K$ in that
coordinate with its image in $\Omega$. All obstacles here are
unions of half-disks over subintervals of $[0,1]$.

Let $U$ be the harmonic function in $\Omega$ with data $\lambda$
on the upper arc, $1-\lambda$ on the slit and zero elsewhere.
Denote by $V_K^\Omega$ the expected value of $U$ at first hit
of $K$ before exit from $\Omega$, counting zero for a miss and
using $U$ itself on $K$. Set $F(K)=V_K^\Omega(0)$. In particular

$$
D(P)=F\left(\bigcup_{I\in P} K_I\right)
$$

by stopping. Since $0\le V_K^\Omega\le U$, the
[union argument](def-flat-capacity.md#inequalities-for-unions)
shows that $F$ is increasing under inclusion and submodular.

## The density

For $0<x<1$ set $f(x)=\phi(-\exp(\pi i x))$. This decreases
from $1$ to $-1$. Write $p(x)$ for the exit density from zero
with respect to $dx$ and $d(x)$ for the inward derivative of
$U$ with respect to $y$. The half-plane Poisson formula gives

$$
p(x)=\frac{\alpha |f'(x)|}{\pi(f(x)^2+\alpha^2)},\qquad
d(x)=\frac{|f'(x)|}{\pi}
\left(\frac{\lambda}{1+f(x)}+\frac{1-\lambda}{1-f(x)}\right).
$$

Define the weight

$$
w(x)=\pi p(x)d(x). \tag{1}
$$

It extends continuously to **positive** values at both endpoints.
At $0$ the lower side of the slit and the real axis in $\zeta$
form a quadrant, straightened by $\zeta^2$. At $1$ the adjacent
arc is the circle of diameter $[1,2]$. The coordinate
$(\zeta-1)/(2-\zeta)$ makes that circle vertical, and squaring
straightens the corner. In both straightened charts the map to
the half-plane extends with nonzero derivative by reflection
of the map and its inverse. Thus $|f'|$ vanishes to first order
and $1-|f|$ to second order.

For **every** single interval $I$ of length $\ell$ and distance
$e$ to the nearer endpoint,

$$
F(K_I)\le M\ell^2. \tag{2}
$$

Indeed $U\le M_1\ell/(\ell+e)$ on the semicircle by the
[reflection estimate](lem-exit-cost.md#upper-bound).
For small $\ell$ its $\phi$-image lies within $M_2\ell(\ell+e)$
of the real point $f(\operatorname{mid}I)$ by the corner charts
and smoothness elsewhere. From $-i\alpha$ the probability of
hitting a half-disk of this small radius before hitting the real
axis is bounded by a constant times the radius. For example,
use the Poisson integral of the indicator of the concentric
interval of twice its diameter, bounded below on the half-disk.
Enlarge $M$ for the remaining lengths.

## Uniform local approximation

For any row $K$ in a block of length $\ell$ containing $x$, with
$x$ in a fixed compact subinterval of $(0,1)$, we claim

$$
F(K)=(w(x)+o(1))C(K)\qquad(\ell\downarrow0). \tag{3}
$$

The error is uniform in the number, lengths and spacings of its
members. On the row $U=(d(x)+O(\ell))y$ by smooth reflection.
Replace $U$ in the hit payoff by $y$ and denote the resulting
function in $\Omega$ by $W$. Compare it with the flat potential
$V_K$ of [D-FLAT](def-flat-capacity.md).

Fix a small radius $R$ such that the half-disk about $x$ of
radius $2R$ lies in the collar, uniformly over the compact set.
On the semicircle of radius $R$ the supremum $S$ of $W$ is at
most its supremum on radius $R/2$ by stopping from the exterior.
On radius $R/2$ stop instead at $K$, the real line or radius $R$.
The hit term is at most $V_K$, which is $O(C(K)/R)$ by the
[far field](def-flat-capacity.md#far-field-and-continuity).
The last event contributes at most $\theta S$ for some
$\theta<1$ by the half-disk exit probability at half radius.
Therefore $S=O(C(K)/R)$.

On radius $r=\sqrt\ell<R/2$ this gives
$|W-V_K|=O(C(K)y/R^2)$ by comparison, since the difference
vanishes on $K$ and on the diameter, and the chance of escaping
through radius $R$ is $O(y/R)$ by reflection. Thus there

$$
W=C(K)\frac{y}{r^2}(1+o(1)).
$$

The Poisson kernel of $\Omega$ at $x$, normalized for $dx$,
is $y/(\pi r^2)+O(y)$ on the same semicircle. Indeed apply the
half-plane formula and expand the reciprocal of
$f(\zeta)-f(x)$ using the holomorphic extension. After its
simple pole the remainder has real coefficients. The kernel
at the starting point $0$ is $p(x)$. Comparison in the exterior
of radius $r$ now gives $W(0)=(\pi p(x)+o(1))C(K)$.
This proves (3).

## Interactions between separated groups

On $[\beta,1-\beta]$ for fixed $0<\beta<1/2$, group disjoint
intervals of length at most $a$ into rows $K_j$. Suppose
intervals in different groups are at distance at least $b\ge a$.
For all sufficiently small $a$,

$$
\sum_j F(K_j)\le(1+M_\beta a/b) F\left(\bigcup_j K_j\right). \tag{4}
$$

To see this, compare the potential for a single interval $I$
to the Poisson kernel at its midpoint multiplied by
$M_\beta' |I|^2$. This dominates the payoff on the obstacle,
since $U\le C_\beta y$ and the kernel is bounded below there
by $c_\beta y/|I|^2$. On a different group the kernel is bounded
above by $C_\beta' y/|x-\operatorname{mid}I|^2$. Both estimates
follow directly from the half-plane formula and the smooth
injective collar chart on a slightly larger compact interval.
Thus on $K_j$ the sum for all other groups is $O_\beta(ay/b)$,
by the [integral bound](def-flat-capacity.md#separating-groups).
There $U\ge c_\beta' y$. Stop on the union to obtain (4).
