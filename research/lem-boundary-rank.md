---
id: L-BOUNDARY-RANK
status: proved
statement: "At a relaxed maximum with no common polynomial factor and at least one degree budget met, the three strictly Hurwitz factors have total degree k≤n. For the fixed boundary factors the coefficient matrix has a one-dimensional kernel. If k=n its determinant vanishes and is stationary in every distinct positive imaginary-root parameter."
requires: [D-STABILIZATION, L-CLOSURE]
---

# A rank bound from the cross product

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [Odd caps](thm-odd-structure.md)

Call a [relaxed triple](lem-closure.md) **primitive at its cap** if
the three polynomials have no nonconstant common divisor and at
least one of the degree budgets $n,n,n+2$ is met. This includes the
condition at infinity. Reversal at the cap preserves primitivity.

Write $x=B_x X$, $y=B_y Y$, $z=B_z Z$, where each $B_i$ is the
full monic factor on the imaginary axis. The degrees $k_x,k_y,k_z$
of $X,Y,Z$ count the strictly left-half-plane roots with multiplicity.
Put $k=k_x+k_y+k_z$. Fix the $B_i$ and consider the row

$$
A=(a_\delta B_x,\ b B_y,\ -B_z)
$$

acting by polynomial multiplication on columns of degrees at most
$k_x,k_y,k_z$. Its coefficient matrix $M$ has $n+3$ rows and
$k+3$ columns. Write $v=(X,Y,Z)^t$. Both $A$ and $v$ have entries
of gcd one, up to constants. For $A$, any common zero would be a
zero of $B_z$, where neither $a_\delta$ nor $b$ vanishes.

## The kernel for any primitive triple

For any $w$ in the kernel, the cross product $v\times w$ is
proportional to $A^t$ over $\mathbb R(s)$, since both columns
annihilate $A$. The multiplier $p$ is a polynomial by the gcd for
$A$. If the $i$th budget is met, then $\deg A_i=n+2-k_i$ and the
$i$th cross product entry has degree at most $k-k_i$. Hence

$$
\deg p\le k-n-2 .
$$

The linear map $w\mapsto p$ has kernel exactly the constant
multiples of $v$. In fact a rational multiple of $v$ with polynomial
entries is a polynomial multiple by the other gcd, and the degree
bounds force that multiplier to be constant. Thus

$$
\dim\ker M\le 1+\max(0,k-n-1).
$$

For $k\le n+1$ the kernel is exactly one-dimensional. For
$k\ge n+1$ the matrix has full row rank by subtracting this bound
from its number of columns.

## At a maximum

If $M$ has full row rank, choose an invertible block of $n+3$
columns. Keep the other coordinates of $v$ fixed and solve for the
chosen ones at slightly larger $\delta$. This gives a nearby
nonzero solution. The residual degrees and strict Hurwitz property
persist by openness. This contradicts maximality by
[L-CLOSURE](lem-closure.md), proving $k\le n$.

When $k=n$ put $F=\det M$. Its entries depend polynomially on
$\delta$ and on the distinct positive parameters $\gamma$ of
factors $s^2+\gamma$ in the $B_i$, keeping their multiplicities.
At the maximum $F=0$ and

$$
\partial_\gamma F=0\qquad\text{for every such }\gamma.
$$

Otherwise the implicit function theorem solves $F=0$ by moving
that parameter at slightly larger $\delta$. The rank remains
$n+2$ because a minor of that size stays nonzero. A kernel vector
can therefore be chosen continuously through $v$, giving the same
contradiction. The test requires no assumption on $\partial_\delta F$.

This bound applies to **each** primitive maximum. The
[all-caps existence proof](thm-all-caps.md) also handles triples
with common factors by choosing one with minimal strict root count.
