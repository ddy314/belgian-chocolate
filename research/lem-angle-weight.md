---
id: L-ANGLE-WEIGHT
status: proved
statement: "For a segment map with T=α², D=4/(1+T)≤0.152 and √(1+T)−1≤c≤5α/2, take −1<k<z<1 with no real one-point in [k,z]. The sum of (1−x²)/((c−x)(x−k)(x−z)) over all one-points, including the nonreal pair and counting multiplicities, is strictly positive."
requires: [D-FIBERS, L-ODD-PART]
---

# The weight of the real one-points

[Structure](main-structure.md) · [D-FIBERS](def-three-fibers.md) · [L-ODD-PART](lem-odd-part.md)

Write $G(x)=(1-x^2)/((c-x)(x-k)(x-z))$.
Only the two nonreal one-points can give a negative contribution
to the real sum. We use one coefficient inequality to show
that the other one-points outweigh that contribution.

## What a failure would imply

Let $b=(k+z)/2$. For each real one-point $x<b$ put
$A=(1+x)/(1-x)$ and for each $x>b$ put $B=(1-x)/(1+x)$.
Let $\lambda$ be the sum of the $A$'s and $\mu$ the sum of
the $B$'s. Endpoint entries contribute zero. Then

$$
(c+1)\sum_{x\ {\rm real}} G(x)
\ \ge\ \frac{4\lambda}{(1+b)^2}+\frac{4\mu}{(1-b)^2}.
$$

Indeed $(x-k)(x-z)\le(x-b)^2$. On the left of $b$ use
$b-x\le(1+b)(1-x)/2$ and on the right use
$x-b\le(1-b)(1+x)/2$.

Set $p=1/\alpha\le1/5$, $C=c/\alpha$ and let
$U=-2(c+1)\operatorname{Re}G(i\alpha)$. Thus

$$
U=\frac{2(C+p)(1+p^2)\big(C(1-p^2kz)+p(k+z)\big)}
         {(1+C^2)(1+p^2k^2)(1+p^2z^2)} .
$$

Taking the modulus bounds $U$ above by
$2(1+p^2)(C+p)/\sqrt{1+C^2}<2.09$, using $C\le5/2$.
If the claim fails, Hölder's inequality with the weights
$(1+b)/2,(1-b)/2$ now gives

$$
(\lambda^{1/3}+\mu^{1/3})^3\le U<2.09. \tag{1}
$$

We need a slightly better bound on $\mu$ when $b\le0$.
In this case $U$ increases in $C$ over the specified range.
Indeed $C(C+p)/(1+C^2)$ increases there, while
$(C+p)/(1+C^2)$ decreases since $C\ge\sqrt{1+p^2}-p$.
Use $C=5/2$. The upper bound $U(1-b)^2/4$ for $\mu$
then decreases in each of $k,z$. The logarithmic derivative
in $k$ is at most

$$
-\frac1{1-b}
+\frac{p-Cp^2z}{C(1-p^2kz)+p(k+z)}
-\frac{2p^2 k}{1+p^2k^2}
\le-\tfrac12+\tfrac{0.3}{2}+0.08<0,
$$

and likewise in $z$. At $k=z=-1$ the bound is

$$
\frac{2(5/2+p)((5/2)(1-p^2)-2p)}{(1+25/4)(1+p^2)} .
$$

It decreases in $p$. For $p\ge0.18$ it is less than
$1.48$, and otherwise it is less than $1.73$ while
$D=4p^2/(1+p^2)<0.13$. For $b>0$ we already have
$\mu\le U/4$. Thus in all cases one of the following holds.

$$
(D,\mu)\le(0.152,1.48)\quad\hbox{or}\quad
(D,\mu)\le(0.13,1.73) \tag{2}
$$

with the inequalities taken coordinatewise.

## A coefficient obstruction

Use [D-FIBERS](def-three-fibers.md#equivalence) and write
the polynomial $H$ up to a positive constant as

$$
u^j\prod_{x<b}(1+A/u)\prod_{x>b}(1+B u)
=u^j\sum_l a_l u^l ,
$$

where $j$ counts the entries on the left. This also works
at $x=\pm1$. Extend the coefficients by zero and set
$S_l=\sum_{i\le l} a_i$. By the
[coefficient inequality](lem-odd-part.md#coefficient-inequalities)
we have, for every $l$,

$$
a_{l+1}\ge a_l-D S_l. \tag{3}
$$

For $r>0$ the elementary symmetric sums give
$r a_r\le\mu a_{r-1}$ and $r a_{-r}\le\lambda a_{1-r}$.
For example, in a term of $a_r$ with $i$ factors $A$,
delete one of its $r+i$ factors $B$ and bound the sum
of choices for the removed factor by $\mu$. In particular

$$
1\le a_0\le e^{\lambda\mu},\qquad
S_0\le a_0 e^\lambda,\qquad
\sum_l a_l\le e^{\lambda+\mu}.
$$

The upper bound for $a_0$ follows by summing
$(\lambda\mu)^i/(i!)^2$. Put $v=a_1/a_0$. Then

$$
\mu\ge v\ge\max(1-D e^\lambda,\ \mu e^{-\lambda\mu}), \tag{4}
$$

by (3) and $a_1\ge\mu$.

If $\lambda\ge1$, (1) first gives $\mu<0.023$.
By (4) this forces $\lambda>1.8$, hence $\mu<0.001$
by (1). But (3) at $-1$ would give

$$
\lambda\le a_{-1}\le (1-D)a_0+D\sum_l a_l
\le 0.848 e^{0.001\lambda}+0.152 e^{\lambda+0.001}.
$$

The last expression is strictly below $\lambda$ at
$1.8$ and $2.09$, hence throughout by convexity.

If $\lambda<1$, (4) first gives $\mu>0.58$, hence
$\lambda<0.09$ by (1). Using $2a_2\le\mu a_1$ in (3)
gives

$$
(1-D-\mu/2)v\le D e^\lambda .
$$

Consequently $\mu>1.2$ by (4), and $\lambda<0.011$ by (1).
Now $v>0.98\mu$ by (2) and (4). Apply (3) at 1 and 2
and use $3a_3\le\mu a_2$ to obtain

$$
(1-D-\mu/3)\big((1-D)v-D e^\lambda\big)
 \le D(e^\lambda+v). \tag{5}
$$

This is impossible. The left side minus the right increases
in $v$ in both ranges of (2). Bound it below by using
$v=0.98\mu$, $e^\lambda=1.012$ and the upper endpoint for
$D$ in each range. The resulting quadratic is concave in
$\mu$. At $1.2$ and the respective right endpoints its
values exceed $0.007$ in the first range and $0.04$ in the
second. This proves the strict claim. All decimal constants
here are rational. The [rational replay](../scripts/check_estimates.py)
checks the scalar comparisons using the exponential series
through degree 16 with remainder
at most $x^{17}/(17!(1-x/18))$ for $0\le x\le2.1$.
