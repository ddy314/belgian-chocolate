---
id: L-BANK-BOUND
status: proved
statement: "In a component of T-SIMPLEX at α≥5 with both endpoints marked and a pole of order at least two at −1, the outside critical point satisfies √(1+α²)−1≤c<5α/2."
requires: [T-SIMPLEX, L-COMPONENT-DOMAIN, T-TREE, D-BALANCE]
---

# An upper bound on the outside critical point

[Structure](main-structure.md) · [T-SIMPLEX](thm-component-simplex.md) · [L-COMPONENT-DOMAIN](lem-component-domain.md) · [T-TREE](thm-tree.md) · [D-BALANCE](def-balance.md)

The lower bound is the [outside critical point estimate](thm-component-simplex.md#the-outside-critical-point).
Use its developing map from the lower half-plane to a domain
$U$ containing zero, with $-i\alpha$ sent to zero. The upper
bank of the slit $[-1,-h]$ is the image of $(c,\infty)$.
From zero its harmonic measure and the combined measure
of the two banks, multiplied by $\pi$, are respectively

$$
B_+=\arctan(\alpha/c),\qquad B=\arctan\alpha.
$$

We compare just these probabilities in two round disks.

## How much of the diameter is present?

Both open [central triangles](thm-tree.md#the-two-central-triangles)
are present by [L-COMPONENT-DOMAIN](lem-component-domain.md#why-no-tile-can-be-covered-twice).
In particular both open half-disks of radius $1/5$ are
present, since the smallest modulus on either bounding
arc is $e^{-\pi/2}>1/5$ by [D-BALANCE](def-balance.md).
The portion $(-h,0)$ is glued. Indeed the upper bank reaches
the tip on the outside ray at a simple critical point.
On this radius the value coordinate has a local inverse at
the tip. Thus the side beyond the tip toward zero is present
locally, as seen from the square map at the critical point.

On the positive radius, a neighborhood of 1 along that radius
is present. Starting along the upper arc, the first pole
has at least two half-plane sectors. Their first common side
lies inside the source half-plane and has value in $(1,\infty)$,
the positive radius in the central chart. This follows also
by writing the reciprocal near the pole as a real local
coordinate raised to the order of the pole. The first sector
is the upper central triangle, since its other side is the
upper arc.

There can be no missing point of either radius between
these present portions and zero. A loop going out in one
central triangle and returning in the other, crossing the
radius on both sides of the missing point, would have winding
number one in absolute value about that point. This contradicts
simple connectivity of the conformal image $U$. In particular,
if $h<1/5$, the disk of radius $1/5$ slit from $-1/5$ to $-h$
is contained in $U$. The unit disk slit from $-1$ to $-h$
contains $U$ in all cases.

## The comparison

In a disk of radius $R$ cut from $-R$ to $-h$, $h<R$,
the harmonic measure at zero of **one** bank multiplied
by $\pi$ is

$$
\frac{\pi}{2}-2\arctan\sqrt{h/R}.
$$

Indeed scale to the unit disk, send the tip to zero by the
real disk automorphism and take the principal square root.
In the right half-disk the starting point is $\sqrt{h/R}$.
The map $z\mapsto(1+z)/(1-z)$ takes this half-disk to the
right half-plane outside the unit circle. Equivalently the
harmonic measure of its curved boundary in the half-disk
is $(4/\pi)\operatorname{Re}\arctan z$, by its boundary
values. Symmetry splits the remaining probability equally.

If $h\le9/100$, the smaller disk gives
$B_+\ge\pi/2-2\arctan\sqrt{9/20}>\arctan(2/5)$.
If $h\ge9/100$, bound the **lower** bank from above by
the unit disk. This gives

$$
B_+\ge 2\arctan(3/10)-\arctan(1/\alpha)
\ge 2\arctan(3/10)-\arctan(1/5)>\arctan(2/5).
$$

Both comparisons follow by stopping at the smaller domain's
boundary. On the shared part of a bank the side of approach
is unchanged. The strict inequalities follow by taking
tangents. Thus $c<5\alpha/2$.
