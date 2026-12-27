---
id: T-INCREMENT
status: proved
statement: "The successive even increments s_{m+1}−s_m and δ*_{2m+2}−δ*_{2m} are both Θ(m⁻²). Every optimal tree has all its splits in a computable O(m)-size set once a fixed lower constant is chosen. On compact interior subintervals a positive total length of leaves has length comparable to 1/m with both denominators comparable to √m."
requires: [T-TREE, G-RATE, L-TIP, L-RESPONSE, L-FLAT-BOUNDS, L-INCLUSION, L-SPLIT-UPPER]
---

# The gain from two more degrees

[Order and accuracy](main-asymptotic.md) · [T-TREE](thm-tree.md) · [G-RATE](goal-rate.md) · [L-TIP](lem-tip-weights.md) · [L-RESPONSE](lem-boundary-response.md) · [L-FLAT-BOUNDS](lem-flat-bounds.md) · [L-INCLUSION](lem-inclusion-motion.md) · [L-SPLIT-UPPER](lem-split-upper.md)

The [upper bound](lem-split-upper.md) is uniform in the shape
of the tree. To obtain a matching lower bound we find a leaf
where both a hit on the old arc and a subsequent escape have
probability of order at least $1/m$. This also controls the
possible denominator pairs in an exact optimizer.

## Many well-proportioned leaves

Take any maximizing $m$-leaf partition $P$. Its mesh tends
to zero and $D(P)=O(1/m)$ by [G-RATE](goal-rate.md) and
[L-TIP](lem-tip-weights.md). For every fixed compact interval
$J\subset(0,1)$ of positive length,

$$
\sum_{I\cap J\ne\varnothing}|I|^2=O_J(1/m). \tag{1}
$$

Indeed cover $J$ by finitely many short open intervals with
closures inside $(0,1)$ on each of which the
[uniform row estimate](lem-boundary-response.md#uniform-local-approximation)
bounds the corresponding loss below by a fixed positive multiple
of the flat capacity. Assign each intersecting leaf to an interval
containing it, possible for sufficiently small mesh by compactness.
The loss of each group is at most $D(P)$ by monotonicity and
its capacity is at least one eighth of its squared-length sum by
[L-FLAT-BOUNDS](lem-flat-bounds.md#the-capacity-comparison).
This proves (1).

For small $a>0$ and large $b>0$ the leaves with
$a/m\le |I|\le b/m$ cover most of $J$. The lost length is
at most $a+O_J(1/b)$. If either denominator is below
$\sigma\sqrt m$ there are at most $O(\sigma^2 m+\sigma\sqrt m+1)$
such leaves, since each small-denominator fraction is incident
to at most two leaves. Among the retained lengths these cost
at most $O(b\sigma^2)+o(1)$ in length. Fixing $\sigma$ small
enough leaves a subset of $J$ of measure bounded below. The
two denominators there are between $\sigma\sqrt m$ and
$\sqrt m/(a\sigma)$ because their product is $1/|I|$.
In particular both children have length at least a fixed
positive fraction of the parent length. We may also restrict the
selected points in each such leaf to have distance at least
$\gamma |I|$ from both ends, for a small fixed $\gamma>0$.
The total excluded length is at most $2\gamma$.

## A point with adequate harmonic measure and Green function

For the rest of the proof take $J=[1/3,2/3]$. Use the actual
balanced tip $h_P$ and compare the domains
$\Omega_P=\Omega(P,h_P)$ and $\Omega_0=\Omega(\infty,h_P)$.
For each of the upper arc and slit let $U_P,U_0$ be the
corresponding harmonic probabilities, and write $G_P,G_0$
for the positive Green functions with pole at the starting point
zero and logarithmic singularity $-\log|z|$.

Each difference $H_U=U_0-U_P$, extending $U_P$ by zero in
the removed row, is a nonnegative superharmonic function in
$\Omega_0$. It is the hit payoff of [L-RESPONSE](lem-boundary-response.md),
and is harmonic off the row. Its value at zero is $O(1/m)$.
Indeed both smooth probabilities dominate $s_m$ there, and
[the factor-two tip comparison](lem-inclusion-motion.md#how-far-can-the-common-tip-be-from-balance)
bounds their excess by $3(s_\infty-s_m)$. Also

$$
0\le G_0-G_P\le C H_U \quad\text{in }\Omega_P . \tag{2}
$$

To see this, fix a small closed disk about zero inside all these
domains for large $m$, disjoint from the row. On its circle $G_0$
is uniformly bounded above by the unit disk Green function, and
$U_0$ is bounded below by positivity and convergence near the
limiting slit. Thus $G_0\le C U_0$ outside the disk by boundary
comparison. Stop at the removed row to obtain (2), using
cancellation of the common logarithmic singularity.

Use the lower log coordinate of [L-RESPONSE](lem-boundary-response.md).
For both payoffs we have uniformly at small heights $y>0$

$$
\int_J H_U(x+iy)\,dx=O(1/m). \tag{3}
$$

In this display and below functions in the collar are read in
the log coordinate. Indeed a small fixed rectangle with bottom
$[1/4,3/4]+iy$ stays in the circular domain. Translate a fixed
interior point of the rectangle by $iy$. At that point $H_U$
is $O(1/m)$ by Harnack from zero, since the intervening compact
sets stay clear of the shrinking row and the tip tends to the
interior limit $H$. The rectangular Poisson density on the
subinterval $J$ of its base is bounded below, by reflection and
positivity of the inward derivative, uniformly by translation.
Superharmonic comparison gives (3) even where the bottom cuts
the row.

On this same compact part of the boundary $U_0,G_0\ge c y$
for small heights, uniformly in $h_P$. For example compare
inside uniformly sized interior tangent disks with the
positive lower values at their centers and use Harnack.
For $G_0$ use domain monotonicity from a fixed slightly longer
slit to bound the center values below.

Choose $y=K/m$ with $K>2b$ a sufficiently large fixed constant.
By (3) the subset where either $H_U>\epsilon y$ has length
$O(1/(\epsilon K))$. Choose $\epsilon$ small relative to the
constants just obtained and in (2), then $K$ large. We can
therefore choose $x$ in one of the well-proportioned leaves
of the first section so that

$$
G_P(x+iy),\quad U_P^{\rm upper}(x+iy),\quad
U_P^{\rm slit}(x+iy) \ \ge\ c_1/m . \tag{4}
$$

## Hitting and escaping

Let the chosen leaf have midpoint $x_0$ and length $\ell$.
At height $K/m$ pass to $x_0$ inside the vertical strip over
the leaf. By the end clearance imposed in the first section, disks of
radius $\gamma\ell/4$ about points on this route stay entirely
inside the strip. This avoids any assumption on the heights
of neighboring leaves.

Continue vertically to $v=x_0+i\ell$. The whole route has
length $O(\ell)$ since $\ell\ge a/m$. Its distance to the old
obstacles is bounded below by a fixed multiple of $\ell$.
A bounded chain of interior disks therefore transfers (4) to
$v$ by Harnack. We use two consequences.

1. The probability from zero of first landing on the old arc
   on a fixed small central portion about its highest point
   is at least $c_2/m$. Indeed first hit a disk of radius
   $\ell/16$ about $v$. By symmetry of the Green function,
   its value with pole at $v$ and starting point zero is at
   least $c_3/m$. On the small circle it is bounded by an
   absolute constant, by comparison with the unit disk Green
   function. In original coordinates both the depth and the
   pole-to-circle distance are comparable to $\ell$ by the
   exponential chart. Stopping gives the same lower order
   for hitting the disk. From that disk the chance of then
   hitting the prescribed portion is bounded below in a fixed
   scaled rectangle above the semicircle and inside the strip.
   This follows by scaling and positive harmonic measure on
   the open arc.
2. After splitting, both new probabilities on that portion are
   at least $c_4/m$. Indeed the values at $v$ can only increase.
   The crown is separated from the child half-disks by at least
   a constant times $\ell$ since both child lengths are a fixed
   fraction of the parent. Choose the central portion short
   enough to preserve this clearance. Apply Harnack along the
   vertical segment from $v$ to the crown and across the portion.

Stopping on the old boundary now shows that at the old tip
both gains are at least $c_2c_4/m^2$. Balancing can only raise
the smaller of the new values. This proves
$s_{m+1}-s_m\ge c_5/m^2$. Enlarge the range of the bound to
all $m$ by strict refinement at the finitely many smaller orders.
The [tree formula](thm-tree.md) and the derivative of the sine,
bounded away from zero on $[0,\pi s_\infty]$, give

$$
s_{m+1}-s_m\asymp m^{-2},\qquad
\delta_{2m+2}^*-\delta_{2m}^*\asymp m^{-2}.
$$

## Consequence for the possible split set

Removing any terminal split from an optimal $m$-leaf tree costs
at least $s_m-s_{m-1}$. By [L-SPLIT-UPPER](lem-split-upper.md)
every terminal split has
$\min(q,r)^{-3/2}\max(q,r)^{-5/2}\ge c_6/m^2$.
The same holds for its ancestors. The counting bound there gives
only $O(m)$ such nodes in the entire infinite tree.
The constant in this last statement depends on the lower bound.
The [certified search](thm-tree-search.md) works without knowing it.
