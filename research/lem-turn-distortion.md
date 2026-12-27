---
id: L-TURN-DISTORTION
status: proved
statement: "For a tree containing the two-leaf tree, also with partial lower attachments as in T-SPLIT-INTERACTION, put Z=x+iy over the disk center, |x|<1. At the radial turn c the logarithmic jet D=f'''(c)/(2 f''(c)) satisfies −(c−1)D > 1/8 + 2/(c+1) + 2(c−1)(c−x)/|c−Z|². In particular c≥5."
requires: [T-TREE, T-SPLIT-INTERACTION, L-PROJECTION-MOTION, D-BALANCE]
---

# A distortion inequality at the radial turn

[Structure](main-structure.md) · [T-TREE](thm-tree.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-PROJECTION-MOTION](lem-projection-motion.md) · [D-BALANCE](def-balance.md)

Use the marked half-plane of T-TREE, by conjugation
taking the point in the upper half-plane. The radial slit
need not be balanced. The lower attachments may include
one or two partial triangles as in
[the two cuts](thm-split-interaction.md#two-cuts).
Require that the entire two-leaf domain at the same tip
be present. Let $f$ be the rational map, $c$ its radial turn,
$D=f'''(c)/(2 f''(c))$, and $Z=x+iy$ the point over the
disk center, with $y>0$ and $-1<x<1$. We prove
$$
c\ge5,\qquad
-(c-1)D>\frac18+\frac2{c+1}
          +\frac{2(c-1)(c-x)}{(c-x)^2+y^2}.                 \tag{1}
$$

## The two-leaf coordinate

In the two-leaf domain at this same radial tip the segment
map has the form
$$
 f_0(t)=k(t-1)^2/(t+1)^3,\qquad k>0.
$$
Indeed its three poles are at $-1$ and its remaining
zeros are at $1$. The radial turn is $5$ and
$D_0=f_0'''(5)/(2 f_0''(5))=-5/12$ directly.
Write $z_0=x_0+i y_0$, $y_0>0$, for its point over the
center. Both the upper arc and bank probabilities can only
increase upon going to the larger domain. Both are less
than $1/2$ there by the Poisson formulas since $|x|<1$.
Consequently $|x_0|<1$.

Put $d=1-x_0$. Taking the imaginary part of
$(z_0+1)^3/(z_0-1)^2=k$ gives
$$
 d^2+y_0^2=6+\sqrt{36-16d}.
$$
To select the sign, let the radial value $2k/27$ vary over
$(0,1)$. There is one real and one conjugate pair of simple
one-points. Write $r_0\in(-1,1)$ for the real one-point.
Since $2x_0=k-3-r_0$, the condition $x_0>-1$ is equivalent
to $k>1+r_0$, or $r_0>0$ by the equation at the real
one-point. This is exactly $k>1$, since
$(1+r_0)^3/(1-r_0)^2$ increases from zero to infinity.
Thus $d<2$ throughout the range from here to $k=27/2$. At radial value tending to one
the pair coalesces at $5$, giving the plus sign, and the
radicand stays positive. In particular
$$
 y_0^2\ge12-2d-d^2\ge4,                                   \tag{2}
$$
by the chord bound on the square root for $0\le d\le2$.

The inclusion of the two-leaf domain in the larger one
is a half-plane map $\Phi$ with $\Phi(z_0)=Z$, $\Phi(5)=c$,
$f\circ\Phi=f_0$. It fixes $-1,1,\infty$ and extends
across the two real exterior rays, including the opened
tip. The [positive measure representation](lem-projection-motion.md#representing-the-displacement)
therefore gives
$$
 \Phi(t)=t+\int_{[-1,1]}\frac{t^2-1}{t-u}\,d\nu(u),
 \qquad \nu\ge0 .
$$
This use of the representation needs no smallness assumption.
Since $c=\Phi(5)$, put
$$
 p=\frac{c-1}4=1+\int\frac6{5-u}\,d\nu,\qquad
 a=1-\frac1p,\qquad r=\frac{1+u}{5-u}\in[0,1/2].
$$
Use the probability law of $r$ obtained by normalizing
$(1+r)\,d\nu$ to mass one, with expectation denoted by
$\mathbb E$. Set $l=\mathbb E r$. In the case $a=0$ take
$l=0$ and use any law of mean zero. Thus the original
measure $(1+r)\,d\nu$ has mass $pa$.

## Three moment bounds

First,
$$
 \Phi'(5)=p(1-2al/3),\qquad
 \Phi''(5)=-\frac{pa}9\mathbb E\big[r(1-2r)\big].
$$
The identity $D_0=D\Phi'(5)+3\Phi''(5)/(2\Phi'(5))$
and $\mathbb E r^2\ge l^2$ give
$$
 -(c-1)D\ \ge\
 \frac{15-16al+12al^2}{(3-2al)^2}=:\frac K U .             \tag{3}
$$

Next put $A=1+\int d\nu$. By convexity
$$
  A/p=1-a+a\,\mathbb E\frac1{1+r}
       \ \ge\ P:=1-\frac{al}{1+l},\qquad y\ge A y_0 .
$$
The latter inequality follows by taking the imaginary part
in the inclusion formula. Finally, the real part gives
$$
 Ad=1-x+\int(1+u)
      \left(1+\frac{(1-u)(u-x_0)}{(u-x_0)^2+y_0^2}\right)d\nu.
$$
The parenthesis is at most $5/4$ by
$(1-u)(u-x_0)\le d^2/4$ and (2).
Since $r/(1+r)^2$ is concave here,
$$
 Ad/p\le E:=(1-a)(1-x)+\frac{15al}{2(1+l)^2}.
$$
Using (2), $d\le E/P$ and $y\ge pP y_0$ now yields
$$
 y^2/p^2\ge 12P^2-2PE-E^2 .                              \tag{4}
$$
The right side is positive. In fact $E/P$ is a ratio
of affine functions in $a$ with positive denominator. Its
endpoint values are $1-x$ and $15l/(2(1+l))\le5/2$.

## An elementary polynomial check

Write $z=1-x$, $b=4+(1-a)z=(c-x)/p$ and
$T=(1+l)^4(12P^2-2PE-E^2)$. In view of (3),(4), to prove
(1) it suffices to show positivity of the polynomial
$$
 J=\big((K-U/8)(3-a)-(1-a)U\big)
          \big(b^2(1+l)^4+T\big)-8Ub(3-a)(1+l)^4 .
$$
It is affine in $z$ since the two terms of degree two
cancel. Here is a short coefficient check at the two ends.
Substitute $a=v/(1+v)$, $l=w/(2+2w)$ and multiply $32J$
by $(1+v)^5(2+2w)^6$. The minimum coefficient in each row
of fixed $v$ degree, over the seven powers of $w$, is

| $z$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 101376 | 817152 | 2254848 | 2875392 | 1747968 | 411648 |
| 2 | 18432 | 660480 | 2282496 | 3068928 | 1840128 | 411648 |

For example a coefficient of $a^i l^j$ in $32J$
contributes to the entry at $(v^s,w^t)$ by the multiplier
$\binom{5-i}{s-i}2^{6-j}\binom{6-j}{t-j}$, using zero
outside the indicated degrees. This and multiplication of
the displayed factors give the table. The coefficients
are strictly positive also in the leading rows and columns,
covering the endpoints by division and passage to the limit.
This proves (1).
