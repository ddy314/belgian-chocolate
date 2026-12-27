---
id: T-TWO-SPLIT-SIZE
status: proved
statement: "For two rows P,Q satisfying the scaled mesh bounds at R, the supermodularity difference of α² multiplied by R⁴ is comparable to the sum of inverse squared scaled midpoint distances over (P∖Q)×(Q∖P) in split sets. The constants depend only on the two mesh bounds."
requires: [T-SPLIT-INTERACTION, L-CROSSING-GAP, L-SHIELD, L-PAIR-CHANGES, L-PRICE-TRANSFER, T-OPTIMAL-MESH, L-CONTACT-COST, D-BALANCE]
---

# The size of the interaction between two splits

[Structure](main-structure.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-CROSSING-GAP](lem-crossing-gap.md) · [L-SHIELD](lem-shielding.md) · [L-PAIR-CHANGES](lem-pair-changes.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [L-CONTACT-COST](lem-contact-cost.md) · [D-BALANCE](def-balance.md)

For a split $i$ let $x_i$ be the midpoint of its **parent
interval**, in units of $R^{-2}$. Suppose $P,Q$ satisfy the
two scaled mesh bounds at $R$, and put $G=\alpha^2$. We prove
$$
 R^4\big[G(P\vee Q)+G(P\wedge Q)-G(P)-G(Q)\big]
 \asymp \sum_{i\in P\setminus Q,\ j\in Q\setminus P}
                 \frac1{|x_i-x_j|^2}.                       \tag{1}
$$
All comparisons are uniform as $R\to\infty$. The empty sum
means equality. We use the physical coordinate of
[D-BALANCE](def-balance.md), then the segment coordinate
in the mixed derivative test.

Order each difference set parent first. Take a grid of
trees starting at $P\wedge Q$ and inserting any two prefixes.
All intermediate rows obey the two bounds since they lie
between the intersection and union in split sets, and the
weight decreases down the tree. Each split in the difference
has scaled weight bounded above and below. Its base length
$\ell$ in physical units is $\gg R^{-2}$. All leaves of
the grid have physical length $O(R^{-4/3})$ by
[T-OPTIMAL-MESH](thm-optimal-mesh.md#a-useful-scale-and-a-sum-over-small-denominators)
using the leaf bound alone. A partial attachment as in
[T-SPLIT-INTERACTION](thm-split-interaction.md#two-cuts)
is bracketed by the grid domains at common tip. All
balancing tips tend uniformly to the circular one, by
convergence at each fixed tip and strict bracketing.
For the convergence of either measure the sum of the
single-hit costs is $O(\sum\ell^2)=o(1)$, since the
weighted payoff dominates either one.

## Two positions on the segment

It suffices to consider a unit square in the grid.
Let
$$
 d=|x_i-x_j|/R^2,\qquad
 e=\min(x_i/R^2,1-x_i/R^2).
$$
The base lengths are at most $2d$ by disjointness.
At any interior positions of the two opening parameters
write $k,l\in(-1,1)$ for the two cut tips on the segment.
We claim
$$
 \frac{1-kl}{(k-l)^2}\gg\frac1{d^2},\qquad
 \frac{1-kl}{(k-l)^2}\ll\frac1{d^2}\quad\text{if }d\ge R^{-1}.
                                                               \tag{2}
$$
The Poisson density at $-i\alpha$ on the segment is bounded
above and below by fixed positive constants, since $\alpha$
converges to the positive finite limit. Thus segment distances
are comparable to harmonic masses between prime ends.

The arc from one tip to the other along the bottom, including
any banks between them, lies within $O(d)$ of the first
midpoint in the physical logarithmic chart. Its harmonic mass
is $O(d(e+d))$. Indeed this neighborhood in the smooth
domain maps into a disk of that radius centered at a real
point in the [marked half-plane chart](lem-shielding.md#uniform-estimates-on-the-closed-arc)
by the derivative bounds. Its hit probability from the pole
is of the same order or smaller by the Poisson estimate.
For $d$ bounded below the claim uses just total mass. Hence
$$
 |k-l|\ll d(e+d).
$$
The bottom from both tips to the global end nearest the first
midpoint is contained in a neighborhood of that end of radius
$O(e+d)$. Each complete base in this part stays in that
horizontal range and its height is at most half its length.
The same estimate then shows that both $k,l$ are within
$O((e+d)^2)$ of the same segment endpoint. In particular
$1-kl\ll(e+d)^2$.

Here is a lower mass estimate away from very short scales.
Take a horizontal subinterval of length a fixed small
multiple of $b\gg1/R$, at distance comparable to $a\ge b$
from the nearer end. On a patch above it of height a fixed
small multiple of $b$, the smooth Green function from
the pole is $\gg ab$ by the squared charts, and so is
the Green function of the partially opened domain.
Indeed the closed grid row suffices by inclusion, and the
[shielding sum](lem-shielding.md#one-obstacle) there is
$O(R^{-4/3}/b)=o(1)$, by bounding one factor of the
length by the maximum and integrating over disjoint bases.
Use heights small enough to remain in a fixed collar.

The probability from the pole of exiting on the bottom
over that interval is $\gg ab$. For detail, center a disk
of radius $\kappa b$ at a point of the patch of height
$2\kappa b$ over the center of the interval, with $\kappa$
small enough in terms of the width. On its circumference
the probability of such an exit is bounded below by a
positive constant, by comparison with hitting the bottom
of a rectangle over the interval before its sides or top.
The actual bottom must be hit no later along such a path.
The Green function with its pole at the center of the
small disk is bounded above on the circumference by the
smooth Green function there, which is $O(1)$ by the
half-plane formula and the chart bounds. One can also
compare to the Green function of the whole unit disk
in the original exponential coordinate, since the
center is at distance $O(b)$ from the unit circle.
Comparison outside the small disk and symmetry of the
Green function prove the lower probability bound.

Apply this estimate when $d\ge R^{-1}$ to the middle
portion between the two base midpoints, clear of both
bases by their $O(R^{-4/3})$ bound. There is an interval
there of length comparable to $d$ with end distance
comparable to $e+d$: this follows by using the central
third if $e\le 2d$, and the entire central third has
distance comparable to $e$ otherwise. This portion is
between the tips, so $|k-l|\gg d(e+d)$. We have proved
the upper bound in (2).

For the other direction if $e\le10d$, use
$1-kl\ge|k-l|$ and $|k-l|\ll d^2$. Otherwise $e\gg1/R$.
In fact the endpoint of the first base of smaller integer
denominator has denominator $O(R)$ by the split lower
bound. It cannot be a global end in this case. It lies
within $d$ of the midpoint. Apply the lower mass estimate
to intervals a distance $e/2$ on either side of the first
midpoint, of lengths $e/10$. Each lies entirely past
both tips in its respective direction. Hence $1\pm k$
and $1\pm l$ are all $\gg e^2$, giving $1-kl\gg e^2$.
With $|k-l|\ll de$ this proves (2).

## Integrating the derivative

Let $u,v$ be the two opening coordinates increasing with
attachment, and $g=\log\alpha$. In the open square the
[polynomials in the mixed derivative](thm-split-interaction.md#sign-and-integration)
give the two-sided bound
$$
 \frac{g_{uv}}{g_u g_v}\asymp\frac{1-kl}{(k-l)^2}.           \tag{3}
$$
Indeed $\alpha^2$ ranges in a compact subset of $[9,\infty)$
and the radial turn $c$ in a compact subset of $[4,\infty)$
by [the upper bank argument](lem-crossing-gap.md).
All cleared factors other than $(k-l)^2$ are bounded above
and below. At either endpoint of the allowed interval for
$f'''(c)/(2 f''(c))$, the two coefficient tables in
T-SPLIT-INTERACTION give positive lower bounds on all
Bernstein coefficients in $k,l$ except the two same-end
corners. More explicitly, undoing each fractional linear
substitution gives products of
$(1+k)^a(1-k)^{4-a}$ and $(1+l)^b(1-l)^{4-b}$ times
fixed positive factors, $0\le a,b\le4$. The original
formula vanishes after clearing denominators at
$k=l=\pm1$. The remaining coefficients are bounded above
by compactness. The first neighbors of both vanishing
corners give a linear lower bound there. Thus the cleared
numerator is comparable to $1-kl$ on the square, also by
affinity at intermediate radial derivatives. Since
$g_u,g_v$ are the two positive factors of the mixed test
up to bounded positive multiples, (3) follows.

Each full side increment of $g$ is comparable to $R^{-4}$
when the other attachment is either open or closed. This
uses the [central patch estimate](lem-crossing-gap.md#mesh-bounds-and-a-partial-opening)
and [split upper bound](lem-shielding.md#the-smaller-child-enters-linearly).
Those arguments require just the two mesh bounds and
$W\asymp1$ in scaled units. On compact interior rectangles
$g_u$ increases in $v$ and $g_v$ in $u$. Therefore the
integral of $g_u g_v$ lies between the products of the
two lower and the two upper side increments. Exhaust
the open square and use continuity at the ends to get
bounds comparable to $R^{-8}$. The mixed derivative of
$G=e^{2g}$ is $2G(g_{uv}+2g_u g_v)$, and
$(1-kl)/(k-l)^2$ is bounded below by a positive constant.
Equations (2),(3) prove the lower estimate of (1) for this
pair, and the upper estimate when $d\ge R^{-1}$.

If $d<R^{-1}$ use [L-PRICE-TRANSFER](lem-price-transfer.md#a-difference-estimate)
on the two single-step gains. After scaling, the mixed
difference for the fixed-tip loss is bounded by the
[joint cost](lem-pair-changes.md#pairs-of-changes) of
losing hits on the two old disks. It is
$O(|x_i-x_j|^{-2})$, and the transfer error
$O(R^{-2})$ is no larger in this range. This proves the
other upper estimate. Summing the mixed differences over
the whole grid telescopes to (1).
