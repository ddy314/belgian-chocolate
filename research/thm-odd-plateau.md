---
id: T-PLATEAU
status: proved
statement: "For all sufficiently large m the equality δ₂ₘ₊₁*=δ₂ₘ* holds. More precisely an improvement at m≥4 forces a tree P with m+1 leaves satisfying s(P)−s_m>10⁻¹²/((m+2)α₂ₘ₊₂⁴), where s_m=arcsin(δ₂ₘ*)/π and αₙ=δₙ*/√(1−δₙ*²)."
requires: [L-CLOSURE, T-TREE, L-SUPERLEVEL, L-COMPONENT-DOMAIN, L-PENCIL, L-INCLUSION, L-REAL-COLLAR, T-CONSTANT]
---

# Odd orders eventually tie the preceding even order

[Structure](main-structure.md) · [Order and accuracy](main-asymptotic.md) · [L-CLOSURE](lem-closure.md) · [T-TREE](thm-tree.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [L-COMPONENT-DOMAIN](lem-component-domain.md) · [L-PENCIL](lem-parity-pencil.md) · [L-INCLUSION](lem-inclusion-motion.md) · [L-REAL-COLLAR](lem-real-collar.md) · [T-CONSTANT](thm-leading-constant.md)

Put $s_m=\arcsin(\delta_{2m}^*)/\pi$ and
$\alpha_n=\delta_n^*/\sqrt{1-(\delta_n^*)^2}$.
For $m\ge4$ an improvement $\delta_{2m+1}^*>\delta_{2m}^*$
requires

$$
s_{m+1}-s_m>\frac{10^{-12}}{(m+2)\alpha_{2m+2}^4}. \tag{1}
$$

We prove a slightly stronger condition for the individual tree
of any improving witness. The numerical factor serves to make
the test unambiguous. It is not intended to locate the last
improving order.

## Opposite signs versus a common side

Take a relaxed triple at $\delta>\delta_{2m}^*$. Put $d=m+2$,
$\alpha=\delta/\sqrt{1-\delta^2}$ and $s=\arctan(\alpha)/\pi$.
The two projections $f_0,f_1$ of [L-PENCIL](lem-parity-pencil.md)
belong to one tree $P$ with $d-1$ leaves.
We claim

$$
s(P)-s>\frac{10^{-12}}{d\alpha^4}. \tag{2}
$$

Otherwise use the two inclusions $\Phi_j$ of
[L-INCLUSION](lem-inclusion-motion.md). In the common half-plane
there is a real rational $F$ of degree $d$ with real poles and
critical points and $f_j=F\circ\Phi_j$ by the
[component construction](lem-component-domain.md#comparing-with-a-larger-tree-domain).
Apply [L-REAL-COLLAR](lem-real-collar.md) to $F$, specifying its
$d$ finite real fiber marks, including the two endpoints.

Outside a set of length less than $3/20$ in $[-1,1]$, both
$\Phi_j(t)$ belong to the same disk of injectivity about $t$,
free of those marks. We ignore finitely many exceptional boundary
points throughout. Since the values $f_j(t)$ are real, both images
are real. They belong to the **same** interval between adjacent
marks of $F$. Thus they land on the same exterior lower side.
By the [boundary correspondence](lem-component-domain.md#the-exterior-and-the-slit),
$t$ lies in the gap between the corresponding consecutive runs
for each projected map.

The number of real zeros to the right of this gap, counted with
multiplicity, is fixed by the ordered run list of
[L-SUPERLEVEL](lem-superlevel-tree.md). The two numerator
polynomials have positive leading coefficients, so they agree
in sign at $t$. This contradicts the sign disagreement on a
set of length at least $\pi/4$ in
[L-PENCIL](lem-parity-pencil.md#an-exact-sign-displacement).
This proves (2).

By the [tree formula](thm-tree.md), $s(P)\le s_{m+1}$.
Since $s>s_m$ and $\alpha\le\alpha_{2m+2}$, (2) gives the
asserted individual-tree test and (1).

## Consequence for the full sequence

By [the leading constant](thm-leading-constant.md#from-prices-to-a-fixed-budget)
there is a fixed $b>0$ with

$$
s_\infty-s_m=b/m+o(1/m).
$$

Subtracting at consecutive indices gives
$m(s_{m+1}-s_m)\to0$. Meanwhile $\alpha_{2m+2}$ stays bounded
because $\delta^*=\sin(\pi s_\infty)<1$. Hence (1) fails for
every sufficiently large $m$. Nesting gives the equality

$$
\boxed{\delta_{2m+1}^*=\delta_{2m}^*\quad\text{eventually}.}
$$

In particular the conjectural strict increase at **every**
odd step fails, despite the strict increases at the first four
odd orders. For the strict feasibility sets the equality is
literal by [L-CLOSURE](lem-closure.md). In particular all sufficiently
large values of the least sufficient order are even.

This proof supplies a test at any given pair of even orders.
It gives no monotonicity of the scaled differences in (1).
The [sharp onset at nine](thm-parity.md) follows from a
separate argument with finite certificates.
