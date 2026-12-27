---
id: L-END-CURVATURE
status: proved
statement: "Continue the first Farey branch from denominator L to k by leaving all its new side intervals unsplit. If the original mesh tends to zero and k/L stays in a compact subset of (1,∞), then the centered second difference in k of s is (−3d₀+o(1))/k⁴. For α² the coefficient acquires the derivative of tan²(πs) at s∞."
requires: [D-BALANCE, L-TIP, L-END-SPLIT, L-CONSTANT-EVAL, L-EFFECTIVE-RESPONSE]
---

# Curvature along a terminal fan

[Structure](main-structure.md) · [D-BALANCE](def-balance.md) · [L-TIP](lem-tip-weights.md) · [L-END-SPLIT](lem-end-split.md) · [L-CONSTANT-EVAL](lem-constant-evaluation.md) · [L-EFFECTIVE-RESPONSE](lem-effective-response.md)

Let a partition with first leaf $[0,1/L]$ have mesh tending to
zero. In particular $L\to\infty$. Replace this leaf by
$[0,1/k]$ and the intervals $[1/(j+1),1/j]$ for $L\le j<k$.
Use $A_k(h),B_k(h)$ for the two exit probabilities and $s_k$
for their balanced value in this family only. We prove

$$
s_{k+1}-2s_k+s_{k-1}=\frac{-3d_0+o(1)}{k^4}
\qquad (1<a\le k/L\le b<\infty). \tag{1}
$$

The [one-step asymptotic](lem-end-split.md) alone does not
allow differencing the error. We interpolate the last wall of
a strip, keeping the rest of the partition arbitrary.

## A strip with a movable wall

In the lower logarithmic coordinate $\zeta$ apply the reflection
and inversion $z=1/\bar\zeta$. The part past the semicircle
on $[0,1/L]$ has become $L<\operatorname{Re} z<k$ above unit
semicircles on successive integers. Its only boundary labels
apart from the entrance are zero for both exit problems.
The point at infinity is irrelevant for harmonic measure.

The region above the entire periodic row admits a conformal
bijection to the upper half-plane taking every integer vertical
line to itself. Indeed $e^{2\pi i z}$ takes the quotient to a
punctured Jordan domain bounded by a positive radial graph.
Fill its center and map to the disk fixing zero with positive
derivative there. The map respects conjugation, so the positive
real radius stays positive. Lift by a logarithm, taking the
imaginary axis to itself. The lift is bijective by the translation
law with period one, which follows either at large heights or
by the winding number about zero. We thus get an ordinary
half-strip with the same vertical walls. On any integer section
the coordinate change in height is independent of $k$.

Choose $J$ an integer between $L$ and $k$, with
$J-L$ and $k-J$ comparable to $L$, for example
$J=\lfloor(1+a)L/2\rfloor$. Use bounded data on the two vertical
sections $L,J$, with heights in the straightened coordinates.
From $L$ first stop upon reaching $J$ or exiting the domain.
The bounded solution $g$ on $L$ satisfies

$$
g=f+S T_w g,\qquad w=k-L ,
$$

where $f$ is the contribution of exits before reaching $J$,
$\|S\|_\infty\le1$ is the operator of first hitting $J$, and
$T_w$ returns data from $L$ to $J$ by the half-strip solution
with zero data on the other sides. Both $f$ and $S$ are
independent of $k$. Here and in the following norm inequalities
we use the operator norm for bounded functions.

Writing $d=J-L$, the kernel of $T_w$ for $y,t>0$ is
$P_w(y-t)-P_w(y+t)$ with

$$
P_w(u)=\frac{\sin(\pi d/w)}
 {2w\big(\cosh(\pi u/w)-\cos(\pi d/w)\big)}.
$$

This follows by odd reflection and the exponential map of a
strip to a half-plane. For real $w$ the operator has norm at
most $1-d/w$ by comparison with the linear strip solution.
As a function of $w/L$ it is holomorphic in an open complex
neighborhood of $[a-1,b-1]$ of fixed thickness with norm
$\le 1-c$ for some $c>0$, for all large $L$. In fact $d/L$
stays in a compact subinterval of $(0,a-1)$. On bounded
$u/L$ the denominator stays away from zero after removing
the factor $2w$. For large $|u|/L$ the kernel is bounded by
$C L^{-1}\exp(-c'|u|/L)$, also for nearby complex parameters.
The same bounds for one derivative in $w/L$ on a smaller
neighborhood follow by Cauchy's formula. Integrating these
bounds proves holomorphy in operator norm and permits the
choice of a common thickness.

Thus $g=(1-S T_w)^{-1}f$ is holomorphic and uniformly bounded
there. The exit probability at zero in the original domain
is also the sum of a fixed term and a fixed hit operator applied
to $T_w g$. The latter operator, from the section $J$ to the
point zero, has norm $O(L^{-2})$. Indeed in the circular
domain reaching that section requires entering the quadrant
within distance $1/J$ of its corner. Squaring and the
half-plane Poisson formula give $O(J^{-2})$ uniformly for
$h\to H$, as in the [corner estimate](lem-end-split.md#a-scaled-corner).
Equivalently one may first map the squared corner into the
marked half-plane. The section there lies in a half-disk of
radius $O(J^{-2})$ and the pole stays in an interior compact
set. The smaller domains can only decrease the hit probability.


## Passing to second differences

Fix any sequence $h\to H$. For $E=A$ or $B$, set respectively
$e_A=0,\ e_B=\pi\gamma/12$ using the coefficient in L-END-SPLIT.
That proof, [before balance](lem-end-split.md#integrating-across-the-moving-arc),
gives $E_{j+1}(h)-E_j(h)=(e_E+o(1))/j^3$. This holds on every
compact range of $j/L>1$, uniformly by taking arbitrary sequences.
Fix $u_0\in(a,b)$. The holomorphic interpolants constructed above,

$$
L^2\big(E_{uL}(h)-E_{\lfloor u_0L\rfloor}(h)\big),
$$

are locally uniformly bounded near $[a,b]$. On real arguments
with $uL$ integral they converge to
$e_E(u_0^{-2}-u^{-2})/2$ by summation. The same holds everywhere
on the interval by Cauchy's derivative bound. Every convergent
subsequence on the complex neighborhood therefore has that same
limit by the identity theorem. Normal compactness and Cauchy's
formula give convergence of the first two derivatives, also on
slightly larger real intervals by starting with a larger range.
It follows that, at fixed tip $h$,

$$
E_{k+1}(h)-2E_k(h)+E_{k-1}(h)
             =\frac{-3e_E+o(1)}{k^4}. \tag{2}
$$

## The adjustment of the tip

Take the common tip in (2) to be the balanced $h_k$. We claim
the two neighbors can both be balanced by using the **same**
weights up to $o(k^{-4})$ in their value differences. Here are
details since the limiting weights alone need not be that accurate.

The imbalance of either neighbor at $h_k$ is $O(k^{-3})$ by
the first differences. Hence $|h_{k\pm1}-h_k|=O(k^{-3})$.
Indeed the [lower slope argument](lem-constant-evaluation.md#circular-quantities)
for $A$ holds uniformly here. At the short slit the upper exit
probability has a positive limiting linear coefficient in the
opened coordinate by [L-TIP](lem-tip-weights.md#the-weights-at-the-tip).
At the longer slit the probability from zero of hitting the
farther half of the newly exposed interval is bounded below by
a constant times the square root of its length. The same fixed
opened half-disk and interior Harnack chain work for all the
partitions, since their mesh tends to zero.

Use the two linear coefficients of $A$ and $1-B$ at the
opened tip of the middle domain at $h_k$. Let $\lambda_k$ be
the second divided by their sum. The analogous coefficients
at $h_k$ for either neighbor differ by $O(k^{-3})$.
Indeed each individual difference of the corresponding
probability functions has fixed sign by inclusion, vanishes
on the local slit and is $O(k^{-3})$ at zero. The reflected
Poisson and Harnack argument of
[L-EFFECTIVE-RESPONSE](lem-effective-response.md#rebalancing)
bounds the change of the linear coefficient by this order.

Moving either neighbor's tip a distance $v=O(k^{-3})$ changes
its two coefficients by $O(\sqrt v)$, uniformly. To see this,
on a fixed small semicircle in the opened coordinates compare
the two functions first at the same physical argument. Stopping
on the exposed segment bounds the difference by $O(\sqrt v)$
using the reflected linear expansion at the short slit. The
horizontal displacement by $v$ adds $O(v)$ by reflection away
from the tip. Apply the Poisson formula in the opened half-disk.
Finally the two linear expansions on the exposed interval have
relative errors $O(\sqrt v)$, so the actual ratio of integrated
changes in the [balance identity](lem-end-split.md#a-useful-balance-identity)
uses weight $\lambda_k+O(k^{-3/2})$. If the two tips agree we
can use $\lambda_k$ directly.

Multiplying this error by the $O(k^{-3})$ first differences
gives $O(k^{-9/2})$. Applying (2) and
$\lambda_k\to\lambda$ now proves (1) with
$d_0=(1-\lambda)\pi\gamma/12$. By Taylor expansion, for any
fixed smooth increasing function $G(s)$ the centered second
difference has coefficient $-3d_0G'(s_\infty)$ with an
$o(k^{-4})$ remainder. The quadratic Taylor errors are
$O(k^{-6})$. In particular this applies to $G(s)=\tan^2(\pi s)$.
