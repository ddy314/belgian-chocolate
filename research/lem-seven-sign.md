---
id: L-SEVEN-SIGN
status: proved
statement: "There is a unique pair (h,p) in (0.71073327,0.71073328) × (0.989682,0.989684) with J_h(p)=J_h′(p)=0 for the quintic below. For this h the polynomial F_h(d,e) defined below is nonpositive throughout d≥17/10, 0≤e≤d²/4, with equality only at (2p,p²)."
requires: []
---

# A polynomial inequality for cap seven

[Application](thm-seven.md) · [Structure](main-structure.md)

The two variables $d,e$ will be the sum and product of the two
smallest positive root parameters of a cubic. Put

$$
\begin{aligned}
T&=1+h,\quad D=1-h,\quad w=d+e,\quad v=wd-e,\\
g&=1-hd+De,\quad k=d-he,\quad l=Dw-h,\\
a&=(w+1)g+vl,\qquad b=d(w+1)g-(d-T)v,\\
F_h(d,e)&=ak-bg .
\end{aligned}
$$

On the upper edge, $F_h(2p,p^2)=p^2 J_h(p)$ with

$$
\begin{aligned}
J_h(p)={}&-h^2p^2(2p+3)^2+2h(p^5-7p^3-5p^2+3p)\\
          &-2p^5+4p^4+14p^3+9p^2+2p-3.
\end{aligned}
$$

All decimals in the proof are rationals. The coefficient bounds
below can be checked by expansion alone. Specifically, for any
coefficient $A+Bh+Ch^2$ use the two endpoints of
$I=[0.71073327,0.71073328]$ in each term separately, taking the
smaller products for a lower bound and the larger for an upper bound.
The [integer and rational check](../scripts/check_seven.py)
replays the tangency inequalities and both tables by finite differences.

## Selecting the tangency

On $0.85\le p\le2$, $J_h$ decreases strictly with $h\in I$.
Indeed $p^4\le4p^2$ and $-5p+3<0$. The second derivative in $p$
at $p=0.85+x$ is bounded above coefficientwise by
$-11x^3-5x^2+4x-5$, negative for $x\ge0$.
Thus the maximum is unique. With $p_-=0.989682$ and $p_+=0.989684$,
direct substitution gives

$$
3<10^6 J_h'(p_-)<5,\qquad -8<10^6 J_h'(p_+)<-5.
$$

At the left endpoint of $I$, $J_h(p_-)>10^{-8}$.
At the right endpoint, $J_h(p_-)<-4\cdot10^{-7}$ and the tangent
at $p_-$ bounds the maximum from above by
$J_h(p_-)+5\cdot10^{-6}(p_+-p_-)<0$.
Continuity and strict decrease of the maximum give exactly one
$h\in I$ with maximum zero, attained at a unique $p\in(p_-,p_+)$.

## Reduction to the upper edge for $1.7\le d\le4$

The derivative $\partial_e F_h$ is quadratic in $e$ with leading
coefficient $-3dD<0$. Its minimum is at one of the two endpoints.
For each endpoint substitute $d=(1.7+4z)/(1+z)$ in that derivative
and clear $(1+z)^j$ by multiplication, where $j$ is the degree in $d$
after the endpoint evaluation. The following are strict lower
bounds on the resulting coefficients in **ascending** powers of $z$.

| Evaluation | $j$ | Lower bounds |
|---|---:|---|
| $e=0$ | 3 | $3,24,52,29$ |
| $e=d^2/4$ | 5 | $2,23,86,135,89,15$ |

For instance the first derivative evaluation before substitution is

$$
(3-3h-2h^2)d^3+(2h^2+6h-2)d^2-(h+3)d+1.
$$

Positivity holds also at $d=4$ by the leading coefficient.
Consequently $F_h(d,e)\le F_h(d,d^2/4)\le0$, with the stated
equality condition.

## The unbounded range

For $d\ge4$, set $d=4+x$, $e=du$ and expand

$$
F_h(d,du)/d=\sum_{j=0}^3 A_j(u)x^j.
$$

Each $A_j$ is cubic. To give short checkable bounds for the two
ranges of $u$, put

$$
B_j(z)=(1+z)^3 A_j\left(\frac{5z}{4(1+z)}\right),\qquad
C_j(z)=A_j(5/4+z).
$$

The following are strict **upper** bounds on the four coefficients
of each polynomial, again in ascending order.

| $j$ | $B_j$ | $C_j$ |
|---:|---|---|
| 0 | $-35,-71,-1,-2$ | $-2,-4,-48,-18$ |
| 1 | $-31,-75,-26,-9$ | $-9,-1,-32,-13$ |
| 2 | $-9,-26,-15,-5$ | $-5,-0.9,-7,-3$ |
| 3 | $-0.9,-2.9,-2.3,-0.8$ | $-0.8,-0.2,-0.5,-0.2$ |

For ease of reproducing the expansion, substitute
$w=d(1+u)$, $v=d^2(1+u)-du$, $g=1+d(Du-h)$,
$k=d(1-hu)$ and $l=Dd(1+u)-h$ in $ak-bg$.
For example $A_3=(1+u)(-h^2(1+u)+h(u^2-u-2)-u^2+2u+1)$.
The two substitutions with $z\ge0$ cover every $u\ge0$. Hence
$F_h<0$ throughout this range. This completes the sign proof.
