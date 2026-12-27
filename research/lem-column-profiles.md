---
id: L-PROFILE
status: proved
statement: "At dyadic height H of O(p) bits and an interior Farey vertex v of denominator at most 2^(100p), the two columns of L-CYLINDER on either side have a common list of exp(O(p⁴)) rational profiles independent of the rest of the partition. For each completion a profile approximates both true functions within ξ/16 at heights at least η/2."
requires: [L-CYLINDER, D-BALANCE]
---

# Compressing the data across a cut

[Order and accuracy](main-asymptotic.md) · [L-CYLINDER](lem-cylinder-grid.md) · [D-BALANCE](def-balance.md)

Take the [cylinder grid](lem-cylinder-grid.md) at fixed $H,p$ with $H$ dyadic of bit length $O(p)$.
For a vertex $0<v<1$ use columns
$x_-=(\lceil v/\tau\rceil-1)\tau$ and $x_+=x_-+\tau$.
Assume $v$ is a vertex of the completed partition. Both bottom
heights are at most $\sqrt\tau$ and both columns are farther
than $\eta$ from the slit. Above $\eta/2$ all their sites are
in the open domain. The difficulty is that the vertical line
at a vertex can run up a very narrow cusp.

## Extension or decay

Put $P=10^4p$. At $z_0=v+iy$ with $\eta/2\le y\le Y$ set

$$
a(y)=\min(y,2^{-48},v+|y-H|),\qquad
r=a(y)/(2^{14}P).
$$

For each of the two functions $U$, one of the following
statements holds on the part of the domain in this disk
with $0<x<1$, the only part used for the two columns.

1. There is a harmonic function of absolute value at most
   two on the disk $|z-z_0|<r$ agreeing with $U$ on its
   domain side there.
2. Throughout the portion of that disk in the domain,
   $0\le U\le2^{-P}$.

Here $z$ denotes the logarithmic coordinate. Inspect a disk
of radius $8r$ first. If it meets a lower semicircle of length
$\ell$, its nearer base endpoint $b$ has $|b-v|\le8r$
since $v$ lies outside the open base. At the meeting point
the height is at least $y/2$. The semicircle equation gives

$$
\ell\ge y^2/(32r).
$$

There is room for at most one such base on either side of
$v$, by disjointness. The near endpoint $b$ is interior to
$[0,1]$. If its denominator is $q$, the length rule gives
$\ell\le1/q\le\min(b,1-b)$. Thus $v,1-v\ge\ell-8r$.
In particular the $8r$ disk is clear of the upper arcs and
the slit.

If there is no lower arc in the larger disk then at most one
upper arc can meet it. The tip is outside since its distance
is at least $(v+|y-H|)/\sqrt 2$. Near $x=0$ if $y<2^{-18}$
and the disk meets the slit, the straight cut passes through
the disk, and only its positive-$x$ side is needed for the
two columns. Any upper arc lies on the far side and can be
ignored for reflection.
For $y\ge2^{-18}$ an upper arc at height at least $y/2$ has
horizontal distance at least $y^2/4$ from the nearer global
end. Thus it cannot meet the disk simultaneously with the
slit by $r\le 2^{-48}/(2^{14}P)$.

With at most one relevant boundary, assertion 1 follows from
reflection after subtracting its constant datum. Indeed if
the smaller disk crosses a circle, its radius of curvature
is at least $y/2$. Inverting a point inside the circle at
distance at most $2r$ from its circumference moves the point
at most $5r$, by the formula for inversion. Thus the reflected
piece stays in the larger disk. Line reflection works as well.
The reflected values lie between $-1$ and $2$. There is no
extension needed when the smaller disk stays inside.

It remains to treat two lower semicircles. At any height
$t\in[y/2,3y/2]$ each of the two inner branches has horizontal
distance from $v$ at most

$$
8r+2t^2/\ell\le152r ,
$$

using the smaller root of $s(\ell-s)=t^2$ and the above
length bound for each arc. The two lines at distance $160r$
to the left and right of $v$ are inside the respective obstacles
at those heights. Any path from the middle to a nonzero datum
must escape through a horizontal side of this rectangle.
The harmonic function

$$
\frac{\cos((x-v)/(160r))\cosh((t-y)/(160r))}
{\cos(1)\cosh(y/(320r))}
$$

majorizes this escape probability. It is nonnegative on the
rectangle and at least one on the horizontal sides. In the
smaller disk it is at most $6\exp(-y/(320r))\le 2^{-P}$.
This proves the alternative, including arbitrarily long
chains of unequal leaves.

## A partition-independent list

Cover the height interval by pieces with centers $y_j$ for
which $|y-y_j|\le r(y_j)/8$. For example start at $\eta/2$,
advance by $r(y_j)/8$ each time and shorten the last step.
There are $O(p^2)$ steps. Indeed $a$ is $1$-Lipschitz and
$\int_{\eta/2}^Y dy/a(y)=O(p)$ by bounding its reciprocal
by the sum of the three reciprocals. Here
$v\ge2^{-100p}$ and $Y=10^4p$. All centers and radii have
polynomial bit length by rational arithmetic, using a dyadic
$H$ of bit length $O(p)$. In particular $\tau<r(y_j)/8$.

In each piece use the variable
$w=(z-v-iy_j)/r(y_j)$ on the two columns. Then $|w|\le1/4$.
The first alternative gives the harmonic expansion

$$
c_0+\sum_{k=1}^{P}(c_k\operatorname{Re} w^k+
                         d_k\operatorname{Im} w^k)
$$

up to an error at most $16\cdot 4^{-P}$ by the disk Poisson
formula. The coefficients have absolute value at most four,
by first taking the expansion on any smaller concentric disk
and passing to the limit. The second alternative permits the
zero expansion. Include all coefficients on the mesh $2^{-P}$
in $[-4,4]$, independently on each piece and for each of the
two probabilities. Clip evaluated numbers to $[0,1]$. The
total pointwise error of the nearest choices is less than
$10\cdot2^{-P}<\xi/16$. For heights below $\eta/2$ specify
zeros on both columns. These sites, when present, are lower
stops and are never neighbors of nonstopped sites. The true
values at such sites are immaterial.

The two arrays so specified constitute one profile. There
are $O(p^2)$ pieces, $O(p)$ coefficients per piece and $O(p)$
bits per coefficient. This gives a list of $\exp(O(p^4))$
profiles constructible within the same bit bound, even writing
out all $2^{O(p)}$ entries of each profile by rational arithmetic.
Only $v,H,p$ enter this list. In particular the branch of the
extension argument need never be determined by the algorithm.
