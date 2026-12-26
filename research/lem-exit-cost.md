---
id: L-EXIT-COST
status: proved
statement: "If P has m intervals, then c/m ≤ s(∞)−s(P) ≤ C Σ_{I∈P}|I|²/(|I|+dist(I,{0,1})), for constants c,C>0 independent of P."
requires: [D-BALANCE]
---

# Comparing the exit probabilities

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md)

Fix the tip $h=h_\infty$ of the balanced circular domain. In this
proof the tip never moves. Let $U$ be either of the two harmonic
functions in $\Omega(\infty,h)$ giving the probability of exiting
on $C$ or on the slit. Thus $U(0)=s(\infty)$. Let $\mu$ be the
exit distribution from zero in $\Omega(P,h)$ and let $X_P$ denote
$A_P(h)$ or $B_P(h)$, respectively. By stopping at the smaller
boundary,

$$
s(\infty)-X_P=\int_{L_P} U(w)\,d\mu(w). \tag{1}
$$

The unchanged boundary parts cancel, and there are only finitely
many endpoints. By [balance](def-balance.md#balance-and-comparison)
$s(P)$ lies between the two choices of $X_P$. It suffices to bound
**both** integrals, with no estimate of the change of tip.

## A boundary disk estimate

For any point $z$ on the unit circle and any $r>0$,

$$
\mu\{w:|w-z|\le r\}\le C_1 r. \tag{2}
$$

For small $r$, take the Poisson integral in the unit disk of the
indicator of the arc of angular radius $6r$ around $z$. It is
$O(r)$ at zero and bounded below by an absolute positive constant
in the disk within distance $r$ of $z$. Indeed $1-|w|\le r$ there,
and the arc covers at least the angular interval of radius $1-|w|$
about $w/|w|$. On that interval the Poisson kernel is at least
$1/(4(1-|w|))$. Stop this bounded harmonic function at the first
exit from the smaller domain. For large $r$ enlarge the constant.

## Upper bound

Over $I=[a,b]$ of length $\ell$ the lower curve is
$w=-e^{\pi ix-\pi y}$ with $y=\sqrt{(x-a)(b-x)}\le\ell/2$.
It lies in a disk of radius $O(\ell)$ about $-e^{\pi ia}$, so its
$\mu$-mass is $O(\ell)$ by (2). Put $d=\operatorname{dist}(I,\{0,1\})$.
On that curve,

$$
U(w)\le C_2\frac{\ell}{\ell+d}.
$$

For $\ell$ at least a fixed small multiple of $d$ this follows
from $U\le1$. Otherwise the point $-e^{\pi ix}$ is at distance
at least $2d$ from the real axis. Near it $U$ vanishes on the lower
unit arc. Harmonic reflection in that circle gives a bounded harmonic
extension to a disk of radius comparable to $d$, since the upper
arc and slit are in the closed upper half-plane. The interior gradient
estimate gives $|\nabla U|=O(1/d)$ on the concentric disk of half
the radius. The radial distance to $w$ is at most $\pi\ell/2$,
giving the bound. Summing proves the upper estimate in (1).

## Lower bound

There is an absolute $\eta>0$ such that the part of $L_P$ with
$1/3\le x\le2/3$ has mass at least $\eta$, uniformly in $P$.
For instance, take a thin tube about the straight segment from
zero to $-2i$. Every lower curve has radius at least $e^{-\pi/2}$.
Choose the tube thin enough to avoid $C$ and the fixed slit, and to
meet every lower curve only in the indicated angles. Brownian motion
has positive probability of traversing this tube to outside the disk
before leaving the tube, independently of $P$. Equivalently use the
positive harmonic measure of its far end in a thin rectangle
containing zero.

On this angular range $U(w)\ge c_1(1-|w|)$ for both functions.
Indeed one can place an interior disk of uniform small radius tangent
to the unit circle at each of these angles. The centers lie in a
compact subset of the domain where $U$ has positive minimum.
Harnack's inequality along the radius gives the bound near tangency.
Away from the circle use compactness and positivity down to radius
$e^{-\pi/2}$.

If $1-|w|\le\epsilon\le1/2$ then $y\le 2\epsilon/\pi$.
Since $\min(x-a,b-x)\le y$, such points are within $O(\epsilon)$
of one of the $m+1$ unit-circle partition vertices. By (2) their
total mass is $O((m+1)\epsilon)$. Taking $\epsilon=c_2/m$ for
a sufficiently small fixed $c_2>0$ leaves mass at least $\eta/2$
in the middle range at depth at least $\epsilon$. This proves the
lower estimate in (1) and hence the claim.
