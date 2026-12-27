---
id: L-SPLIT-PRICE
status: proved
statement: "In any finite partition a split at denominators q,r increases s by at most 8/(qr(q+r)²). For an interior interval [a,b] of length 2R one may replace 8 by min(8,(1/(a−R)+1/(1−b−R))/2). Consequently s_{m+1}−s_m≤2π²/m² for the optimal m-leaf values."
requires: [D-BALANCE, T-TREE, T-TREE-FACTORS, L-INCLUSION, L-BANK-BOUND]
---

# An explicit upper price for every split

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-INCLUSION](lem-inclusion-motion.md) · [L-BANK-BOUND](lem-bank-bound.md)

Write $\ell=2R=1/(qr)$ for the length of the old interval
$[a,b]$, $u$ for its midpoint, and $\beta=\min(q,r)/(q+r)$
for the smaller child's relative length. The quantity to which
we compare the gain is

$$
W(q,r)=\ell^2\beta(1-\beta)=\frac{1}{qr(q+r)^2}.
$$

The initial split satisfies the stated bound since $s<1/2$.
Otherwise keep the **old** balancing tip $-h$. By
[T-TREE-FACTORS](thm-tree-factors.md#why-there-is-exactly-one-solution-above-the-cutoff)
the old bank probability is at least $2/5$. Comparison with
the [slit unit disk](lem-bank-bound.md#the-comparison)
gives $2/5\le 1-(4/\pi)\arctan\sqrt h$, so the log-coordinate
height $-\log h/\pi$ exceeds $2/5$.

At this tip, let the increases of the upper arc and bank
probabilities be $A$ and $B$. The balanced gain is a convex
combination with both weights at most $2/3$. Indeed the changes
of the two probabilities when the new domain is rebalanced
have opposite signs, with the absolute bank change between
one and two times the absolute upper change by
[the tip comparison](lem-inclusion-motion.md#how-far-can-the-common-tip-be-from-balance).
This argument only uses the comparison of the two target
probabilities on the opened interval. It also applies at
small degree. Thus it suffices to bound $2(A+B)/3$.

## The old flux

Use $\zeta=x+iy$ with $w=-\exp(\pi i\zeta)$ as in
[D-BALANCE](def-balance.md), and the positive Green function
$G$ with singularity $-\log|w|$ at zero, pulled back periodically.
The old arc is $\zeta=u+R e^{i\phi}$, $0<\phi<\pi$.
Its first-exit density satisfies

$$
\frac{1}{2\pi}\partial_{\rm in}G\le M\sin\phi,\qquad
M=
\begin{cases}
\min(1,10e),&e=\min(a,1-b)>0,\\
\min(1,9\ell),&e=0 .
\end{cases} \tag{1}
$$

The flux formula follows by mapping to the disk with zero fixed
and differentiating minus the log modulus of the map. First,
$G\le\pi y$ by comparison with the disk. In fact

$$
G\le\pi\operatorname{Im}\left(\zeta+
                       \frac{R^2}{\zeta-u}\right)
 =\pi y\left(1-\frac{R^2}{|\zeta-u|^2}\right).
$$

The right side is nonnegative on the boundary. On large
semicircles the positive part of the difference is $O(1/|\zeta|)$
by the first bound. The maximum principle and the inward
derivative give (1) with $M=1$.

Two other majorants obtained the same way are

$$
\pi\operatorname{Im}\sqrt{\zeta^2+(2/5)^2},
\qquad
\pi y\left(1-\frac{1/4}{|\zeta-3/2|^2}\right). \tag{2}
$$

The first uses the vertical slit at zero, with the branch
asymptotic to $\zeta$ in the upper half-plane. The second uses
the upper disk on $[1,2]$. At $y<2/5$ the first divided by
$\pi y$ is at most $|x|/\sqrt{(2/5)^2-y^2}$ by squaring.
The corresponding quotient for the second is at most
$4(\max(1-x,0)+y^2)$ when $0\le x\le1$ or $1<x<2$.
Indeed for $d=1-x\ge0$ the quotient is
$4(d+d^2+y^2)/(1+4d+4d^2+4y^2)\le4(d+y^2)$, and for
$-1<d<0$ use $d+d^2<0$ outside the disk.

For an interior interval $e\ge2\ell$ since $q,r\ge2$.
If $e\le1/10$, on $|\zeta-u|=2R$ the horizontal distance
from the nearer end is at most $7e/4$ and $y\le e/2$.
Thus (2) bounds $G/(\pi y)$ by $15e/2$ there.
For an end interval with $\ell\le1/9$ the corresponding
distances are $3\ell/2$ and $\ell$, giving $27\ell/4$.
On this outer semicircle the first majorant with radius
$R$ equals $3\pi y/4$. Compare in the intervening
half-annulus, restricted to the domain, with $4/3$ times
the indicated bound times that majorant. Its normal derivative
at radius $R$ proves (1). All comparisons on the periodic
lift use only boundary inequalities and the decay at infinity.

## Reaching either target

Stop at the old arc. For $A+B$ the remaining payoff is the
probability of reaching either unchanged target. Drop the
smaller new disk to increase this probability. The larger
one has center $u'=u\pm\beta R$ and radius $R'=(1-\beta)R$.

First take $e>0$. Before reaching either target a path must
leave $0<x<1$ through a vertical side. Under the map

$$
\xi=\zeta+\frac{(R')^2}{\zeta-u'}
$$

the exterior of the larger half-disk maps conformally to
the upper half-plane. The left vertical side maps to
$\operatorname{Re}\xi\le0$ and the right side to
$\operatorname{Re}\xi\ge1$. The starting points on the old
arc satisfy $a-R\le\operatorname{Re}\xi\le b+R$.
The probability is therefore at most

$$
\frac{2}{\pi}\operatorname{Im}\xi
\left(\frac{1}{a-R}+\frac{1}{1-b-R}\right).
$$

Indeed use the two quadrant exit probabilities and
$\arctan v\le v$ for $v\ge0$. On the old arc,

$$
\int_0^\pi\sin\phi\,\operatorname{Im}\xi\,d\phi
 =\frac{\pi R}{2}(2\beta-\beta^2).
$$

To check this, expand $1/(e^{i\phi}\mp\beta)$ in negative
powers of $e^{i\phi}$ and keep the first sine term.
Combining with (1) and the arc element $R\,d\phi$, the
balanced gain divided by $W$ is at most

$$
M\frac{2-\beta}{6(1-\beta)}
 \left(\frac{1}{a-R}+\frac{1}{1-b-R}\right)
\le\frac M2\left(\frac{1}{a-R}+\frac{1}{1-b-R}\right).
$$

This is below 8. For $e\le1/5$ the sum is bounded by
$4/(3e)+1/(1-7e/4)$, which suffices using $M$.
For $e\ge1/5$ use $8/(3e)$.

For $e=0$ write $\ell=1/r$ after exchanging denominators
if needed, and use the coordinate from the shared endpoint
(reflect the strip horizontally at the right end). The larger
child shares that endpoint and has length $1/(r+1)$.
Inverting by $1/\bar\zeta$ puts the two arcs on the vertical
lines with real parts $r,r+1$. The vertical sides of the
original strip have images of real part at most one.
To reach a target a path must therefore reach abscissa one
before $r+1$, which has probability at most $1/r=\ell$ from
the old arc. By (1) the balanced gain is at most $2M\ell^2/3$.
Dividing by $W$ gives at most
$(2/3)\min(1/\ell,9)(1+\ell)^2\le 200/27<8$.

## Counting possible prices

The region $qr(q+r)^2\le X$ in the positive quadrant has
area $\pi\sqrt X/2$, by setting $q=vr$ and integrating
$1/(2\sqrt v(1+v))$. Every positive integer pair there
accounts for a disjoint unit square to its lower left, up
to boundaries. A denominator pair identifies its interval
by repeated subtraction. Thus among $m$ splits there is
one with $W\le\pi^2/(4m^2)$, and a smallest $W$ is terminal
by strict decrease along ancestry. Remove it in a winning
$(m+1)$-leaf tree of [T-TREE](thm-tree.md). The upper bound
just proved gives $s_{m+1}-s_m\le2\pi^2/m^2$.
