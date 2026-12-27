---
id: L-CENTER-KERNEL
status: proved
statement: "For −1<x<1 and at most four partial lower cuts over a tree with at least two leaves, write Y for the moved height at x. The kernel Yᵢⱼ/(YᵢYⱼ) at turns k,l is comparable to (1−kl)/(k−l)². Its first derivatives for k<l have signs +,− and its negative mixed derivative is comparable to (1−kl)/(k−l)⁴, uniformly in the center and the cuts."
requires: [T-ONE-CROSSING, L-TURN-DISTORTION, L-TURN-MONGE, L-CROSSING-GAP, T-SPLIT-INTERACTION, L-TREE-GERMS, L-SPLIT-UPPER, L-EVALUATE]
---

# The interaction kernel for every real center in the segment

[Structure](main-structure.md) · [T-ONE-CROSSING](thm-one-crossing.md) · [L-TURN-DISTORTION](lem-turn-distortion.md) · [L-TURN-MONGE](lem-turn-monge.md) · [L-CROSSING-GAP](lem-crossing-gap.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-TREE-GERMS](lem-tree-germs.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [L-EVALUATE](lem-harmonic-evaluation.md)

Use [the marked family](lem-tree-germs.md#the-marked-family)
at $Z=x+iy$, $y=Y(x)$, with $-1<x<1$. Use up to four
[partial openings](lem-turn-monge.md#more-than-two-cuts),
starting with the entire two-leaf tree or a refinement.
The same smooth coordinates work by
[T-ONE-CROSSING](thm-one-crossing.md#a-path-at-a-common-height).
Write $g=\log Y$ and use indices $i,j$ for derivatives in
two opening parameters. At a common state put
$$
 t=y^2,\quad D=f'''(c)/(2f''(c)),\quad
 d(s)=(s-x)^2+t,\quad A(s)=(s^2-1)d(s),
$$
$$
 B(s)=(s+x)t+(s-x)(1-x^2),\qquad R=d(-1)d(1).
$$
Here $c$ is the radial turn. At the two lower turns $k,l$,
write
$$
 K(k,l)=\frac{g_{ij}}{g_i g_j},\qquad
 \frac{Y_{ij}}{Y_iY_j}=\frac{1+K(k,l)}{y}.
$$
All kernel derivatives below hold $x,t,c,D$ fixed. We prove
for $-1<k<l<1$ that
$$
 1+K\asymp\frac{1-kl}{(k-l)^2},\quad K_k>0,\quad K_l<0,\qquad
           -K_{kl}\asymp\frac{1-kl}{(k-l)^4}.                \tag{1}
$$
In particular the positive comparison is for **height**
itself. The added constant one is kept throughout.

## Uniform bounds at the radial turn

The [two-leaf comparison](lem-turn-distortion.md#the-two-leaf-coordinate)
gives $c\ge5$ and $y\ge2$ since $y\ge y_0$ there.
The same proof works with four cuts, as inclusion and
the two unchanged exterior rays are all that it uses.
We also have $y\le 2\alpha(P_{\rm full})<2^{15}$ by the
[upper bound](lem-split-upper.md#an-effective-range), where
all the current cuts have been fully attached. Both ray
probabilities exceed $1/4$ since $y>1\pm x$. The tip
thus stays in the [compact tip range](lem-harmonic-evaluation.md#a-uniform-range-and-modulus-for-the-tip).
The upper bank in the two-leaf domain at the same tip
gives $c\ll1$ as in L-TREE-GERMS.

In the [moment calculation](lem-turn-distortion.md#three-moment-bounds)
write $a=1-4/(c-1)$, $0\le L\le1/2$ for the mean there.
It gives two useful bounds:
$$
             \frac5{3(c-1)}\le -D\le\frac5{2(c+1)} .         \tag{2}
$$
For the first, subtract $5(3-2aL)^2/3$ from
$15-16aL+12aL^2$. The difference is
$4aL+aL^2(12-20a/3)\ge0$. For the second use
$\Phi''(5)\le0$ and
$\Phi'(5)=(c-1)(1-2aL/3)/4\ge(c+1)/6$ in
$-5/12=D\Phi'(5)+3\Phi''(5)/(2\Phi'(5))$.

## Differentiating at a lower turn

In the opening at $k$, use $g$ as time with the other
cut values fixed. By [the two-pole field](lem-crossing-gap.md#uniform-comparison-as-the-center-varies),
or interpolation at $Z,\bar Z$, the velocity is
$$
 V(s)=(s^2-1)\left(\frac{U}{s-k}+\frac{W}{s-c}\right),\quad
 U=\frac{d(k)B(c)}{R(c-k)},\quad W=-\frac{d(c)B(k)}{R(c-k)} .
$$
Its value at $Z$ is $iy$. Put
$$
 h(s)=\frac{-A(s)}{c-s},\qquad
 b(s)=\frac{B(s)}{(c-s)B(c)}=\frac1{c-s}-\frac{1-x^2+t}{B(c)},
 \qquad \rho=A'(c)+DA(c).
$$
The magnitude of the residue for the opening at $l$ is
$H(l)=h(l)B(c)/R$. Its tip moves with velocity $V(l)$
when only the other cut moves. From the derivative of the
second jet, as in [T-SPLIT-INTERACTION](thm-split-interaction.md#differentiating-one-gain),
$$
\begin{aligned}
 c_g&=(c^2-1)U/(c-k)+(2c+(c^2-1)D)W,\\
 K&=2V'(l)-(\partial_l\log H)V(l)
                  +b(l)c_g-2t\,\partial_t\log H .             \tag{3}
\end{aligned}
$$
Indeed $\partial_c\log H=-b(l)$ and $t_g=2t$.
The cut charts have disappeared. The kernel is symmetric
by the formula, or by interchanging the two derivatives.

Set $J=R K/B(c)$. Its partial fractions in $k$ are
$$
 J=\frac{2h(l)}{(k-l)^2}+\frac{h'(l)}{k-l}
       +b(l)\left(\frac{A(c)}{(k-c)^2}+\frac{\rho}{k-c}\right)
       +C(l).                                                \tag{4}
$$
For verification the diagonal double coefficient follows
from $2V'(l)$ and the simple one from it and
$-(\partial_l\log H)V(l)$. At $k=c$ the apparent pole
of $V(l)$ cancels. In $c_g$ the double coefficient after
normalization is $A(c)$, and the simple coefficient is
$(c^2-1)d'(c)+(2c+(c^2-1)D)d(c)=\rho$.
The expression is bounded at infinity, proving (4).
No formula for $C(l)$ will be needed.

## The mixed sign and the endpoint value

Put $u=l-k,\ v=c-l,\ a=c-k$. By (4),
$$
 -J_{kl}=\frac{12h(l)}{u^4}-\frac{6h'(l)}{u^3}
              +\frac{h''(l)}{u^2}
              -\frac{2A(c)-\rho a}{a^3v^2}.                \tag{5}
$$
This increases with $D$. At the lower endpoint
$D=-5/(2(c+1))$, put $\rho_0=A'(c)-5(c-1)d(c)/2$. The
numerator $N=2a^3 v^3 u^4(-J_{kl})$ becomes
$$
\begin{aligned}
 N={}&2a^3\big[-12A(l)v^2+6u(A'(l)v^2+A(l)v)\\
     &\hspace{32mm}-u^2(A''(l)v^2+2A'(l)v+2A(l))\big]\\
     &-2u^4v(2A(c)-\rho_0a).
\end{aligned}
$$
At $k=-1,l=1$ the expression $1+K$ also increases with
$D$ by (3), using $B(\pm1)=\pm(1\pm x)d(\pm1)$. At this
same lower endpoint its value is
$$
\begin{aligned}
 Z={}&1+\frac{2t}{d(-1)}-\frac{2t(c+x)}{B(c)}
       +\frac{B(c)}{(c+1)d(1)}-\frac{2d(c)(1-x)}{d(1)(c^2-1)}\\
    &+\frac{1+x}{c+1}+\frac{(1-x^2)d(c)(5-c)}{2B(c)(c^2-1)} .
\end{aligned}
$$
Use $P=2B(c)(c+1)R Z$, a polynomial after cancellation.

Here are two binomial checks. Expand $c=5+C,\ t=4+T$.
For $N$ use degrees $5,5,2$ in $k,l,x$ respectively,
for $P$ just degree eight in $x$. Replace the $i$th power
of each variable of degree $d$ by $(z-1)^i(z+1)^{d-i}$
using its own $z$. For $N$ the two entries with $k,l$
indices $(0,0),(5,5)$ vanish for all remaining indices.
Over the other $k,l$ indices and all $x$ indices the
minimum coefficients at fixed $T$ and $C$ powers are
$$
\begin{array}{c|rrrrrr}
 &0&1&2&3&4&5\\\hline
0&196608&244736&114432&25472&2560&96\\
1&49152&61440&30720&7680&800&32
\end{array}.
$$
For $P$, in the same row and column convention the minima
over all $x$ indices are
$$
\begin{array}{c|rrr}
 &0&1&2\\\hline
0&3072&2048&256\\
1&2688&1600&192\\
2&768&416&48\\
3&72&36&4
\end{array}.
$$
Explicitly a power $s^i$ of any of $k,l,x$ contributes at
index $j$ with multiplier
$\sum_b(-1)^{i-b}\binom ib\binom{d-i}{j-b}$,
using zero out of range. For $c^i,t^i$ use instead
$\binom ij 5^{i-j},\binom ij 4^{i-j}$, respectively.
Multiplication of the displayed factors and these one-variable
replacements suffice for the tables.

Thus $Z\gg1$ by compactness. In the first check the only
zeros on the closed square are at equal endpoints, and both
neighboring coefficients there are positive. On undoing the
substitutions we therefore have $N\asymp 1-kl$ there and
on the entire square. For other allowed $D$ the positive
change to $N$ is $O(u^4)=O(1-kl)$. This proves the final
estimate in (1).

## The first derivatives and size

For $s=\pm1$, (4) gives
$$
 sJ_k(k,s)=\frac{d(s)}{c-s}
 \left(\frac2{(s-k)^2}
   -\frac{1+sx}{B(c)a^2}\left(\rho-\frac{2A(c)}a\right)\right).
$$
By (2), setting $r=c-x$,
$$
 \rho-\frac{2A(c)}a
 \le -\frac{5c-1}3(r^2+t)+2(c^2-1)r
 \le \frac{c+7}3(c-1)^2-\frac{4(5c-1)}3 < (c-1)^3 .
$$
For the middle bound the quadratic decreases for $r\ge c-1$.
Use $c\ge5,\ t\ge4$. Since $B(c)\ge 4(c-1)$ the bracket is
strictly positive with a uniform margin. Integrating (5) from
the appropriate end shows $K_k(k,l)>0$ when $k<l$ and
$K_k(k,l)<0$ when $k>l$. Symmetry gives the other sign.
In particular $1+K$ is bounded below by its value at $(-1,1)$
for $k<l$.

Finally $(l-k)^2(1+K)$ is smooth on the closed square, also
along its diagonal by (3) or (4). The only diagonal zeros
are at the two endpoints, since the diagonal value is
$2h(k)B(c)/R$. At each zero the linear term is a positive
multiple of the sum of the two distances to that endpoint,
by symmetry and the simple vanishing on the diagonal.
Compactness gives the first comparison of (1). This also
proves that all constants can be taken independently of
the center, the tree and the cut positions.
