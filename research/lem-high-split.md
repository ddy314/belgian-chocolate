---
id: L-HIGH-SPLIT
status: proved
statement: "If the balanced value s after a split is at least 0.446 and the old denominators satisfy qr≥50, the increase in s is at most the bound (8) below on an interior interval, and at most 0.8W on the left or 2W on the right for W=1/(qr(q+r)²)."
requires: [D-BALANCE, L-SPLIT-PRICE, L-TIP, T-SIMPLEX]
---

# A split at a high balanced value

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md) · [L-SPLIT-PRICE](lem-split-price.md) · [L-TIP](lem-tip-weights.md) · [T-SIMPLEX](thm-component-simplex.md)

Use the coordinate $w=-\exp(\pi i\zeta)$ and write
$[a,b]$ for the old leaf, $\ell=b-a=1/(qr)$,
$o=(a+b)/2$, $R=\ell/2$. By [L-SPLIT-PRICE](lem-split-price.md)
the gain is at most $8W\le2\ell^2\le0.0008$. In particular
the old balanced value exceeds $0.445$.

## Weights and radial slit

Fix the old tip $-h$. If the increases of the upper and bank
probabilities are $A,B$ at this tip, the balanced gain is at most

$$
\frac{29}{50}(A+B). \tag{1}
$$

In fact in the new domain throughout rebalancing both
probabilities are at least $0.445$, by monotonicity between
the two tips. Use the half-plane normalization of
[L-TIP](lem-tip-weights.md), with zero mapped to $x-iy$.
Then $(1\pm x)/y\le\cot(0.445\pi)<0.175$, so $y>5.7$.
The [Green function comparison](thm-component-simplex.md#the-outside-critical-point)
applies since the whole upper triangle and its reflection
are present. The upper bank $(c,\infty)$ has at most half
the measure of $(1,\infty)$, so the half-angle formula gives

$$
c\ge1+\sqrt{(1-x)^2+y^2}>6.7.
$$

For a shortening of the slit let $u$ be the upper gain and
$v$ the bank loss. In the limit of a vanishing shortening,
$v/(u+v)$ tends to $(c+1)/(2c)$ by the
[opened-tip calculation](lem-tip-weights.md#the-weights-at-the-tip).
Here the same calculation uses one fixed finite partition.
Convergence of the two harmonic functions follows by stopping
at the longer slit as in [D-BALANCE](def-balance.md), and
reflection in the square-root coordinate takes place in a
common neighborhood of the tip. Thus the upper gain as a
function of total variation $u+v$ has derivative between
$0.42$ and $0.5$ at every interior point. The same bounds
hold on the entire interval by the mean value theorem.
Taking the combination with weights $v/(u+v),u/(u+v)$
at the two tips proves (1), with equal tips immediate.

## A comparison domain

Put $h_0=3/25$ and $\kappa=(1+h_0)/(1-h_0)=14/11$.
The slit unit disk at this tip maps to the upper half-plane by

$$
\xi=\sqrt{\frac{w+h_0}{1+h_0w}},\qquad
Z=i(1/\xi-\xi),\qquad \Re\xi>0 .
$$

The lower circle goes to $[-2,0]$, and the upper circle
to $[0,2]$. The upper arc $C$ of [D-BALANCE](def-balance.md)
lies outside the open disk $|Z-1|<1$. To see this, use

$$
\frac4{Z^2}=1+\kappa^2\tan^2(\pi\zeta/2).
$$

On $C$ write $\zeta=-x+iy$, $y^2=x(1-x)$,
$u=\sin\pi x,\ v=\sinh\pi y,\ w_0=\cos\pi x+\cosh\pi y$.
Then $\tan(\pi\zeta/2)=(-u+iv)/w_0$.
A sufficient condition for $\Re(2/Z)\le1$, by squaring, is

$$
\kappa^2 u^2 v^2\le(v^2-u^2)w_0^2 .
$$

For $t=\min(x,1-x)$, $w_0\ge\pi^2t/2$ by keeping terms
through degree four in $\cosh(\pi y)-\cos(\pi t)$ and
using $y\ge t$. Also $u\le\pi t$ and $u^2/v^2\le1/3$.
For $t\le1/4$ the last bound follows from $t^2/y^2$,
and otherwise from $\sinh(\pi\sqrt3/4)>\sqrt3$.
Now $\pi^2/6>\kappa^2$ gives the condition.

The image of $C$ joins 0 and 2, cutting off the half-disk
on that diameter on the side of the upper circle. Replacing
this obstruction by the half-disk and dropping the lower
obstructions enlarges the domain. Map the enlarged domain
to the upper half-plane by $Q=Z+1/(Z-1)$. Write

$$
B_0=(1-h_0)/\sqrt{h_0},\qquad U=1/(1+B_0^2),\qquad
V=B_0(1-U).
$$

The pole $w=0$ goes to $-U+iV$ and the banks to the rays
outside $[-7/3,3]$. Their combined probability is

$$
1-\frac1\pi\left(\arctan\frac{3+U}V+
                  \arctan\frac{7/3-U}V\right)<0.44481. \tag{2}
$$

This numerical inequality can also be checked by
$\arctan z=\pi/4+\arctan((z-1)/(z+1))$ and the alternating
series through the eleventh power. A [rational replay](../scripts/check_estimates.py)
uses more terms and also checks the constants at the ends.
Thus the old balanced
tip has $h<h_0$ and $-\log h/\pi>0.67$. At this longer
slit the old Green function $G$ with logarithmic pole at
zero is bounded above by that of the enlarged domain,

$$
G_*=\log\left|\frac{Q+U+iV}{Q+U-iV}\right|.
$$

## Flux into an interior leaf

Assume $a>0,b<1$. On the lower strip $0<\Re\zeta<1$ use

$$
Z=\frac{-2\cos(\pi\zeta/2)}
        {\sqrt{1+(\kappa^2-1)\sin^2(\pi\zeta/2)}},\qquad
P=\frac{2V Q'}{\pi((Q+U)^2+V^2)}. \tag{3}
$$

The square root continues the positive real one. The open
strip above the base maps inside the comparison domain.
Thus $G_*$ is harmonic there and zero on the base, with
$((G_*)_x,(G_*)_y)=\pi(\Im P,\Re P)$. Put
$T_0=\min(o,1-o)\ge5R$ by the Farey denominators.
Take $p=P(o)$ and $D\ge\sup_{|\zeta-o|\le R}|P'|$. Set

$$
\eta=\frac{R^2}{T_0^2-R^2}(p+RD),\qquad
M=p+2RD+\eta .
$$

On the old semicircle $\zeta=o+R e^{i\phi}$ the first-exit
density per unit length is bounded by

$$
\frac{\partial_{\rm in}G}{2\pi}\le M\sin\phi . \tag{4}
$$

Indeed in the upper half-annulus of radii $R,T_0$ use the
harmonic majorant

$$
G_*(\zeta)-G_*\left(o+\frac{R^2}{\bar\zeta-o}\right)
    +\pi\eta y\left(1-\frac{R^2}{|\zeta-o|^2}\right).
$$

It vanishes on the inner and flat boundaries. On the outer
one it dominates $G_*$ by integrating the vertical derivative
at the inverted point. It is therefore nonnegative throughout
the half-annulus and dominates $G$ on the part in the old
domain, even in the presence of other obstacles. Its inward
derivative at radius $R$ is twice the radial derivative of
$G_*$ plus $2\pi\eta\sin\phi$. Use $|\Im P|\le Dy$ and
$\Re P\le p+RD$ there to obtain (4).

## The two tangent children

Keep both smaller half-disks in the upper half-plane,
dropping all other obstructions for the moment. Write
$\ell_1,\ell_2$ for the left and right lengths, $z_0=a+\ell_1$,
$\theta=\pi\ell_1/\ell$, $L=\pi\ell_1\ell_2/\ell$.
Inversion $u=-1/(\zeta-z_0)$ gives the vertical half-strip
$-1/\ell_2<\Re u<1/\ell_1$. Then $-\cos(\theta+Lu)$
maps it to the upper half-plane. Postcomposing by a real
fractional linear map gives the normalization at infinity

$$
g=z_0-\frac L2\cot\theta+
 \frac{L\sin\theta}{\cos(\theta+Lu)-\cos\theta}
 =\zeta+\frac{C_0}{\zeta}+O(|\zeta|^{-2}),\qquad
 C_0=L^2\left(\frac16+\frac{\cot^2\theta}4\right). \tag{5}
$$

On the old semicircle,

$$
a-R\le\Re g\le b+R,\qquad
\int_0^\pi\sin\phi\,\Im g\,d\phi=\frac{\pi}{2R}(R^2-C_0). \tag{6}
$$

Here are details of the bounds on the real part. With
$J(\zeta)=\zeta+R^2/(\zeta-o)$, both $g\circ J^{-1}$ and
$g^{-1}$ are self-maps of the upper half-plane with expansion
$z+O(1/z)$. For either map the difference from $z$ is
$\int d\mu(t)/(t-z)$ with positive finite measure supported
on the interval between the two endpoint images in the
source half-plane. Indeed the imaginary boundary data are
nonnegative, bounded and zero outside this interval. The
Poisson integral and normalization at infinity give the
formula. For the first map it follows on the outer real rays
that $g(a)\ge a-R$, $g(b)\le b+R$ by endpoint limits.
For the second, $f=g^{-1}$, one has
$\Re f(X+iY)\le f(X)<a$ for $X<g(a)$ and the reversed
inequality with $b$ for $X>g(b)$. This proves the real bounds.
Also on $\Re\zeta=0$ we have $\Re g<g(a)$, by continuity
from infinity and $\Re f(g(a)+iY)\ge g(a)>0$. Thus
$\Re g\le0$ there by the same representation, and similarly
$\Re g\ge1$ on $\Re\zeta=1$. The integral in (6) follows
by taking the first sine coefficient in (5) about $o$,
first at radius greater than $R$ and then by continuity.

To reach either target from the old arc a path must cross
a vertical side of the strip before hitting the children.
In $g=X+iY$ coordinates it must leave $0<X<1$ before
hitting the real line. This probability is

$$
\frac2\pi\arctan\frac{\sinh\pi Y}{\sin\pi X}
\le \frac{2Y}{\sin\pi X}
\le Y\left(\cot\frac{\pi(a-R)}2+\tan\frac{\pi(b+R)}2\right).
\tag{7}
$$

The formula follows by mapping by $-\cos(\pi g)$ and using
the half-plane Poisson kernel. For the first inequality,
differentiate in $Y$ and use $\cosh t\le1+\sinh^2 t$.
For the second use $2/\sin t=\cot(t/2)+\tan(t/2)$ and (6).

Stopping at the old arc and integrating (4) and (7) against
$R\,d\phi$ gives the promised bound by (1) and (6),

$$
\Delta s\le
\frac{29}{50}\frac{\pi M}{2}(R^2-C_0)
\left(\cot\frac{\pi(a-R)}2+\tan\frac{\pi(b+R)}2\right).
\tag{8}
$$

## Leaves at the two ends

Write $\ell=1/r$ at either end, so $r\ge50$. The payoff
after reaching the old arc is at most $1/r$ by the
[end inversion](lem-split-price.md#reaching-either-target).
We bound the total mass of the old arc before applying this
factor. Put $\chi=\zeta$ on the left and
$\chi=(1-\bar\zeta)/(2-\bar\zeta)$ on the right.
In $u+iv=1/\bar\chi$ the old arc is the line $u=L$,
where $L=r$ on the left and $L=r+1$ on the right.
For $|u+iv|\ge8$ the region on the domain side lies in
$0<u<L,\ v>0$ near the arc. The side $u=0$ is the slit
on the left and the neighboring upper semicircle on the right.

The [two corner majorants](lem-split-price.md#the-old-flux)
give, on this part of the strip,

$$
G\le\pi c\frac{uv}{|u+iv|^4},\qquad
c=\begin{cases}1.55&\text{left},\\4.13&\text{right}.\end{cases}
$$

On the left use the slit of height $0.67$, giving coefficient
at most $(0.67^2-1/64)^{-1/2}$. On the right direct substitution
gives $4/|1-\chi^2|^2$. Compare with the positive harmonic function

$$
V_0=\frac{\pi^2}{4L^2}\,
\frac{\sin(\pi u/L)\sinh(\pi v/L)}
     {(\cosh(\pi v/L)-\cos(\pi u/L))^2},
$$

a constant times the negative $v$ derivative of the strip
Poisson kernel at zero. On the circle of radius 8 it is
at least $0.90uv/|u+iv|^4$. Indeed for $0\le t\le0.503$
use $\sin t\ge0.957t$, $\sinh t\ge t$ and
$\cosh t-1\le0.511t^2$ by the power series.
At infinity the preceding bound for $G$ tends to zero.
Thus $G\le\pi cV_0/0.90$ by the maximum principle. Integrating
the inward derivative of $V_0$ along $u=L$ gives
$\pi^2/(8L^2)$ by substitution of $\cosh(\pi v/L)$.
The old exit mass is at most $c\pi^2/(16\cdot0.90 L^2)$.
Multiplying by $0.58/r$ and dividing by $W=1/[r(r+1)^2]$
gives less than $0.8$ on the left and less than $2$ on the right.
