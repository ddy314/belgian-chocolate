---
id: L-CLOSURE
status: proved
statement: "For every cap n≥1, F_n=(0,δ_n*) with 0<δ_n*<1. Its upper endpoint is the maximum for nonzero quasi-stable triples with separate degree bounds n,n,n+2 on x,y,z. Reversal exchanges the two gain signs in this enlarged class."
requires: [D-STABILIZATION]
---

# Compactness at the degree budget

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md)

Call a triple **relaxed** at cap $n$ if the three nonzero polynomials are
quasi-stable, satisfy the plant identity and have degrees at most
$n,n,n+2$, respectively. The separate bounds allow $\deg y>\deg x$.
This distinction matters both for limits and for reversal.

## From a relaxed triple to strict feasibility

Normalize $x(1)=1$. A real quasi-stable polynomial has coefficients of
one weak sign, by grouping conjugate factors. Thus $x,z$ have nonnegative
coefficients, since $z(1)=2(1-\delta)>0$. For $0<h<1$ set

$$
T=\frac{s+h}{1+hs},\qquad M=1+h^2-2\delta h,\qquad
\eta=\frac{\delta(1+h^2)-2h}{M}.
$$

Then $M>0$ and

$$
a_\eta\, M(1+hs)^n x(T)+b\,(1-h^2)(1+hs)^n y(T)
=(1+hs)^{n+2}z(T).
$$

Indeed $(1+hs)^2a_\delta(T)=M a_\eta(s)$ and
$(1+hs)^2b(T)=(1-h^2)b(s)$. The numerator of $\operatorname{Re}T$
over $|1+hs|^2$ is $h(1+|s|^2)+(1+h^2)\operatorname{Re}s$.
All three cleared polynomials are strictly Hurwitz. Each has the
full degree used for clearing, since the original polynomial is nonzero
at $1/h$. This accounts for missing leading coefficients. As $h$ runs
from zero to one, $\eta$ runs continuously from $\delta$ to $-1$.
Consequently $(0,\delta)\subset F_n$.

For example at $\delta=1/\sqrt2$, $x=s+\delta$, $y=\delta$ give
$z=s^3$, so all the suprema are positive.

## Compactness and the open endpoint

In the normalization above the coefficient sums of $x,z$ are $1$ and
$2(1-\delta)$. The coefficients of $y$ are bounded as well, by exact
division of $z-a_\delta x$ by the fixed monic $b$. Along a maximizing
sequence take a coefficientwise limit. A nonzero limit retains
quasi-stability by continuity of the zeros on bounded disks (or Rouché's
theorem). This allows degree loss.

If the limiting parameter were one, $z$ would vanish identically and
$(s-1)x=-(s+1)y$. This forces $y(1)=0$, impossible for a nonzero
polynomial with coefficients of one weak sign. The identity and $x(1)=1$
exclude $y=0$ here. Thus the parameter lies in $(0,1)$, $z(1)>0$,
and $y=0$ is again impossible since $a_\delta x$ has right half-plane
zeros. We obtain a relaxed maximum by the preceding perturbation.

At a strict witness put $j=\deg x$. We have $j\ge1$ since for constant
$x,y$ the linear coefficient of $z$ is negative. If $\deg z=j+2$,
increase $\delta$ slightly with $x,y$ fixed, using openness at fixed
degree. Otherwise $\deg y=j$. Keep $z$ fixed and, for $\eta$ near
$\delta$, add to $x$ the affine correction determined by

$$
x_\eta(\pm1)=z(\pm1)/a_\eta(\pm1).
$$

The correction tends to zero. Then $y_\eta=(z-a_\eta x_\eta)/b$ is a
polynomial of degree at most $j$ tending to $y$. Both degrees stay
$j$ and both polynomials stay strictly Hurwitz. This excludes a strict
witness at the upper endpoint even when several leading terms cancel.

## Reversal

The involution

$$
(x,y,z)\longmapsto
\big(s^n x(1/s),-s^n y(1/s),s^{n+2}z(1/s)\big)
$$

preserves the relaxed identity, since $a_\delta$ is reciprocal and $b$
is anti-reciprocal at degree two. Nonzero roots are inverted and missing
degrees give zeros at the origin. It exchanges gain signs.

The perturbation is the substitution of
[Charles and Boston](../docs/REFERENCES.md#cb), §6, cleared here at
the budget. The compactness and degree-loss arguments are local.
