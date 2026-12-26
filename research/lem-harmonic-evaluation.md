---
id: L-EVALUATE
status: proved
statement: "For a rational Farey partition or the circular boundary, the two exit probabilities at rational tips in [2⁻¹²,1−2⁻¹²] admit deterministic rational enclosures of width ε in time polynomial in the input length and 1/ε. All balanced tips are in this interval and both probabilities have a common square-root modulus there."
requires: [D-BALANCE, T-TREE, T-SMALL]
---

# Evaluating the boundary data with rational errors

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md) · [T-SMALL](thm-small.md)

We give an elementary precision bound for the [balanced domains](def-balance.md).
The algorithms here use polynomial time in **reciprocal absolute
error**. This relatively weak accuracy model suffices for the
discrete search reduction. The powers in the proof are for a size
bound, not a recommended numerical scheme.

## Two geometric bounds

In the unit disk the probability from zero of meeting the disk of
radius $r$ about a point of the unit circle before exit is at most
$100r$. For $r<1/100$ use the harmonic measure of the arc of
angular radius $6r$ around that point. Its value at zero is
$6r/\pi$ and it is at least $1/(4\pi)$ in the indicated
neighborhood. Indeed integrate the Poisson kernel over angular
distance $1-|z|$ on either side of $\arg z$, where the kernel
is at least $1/(4(1-|z|))$. Stop on entering the neighborhood.
For larger radii use the trivial bound.

Here is a second estimate applicable to any continuous barrier
starting at a point $v$ and reaching distance $R$ from it.
From within distance $r<R$, the chance of reaching radius $R$
before hitting the barrier is at most

$$
2(r/R)^{1/16}. \tag{1}
$$

For $8r\le R$, center at $v=0$ and select on the barrier the
first point $b(u)$ at each radius $u\in[r,2r]$ along the path.
These choices are measurable by monotonicity of the first
parameter. The potential

$$
\frac1r\int_r^{2r}\log\frac{6r}{|z-b(u)|}\,du
$$

is harmonic off the barrier. It is at least $\log2$ for
$|z|\le r$ and nonpositive at radius $8r$. It is bounded above
by $\log6+1+\log2<4$, using $|z-b(u)|\ge||z|-u|$ and integrating
the logarithmic singularity. Stopping, or first stopping a
positive distance from the barrier and sending the distance to
zero, gives hit probability at least $1/8$ before radius $8r$.
Iterate by the strong Markov property, using
$7/8\le8^{-1/16}$, to prove (1).

## A uniform range and modulus for the tip

Put $b_0=2^{-12}$. At $h=b_0$ a path avoiding the slit must
escape the disk of radius $1/8$ about the tip cut along its
negative radius before reaching the outer arcs. Their radii
are at least $\exp(-\pi/2)>1/5$. The square root maps the
cut disk to a half-disk. The escape probability is
$(4/\pi)\arctan\sqrt{8b_0}<1/4$ by the half-disk Poisson
formula on its symmetry axis. At $h=1-b_0$ the slit probability
is at most $100 b_0$. The balanced value is at least $1/3$
by refinement from one leaf and the
[cap-two value](thm-small.md) in [T-TREE](thm-tree.md).
Monotonicity therefore puts all balanced tips in
$[b_0,1-b_0]$.

On that range each of $A_P,B_P$ changes by at most
$4096\sqrt{|h-h'|}$. Indeed only an exit from the longer slit
domain within $r=|h-h'|$ of its tip can contribute. Center
at that tip and set $R=b_0/2$. For $r<R/2$ let $S$ be the
supremum of the probability of reaching radius $r$ before
exit, from radius $R/2$. From any point farther away, including
zero, the same bound holds. Until reaching radius $R$ the
negative radius is cut. The probability of reaching the inner
circle before the cut, ignoring the outer circle and using a
cut extending to infinity for this local comparison, is bounded
for paths staying inside $R$ by
$(4/\pi)\arctan\sqrt{2r/R}$, by inversion and the square root.
The probability of leaving through radius $R$ before the cut
is at most $(4/\pi)\arctan(1/\sqrt2)<4/5$. These bounds use
the maximum on a fixed half-disk radius at its symmetry axis,
also immediate from the Poisson formula. Hence
$S\le(4/\pi)\sqrt{2r/R}+(4/5)S$, which suffices.
For larger $r$ the claimed bound exceeds one.

## A finite rational computation

We give details because the boundary can have narrow cusps.
Use $0<\epsilon<1$ and choose positive rational scales
$\rho,\eta,\tau$ successively small as below. They can all be
fixed powers of $\epsilon$ times absolute rational constants.

Approximate each of the three labeled parts by a finite set of
rational points within Hausdorff distance $\eta/4$. This takes
polynomial time in the input length and $1/\eta$. For example
sample the formulas of [D-BALANCE](def-balance.md) with spacing
at most $(\eta/100)^2$ in the real coordinate, including both
ends of each interval. The square roots have a common
square-root modulus since the products under them are
$1$-Lipschitz. On the bounded arguments all elementary functions
can be enclosed rationally by bisection and their Taylor series,
using for example the arctangent series at $1/2$ and $1/3$ for
$\pi/4=\arctan(1/2)+\arctan(1/3)$. Round within $\eta/16$.

Use the square lattice of step $\tau<\eta/4$ starting at zero.
At any point within $2\eta$ of a sample stop and give it the
label of a nearest sample, breaking ties by any fixed rule.
Otherwise move to one of the four lattice neighbors with equal
probability. No unstopped step can leave the domain because its
starting distance to the true boundary is at least $\eta$.
Keep only the reachable states. There are $O(\tau^{-2})$ of them
and the expected stopping time is at most $\tau^{-2}$ by the
increment $\tau^2$ of expected squared norm, stopping first at
a bounded time. The discrete exit probabilities are the unique
solutions of rational linear systems, by almost sure absorption.
Gaussian elimination with rational arithmetic takes polynomial
bit cost here. After clearing fours, determinant bounds give
polynomial bit lengths, for example by fraction-free elimination.

For every harmonic function between zero and one, the difference
between its value at zero and its expected **true value** at the
stopped lattice point is at most

$$
100\,\tau^2/\eta^4. \tag{2}
$$

In fact the error of one averaging step is at most
$100(\tau/\eta)^4$. Expand by the disk Poisson formula on
radius $\eta$ at an unstopped point. The Fourier coefficients
are bounded by two in the real sine and cosine convention,
and the four directions cancel the first three orders.
Sum over the expected number of steps.

At stops within $\rho$ of either $1$ or $-1$, use the two
unit-disk Poisson tests from the first geometric bound with (2).
The total probability of such stops is at most
$100\rho+3000\,\tau^2/\eta^4$ for $\rho<1/100$.
At any other stop there is a true boundary point $v$ of the
declared label within $3\eta$. For $\eta\ll\rho^2$, all boundary
within $R=\rho^2/10^5$ of $v$ has that label. Indeed a point
on either outer arc at distance at least $\rho/2$ from both
ends has imaginary part of absolute value at least $\rho^2/1000$.
If its angular parameter is at distance $q$ from the nearer
end of the **whole** semicircle in the exponential coordinate,
the distance to that end is at most $2\pi\sqrt q$ and the
absolute imaginary part is at least $2q/5$. The slit is real,
and the outer arcs are on opposite sides. The same argument
applies to a proposed other label near a point of the slit.

The boundary contains a continuous path from $v$ reaching
radius $R$. By (1) the true exit probability of a different
label from the stop is at most $2(3\eta/R)^{1/16}$. Thus the
error in either computed probability is bounded by

$$
100\rho+3100\,\tau^2/\eta^4+2(3\eta/R)^{1/16}.
$$

Choose each term at most $\epsilon/8$ in the order $\rho$,
then $\eta$, then $\tau$, using dyadic rounding down.
This proves the claimed enclosures. In particular gridding the
tip at spacing at most $(\epsilon/4096)^2$ and maximizing
$\min(A_P,B_P)$ gives the balanced value with an additional
error at most $\epsilon$.
