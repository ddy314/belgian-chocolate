---
id: T-FIVE
status: proved
statement: "Let P be the root of 2P³+P²−4P−1=0 in (13/10,4/3). Then δ₅*=√(2P+1)/2, strictly between δ₄* and δ₆*. A fifth-degree boundary denominator can have a strictly stable cubic factor."
requires: [D-STABILIZATION, L-CLOSURE, L-ODD-PART, T-SMALL, Q-SIX]
---

# The sharp fifth-order threshold

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md) · [T-SMALL](thm-small.md) · [Q-SIX](conj-six.md)

This odd-cap calculation uses interlacing as well as coefficient
inequalities. It gives a second obstruction beyond cap three to the
literal all-caps reading of the even factor family.

## A cubic times a quadratic

Let $\phi=(1+\sqrt5)/2$. The stated cubic in $P$ changes sign
from negative to positive across the interval and is increasing
there. Its value at $1.31$ is negative, so
$T_0=2P-1>1.62>\phi$. Write

$$
d_5=\frac{\sqrt{2P+1}}2,\qquad R=\frac{P}{2d_5(P+1)}.
$$

Then $4d_5^2-2=T_0$. Take

$$
x=(s^2+P)(s^3+2d_5s^2+Ps+R),\qquad
y=R(s^2+2d_5P^2s+P).
$$

Multiplying $a_{d_5}x+by-s^7$ by $2d_5(P+1)$ gives
$-s^2(s^2+P)(2P^3+P^2-4P-1)=0$.
The cubic factor is strictly Hurwitz since $2d_5P>R$, and $y$
is strictly Hurwitz. This proves the lower bound by
[L-CLOSURE](lem-closure.md). The strict comparisons with caps four
and six follow from $\phi<T_0<5/3<2A$ in their respective proofs.

## Necessary inequalities

Suppose $\delta\ge d_5$ is strictly feasible. Multiply the triple
by a common power of $s+1$ to make $\deg x=5$. Normalize the sign
of $x$ and use reversal at five if needed to make $y$ positive on
the positive axis. The new denominator is still strictly Hurwitz
since both end coefficients were nonzero. For $y,z$ we need only
nonnegative coefficients. Normalize $x$ to be monic and write

$$
x=E(u)+sH(u),\quad u=s^2,\quad E=e_0+e_1u+e_2u^2,\quad
H=u^2+bu+a=(u+p)(u+q).
$$

Here $b$ in $H$ is a coefficient. The argument of $x(iw)$
increases strictly from zero to $5\pi/2$ as in the
[parity proof](lem-odd-part.md#a-parity-fact). The crossings at
$\pi,2\pi$ give $0<p<q$ and $E(-p)<0$.

Write $T=4\delta^2-2$, $v=T-1$, $D=2-T$, $S=1+b+a$ and
$J=e_0+e_1$. The six [same-parity sums](thm-small.md#odd-caps)
at indices one through six are

$$
\begin{aligned}
2\delta e_0&\le a, &2\delta a&\le J+e_0,\\
2\delta J&\le b+2a, &2\delta(a+b)&\le 2J+e_2,\\
2\delta(J+e_2)&\le 2S-1, &\delta S&\le J+e_2.
\end{aligned}
$$

Using the third inequality in the second and fourth gives

$$
2\delta e_0\ge Ta-b,\qquad 2\delta e_2\ge Tb-Da.
$$

Combining with the first, fifth and last inequalities yields

$$
b\ge va,\qquad vb\le1+Da,\qquad DS\ge2. \tag{1}
$$

## Excluding the larger roots

Since $E(-p)<0$, we have $(1+1/p)e_0+p e_2<J$. Hence

$$
(1+1/p)(Ta-b)+p(Tb-Da)-(b+2a)<0.
$$

The left side increases with $T$. At $T=\phi$ it factors, using
$a=pq,\ b=p+q$, as

$$
\frac{p-\phi}{\phi^2p}
\left[\phi^3p^2+\phi p+q\big(\phi-p(p-\phi)\big)\right].
$$

The bracket is positive since $b\ge va$ and $v>1/\phi$ give
$q(p-\phi)\le\phi p$. Thus $p<\phi$.
Now $(v-Dp)q\le1-vp$ by (1). Since $v/D>\phi$ and $v^2>D$,
this gives $q\le1/v<\phi$.

## Closing the bound

Put $r=b/2<\phi$. Then $a\le r^2$, so (1) implies

$$
D(1+r)^2\ge2,\qquad 1-2vr+Dr^2\ge0.
$$

Write $D_0=2-T_0$, $v_0=T_0-1$. The cubic for $P$ says
$D_0(1+P)^2=2$. Also $1-2v_0P+D_0P^2=0$.
Since $T\ge T_0$, the first inequality forces $r\ge P$.
The second forces $1-2v_0r+D_0r^2\ge0$. This quadratic decreases
strictly up to $\phi$ since $v_0/D_0>\phi$. Thus $r=P$, forcing
$D=D_0$ and $a=r^2$, contrary to $p<q$. This rules out all strict
witnesses at and above $d_5$.
