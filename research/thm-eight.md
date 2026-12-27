---
id: T-EIGHT
status: proved
statement: "Let p be the root of 3p³+3p²−8p−6=0 in (31/20,39/25) and T₀=p+1/(3p). Then δ₈*=√((2+T₀)/4)>4/√17. The positive projected triple at equality is unique up to scale."
requires: [D-STABILIZATION, L-CLOSURE, L-ODD-PART, Q-SIX]
---

# The sharp eighth-order threshold

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md) · [Q-SIX](conj-six.md)

The pattern is the degree-eight entry in
[Charles and Boston, Figure 1](../docs/REFERENCES.md#cb).
We give its exact parameter and an upper bound for the full cap.

## The witness

The cubic $3p^3+3p^2-8p-6$ changes sign from negative to positive at
the stated bounds and has positive derivative throughout. The function
$p+1/(3p)$ increases there, so $30/17<T_0<2$. Put

$$
H=(u+p)^3,\qquad K=2p(p^2-1)u+p^3,\qquad
L=u^4(u+3p-T_0).
$$

Then $L=(u^2-T_0u+1)H+(u-1)K$. The cubic term on the right vanishes
by the definition of $T_0$, and the linear term is
$-p(3p^3+3p^2-8p-6)/3$. The other coefficients agree directly.
All the roots of $H,K,L$ are real and nonpositive.
[L-ODD-PART](lem-odd-part.md) and [L-CLOSURE](lem-closure.md)
give the lower bound.

## Two successive coefficient ratios

Let $T=4\delta^2-2\ge T_0$, $v=T-1$, $D=2-T$, and use the projected
identity. If $\deg H\le2$, the first three inequalities (2) give
exactly the [sixth-order obstruction](conj-six.md), which uses no
bound on $\deg K,\deg L$. This is impossible since $T_0>30/17>2A$
in the notation of that proof. Write
$H=u^3+bu^2+au+g$. The four inequalities give

$$
a\ge vg,\quad b+Dg\ge va,\quad 1+D(a+g)\ge vb,\quad
D(1+b+a+g)\ge1. \tag{1}
$$

The real-root conditions imply
$b^2\ge3a$ and $a^2\ge3bg$. Indeed for the three nonnegative
numbers whose negatives are the roots, apply the sum of squared
differences inequality first to the numbers and then to their three
pairwise products. Thus $b>0$ by (1). Put $r=a/b$. Since
$v>13/17$ and $D<4/17$, the first two inequalities imply

$$
(v-D/v)r\le1,\qquad 0\le r<3.
$$

Write $v_0=T_0-1$, $D_0=2-T_0$. Using $g/b\le r^2/3$ in the
second inequality now gives

$$
v_0r-D_0r^2/3\le1.
$$

The left side increases strictly on $[0,3]$ since $v_0>2D_0$.
It equals one at $p$ by the cubic. Hence $r\le p$. The third
inequality in (1) gives

$$
1\ge b\left(v_0-D_0(p+p^2/3)\right)=\frac{b}{3p},
$$

again by the cubic. We have proved $b\le3p$.

## Forcing equality

Put $q=b/3$. The two root inequalities give $a\le3q^2$, $g\le q^3$.
Using the last two inequalities of (1), we obtain

$$
D_0(1+q)^3\ge\max\{1,\,1+3q-T_0\}.
$$

For $q\le T_0/3$ this is impossible. Indeed
$(2-T)(1+T/3)^3$ decreases for $T\ge30/17$ up to two
and its value at $30/17$ is $(4/17)(27/17)^3<1$.
On $[T_0/3,p]$ the strictly convex function

$$
D_0(1+q)^3-(1+3q-T_0)
$$

is negative at the left endpoint and zero at the right by the witness.
Thus $q=p$ and every inequality used in the comparison with
$1+3q-T_0$ is tight. In particular $T=T_0$ and $H=(u+p)^3$.
Equality in the third inequality of (1) makes $l_0,\ldots,l_3$ and
$k_3$ zero. Also $L(1)=1+3p-T_0$.

Now $K(0)=g=p^3>0$ and equality at index two
($v_0p-D_0p^2/3=1$) gives $k_2=0$. A polynomial with positive
constant term, nonnegative coefficients and only nonpositive real
roots has no internal zero coefficient. Thus $\deg K\le1$ and
the two leading terms of $L$ come from $QH$. This recovers $L,K$
as displayed and proves the equality claim.
