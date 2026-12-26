---
id: L-SHIELD
status: proved
statement: "For a smooth slit domain at a tip tending to balance, each lower half-disk of length ℓ and midpoint u contributes at most Cℓ²/|ζ−u|² of the local Green function or of the weighted harmonic payoff at any point ζ of the lower collar. The bound is uniform through both corners. A split with smaller child fraction θ gains at most Cℓ²θ."
requires: [D-BALANCE, L-RESPONSE, L-TIP, L-BLOCK-MARGINS, L-END-SPLIT]
---

# Controlling the effect of neighboring arcs up to the two ends

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md) · [L-RESPONSE](lem-boundary-response.md) · [L-TIP](lem-tip-weights.md) · [L-BLOCK-MARGINS](lem-block-margins.md) · [L-END-SPLIT](lem-end-split.md)

Use the circular domain at parameter $h\to H$, its positive
Green function $G$ with pole zero and logarithmic normalization,
and the harmonic function $U$ of
[L-RESPONSE](lem-boundary-response.md) with the two fixed positive
weights. Write $z=-\exp(\pi i\zeta)$,
$\zeta=x+iy$, $0\le x\le1$, in the lower collar.
Functions of $\zeta$ below are pulled back by this chart.

## Uniform estimates on the closed arc

Let $f_h$ be the chart into the lower half-plane with the
three markings of [L-TIP](lem-tip-weights.md). As a function
of $\zeta$ it extends through each end by the squared corner
coordinates there. At zero use $\zeta^2$. At one use
$((\zeta-1)/(2-\zeta))^2$. The nonsquared coordinates take
the adjacent sides to perpendicular lines. The straightened
maps have nonzero first derivative and converge with all
derivatives in fixed smaller disks as $h\to H$.

For detail on uniformity at a corner, let $u,v$ be the smooth
upper and slit probabilities in the domain. In a half-disk
after squaring, each has boundary constants on the two sides
of the origin. Subtract the corresponding angular interpolation
between these constants. The remainder extends by odd reflection
to a bounded harmonic function, with derivative convergence on
smaller disks by interior convergence. On a fixed small
semicircle, $f_h$ is recovered from the two cotangents as in
[the interior comparison](lem-block-margins.md#comparison-for-single-block-removals).
This recovery is uniform up to the ends of the semicircle.
On any smooth marked side use its two **vanishing** probabilities,
obtained if necessary by permuting the three markings by a fixed
real fractional linear change. Divide the two sines by normal
distance as in that comparison, then undo the permutation.
The limiting arc avoids the marking at infinity. Thus $f_h$
converges uniformly on that semicircle and, by reflection, on
the complete circle of the squared coordinate. The maximum
principle and Cauchy formula give the assertion throughout
a smaller disk.

For small fixed collar height and $e=\min(x,1-x)$ put
$d=e+y$ and $Z=f_h(\zeta)$. Uniformly there,

$$
G\asymp|\operatorname{Im}Z|,\qquad
U\ge c\,|\operatorname{Im}Z|/d^2,\qquad
U\le C\min(1,y/d). \tag{1}
$$

The first follows from the half-plane Green formula with its
pole in an interior compact set. For the second use the two
positive weights on the real rays. The nearer marked endpoint
is at distance comparable to $d^2$ in the half-plane near
either corner. Integrating the Poisson kernel along the adjacent
ray for that distance proves the lower bound. The upper bound
follows from boundedness when $e\le2y$, and otherwise from
reflection in a disk of radius comparable to $e$. Also
$|\operatorname{Im}Z|\le Cyd$ by the derivative bounds.
At points with $y\le C_0 e$ one has
$|\operatorname{Im}Z|\asymp_{C_0} yd$ by the same charts.
Indeed near the right end the horizontal distance in the
straightened quadrant is comparable to $1-x$ in this range.
All these estimates apply at interior points of the collar.

## One obstacle

For a lower interval $I$ of length $\ell$ and midpoint $u$,
write $V_I^T$ for the expectation of $T$ at first hit of
its half-disk, zero for a miss, with $T=G$ or $U$.
Both potentials are bounded by $T$ by stopping, using positive
superharmonicity for $G$. For $w=\min(u,1-u)$ the image of the
disk lies within radius $C\ell w$ of $f_h(u)$, by the derivative
bounds and $\ell\le2w$. On the disk we have

$$
G\le C\ell w,\qquad U\le C\ell/w .
$$

For $U$ use boundedness if $w\le2\ell$, and (1) otherwise.
Take $\ell$ sufficiently small here, as suffices for vanishing
mesh. At $\zeta$ in the collar the chart satisfies

$$
|Z-f_h(u)|\ge c|\zeta-u|\,(d+w). \tag{2}
$$

Near the same corner, factor the difference of squares. The
modulus of the sum in the straightened coordinate is comparable
to $d+w$ since the real boundary point and the other argument
lie in a common closed quadrant. Away from that case use
injectivity, compactness and the nonzero derivative on interior
subarcs, taking the collar sufficiently narrow.

For $|\zeta-u|\ge C_1\ell$ with $C_1$ sufficiently large,
the probability of a hit is at most

$$
C\ell w\,|\operatorname{Im}Z|/|Z-f_h(u)|^2 .
$$

Indeed in the half-plane majorize the disk hit by a constant
times the harmonic measure of a concentric real interval of
four times the radius, by the Poisson formula. Multiplying
by the two payoff bounds and using (1),(2) gives

$$
V_I^T(\zeta)\le C\frac{\ell^2}{|\zeta-u|^2}T(\zeta),
\qquad T=G,U. \tag{3}
$$

For the remaining distances this follows by enlarging $C_1^2$
as a constant and using $V_I^T\le T$. Lengths bounded away
from zero can also be included by adjusting the constant.
The same estimate can be summed over any family by positivity.
In particular the Green function and weighted payoff after
removing that family are bounded below by $T-\sum V_I^T$.
For $G$ this follows by cancellation of the common pole.

## The smaller child enters linearly

In a fine Farey partition split a leaf of length $\ell$ with
smaller child fraction $\theta$. At the old balanced tip
the increase of either exit probability is the old exit
measure on the parent arc integrated against the new probability.
Write $e$ for the distance of this leaf from the nearer global
end. The hit probability is $O(\ell(\ell+e))$ as in the
[single-interval argument](lem-end-split.md#a-scaled-corner).

If the leaf is interior, $e\ge\ell$ by the denominator formula.
Every point of the old arc is at most $\theta\ell$ from the
larger child's full disk. The chance of moving distance $\ell/2$
before touching that disk or the real line is $O(\theta)$.
Indeed use an internally tangent disk of radius $\ell/16$
at the nearest point and the annulus to twice this radius.
For $\theta\ge1/16$ the estimate follows by boundedness.
The move is necessary to reach an upper or slit label.
After it the remaining probability is $O(\ell/(\ell+e))$
by (1), since each individual smooth probability is bounded
by a fixed multiple of $U$. Thus either change is $O(\ell^2\theta)$.

On a terminal interval touching a global end the larger child
retains that end. Use horizontal distance $x'$ to that end
on the old semicircle, in units of $\ell$. At an old arc point
the squared distance to the new center minus the new squared
radius in these units is $\theta x'$. The disk distance is
therefore at most $4\theta x'$. A displacement of $x'/2$
in those units is needed to hit a nonzero label, since until
then the point remains over the lower strip. Use the same
annulus with inner radius $x'/16$ to obtain $O(\theta)$.
Here the hit probability is already $O(\ell^2)$.
By the [balance identity](lem-end-split.md#a-useful-balance-identity)
these estimates prove the split bound. They also apply at a
fixed nearby tip without rebalancing.
