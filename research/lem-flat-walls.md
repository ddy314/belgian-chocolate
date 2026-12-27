---
id: L-FLAT-WALLS
status: proved
statement: "In a flat minimum at a small denominator p with one or two long incident branches, the terminal adjacent denominator divided by p equals (1/2)^(1/3)p^(−4/3)+O(p^(−1/3)) for one side, or (π²/24)^(1/3)p^(−4/3)+O(p^(−1/3)) on each of two joined sides. The constants are uniform in the opposite endpoints as specified below."
requires: [L-CONTACT-COST, D-FLAT, D-CELL, L-PINNED-ARMS]
---

# Integer wall estimates from reversible paths

[Order and accuracy](main-asymptotic.md) · [L-CONTACT-COST](lem-contact-cost.md) · [D-FLAT](def-flat-capacity.md) · [D-CELL](def-cell-energy.md) · [L-PINNED-ARMS](lem-pinned-arms.md)

Use unit leaf price and multiplier one on the flat capacity.
At the vertex of denominator $p$ consider either an outside
endpoint of the base cell or a prescribed interior vertex
separating the two children. Include the latter in the row
by forcing its split. On every side under consideration
assume the initial other denominator is at most
$\eta p^{-1/3}$ for a sufficiently small absolute $\eta$.
For an endpoint this is the opposite denominator of the
root interval. For a prescribed interior split it is
automatically at most $p$. We let $p$ tend to zero.

Write $k_i$ for the last adjacent denominator divided by $p$
on side $i$, a variable on a fixed translate of the integers.
The assertion is
$$
 k_i=d^{1/3}p^{-4/3}+O(p^{-1/3}),\qquad
 d=\begin{cases}
 1/2&\text{at an outside endpoint},\\
 \pi^2/24&\text{at an interior split}.
 \end{cases}                                                \tag{1}
$$
The proof gives a marginal estimate stronger than the value
estimate in the contact calculation.

## A finite reversible measure

For a finite collection of obstacles within $|\xi|<T$ use
Brownian paths in the half-plane killed on the real line.
Use initial area density
$$
 h(r e^{i\theta})=\mathbf1_{T<r<2T}\sin\theta.
$$
Integrate over terminal times $t>0$, weighting each path up
to $t$ by $h(B_t)\,dt$, taking weight zero after killing.
This measure is finite by local integrability of the
half-plane Green kernel. It is invariant under path reversal:
for each fixed $t$ this follows from the symmetry of the
killed transition density and the same density factor at
both ends. The assertion on entire paths follows from
finite-dimensional distributions and continuity.

Up to a single positive constant, the mass hitting any
union $K$ of the given obstacles equals $C(K)$.
Indeed the expected integrated terminal weight at $\xi$
inside radius $T$ is exactly a constant times
$\operatorname{Im}\xi$. Integrate the Green function,
a fixed multiple of $\log|(\xi-\bar z)/(\xi-z)|$,
against $h(z)$, or expand in angular sines: only the
first mode survives. Hence by stopping at the first hit
the integral from an initial point $z$ is that same
constant times $V_K(z)$. In the exterior the first angular
sine coefficient of $V_K$ is $C(K)/r$, by harmonicity,
odd reflection and [the far field](def-flat-capacity.md#far-field-and-continuity).
Integration of the initial density proves the assertion.
Divide the path measure by the common constant. In particular
differences of hit events for nested hulls have exactly the
corresponding capacity differences.

## Shrinking one incident disk

Let $A\asymp p^{-2/3}$ denote the length of an incident disk,
$A'=(1-\rho)A$ with the same endpoint at the vertex, and let
a nonincident disk of length $l$ have midpoint at distance $b$
from that vertex. Suppose its interior is disjoint from the
old disk and the row has the two mesh bounds of L-CONTACT-COST.
We claim
$$
 \operatorname{mass}(\text{hit }A,\ \text{miss }A',
                              \ \text{hit }l)
       \ll \rho A^2 l^2/b^2 .                               \tag{2}
$$
This holds even for a disk adjacent to the shrinking end.

Indeed by reversal it suffices to bound paths hitting $l$
and subsequently $A$, missing $A'$ from then on. At the hit
of $l$ the ratio of this restricted future mass to the
unrestricted one is
$$
 \frac{V_A(\xi)-V_{A'}(\xi)}{\operatorname{Im}\xi}.
$$
Here we have dropped any condition on the path before the
hit of $l$. Put the vertex at zero with $A$ on the right.
For $0<r\le A$ the corresponding ratio for a hit of $r$
is $(r/2)^2/|\xi-r/2|^2$ by D-FLAT. Throughout this range
$|\xi-r/2|\gg|\xi|$, since $\xi$ lies outside the disk on
$[0,A]$ and thus outside the disk on $[0,r]$.
Also $|\xi|\gg b$. For the latter assertion, near the
vertex $l\le(4pb)^2$ by the determinant bound in (3) of
L-CONTACT-COST, so $l/b\ll p^2 b$ up to $b=1/p$.
Beyond this range $l\ll1+(pb)^{2/3}$ by the leaf weight,
again $o(b)$ uniformly. For $b\ge A/4$ differentiation
in $r$ bounds the difference of the two ratios by
$O(\rho A^2/b^2)$. For $b<A/4$ use
$|\xi-r/2|\ge r/2$ for $r\asymp A$ for an $O(\rho)$
bound, or the trivial bound one if $\rho\ge1/2$.
Multiplication by the hit mass $l^2/4$ proves (2).

Summing (2) using
[the mass estimate](lem-contact-cost.md#contacts-and-all-the-other-disks)
gives $O(\rho p^{-1/3})$ since $\sum l^2/b^2\ll p$.
In a single forward step of the incident branch
$\rho\asymp p^{4/3}$. The new side leaf has length
$O(p^{2/3})$, so its entire capacity is $O(p^{4/3})$.
Consequently the change of capacity differs by $O(p)$
from that of the incident disk, or the two incident disks
together. To check this in the two-sided case, first omit
the new side leaf. The error event requires a hit change
on the moving side, a miss on the opposite incident disk
and at least one nonincident hit. Dropping the miss gives
the estimate just proved. A backward step uses the same
comparison starting at the longer disk.

## The first differences select the wall positions

By the two mesh bounds at a leaf and its parent,
$k_i\asymp N=p^{-4/3}$. For the single endpoint the
assumption on the initial other denominator guarantees
that one has passed the stop in
[L-CONTACT-COST](lem-contact-cost.md#optimizing-the-two-incident-lengths).
That calculation, with one side omitted in the endpoint
case, applies uniformly. Put $u_i=k_i/N$.
Up to an additive constant and error $O(p^{-1/3})$ the
objective is $N\mathcal H(u)$ where
$$
 \mathcal H(u)=
 \begin{cases}
 u+1/(4u^2),&\text{one side},\\
 u_1+u_2+C(1/u_1,1/u_2),&\text{two sides}.
 \end{cases}
$$
The unique minimum is at all coordinates $d^{1/3}$.
Its Hessian is positive definite by the
[quadratic bound](lem-pinned-arms.md#lower-and-upper-quadratic-bounds)
or directly in one dimension. The touching capacity is
smooth in the positive lengths by the same formula.
Comparison with rounded minimizing positions first shows
that $u$ converges uniformly to this point. Both unit
steps in each coordinate are allowed, with no side
subdivisions past the stop by the small lengths there.
By (2) and its summed version just proved, their objective
changes are
$$
 \pm\partial_i\mathcal H(u)+O(N^{-1}+p).
$$
Both are nonnegative. The lower Hessian bound near the
minimum gives $|u_i-d^{1/3}|\ll p$, proving (1).
