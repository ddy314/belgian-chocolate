---
id: L-SPLIT-UPPER
status: proved
statement: "A mediant split at denominators q≤r increases the balanced value by at most 10²⁰ q^(−3/2)r^(−5/2), with the symmetric rule for r≤q. Hence 0<s_{m+1}−s_m≤10²²/m² for every m≥1. The odd plateau and its extremizer classification hold, in particular, for every m≥10⁵²."
requires: [D-BALANCE, L-EVALUATE, T-TREE, T-PLATEAU, T-ODD-EQUALITY]
---

# A bound for one split and an explicit plateau range

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md) · [L-EVALUATE](lem-harmonic-evaluation.md) · [T-TREE](thm-tree.md) · [T-PLATEAU](thm-odd-plateau.md) · [T-ODD-EQUALITY](thm-odd-equality.md)

The small child matters even when its sibling is much larger.
We keep explicit slack to obtain an unconditional order cutoff
without a rate of convergence in the leading-constant theorem.

## A quantitative corner bound

Fix any tip $2^{-12}\le h\le1-2^{-12}$ and work in the circular
domain. Use $z=-\exp(\pi i\zeta)$ and write $\zeta=x+iy$.
From the original starting point $z=0$ the following bounds hold.

* Hitting the half-disk on an interval of length $\ell$ at
  distance $e$ from the nearer end costs probability at most
  $10^{16}\ell(\ell+e)$.
* Entering a disk of radius $b$ about either endpoint in the
  **lower** collar costs at most $10^{16}b^2$.

For details, set $r_0=2^{-16}$. The lower end neighborhoods
are quadrants in the coordinates $\chi=\zeta$ near zero and
$\chi=(\zeta-1)/(2-\zeta)$ near one, up to radius $r_0$ in
$\chi$. At zero the vertical slit has height
$-\log h/\pi>2^{-14}$, and at one the neighboring semicircle
has diameter $[1,2]$. Squaring, with a choice of sign, sends
each quadrant to an upper half-disk of radius $r_0^2$.
In the first estimate for $\ell+e<r_0/8$ the target is then
in a disk centered on the diameter of radius
$8\ell(\ell+e)$ and its center has modulus at most $r_0^2/16$.
Indeed $|\chi'|\le2$ and $|\chi|\le2(\ell+e)$ on the
original target. In the second estimate for $b<r_0/8$ use
the disk at zero of radius $4b^2$.

For either image disk of radius $a$, a path coming from the
exterior must first reach $|\chi|=r_0/2$ within the quadrant.
This applies also at the slit attachment, using its lower side.
From this intermediate semicircle the probability of hitting
the target before leaving the chart is at most
$100a/r_0^2$. To see this, the squared coordinate starts at
distance at least $r_0^2/8$ from the disk center. Invert about
that center and use the half-disk formula
$(4/\pi)\arctan(a/\text{distance})$, or the trivial bound if
already inside. The chance of returning to the outer semicircle
before boundary exit is at most $(4/\pi)\arctan(1/4)<1/2$.
Repeat on the next entry. Thus the total bound is $200a/r_0^2$.
For $\ell+e\ge r_0/8$ use the [unit disk bound](lem-harmonic-evaluation.md#two-geometric-bounds)
with radius $2\pi\ell$ about the left endpoint on the circle.
For $b\ge r_0/8$ use one. These estimates imply both claims.

## Escaping past the larger child

First keep the tip fixed. Let $I$ be the parent of length
$\ell$, and write $\beta\le1/2$ for the smaller child length
divided by $\ell$. The increase in either exit probability is
the integral of the new probability on the old semicircle,
against the old first-exit law. Put $R=\ell\sqrt\beta$.

For the part with $x<R$ or $1-x<R$ the log-coordinate distance
to a corresponding end is at most $\sqrt{2\ell R}$, since
$y^2\le\ell\min(x,1-x)$. The second corner estimate bounds
its total contribution by $4\cdot10^{16}\ell R$.

Elsewhere start at a point on the parent semicircle. A path
that contributes must travel distance $R/2$ in the logarithmic
coordinate without touching the larger child or the real axis.
Indeed the intervening ball lies in the strip $0<x<1$.
The starting distance to the larger child's full disk is at
most $\beta\ell$ by the changes in center and radius. The
whole disk is forbidden, its lower half already lying below
the real axis. At the nearest point one can place an interior
tangent disk of radius $R/8$ inside it, since the larger child
has radius at least $\ell/4$.

Before traveling $R/2$ from the starting point the path must
escape the disk of radius $R/4$ concentric with the tangent
disk, if $\beta\ell<R/8$. The annulus formula bounds the
probability by $\log(1+8\beta\ell/R)/\log2\le12\sqrt\beta$.
When $\beta\ell\ge R/8$ the same bound is trivial.

After such an escape to distance $R/2$ the remaining probability
of either desired label is at most $100\ell/(\ell+e)$.
For $e\le20\ell$ this follows from one. Otherwise dominate
by the circular domain probability. Its boundary data vanish
on the real diameter in the log coordinate. Reflect in that
diameter in a disk of radius $e/2$ centered at the real part
of the escape point. This disk stays away from the two ends.
The bounded harmonic gradient estimate on its half-sized disk
is at most $8/e$, and the height of the escape point is at
most $\ell$. This gives the asserted bound.

Multiplying by the first corner estimate and adding the two
end contributions gives an increase at most

$$
10^{20}\ell^2\sqrt\beta. \tag{1}
$$

The estimate also bounds the balanced increase. Use the new
balanced tip, which lies in the required range by
[L-EVALUATE](lem-harmonic-evaluation.md#a-uniform-range-and-modulus-for-the-tip),
and the old balanced value is at least the smaller of its
two probabilities at that tip. For denominators $q\le r$,
$\ell=1/(qr)$ and $\beta=q/(q+r)$, proving the split bound.

## Choosing a terminal split

Put $W(q,r)=\min(q,r)^{-3/2}\max(q,r)^{-5/2}$.
The number of ordered integer pairs with $W\ge v$ is at most
$5v^{-1/2}$, since for $q\le r$ one has
$q\le v^{-1/4}$ and $r\le v^{-2/5}q^{-3/5}$.
Sum using $\sum_{q\le X}q^{-3/5}\le(5/2)X^{2/5}$
and count both orders. Each pair occurs at most once by
subtraction. Among $m$ splits the smallest $W$ is thus at
most $25/m^2$. It occurs at a terminal split since $W$
strictly decreases along ancestry.

Take an optimizing $(m+1)$-leaf tree for the
[even threshold](thm-tree.md). Collapse such a terminal split.
The resulting value is at most $s_m$, so (1) proves

$$
0<s_{m+1}-s_m\le 10^{22}/m^2. \tag{2}
$$

## An effective range

For the circular balanced domain the open disk about zero of
radius $r=2^{-13}$ lies inside. After first reaching its lower
semicircle, a path can reach the unit semicircle in the lower
half-disk without hitting the real axis. Its conditional chance
of doing so from $z$ there is at least $-\operatorname{Im}z$
by harmonic comparison. Averaging over the first circle gives
$1-2s_\infty\ge r/\pi$. Thus
$\alpha_n\le\cot(\pi(1-2s_\infty)/2)\le 2^{14}$.
For $m\ge10^{52}$, (2) is at most
$10^{-12}/((m+2)2^{56})$. Hence both
[T-PLATEAU](thm-odd-plateau.md) and
[T-ODD-EQUALITY](thm-odd-equality.md) apply throughout that
range. This very coarse cutoff illustrates effectiveness.
The separate [ninth-order calculation](thm-nine.md) locates
the first tie.
