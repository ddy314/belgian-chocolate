---
id: L-CONSTANT-EVAL
status: proved
statement: "The leading constant in T-CONSTANT admits rational enclosures of any prescribed width ε>0 independently of the finite-order thresholds, in deterministic time polynomial in 1/ε. In particular the universal capacity integral is effective even at its two thin ends."
requires: [T-CONSTANT, T-PRICE, D-CELL, D-FLAT, L-EVALUATE, L-PRICED, L-TIP]
---

# Computing the constant without extrapolating thresholds

[Order and accuracy](main-asymptotic.md) · [T-CONSTANT](thm-leading-constant.md) · [T-PRICE](thm-price-limit.md) · [D-CELL](def-cell-energy.md) · [D-FLAT](def-flat-capacity.md) · [L-EVALUATE](lem-harmonic-evaluation.md) · [L-PRICED](lem-priced-oracle.md) · [L-TIP](lem-tip-weights.md)

Here is a precision analysis for the exact integral formula. Its
purpose is to give finite upper and lower bounds at arbitrary
accuracy. Polynomial dependence below is on reciprocal error,
with no claim of small exponents.

## A capacity query

Suppose all bases of a rational row are in $[0,M]$, $M\ge1$.
To evaluate $C(K)$ to absolute error $e<1$, use
$Y\ge 1000 M^3/e$ and compute $Y V_K(iY)$.
The [inverted disk formula](def-flat-capacity.md#far-field-and-continuity)
gives error at most $100 M^3/Y$. Indeed the kernel multiplier
there lies between $(1-r^2)/(1+r)^4$ and $(1-r^2)/(1-r)^4$
at $r=M/Y\le1/2$, and $C(K)\le M^2$.

Truncate to an upper half-disk of radius $Z\ge 10YM^2/e$ with
zero payoff on the semicircle. On that arc $V_K\le M^2/Z$
by comparison with the half-disk of radius $M$. This introduces
error at most $e/10$ after multiplication by $Y$.
Choose the least integers satisfying these bounds. The truncated
payoff is the restriction of the Lipschitz function

$$
\operatorname{Im}z\cdot\max(0,\min(1,2-|z|/M))
$$

in the upper half-plane. It has Lipschitz constant at most three.
Scale the domain to unit radius and the payoff by $Z$.

The [finite grid proof](lem-harmonic-evaluation.md#a-finite-rational-computation)
now applies starting at $iY/Z$. Translate the lattice to put
the start at a grid point. Each boundary part lies on a circle
or line and can be sampled to Hausdorff precision $\eta/4$ in
polynomial time. One can include the whole real diameter with
zero payoff. The arcs and diameter form a connected barrier,
so [estimate (1)](lem-harmonic-evaluation.md#two-geometric-bounds)
at any stop bounds the payoff error by
$3R+2(3\eta/R)^{1/16}$ using the payoff at a true boundary point
within $3\eta$ and distance $R$ from that point as the escape
cutoff. Using a sample instead adds at most $3\eta$.
There are no discontinuous labels to handle. Take $R$, then
$\eta$, then the grid step small by successive fixed powers
of $e/(YZ)$. Using the same Taylor estimate gives a rational
enclosure of $C$ at polynomial cost in $M,1/e$ and the input size.

## A common modulus for rows and for minima

For two rows in $[0,M]$ whose corresponding base endpoints
are within $h\le M/4$, each point of one obstacle is within
$2h$ of the other obstacle or of the real line. In the two
potentials, count the whole real line as part of the barrier.
Starting on one obstacle, compare the payoff there with that
for the other set by stopping within distance
$R=\sqrt{2Mh}$ of the nearby barrier point. The good event
costs at most $2R$ and the other at most $M$ times
$2(2h/R)^{1/16}$. Indeed the two payoffs are heights in $[0,M]$.
Boundary comparison outside the union gives

$$
\|V_K-V_{K'}\|_\infty\le 8 M(h/M)^{1/32}.
$$

For the comparison on overlapping interiors one may use the
same estimate directly there. The derivative at zero in the
inverted Poisson formula gives

$$
C(K)=\frac{4M}{\pi}\int_0^\pi V_K(2Me^{i\varphi})\sin\varphi\,d\varphi .
$$

Thus the capacity difference is at most $32M^2(h/M)^{1/32}$.

In [D-CELL](def-cell-energy.md) restrict to $u,v\ge\sigma$.
Take $M=\max(1,\sigma^{-2})$ and align bases at zero. If the
two arguments change by at most $b\le\sigma/32$, every
descendant denominator changes relatively by at most $b/\sigma$
by positivity of addition. Every length changes relatively
by at most $4b/\sigma$. Summing consecutive lengths bounds
the endpoint changes by $4Mb/\sigma$ for the same tree.
The preceding modulus therefore applies uniformly, and passes
to the minimum $E(1;u,v)$ by testing each minimizer on the
other arguments. For a query the cutoff in D-CELL has polynomial
size in $1/\sigma$. To compute the minimum to error $e$, apply
the [approximate prefix minimization](lem-priced-oracle.md#approximate-evaluations-suffice)
to the decreasing capacity plus leaf charge, dividing both
objective and tolerance by $1+M^2$ so all increments are
bounded as there. The capacity approximation above supplies
the evaluations.

To enclose $\kappa$ to width $\epsilon$, first choose
$\eta$ with $60\eta^{1/4}<\epsilon/4$ by
[T-PRICE](thm-price-limit.md#passing-to-the-limit). Next discard
the two tails $\min(u,v)<\sigma$ with error less than $\epsilon/4$
using the [integrable bound](def-cell-energy.md#integrating-the-cost).
For example their combined unnormalized integral is at most
$20(1+\eta^{-4})\sigma^{2/3}$ for
$\sigma\le\min(1,\eta/2)$, by direct integration.
On the remaining polygon use a square grid, intersect each
square with the polygon and use its exact area. The displayed
modulus bounds the error of using a sample point in each piece.
All scales can be chosen dyadic with reciprocals polynomial
in $1/\epsilon$, since only a fixed number of power estimates
are involved. Round the factor $6/\pi^2$ with rational bounds
as well.

## Circular quantities

The following elementary argument uses only low-accuracy grid
estimates. For a faster method, [T-CIRCULAR-BITS](thm-circular-bits.md)
uses one slit bank and gives polynomial time in the number of
bits for this part.

Use [L-EVALUATE](lem-harmonic-evaluation.md) for $s_\infty$.
The balanced tip $H$ can be bracketed to width $\epsilon$ in
time polynomial in $1/\epsilon$ as well. Here are details to
avoid assuming an inverse modulus for a strictly monotone
function. For $h_1<h_2$ close to $H$ the increase of $A_\infty$
is bounded below by $c_0(h_2-h_1)$ with $c_0>0$ fixed.
In the [tip argument](lem-tip-weights.md#the-weights-at-the-tip)
use just the half of the newly exposed interval farther from
$-h_2$. The payoff there is at least a fixed positive multiple
of $\sqrt{h_2-h_1}$ by the nonzero limiting derivative.
The probability of hitting that half is also bounded below
by a positive multiple of $\sqrt{h_2-h_1}$. In the square-root
coordinate at $-h_1$ this is a diameter interval of that length
in a fixed half-disk. From a fixed interior point on the
positive radius the half-disk Poisson density has a positive
lower bound near the diameter center. Harnack's inequality
along the real segment to the original starting point zero
transfers the bound uniformly for nearby tips. This proves
the assertion. A dyadic grid search with probability errors
bounded by the square of its spacing thus eventually brackets
$H$ within four grid steps by opposite signs of $A_\infty-B_\infty$.
One can simply refine until the signs certify the requested
width. The algorithm does not need $c_0$.

For $\lambda$ use the two inward derivatives from L-TIP,
of the upper probability and of one minus the slit probability.
In the coordinate $\xi=\sqrt{z+H}$ both functions extend by
odd reflection bounded by one in the disk of radius $r_0=2^{-20}$
about zero. Indeed the remaining slit has length at least
$2^{-12}$. At distance $q\le2^{-32}$ from the attachment in
the upper exponential coordinate, the upper arc is within
$2\pi\sqrt q<2^{-13}$ of that attachment. For
$2^{-32}\le q\le1/2$ its imaginary part is at least
$2q/5>r_0^2$. The other half of the upper arc has nonnegative
real part while $H\ge2^{-12}$. The circular arc is also at
distance at least $2^{-12}$ from the tip.

For a rational real point $z$ just to the right of $-H$,
divide the two values there by $\xi=\sqrt{z+H}$. The error
in each derivative is at most $4\xi/r_0^2$ for $\xi<r_0/2$
by the disk Poisson expansion. Bracket the values by evaluating
at the two certified enclosing tips, since both probabilities
in this paragraph increase with tip parameter. The grid argument
of L-EVALUATE works from this rational starting point. Its
distance from the unit circle is bounded below by a fixed
positive constant, so the endpoint Poisson bounds only change
by a fixed factor. Its distance to the slit is of order $\xi^2$,
which bounds how fine to take the initial stopping scale.
For a tip bracket of width $b\ll\xi^2$ the changes of the
probabilities at $z$ are $O(\sqrt b/\xi)$ by the same cut-disk
argument as in L-EVALUATE, taking outer radius comparable
to $\xi^2$. Thus one may take $\xi$ of order $\epsilon^2$,
$b$ of order $\epsilon^{12}$ and evaluation errors of order
$\epsilon^5$, refining until the ratio of the second inward slope
to the sum of the slopes is certified to the desired accuracy. Its denominator
has a positive limit. This gives $\lambda$ with polynomial cost.

Finally $1/c=2\lambda-1$ and $\alpha=\tan(\pi s_\infty)$.
After $u=\sin\varphi$ the [integral for the constant](thm-leading-constant.md)
has a smooth positive integrand on a fixed compact interval
with $1/c<1$ and $\alpha>0$. Certified Riemann sums with a
first derivative bound, using rational enclosures for these
parameters, suffice. Refining until the final interval has
the prescribed width has polynomial cost in reciprocal error.
