---
id: T-ALL-CAPS
status: proved
statement: "For every n≥1 there is a quasi-admissible triple at δ_n* with deg x=n and at most n strictly left-half-plane roots in total across x,y,z, counted with multiplicity. Its imaginary-axis factors and degree losses can be chosen so the remaining coefficient system has a one-dimensional kernel. An algebraic witness exists."
requires: [D-STABILIZATION, L-CLOSURE]
---

# An all-caps version with a bound on the remaining factors

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md)

The displayed Charles–Boston family has even denominator degree.
Here is a different assertion valid for **every** cap. It gives
a proper witness at the endpoint and an upper bound on the combined
degree of the strictly Hurwitz factors. At cap five the
[explicit construction](thm-five.md) uses a cubic and a quadratic.

## Fixing the boundary factors

Among [relaxed maxima](lem-closure.md) choose one minimizing the
total number $k$ of roots strictly in the left half-plane across
the three polynomials. Count multiplicities. At the separate budgets
$n,n,n+2$, missing leading coefficients count as roots at infinity,
on the boundary. Thus we maximize the total number of boundary roots.

For each polynomial fix its degree and its full monic imaginary-axis
factor, a power of $s$ times a product of powers of $s^2+\beta$,
$\beta>0$. For example write $x=B_x X$ with $\deg X=k_x$, and
similarly for $y,z$. The residual polynomials have all roots strictly
in the left half-plane and $k_x+k_y+k_z=k$. For these fixed data
consider the linear map

$$
(X,Y,Z)\longmapsto a_\delta B_x X+bB_y Y-B_z Z
$$

on coefficient spaces of degrees at most $k_x,k_y,k_z$, with
codomain of degree at most $n+2$. It has $k+3$ columns and $n+3$
rows.

## Kernel and count

The kernel has dimension one. Otherwise normalize $x(1)=1$ and
choose a nonconstant affine line of solutions preserving this
normalization. Near the given point the residual polynomials retain
their degrees and strict stability. This open interval cannot extend
indefinitely since the normalized relaxed set is bounded by
[L-CLOSURE](lem-closure.md). At a finite endpoint the limit is still
relaxed. In particular $x,z$ are nonzero by evaluation at one, and
$y=0$ would force a right half-plane zero of $z$. All the fixed
boundary factors persist. At least one residual polynomial must lose
degree or acquire an imaginary-axis zero, contradicting minimality
of $k$.

The map has rank $k+2$. If it were onto, hold $x(1)=1$ and solve
the resulting nonsingular linear system also for slightly larger
$\delta$. Its solutions remain strictly stable in the residual
factors by continuity. This contradicts the relaxed maximum.
Consequently $k+2<n+3$, giving $k\le n$. In particular at least
$2n+2$ of the $3n+2$ roots in the budgets lie on the boundary.

## Properness and algebraicity

First orient to positive gain by reversal. The strict root count is
unchanged. If $x(0)=0$, then $z(0)=x(0)-y(0)$ and nonnegativity
force a common factor $s$. Divide out common powers of $s$ until
$x(0)>0$. Reverse at the **original** budgets if $\deg x<n$.
The denominator now has degree $n$, so properness holds. The
strict root count stays minimal throughout, so the kernel conclusion
applies to the final triple too.

Finally the finitely many degree and multiplicity choices give
semialgebraic conditions over the rationals. Strict residual stability
can for example be expressed by factoring into real linear and quadratic
factors with positive coefficients and allowing either overall sign.
The plant equation and the comparisons are polynomial. By real
quantifier elimination the endpoint is algebraic, since a singleton
definable over the rationals is algebraic. The same real closed field
principle gives a witness over the real algebraic numbers with the
stated properties. No elimination computation is needed for the proof.

The rank argument bounds the number of strictly stable roots. It
does not prescribe their locations or assert that each choice of
multiplicities has only finitely many solutions. For even caps the
[stronger classification](thm-lift-equality.md) leaves just the two
roots of $a_\delta(-s)$. At odd caps [T-ODD-STRUCTURE](thm-odd-structure.md)
gives a matching lower bound $k\ge n$ for every primitive triple.
In particular the bound above is sharp whenever the odd threshold
improves on the preceding one. For those caps
[L-BOUNDARY-RANK](lem-boundary-rank.md) gives one determinant equation
and one stationary equation per positive root parameter.
