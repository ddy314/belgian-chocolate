---
id: L-MIRROR-FIELDS
status: proved
statement: "At the fixed smooth tip, compare the normalized Green and weighted payoff fields in a row on the right of 1/2 with those in the reflected left of another row. At distances from 1/2 and 1 at least c/R, local inclusion gives the bottom comparison up to relative losses at most ε times the distance to 1/2 after dividing by the corresponding smooth slopes. This holds for rows between the intersection and union of two mesh-bounded bounded-excess rows and their reflections."
requires: [L-FAN-MATCH, L-FAN-SHIFT, L-SHIELD, L-ARM-PRECISION, L-PRICE-TRANSFER, L-CONTACT-COST]
---

# Comparing reflected fields down to a common boundary

[Structure](main-structure.md) · [L-FAN-MATCH](lem-fan-match.md) · [L-FAN-SHIFT](lem-fan-shift.md) · [L-SHIELD](lem-shielding.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-CONTACT-COST](lem-contact-cost.md)

Write $P^*$ for reflection of the bottom row $P$ about
$1/2$, with **no** reflection of the rest of the physical
domain. Let $P,Q$ obey the mesh bounds at scale $R$ and
have excess $O(1)$ in $J_G$ at this scale. The rows we use
may be any $A,B$ between the intersection $I$ and the
union of $P,Q,P^*,Q^*$ in split sets. Such rows still have
both mesh bounds by monotonicity of the weight. No near
optimality of $P^*,Q^*,A,B$ is assumed.

For $U$ use either the positive Green function or the
weighted harmonic payoff of [L-SHIELD](lem-shielding.md)
at the fixed smooth tip. Use a row subscript on the field,
a subscript $0$ for the smooth field and $a(x)$ for the
inward derivative of the smooth field on the bottom in
logarithmic coordinates. Fix $c,\epsilon>0$, and take
$$
 \tfrac12<x<1,\qquad D=x-\tfrac12,\quad E=1-x,\quad
          s=\min(D,E)\ge c/R,\quad Y=s/\log^2 R.
$$
Choose $\kappa>0$ sufficiently small in terms of $\epsilon$.
Suppose on $|X-x|\le\kappa s$ the bottom under $A$ is no
higher than the reflected bottom under $B$. Then for large
enough $R$, throughout $|X-x|\le\kappa s/4$, above the
reflected bottom of $B$ and up to height $Y$,
$$
 \frac{U_A(X+iy)}{a(x)}\ \ge\
       (1-\epsilon D)\frac{U_B(1-X+iy)}{a(1-x)} .            \tag{1}
$$
On a common bottom arc this includes comparison of inward
derivatives. The point is the error proportional to $D$,
which can be as small as a constant times $1/R$.

## The comparison at height $Y$

Write $M=C R^{-4/3}$ for a bound on physical leaf lengths
from the [mesh estimate](lem-contact-cost.md). At points
above either of these bands and at height $Y$, for every
allowed row $A$,
$$
 0\le U_0-U_A\ll (M/Y) U_0=o(U_0).                           \tag{2}
$$
Indeed the [one-obstacle bound](lem-shielding.md#one-obstacle)
sums squared lengths divided by squared distances. Bound
one length by $M$ and integrate the other on disjoint
bases, using $Y\gg M$. For the smooth fields,
$$
 U_0(X+iY)=Y a(X)(1+O((Y/E)^2)),\qquad
 |(\log a)'(X)|\ll 1/E
$$
and similarly at $1-X$. These follow by odd reflection
in an interior half-disk of radius comparable to $E$ and
the [corner estimates](lem-shielding.md#uniform-estimates-on-the-closed-arc).
The relative Taylor error is $o(D)$, since for small $D$
we have $E$ bounded below. The change of slope across the
band is a fraction $O(\kappa s/E)=O(\kappa D)$. In particular
these estimates give (1) at height $Y$ on the full band,
with $\epsilon/2$, when $D$ is bounded below.

For $D\le1/32$ we first prove
$$
            U_A-U_I=o(U_0/R)                                \tag{3}
$$
at height $Y$ on either band. The intersection is taken
over all four trees, so $I^*=I$. A leaf of $I$ further
split $n$ times in $A$, at physical midpoint distance $d$
from a test point, costs a fraction $O(n/(R^4 d^2))$ of
$U_0$. This is [the shortened disk estimate](lem-fan-shift.md#comparing-the-two-fields-at-a-small-height):
the test distance exceeds the diameter by a large factor.
For a long leaf the fraction of shortening is at most
a constant times $n$ divided by its squared scaled length,
and for bounded scaled lengths the one-obstacle estimate
suffices. This comparison only needs the mesh bounds.
The pole cancels when comparing the two Green functions.

At $v=1/2$ each of the four terminal positions of $P,Q$
equals the same $k_*+O(R^{2/3})$ by
[the arm estimate](lem-arm-precision.md#applying-the-price-tests)
(or the bounded displacement for arbitrary bounded excess).
The incident leaves therefore cost at most
$O(R^{2/3}/(R^4Y^2))=o(1/R)$.
For the other leaves use the inverted unit grids at
$1/2$. They agree on reflection, with positions in
$1/2+\mathbb Z$. For large $K$ the cells of positions
$[K,2K]$ with possible side changes satisfy $K\ll R$
by the split bound. The total number of changes there
is $O(R^2 K^{-3/2})$ by
[L-FAN-MATCH](lem-fan-match.md) at zero offset and
$\Delta=0$, summed over the finitely many pairs of
the two trees' wings. Indeed the difference between
the union and intersection is covered by these pair
differences. Each such cell has distance $\asymp1/K$
from $1/2$, so
$d\gg1/(K\log^2 R)$ by horizontal separation or by
$Y\asymp D/\log^2 R$. Thus these leaves cost in total
$$
       \ll R^{-2}\log^4 R\sum_{K\ll R}^{\rm dyadic}\sqrt K
                  =o(1/R).
$$
For the bounded initial positions use the trivial
$O(R^2)$ changes and $d\gg1/\log^2 R$. This proves (3)
also on the opposite side, independently of the choice
of $A$.

For $V=U_0-U_I$ in a fixed small rectangle above the
center we have $0\le V\ll M$. Indeed on all disks in
a slightly wider rectangle $U_0\ll M$, so that the
first hit of this group costs at most that bound.
More distant disks cost $O(\sum\ell^2)=O(M)$ by L-SHIELD.
For the Green function stay in a collar away from the pole.
In the right half of this rectangle,
$$
 |V(X+iy)-V(1-X+iy)|\ll M(X-1/2) .                           \tag{4}
$$
The graph of $I$ is symmetric. On it the difference is
that of the smooth fields and costs $O(y(X-1/2))$ by
reflection and Taylor's theorem. On the center line it
is zero. On a fixed right cut use the bound $O(M)$, and
on a fixed top use its interior gradient version.
A constant times $M(X-1/2)$ is harmonic, giving (4)
by comparison of both signs. The rectangle may for example
have right cut at $1/2+1/8$ and small fixed height.

At height $Y$, (4) costs a fraction $O(MD/Y)=o(D)$.
Moreover $U_0(X+iY)/U_0(1-X+iY)=1+O(D)$ and
$V/U_0=o(1)$ there by (2), so subtracting the two
losses changes this ratio by $o(D)$. By (3) this also
holds with any of the allowed rows on the two sides.
This proves (1) with $\epsilon/2$ at the top everywhere.


## Reaching the bottom

Write $u=U_A(X+iy)/a(x)$, $v=U_B(1-X+iy)/a(1-x)$,
$W=(1-\epsilon D/2)v-u$, on the upper region of the
reflected graph of $B$. We may assume $0<\epsilon<1$.
The domain of $u$ contains the domain of $v$ throughout
the band. Thus $W\le0$ on its bottom and top. On the
two vertical sides $W\le C y$ by the smooth upper bound.
The two harmonic barriers
$$
              CY\exp(-\pi l/(2Y))\sin(\pi y/(2Y)),
$$
where $l$ measures horizontal distance from either side,
give $W\le R^{-5} y$ on $|X-x|\le 3\kappa s/4$
for large $R$.

On either side of the smaller band in (1) take a vertical
line through the center of a reflected bottom disk of
radius $h$ with every bottom height in horizontal distance
$Y$ at most $2h$. Such lines exist between distances
$\kappa s/3$ and $2\kappa s/3$ from $x$. Start at a disk
over distance $\kappa s/2$, and if the condition fails
move to a disk with more than twice the radius. Each move
costs at most $Y+M$, and there are $O(\log R)$ moves since
every leaf has length at least $c'R^{-8/3}$. In fact every
denominator is $O(R^{4/3})$ by the split lower bound for
the parent. Thus the motion is $o(s)$.

Along the selected line,
$$
       v\gg y-h,\qquad W\le C R^{-5}(y-h)
                         \qquad (h<y\le Y).
$$
For the first inequality the top has $v\gg Y$ by (2).
Above $2h$ use the rectangle of half-width $Y$ with
bottom at $2h$, with the cosine in the horizontal direction
and its matching hyperbolic sine in the vertical one.
This gives $v\gg y$ above $4h$ on the line.
To reach $3h/2$ use Harnack along the line, possible in
boundedly many disks of radius comparable to $h$ since the
centered bottom disk keeps all other bases at horizontal
distance at least $h$. Finally use the lower Harnack bound
on a disk of radius $h/2$ tangent above its top. For $W$
below $3h/2$ use the harmonic radial logarithm in the
annulus about the bottom disk with radii $h,2h$ and data
$0,2h R^{-5}$. This is nonnegative on all other portions
of the lower graph. This is also the
[vertical comparison of L-FAN-SHIFT](lem-fan-shift.md#propagating-the-inequality-through-a-region-of-inclusion).

Since $D\ge c/R$, we have $W-\epsilon Dv/2\le0$
on the two lines. The maximum principle between them
proves (1). Division by distance to any common open arc
proves the derivative comparison.
