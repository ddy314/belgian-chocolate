---
id: T-CIRCULAR-BITS
status: proved
statement: "The unrestricted threshold δ*, balanced circular tip H, its half-plane position c, and the geometric factor δ* J²/2 in T-CONSTANT have rational enclosures of width 2^(−p) in polynomial bit time in p. For every finite m-leaf tree the physical balancing tip and the measures of the separate banks have the same bound polynomial in m,p."
requires: [D-BALANCE, L-EVALUATE, L-CUSP-COVER, L-HARMONIC-BITS, L-TIP, G-RATE, T-CONSTANT, L-SPLIT-UPPER]
---

# Computing the geometric factor in polynomial bit time

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md) · [L-EVALUATE](lem-harmonic-evaluation.md) · [L-CUSP-COVER](lem-cusp-cover.md) · [L-HARMONIC-BITS](lem-harmonic-bits.md) · [L-TIP](lem-tip-weights.md) · [G-RATE](goal-rate.md) · [T-CONSTANT](thm-leading-constant.md) · [L-SPLIT-UPPER](lem-split-upper.md)

Here we compute the circular part of the
[leading coefficient](thm-leading-constant.md), independently
of the universal capacity integral. The useful extra observation
is that **one bank alone** gives the real tip position by
a Poisson integral. There is no need to differentiate harmonic
measure numerically.

## A uniform inverse estimate

Write $h=\exp(-\pi l)$ with $2^{-16}\le l\le4$. This gives
a fixed compact subinterval of $0<h<1$ containing all the
balanced tips of [D-BALANCE](def-balance.md), by
[L-EVALUATE](lem-harmonic-evaluation.md#a-uniform-range-and-modulus-for-the-tip).
For every tree, including the circular limit, there is a
common constant $a>0$ such that for $h_1<h_2$ there,

$$
A_P(h_2)-A_P(h_1)\ge a(h_2-h_1). \tag{1}
$$

It suffices to prove this for the **one-leaf** domain.
Couple paths until they hit the interval exposed by shortening
the slit. A path contributing to the increase in that domain
must hit the exposed interval before exiting at the upper arc
in the shorter-slit domain. The same path contributes in every
larger domain, since the slit and upper arc stay fixed.

Put $r=h_2-h_1$ small and use the half of the exposed interval
closest to $-h_1$. For the one-leaf domain at $h_1$ the
probability of exiting there is at least $a_1\sqrt r$.
Indeed in $\xi=\sqrt{z+h_1}$ it contains a diameter interval
of length $\sqrt{r/2}$ in a fixed right half-disk. From the
positive radius at half the disk radius the half-disk Poisson
density is bounded below near the center of the diameter.
Harnack along the real segment to the original start transfers
this bound uniformly. The half-disk and the finite chain of
interior disks can be chosen uniformly by compactness of the
tip range and the positive clearance from both outer arcs.

In the corresponding chart for $h_2$ the upper exit
probability on that same piece is at least $a_2\sqrt r$.
For example, at a fixed positive coordinate it is bounded
below uniformly by Harnack and the positive minimum of
$A_P$ for one leaf on the compact tip interval. Another
Harnack chain gives this bound up to a constant on the
middle third of a smaller half-circle. Its harmonic measure
from a point on the positive radius near zero is bounded
below by a constant times the coordinate, by odd reflection
of the Poisson kernel across the diameter. Here the coordinate
is at least $\sqrt{r/2}$. Stopping on the exposed piece proves
(1) for small $r$. Summing over subintervals proves it in
general.

## Certified bisection of height

In the $l$ coordinate the imbalance $A_P-B_P$ therefore
decreases by at least a fixed positive multiple of the change
of height, since $\pi h$ is bounded below. Bisect with two
tests, at the quarter and three-quarter points. Enclose the
probabilities by [L-HARMONIC-BITS](lem-harmonic-bits.md)
with successively increased precision until at least one sign
is certified. Keep the indicated side, reducing the length by
a factor at most $3/4$. If the length is $r$, at most
$\log_2(1/r)+O(1)$ bits suffice since one of the imbalances
has magnitude bounded below by a fixed multiple of $r$.
The algorithm does not use the unknown constant in (1).

After $O(j+1)$ steps the bracket can be made shorter than
$2^{-2j-40}$. Evaluate at its midpoint. The
[slit tip disk estimate](lem-cusp-cover.md#truncating-the-ends)
bounds the error in **each bank** due to the changed height
by $10\sqrt{2^{18}2^{-2j-40}}<2^{-j}$. Indeed the two exit
labels agree unless the path encounters the extra piece of
slit. This works also for the two outer arc probabilities.
Dyadic input lengths are $O(j+1)$, and the exponential for
the physical tip has bounded argument. The cost to $p$ bits
is polynomial in $m,p$, taking $m=1$ for the circle via the
[circular cover](lem-cusp-cover.md#the-circular-lower-boundary).

## A bank and an absolutely convergent series

For the circular balance denote the measure of the upper
bank by $b$. Its image under the
[marked conformal map](lem-tip-weights.md) is $(c,\infty)$,
with $c>1$. Thus

$$
\delta^*=\sin(\pi s_\infty),\qquad
\alpha=\tan(\pi s_\infty),\qquad
b=\frac1\pi\arctan(\alpha/c),\qquad
z_0=\frac1c=\frac{\tan(\pi b)}{\alpha}.
$$

The first equality follows from [G-RATE](goal-rate.md).
All these operations take polynomial bit cost since
$0<b<s_\infty<1/2$ and $1<\alpha\le 2^{14}$ by
[L-SPLIT-UPPER](lem-split-upper.md#an-effective-range).
Fixed strict inequalities can be certified once by refining
rational enclosures.

For $J$ expand
$(1-z_0 u)^{1/2}(1+\alpha^{-2}u^2)^{-1/2}/\alpha$
and integrate against $du/\sqrt{1-u^2}$. The moments divided
by $\pi$ are zero at odd degrees and $\binom{2k}{k}/4^k$ at
degree $2k$, by the sine substitution and integration by parts.
Choose a rational $q<1$ above both $z_0$ and $\alpha^{-2}$.
Truncating each binomial sum before index $N$ costs at most
$2\pi q^N/(1-q)^2$ in the integral, since the absolute binomial
coefficients are at most one. Hence $N=O(p+1)$ suffices.
On $[0,q]$ the sums and their first derivatives are uniformly
bounded by geometric series and their derivatives. Use dyadic
enclosures with $p+O(1)$ bits and exact rational evaluation
on dyadic approximants. All degrees, coefficient bit sizes
and evaluation costs are polynomial in $p$. This gives $J$
and $\delta^*J^2/2$ to the asserted width.

Only the independent [flat factor](def-cell-energy.md) $\kappa^2$
remains in $\mathcal C$. The bit bound here does not extend
to the whole of $\mathcal C$ by this argument.
