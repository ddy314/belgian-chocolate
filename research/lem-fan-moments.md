---
id: L-FAN-MOMENTS
status: proved
statement: "Take an interior vertex v with p=q/R small in a mesh-bounded row of J_G excess O(1). Extend both its terminal progressions indefinitely by unsplit side cells. In the periodic half-plane coordinate the normalized fixed-tip payoff and Green function each have first two negative sine coefficients 1+O(p), a′(v)/(2q²a(v))+O(√p) at infinity, with a their own smooth bottom normal slope. The bounds are uniform up to the end vertices."
requires: [L-FAN-MATCH, T-FAN-ORDER, L-FAN-SHIFT, L-SHIELD, L-CONTACT-COST, L-END-CURVATURE, L-RESPONSE, L-PRICE-TRANSFER]
---

# The first and second sine coefficients seen by both walls

[Structure](main-structure.md) · [L-FAN-MATCH](lem-fan-match.md) · [T-FAN-ORDER](thm-fan-order.md) · [L-FAN-SHIFT](lem-fan-shift.md) · [L-SHIELD](lem-shielding.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-END-CURVATURE](lem-end-curvature.md) · [L-RESPONSE](lem-boundary-response.md) · [L-PRICE-TRANSFER](lem-price-transfer.md)

Use the fixed circular tip, and let $U$ be either the
weighted payoff of [L-RESPONSE](lem-boundary-response.md)
or the positive Green function with pole zero and logarithmic
normalization. Use $U_0$ for its smooth-domain counterpart,
$a(v)$ for the inward normal derivative of $U_0$ in the
logarithmic coordinate $\zeta$ at an **interior** vertex $v$.
In this proof normalize both fields by multiplying by
$q^2/a(v)$, where $q$ is the integer denominator of $v$.
Take a row at scale $R$ under the two mesh bounds and
with bounded excess for [the price $J_G$](lem-price-transfer.md).
Use
$$
 p=q/R,\quad N=p^{-4/3},\quad
 z=x+iy=\frac1{q^2(\bar\zeta-v)},\quad
 \sigma_U=\frac{a'(v)}{2q^2 a(v)} .                         \tag{1}
$$
Here $p$ tends to zero. For $|z|\ge C$ the patch is the
whole upper half-plane above the bottom graph, in this
inverted coordinate, restricted to this range. Indeed the
other denominator at creation is less than $q$ on each side,
and $v$ is at least $1/q$ from either global end. Use the
[signed inverted grid](thm-fan-order.md#the-coordinate-and-the-reflected-change)
with the left wing having negative $x$. Both grids are
on the same translate of $\mathbb Z$, since the two
initial other denominators sum to $q$.

Extend the two wings indefinitely past their final walls
by unit unsplit cells. This is just increasing the two
terminal positions on their grids and passing to the
limit. The resulting fields exist by monotone convergence,
or stopping in the domain filled to the new graph. Its
only accumulation at $v$ causes no boundary contribution
since a point has zero harmonic measure. Write $U$ for
this extended field. All cells past $C_0/p$ in absolute
position are unsplit, with $C_0$ fixed and large. The
leaf bound continues to hold since subdivision only
decreases the weight. We do not need a lower weight
bound for the extra splits beyond the walls.

## The coordinate at infinity

Let $w=g(z)$ be the half-plane coordinate for the
periodic row of unit semicircles on this translate of
the grid, as in
[L-END-CURVATURE](lem-end-curvature.md#a-strip-with-a-movable-wall).
It preserves the horizontal position of each vertical
grid line. Both $g(z)-z$ and its inverse displacement
are bounded, by the continuous boundary correspondence
on one period and the analytic expansion at the filled
center of the quotient. This coordinate commutes with
reflection about any vertical line through a grid point
or a half step past one: use the conjugation symmetry
and translation by one. We use it only outside a fixed
multiple of $1/p$, where the extended graph is periodic.

For $r=|z|$ large and $\theta=\arg z$, the smooth
normalized field satisfies
$$
 U_0(z)=\frac{\sin\theta}{r}+
          \sigma_U\frac{\sin(2\theta)}{r^2}
                         +O(\sin\theta/r^3),\qquad
                         |\sigma_U|\ll1 .                   \tag{2}
$$
This follows from the first two terms at $v$,
$a(v)\operatorname{Im}\zeta$ and
$a'(v)\operatorname{Re}(\zeta-v)\operatorname{Im}\zeta$,
before normalization. The higher derivatives after factoring
out height have relative bounds $O_j(e^{-j})$ on a disk
of radius comparable to $e=\min(v,1-v)\ge1/q$ by positive
harmonic reflection on a half-disk, as in
[T-FAN-ORDER](thm-fan-order.md#three-fields-above-the-row).
All estimates below are uniform in $v$.

In $w$ the field vanishes on the real portions outside
a bounded interval and decays at infinity by (2). Thus
for $|w|$ sufficiently large it has the expansion
$$
       U=\sum_{j\ge1} A_j \operatorname{Im}(-w^{-j}).
$$
We will prove
$$
 A_1=1+O(p),\qquad A_2=\sigma_U+O(\sqrt p),\qquad
 |A_j|\le C_1^j p^{2-j}\quad(j\ge2).                         \tag{3}
$$
The second coefficient is sensitive to the direction
of the grid. Bounding the total effect of the disks will
only give $A_2=O(1)$.

## Two radii in the inverted chart

Put $J=p^{-1/2}$ and $K=C_2/p$, with $C_2$ sufficiently
large compared with $C_0$. For the actual extended row,
and for the symmetric comparison below, throughout the
domain on annuli $|z|\asymp T$ for $T=J,K$,
$$
                   0\le V=U_0-U\ll p/T .                    \tag{4}
$$
To check this, work in the original lengths multiplied
by $R^2$. The distance from $v$ is $D=1/(p^2|z|)$.
For disks whose midpoint is not at distance comparable
to $D$ from $v$, use [L-SHIELD](lem-shielding.md#one-obstacle)
and [(3) of L-CONTACT-COST](lem-contact-cost.md#contacts-and-all-the-other-disks).
There are no incident leaves left. The sum of squared
lengths divided by squared distances to this point is
$O(p)$ by the dyadic estimate $\sum_d M(d)/d^2\ll p$.
The same proof applies to countably many disks by summation.
For disks with midpoint distance comparable to $D$ the
inverted positions have size $\asymp T$ and the height
is $O((pT)^{4/3})$. In fact the two starting scaled
denominators of their unit cell are comparable to $pT$,
so the original scaled leaf length is $O((pT)^{-2/3})$
and inversion multiplies lengths by $O((pT)^2)$ there.
Thus the smooth field on these disks is at most
$C (pT)^{4/3}/T^2\ll p/T$. Stop at the first hit, using
the supremum for this group. This proves (4).

On a semicircle of radius comparable to $K$ in $w$,
$U=\operatorname{Im}(-1/w)+O(K^{-2})$ by the bounded
displacement of the periodic chart. The sine coefficients
already give all of (3) except the sharper value of $A_2$.

## Comparing with a symmetric bottom

Take $d_0$ within one unit of zero such that reflection
$z^*=2d_0-\bar z$ preserves the grid. On paired cells to
the right of $d_0+J/2$ and their mates use the intersection
of the two reflected split sets in each cell. Choose the
nearest whole cells at the inner cuts. All positions beyond
$C_0/p+O(1)$ are unchanged. These coarsenings still satisfy
the uniform leaf bound: corresponding denominators are
comparable by positive column addition. Write $U_s,V_s$
for the fields on this new row and its loss. The bottom is
now symmetric outside $|z-d_0|=J$.

At all points with $|w-d_0|=K$ we have
$$
                   |U-U_s|\ll p^{3/2}/K.                   \tag{5}
$$
For a band of unit positions comparable to $T$, $J/3\le T\le
2 C_0/p$, put $t=pT$. The
[matching estimate](lem-fan-match.md) for the two sides
of the **same** initial row gives at most
$O(t^{-2}\sqrt T)$ missing splits there, since $\Delta=0$.
Take the reflection axis with $|2d_0|\le1$ so the grid
offset is allowed. Nothing in these cells depends on
the extension past the terminal walls. At distance
$\asymp 1/(pt)$ from $v$, one changing old leaf with $n$
new splits has fractional effect at most $C n (pt)^2$,
by [the shortened-disk estimate](lem-fan-shift.md#comparing-the-two-fields-at-a-small-height).
Here no logarithmic loss is needed since the test points
are at most half as far from $v$ as any changed disk,
by the choice of $C_2$. The proof of that estimate uses
just the bounds on the changed leaves and their subtrees,
and a smooth upper bound for the finer field. The infinite
unchanged tails make no difference. Summing $O(p^2\sqrt T)$
and using $U_0\ll 1/K$ proves (5).


In the right quadrant about $d_0$ outside radius $J$
compare $V_s(z)-V_s(z^*)$. It is harmonic, zero on the
axis and of size $O(p/J)$ on the inner circle by (4).
At the bottom it equals $U_0(z)-U_0(z^*)$, bounded by
$C y/(x-d_0)^3$ by (2). At distance comparable to $K$
the inner-circle contribution is at most
$C(p/J)(J/K)^2$ by squaring the quadrant and the
half-disk estimate at infinity. For the bottom, writing
$X=x-d_0>0$, use the positive harmonic majorant
$$
 C\int_{J/2}^{\infty} s^{-3}
 \left(\frac{y}{(X-s)^2+y^2}-\frac{y}{(X+s)^2+y^2}\right)\,ds .
$$
On the graph $X\ge J-O(1)$, $0<y\le1$, the interval
from $X$ to $X+y$ supplies the bound. On the outer test
arc the part $s\le K/4$ is $O(1/(J K^2))$ by subtracting
the kernels, and the rest is $O(K^{-3})$ by integration
of the first kernel. Both comparisons apply to either
sign, with decay at infinity. It follows that on this arc
$$
                     |V_s(z)-V_s(z^*)|\ll\sqrt p/K^2 .
$$
Together with (5) the same holds for $V$.

Finally use $|w-d_0|=K$. Reflection about $d_0$ pairs the
angles $\theta$ and $\pi-\theta$ in this coordinate.
In (2), after recentering at $d_0$, the first term is
exactly even under that reflection, and the second has
coefficient $\sigma_U-d_0$. Replacing $z-d_0$ by $w-d_0$
**in the second term** costs $O(K^{-3})$.
The second sine coefficient about $d_0$ is consequently
$\sigma_U-d_0+O(\sqrt p)$. It equals $A_2-d_0 A_1$
by translation of the series. This proves (3).
