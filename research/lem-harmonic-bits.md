---
id: L-HARMONIC-BITS
status: proved
statement: "For a finite tree with m leaves or the circular lower boundary (m=1 in the size bound) and a dyadic logarithmic slit height H in [2⁻¹⁶,4], the harmonic measure at zero of any union of its open boundary arcs and slit banks has rational enclosures of width 2^(−p) in polynomial bit time in m, p and the bit length of H."
requires: [D-BALANCE, L-CUSP-COVER]
---

# A rational computation with exponential accuracy

[Fixed orders](main-fixed-order.md) · [D-BALANCE](def-balance.md) · [L-CUSP-COVER](lem-cusp-cover.md)

Use the logarithmic cylinder and the [cover](lem-cusp-cover.md)
with $P=2^{20}(m+p+\operatorname{bits}(H)+1)$, $p\ge1$.
For the circular lower arc use the [modified cover](lem-cusp-cover.md#the-circular-lower-boundary)
with $m=1$. The bit length counts the entire fixed-point representation.
Write $K=P^2$, $Y=200K$, $z_* = iY/2$. Give the selected pieces
datum one and the rest zero. Write $U$ for the lifted solution,
$u_0$ for its value at the disk origin. The origin corresponds
to infinite height. In particular

$$
|U-u_0|\le 10 e^{-\pi(Y/2-5)}\quad(y\ge Y/2)
$$

by the disk Poisson expansion, using the disk of radius
$e^{-5\pi}$ contained in every domain here.

We construct the approximation from a rational least-squares
problem. We prove its accuracy directly by an a posteriori
estimate on the **function**, so no lower bound on singular
values of a continuation operator is needed.

## Local unknowns and observations

Use unwrapped coordinates on each support, matching translates
when taking overlaps. In the patch with center $c_i$ and core
side $s_i$ take a real harmonic polynomial

$$
Q_i=a_{i0}+\sum_{j=1}^{K}
\big(a_{ij}\operatorname{Re} w^j+b_{ij}\operatorname{Im}w^j\big),
\qquad w=\frac{\zeta-c_i}{8s_i}.
$$

Include one more real unknown $u_*$. The true harmonic Taylor
polynomials and $u_0$ supply a comparison vector. Indeed the
disk of radius $2^{50}s_i$ from the cover has a continuation
bounded by two. The Poisson series gives coefficients bounded
by four in the displayed basis and error below $2^{-35K}$
on $|\zeta-c_i|\le 64s_i$.

Use the following rows $A X=b$, with one row for each sample.
A patch split by the slit is always tested on its own side
for the physical data. Its polynomial itself is defined on
the full square.

1. Whenever two open supports on their indicated sides meet
   in the open retained domain, require $Q_i=Q_j$ on the
   tensor grid of $K+1$ equally spaced coordinates in each
   direction on the **whole** closed support square of the
   smaller side. Include its edges. This square lies within
   $64s_l$ of either center $c_l$. The true continuations
   agree there by the open overlap and uniqueness on the
   intersection of disks.
2. Require the prescribed value on the portions of each
   physical boundary in the support and the value $u_*$ on
   its portion of $y=Y$. On a line segment take $2K+1$
   equally spaced samples. For a semicircle of base $[a,b]$,
   $l=b-a$, use the two halves
   $$
   x=a+\frac{l r^2}{1+r^2}\quad\text{or}\quad
   x=b-\frac{l r^2}{1+r^2},\qquad
   y=\frac{l r}{1+r^2},\qquad 0\le r\le1 .
   $$
   Take $2K+1$ equally spaced **parameter** samples per
   component. Use the closures of the portions, testing a
   singleton just once. No condition is imposed on artificial
   cusp or tip cuts.
3. At $z_*$ require $Q_i=u_*$ for every support containing
   the point.

The first and last rows use exact dyadic points or rational
subdivisions. For the boundary samples in step 2 round the
final coordinates to dyadics within $2^{-100K}$, keeping the
same right hand side. The parameter endpoints from square
edges require only quadratic roots. Even if a parameter
interval is extremely small, it suffices to approximate its
two endpoints in absolute error, take the indicated convex
combinations and evaluate the rational parametrization.
All comparisons and sample constructions have polynomial
bit cost by the [cover construction](lem-cusp-cover.md#counting-and-producing-the-cover).
In particular we do not need a lower bound on the length
of such an interval.

## Residual and coefficient control

There are at most $2^{2000}P^{100}$ rows and columns by the
support count, pairwise tests and at most a constant number
of pieces per arc per square. Write $s_{\min}=\min_i s_i
\ge2^{-150P}$. On the support and within the rounding distance
we have $|w|\le1/2$. Coefficients bounded by $M\ge1$ give
value at most $5M$ there and first derivatives bounded by
$10M/s_i$, by summing the geometric series. In particular
the comparison vector satisfies every row within $2^{-30K}$,
including the rounding errors and the two tests at high
altitude.

Minimize over all the unknowns

$$
\|AX-b\|_2^2+2^{-40K}\|X\|_2^2 .
$$

This amounts to a positive definite rational linear system
with coefficient matrix $A^\mathsf{T}A+2^{-40K}\mathrm{Id}$.
Every entry has polynomial bit size, even if denominators
are simply multiplied when forming a sum. Clearing denominators,
the minor bounds for fraction-free elimination give polynomial
bit time. By comparison with the true polynomials, the fitted
vector satisfies

$$
\|X\|_2\le 2^{4000}P^{200}<2^P,\qquad
\|AX-b\|_2\le 2^{-19K}.
$$

Thus the residual at every **exact** sample in step 2 is
below $2^{-18K}$ by the same derivative bound.

## Extending the observations to the full pieces

On a unit interval, the sum of absolute values of the
Lagrange basis polynomials at $d+1$ equidistant nodes is
at most $(2e)^d$. Indeed each numerator product is bounded
by one and the denominators have absolute values
$j!(d-j)!/d^d$. For derivatives multiply the bound by $d$
by differentiating the products. Rescaling preserves the
value bound and divides the derivative bound by interval
length.

On the tensor grids apply the estimate twice with $d=K$.
Everywhere in the common part of two active supports this
bounds the difference and both first derivatives by
$2^{-10K}$, even allowing the factor $K/s_{\min}$ for
derivatives. On a circle multiply $Q_i$ minus the datum by
$(1+r^2)^K$ to obtain a polynomial of degree at most $2K$.
The factor costs at most $2^K$ at the nodes and is at least
one elsewhere. Hence $2^K(2e)^{2K}2^{-18K}<2^{-10K}$ also
bounds the boundary error. The line and point tests have the
same bound.

## A global check by the maximum principle

On the retained region weight each polynomial by the product
of two bumps, one per coordinate, of the form

$$
\left(1-\frac{(x-\operatorname{Re}c_i)^2}{4s_i^2}\right)_+^3 .
$$

Restrict split patches to their indicated side. This causes
no internal edge since a support meeting the slit stays away
from its tip and base. Normalize by the sum to get weights
$\psi_i$. The closed cores give a lower bound $(3/4)^6$
on the sum up to the boundary, taking separate limits at the
banks. These weights are $C^2$ inside, with sums of absolute
first and second derivatives bounded by
$2^{2000}P^{60}s_{\min}^{-2}$ by the product and quotient
rules and the support count.

Set $V=\sum\psi_i Q_i$. Since $\sum\psi_i=1$, in computing
$\Delta V$ we may subtract the same active harmonic polynomial
from all the others locally at the point. Use the overlap
bounds on the remaining values and first derivatives.
Terms at the edge of a bump vanish through second order.
Consequently

$$
|V|\le2^{2P},\qquad |\Delta V|\le 2^{-6K}.
$$

On the physical boundary $|V-U|\le2^{-10K}$ except for the
discarded ends. On the top and at $z_*$, $|V-u_*|\le2^{-10K}$.
In the truncated domain the harmonic measure of the top
from $z_*$ is at most $1/2$ by comparison with $y/Y$.
That of the discarded ends is at most $2^{-10P}$ by
[L-CUSP-COVER](lem-cusp-cover.md#truncating-the-ends).
For the Laplacian error use the barrier $y(Y-y)/2$.
The maximum principle, or stopping at the first boundary
hit, therefore gives for $E=|u_*-u_0|$

$$
E\le 4\cdot2^{-9K}+\tfrac12 E
       +(2^{2P}+1)2^{-10P}+Y^2 2^{-6K}.
$$

This proves $E<2^{-p-1}$. The interval about the computed
rational $u_*$ of that radius is the required enclosure.
All exponents in the bit-cost estimates are absolute.
