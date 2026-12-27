---
id: Q-SIX
status: proved
statement: "Under D-STABILIZATION, δ₆* equals the largest real root d of 16d⁶−16d⁴+1=0. The positive projected triple at d is unique up to scale."
requires: [D-STABILIZATION, C-SIX, L-CLOSURE, L-ODD-PART]
---

# Sharpness at order six

[Route](main-six.md) · [D-STABILIZATION](def-stabilization.md) · [C-SIX](con-order-six.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md)

The [published witness](con-order-six.md) supplies the lower bound.
We prove the upper bound here with only three prefix inequalities and
the discriminant of a quadratic. In particular, no numerator degree
or root pattern needs to be guessed.

## Three inequalities

Suppose $\delta\ge d$. Project by [L-ODD-PART](lem-odd-part.md),
which includes reversal for negative gain. Put
$T=4\delta^2-2$, $v=T-1$, $D=2-T$. From the bracket for $A$ in
[C-SIX](con-order-six.md), $T\ge2A>17/10$, so $v>7/10$ and $0<D<3/10$.

If $H=a+bu$ has degree at most one, (2) of the projection gives
$b\ge va$ and $Da\ge vb$. This is impossible since $v^2>D$ and
$H\ne0$. Scale to $H=u^2+bu+a$. Its roots are real and nonpositive,
so $0\le a\le b^2/4$. At indices $1,2,3$ the inequalities are

$$
b\ge va,\qquad 1+Da\ge vb,\qquad D(1+b+a)\ge1.
$$

In particular $(v-D/v)b\le1$, so $b<70/19<4$.

## The sharp comparison

If $b\le T$, the last inequality gives
$1\le D(1+b/2)^2\le D(1+T/2)^2$.
If $b>T$, the middle inequality gives

$$
0\le g(b),\qquad
g(r)=D(1+r/2)^2-(1+r-T).
$$

But $g'(r)=D(1+r/2)-1<0$ on $[T,4]$, so
$0<g(T)=D(1+T/2)^2-1$ in this case.

In either case

$$
1\le D(1+T/2)^2=16\delta^4(1-\delta^2).
$$

The right side is strictly decreasing for $\delta>\sqrt{2/3}$
and equals one at $d$. Thus $\delta=d$, $b=T$ and $a=b^2/4$.
Equality at index three makes $L$ a multiple of $u^4$ and
$L(1)=D H(1)=1$. Equation (1) then recovers precisely
$H=(u+A)^2$, $K=(3A^2-1)u+A^2$ from [C-SIX](con-order-six.md).

By [L-CLOSURE](lem-closure.md), $F_6=(0,d)$. The equality statement
above concerns the projection. Lifting equality to every relaxed
triple is a [separate step](main-structure.md).
