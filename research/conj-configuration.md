---
id: Q-CONFIGURATION
status: proved
statement: "Even-cap version of Charles–Boston Conjecture 7.1: for every even n≥2, δ_n* is quasi-admissible at degree at most n via the factor family in Charles–Boston (5.2)–(5.4)."
requires: [D-STABILIZATION, L-CLOSURE, L-ODD-PART, D-FIBERS, T-SEGMENT-MAX, T-LIFT-EQUALITY]
---

# The Charles–Boston conjecture at every even cap

[Route](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md) · [D-FIBERS](def-three-fibers.md) · [T-SEGMENT-MAX](thm-segment-max.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Fix $n=2m\ge2$. At $\delta=\delta_n^*$ there is a triple of the
form in [Charles and Boston](../docs/REFERENCES.md#cb), (5.2)–(5.4),
with $\deg x=n$, $\deg y\le n-2$ and $\deg z=n+2$.

$$
\begin{aligned}
x(s)&=(s^2+2\delta s+1)\prod_i(s^2+A_i)^{j_i},\\
y(s)&=k\prod_i(s^2+B_i)^{m_i},\\
z(s)&=s^c\prod_i(s^2+C_i)^{\ell_i}.
\end{aligned}
$$

The displayed family allows nonnegative root parameters, nonzero
real $k$ and $c\ge0$ chosen to give $\deg z=\deg x+2$.
We obtain $k>0$, a positive even $c$ and strictly positive root
parameters. There are exactly $m-1$ distinct
parameters in the three lists combined, with no coincidences.
Multiplicities are positive integers and empty products are allowed.

## Proof

By [L-CLOSURE](lem-closure.md) take a relaxed maximum, orienting it
to positive gain. The [odd-part projection](lem-odd-part.md) and
[D-FIBERS](def-three-fibers.md) turn it into a maximizing rational
map of degree at most $m+1$. The passage to a segment records all
roots at infinity, even when the relaxed numerator has higher degree
than the denominator.

By [T-SEGMENT-MAX](thm-segment-max.md) the degree is exactly $m+1$,
the map has a zero at $1$ and a pole at $-1$, and precisely $m-1$
other distinct real points of the three fibers lie in the open
segment. The [inverse construction](def-three-fibers.md#why-the-endpoint-matters)
now gives monic $H,L$ of degrees $m-1,m+1$ and $K$ of degree at
most $m-1$, with $H(0)K(0)>0$ and $L(0)=0$.
Their roots off zero are the images of those interior points and
are strictly negative. Factoring

$$
x=a_\delta(-s)H(s^2),\qquad y=K(s^2),\qquad z=L(s^2)
$$

proves the assertion with actual properness. All smaller positive
parameters are strictly feasible by [L-CLOSURE](lem-closure.md).

## Strength and scope

[T-LIFT-EQUALITY](thm-lift-equality.md) further proves that **every**
relaxed maximum has this form up to a common scalar and possible
reversal. In particular all normalized limiting triples come from
a finite list. This does not require uniqueness of the best
multiplicity pattern.

Conjecture 7.1 says “for all $n$”. Both the displayed equations
and the §5 restriction on the number of exceptional roots have
[odd-cap counterexamples](fail-odd-display.md).
The [all-caps theorem](thm-all-caps.md) bounds the degree left
off the imaginary axis. The [odd root count](thm-odd-structure.md)
proves sharpness when the odd cap improves on the even one.
