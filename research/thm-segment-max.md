---
id: T-SEGMENT-MAX
status: proved
statement: "Every positive maximizing segment map at cap 2m has degree m+1, f(1)=0, f(−1)=∞, and exactly one critical point outside the three fibers, simple and in (1,∞). The maxima come from finitely many nonsingular square systems. The even thresholds increase strictly."
requires: [D-FIBERS, L-VARIATION, L-FACE, T-SMALL, Q-SIX, T-EIGHT]
---

# The extreme maps on the segment

[Structure](main-structure.md) · [D-FIBERS](def-three-fibers.md) · [L-VARIATION](lem-variation.md) · [L-FACE](lem-face.md) · [T-SMALL](thm-small.md) · [Q-SIX](conj-six.md) · [T-EIGHT](thm-eight.md)

Maximize $\alpha$ over the maps of [D-FIBERS](def-three-fibers.md)
with degree at most $m+1$. A maximum exists. Let $r$ count the critical
points outside the three fibers with multiplicity, and $e$ the number
of marked segment endpoints. By [L-VARIATION](lem-variation.md)
we have $r\le e-1\le1$.

## From cap eight onward

By [T-EIGHT](thm-eight.md) and nesting, $\alpha>4$. Let $b$ be the
rightmost finite point in the three fibers. On $(b,\infty)$ we have
$0<f<1$, with $f$ decreasing near infinity. There must be a critical
point on this ray. Otherwise $f$ decreases throughout it, $f(b)=1$,
and by local inversion the ray lies in the boundary of the outer
face. That face already has $-i\alpha$ as its unique boundary point
over one by [L-FACE](lem-face.md).

Hence $r=1$, $e=2$ and $b=1$. The critical point $c$ on the ray is
simple, so $f$ increases on $(1,c)$ and decreases on $(c,\infty)$.
This forces $f(1)=0$. On $(-\infty,-1)$ the map is negative with
negative derivative and no critical point, so $f(-1)=\infty$.
If its degree were less than $m+1$, the
[one-degree variation](lem-variation.md#adding-one-degree) would
increase $\alpha$ within the budget. Thus the degree is full.

## The three smaller caps

Use the converse of [D-FIBERS](def-three-fibers.md) at a maximum.
The positive projected triples are determined by
[T-SMALL](thm-small.md) and [Q-SIX](conj-six.md). In each of
the three cases $\deg H=m-1$, $\deg L=m+1$, $\deg K\le m-1$,
$L(0)=0$ and $H(0)K(0)>0$. Thus the degree is full and
$f(1)=0$, $f(-1)=\infty$. Since $f$ is positive on $(1,\infty)$
and tends to zero at both ends, it has a critical point there.
Again $r=1$ and this critical point is simple.

## Consequences for every cap

Adding one degree to any maximizing map now proves
$\delta_{2m}^*<\delta_{2m+2}^*$. The extra critical point $c>1$
also implies nonsingularity by [L-VARIATION](lem-variation.md#the-square-system).

More explicitly, for $d=m+1$ let $N$ be the number of distinct finite
real points in the three fibers. Their total multiplicity is $3d-3$.
Their contribution to the critical count is $2d-3$, so $N=d$.
Two of these points are fixed endpoints. In the $u$ coordinate the
$d-2=m-1$ remaining distinct points are strictly negative.
The multiplicities specify positive parameters in factors $u+A_i$,
$u+B_i$, $u+C_i$, counted once per distinct point. Along with
$\delta$ and the scale of $K$ these give $m+1$ unknowns for the
$m+1$ coefficients below the monic top term in $L=QH+(u-1)K$.

For a direct nonsingular system use $P,R$ and the marked positions
as in [L-VARIATION](lem-variation.md), with $\alpha$ unknown.
Enumerate the finitely many assignments of multiplicities, retaining
positive orientation, the two endpoints and one extra critical point
$c>1$. Every maximum occurs among the isolated solutions. This proves
finiteness of the candidates after these tests. It does not select a
particular row of the [published table](index-candidates.md) at higher
orders.
