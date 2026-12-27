---
id: L-VARIATION
status: proved
statement: "At a maximum of α for segment maps of bounded degree, let r count critical points outside the three fibers with multiplicity, and e count endpoints belonging to the fibers. Then r≤e−1. Every maximizing map is isolated at fixed multiplicities, and there are finitely many. If r=1 the degree can be increased by one to improve α strictly."
requires: [D-FIBERS]
---

# Varying a rational map with marked fibers

[Structure](main-structure.md) · [D-FIBERS](def-three-fibers.md)

Write $f=P/R$ of degree $d$ as in [D-FIBERS](def-three-fibers.md).
Use the $2d$ real coefficients of $P$ and of the monic $R$ below its
leading term. The infinitesimal change of $f$ is $W/R^2$ where

$$
W=\dot P R-P\dot R,\qquad \deg W\le2d-1.
$$

Every such real polynomial $W$ occurs uniquely. The kernel is zero
by coprimality and $\deg\dot R<d$, and dimensions agree.

## Local constraints

Mark each distinct finite real point $a$ in the three fibers. Let $k_a$
be its multiplicity as a root of the corresponding polynomial
$P,R-P$ or $R$. Hold the marked endpoints fixed and allow the other
points to move in the open segment. Preserving the multiplicities
imposes exactly the divisibility condition on the tangent space

$$
B\mid W,\qquad
B(t)=\prod_a(t-a)^{k_a-1}
\prod_{a\in\{-1,1\}\ \mathrm{marked}}(t-a).
$$

Here and below these constraints define smooth local families. For a
moving root of multiplicity $k$, set derivatives of orders $0,\ldots,k-1$
equal to zero using its position as an extra variable. The last equation
determines the velocity of the position since the $k$th derivative is
nonzero. The first $k-1$ linearizations require vanishing jets of the
coefficient variation. A fixed root requires all $k$ jets. Passing to
$W$ multiplies these jets by a unit, as is seen modulo the corresponding
fiber polynomial, also for $R=0$. Jets at distinct points are independent
by polynomial division modulo $B$ whenever $\deg B\le2d$.
Thus the implicit function theorem applies. Small variations keep
the distinct interior points inside the segment and retain the sign
at infinity.

The polynomial $P'R-PR'$ has degree $2d-2$ since $\deg P=d-1$.
It counts every finite critical point with multiplicity, including
multiple poles. Infinity and the two nonreal one-points are simple.
Consequently

$$
\deg B=2d-2-r+e,\qquad \dim\{W:B\mid W\}=2+r-e. \tag{1}
$$

## Moving the nonreal pair

If the dimension in (1) is at least two, $B$ and $tB$ give arbitrary
complex values of $W(i\alpha)$ over the reals. Equivalently the
two real equations $(R-P)(i\beta)=0$ have full rank in the remaining
coefficient directions at $\beta=\alpha$. By the implicit function
theorem one can prescribe $\beta$ slightly larger. Conjugacy supplies
the other root. All roots have been accounted for by degree, so this
contradicts maximality. Thus $r\le e-1\le1$. In particular, if there
is a critical point outside the three fibers it is real and simple.

At fixed $\alpha$ even a one-dimensional tangent space is killed by
the nonreal equation since $B(i\alpha)\ne0$. Keeping the marked
positions as variables, the real polynomial equations have full column
rank at each maximum. There are only finitely many such solutions.
Indeed some square subsystem has invertible Jacobian there, so the
solution is an isolated point even over the complex numbers. A polynomial
system has only finitely many isolated complex points by finite
irreducible decomposition. There are finitely many choices of subsystem,
degree, multiplicities and endpoint assignments. This argument also
works with $\alpha$ as an unknown when the corresponding square
Jacobian is invertible, as checked below.

## Adding one degree

Suppose $r=1$, so $e=2$ and $\deg B=2d-1$. Choose a point $b$ in the
open segment outside the fibers. Start with the unreduced pair
$((t-b)P,(t-b)R)$ of degree $d+1$. Keep all old marks with the same
multiplicities, including both fixed endpoints. Do not constrain the
three extra simple roots at $b$.

For variations $U,V$ of this numerator and denominator, each of degree
at most $d$, the polynomial $UR-PV$ ranges over all degrees through
$2d$. The kernel is the line spanned by $(P,R)$. At each old mark
and at $i\alpha$ the extra factor $t-b$ is a unit. Thus the same jet
argument applies, with $B,tB$ still available after imposing the real
marks. Move the nonreal pair to $\pm i\beta$ with $\beta>\alpha$.
In each of the three fiber polynomials the one remaining root is real
and near $b$ by simplicity. Any cancellation there would give an
improvement at degree at most $d$, impossible. This proves strict
improvement at degree $d+1$.

## The square system

When $r=1$, let $c$ be the extra critical point. The critical
polynomial is a nonzero multiple of $B(t)(t-c)/(t^2-1)$.
For $W=B$ the velocity of the nonreal one-point is

$$
-\frac{W(i\alpha)}{(P'R-PR')(i\alpha)}
=\text{a nonzero real multiple of }\frac{-1-\alpha^2}{i\alpha-c}.
$$

If $c\ne0$ this velocity has nonzero real part, so it cannot equal
$i\dot\alpha$. The full system with $\alpha$ variable is then
nonsingular. Indeed there is one free coefficient direction before the
two real one-point equations, and $\alpha$ supplies one more variable.
This gives a finite collection of isolated algebraic candidates when
$c\ne0$, by the same square-system argument. These variation arguments
are local deductions.
