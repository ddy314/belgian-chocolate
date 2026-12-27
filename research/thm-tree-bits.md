---
id: T-TREE-BITS
status: proved
statement: "For any given m-leaf tree P, s(P), sin(πs(P)), the segment positions of its vertices and all coefficients of the associated relaxed triple normalized by x(1)=1 can be enclosed to width 2^(−p) in deterministic bit time polynomial in m and p."
requires: [D-BALANCE, L-EVALUATE, L-CUSP-COVER, L-HARMONIC-BITS, L-SPLIT-UPPER, T-TREE, T-TREE-FACTORS, D-FIBERS, L-ODD-PART]
---

# Evaluating a tree and its controller to any number of bits

[Fixed orders](main-fixed-order.md) · [D-BALANCE](def-balance.md) · [L-EVALUATE](lem-harmonic-evaluation.md) · [L-CUSP-COVER](lem-cusp-cover.md) · [L-HARMONIC-BITS](lem-harmonic-bits.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [D-FIBERS](def-three-fibers.md) · [L-ODD-PART](lem-odd-part.md)

For one tree the only scalar search we need is for the
[balanced tip](def-balance.md#balance-and-comparison).
All other parameters come from harmonic measures. In particular
we can handle trees whose interior vertices are very close to
one another or to an endpoint.

## Bisection without an inverse modulus

Write $h=e^{-\pi H}$ and bisect in $H$. The interval
$[2^{-16},4]$ contains every balancing height in its interior by
[L-EVALUATE](lem-harmonic-evaluation.md#a-uniform-range-and-modulus-for-the-tip).
At every dyadic midpoint enclose $A_P,B_P$ to width
$\eta=2^{-j}$ by [L-HARMONIC-BITS](lem-harmonic-bits.md).
If the intervals are disjoint the direction is known since
$A_P-B_P$ decreases in $H$. If they intersect, stop.
The true difference is then at most $2\eta$ in magnitude.

At any height, the change in the probability of **any union
of outer arcs** in going to balance is at most
$|B_P(H)-s(P)|\le|A_P(H)-B_P(H)|$, writing the functions here
in the height variable. Indeed every outer component probability
changes in the same direction and their sum is $1-B_P$.
Thus stopping on an undecided sign suffices even for recovering
all the individual positions.

We can also stop after $2j+40$ bisections. Two heights at
distance $r$ affect the exit on an outer component only for
paths reaching distance $r$ from the longer slit tip before
exit in the logarithmic coordinate. As in the
[tip bound](lem-cusp-cover.md#truncating-the-ends), the cut
of length $2^{-18}$ gives probability at most $10\sqrt{2^{18}r}$
for paths from infinite height. One may first start at finite
large height and take the limit. This gives error below $\eta$
in all the outer measures for the final bracket. Including
evaluation, an absolute error $3\eta$ suffices in both stopping
cases. The input lengths and number of calls are polynomial in
$m,j$.

## Marking the real line

For a vertex $v$ use the cumulative harmonic measure $M_v$
of the upper arc followed by the lower arcs from vertex one
to $v$ in decreasing vertex order. By the
[boundary correspondence](thm-tree.md#from-a-tree-to-a-rational-map),
this is the measure of $(-\infty,t_v)$ seen from $-i\alpha$.
Therefore

$$
\delta=\sin(\pi s(P)),\qquad
\alpha=\tan(\pi s(P)),\qquad
t_v=\alpha\tan\big(\pi(M_v-1/2)\big).
$$

Use the exact endpoint coordinates $-1,1$. All the angles
are uniformly separated from tangent poles since
$1/3\le s(P)\le s_\infty$, $s(P)\le M_v\le1-s(P)$ and
$\tan(\pi s_\infty)\le 2^{14}$ by
[L-SPLIT-UPPER](lem-split-upper.md#an-effective-range).
The values and derivatives here are bounded by absolute
constants. Ordinary rational Taylor bounds on sine and cosine
and the arctangent series at $1/2,1/3$ for $\pi/4$ give
the indicated precision in polynomial bit time.

## Well-conditioned reconstruction in the segment coordinate

Let $d=m+1$. Take $R,S$ monic from the pole and real one-point
lists with the [prescribed multiplicities](thm-tree-factors.md#the-rule).
At $m=1$ use $R=(t+1)^2$, $S=1$. Form the numerator
$P_0=R-(t^2+\alpha^2)S$, of degree $d-1$. Apply the
[inverse formulas](def-three-fibers.md#equivalence)

$$
L=(u-1)^dR(t),\quad K=(u-1)^{d-1}P_0(t),\quad
H_0=(1+\alpha^2)(u-1)^{d-2}S(t),\qquad
t=(u+1)/(u-1).
$$

They give the [relaxed triple](lem-odd-part.md#projection-and-converse)
$x=a_\delta(-s)H_0(s^2)$, $y=K(s^2)$, $z=L(s^2)$.
Divide all three by
$x(1)=2(1+\delta)(1+\alpha^2)2^{d-2}$.

Here it is important to retain $t_v$ throughout. For example,
a factor of $R$ transforms to $(1-t_v)u+(1+t_v)$,
so no division by $1-t_v$ occurs. In coefficient sum norm
the input factors have norm at most three even with small
rounding errors. A product of $d$ such factors incurs error
at most $d3^{d-1}$ times the largest factor error, by telescoping.
The substitution on a polynomial of degree at most $l$
has operator norm at most $2^l$ in the same norm. All scalar
operations cost at most an additional absolute factor apart
from powers of two, and the normalizing denominator is bounded
below by one. The top coefficient of $P_0$ in degree $d$ is
identically zero. Thus $j=p+O(m+1)$ suffices, using rational
intervals with outward rounding or carrying out the polynomial
operations exactly on dyadic approximants and applying the
norm bounds. This proves the claim for the entire triple.
