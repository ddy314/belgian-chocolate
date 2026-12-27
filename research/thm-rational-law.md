---
id: T-RATIONAL-LAW
status: proved
statement: "At any reduced fraction v=a/q in [0,1] with q=o(√m), every incident leaf I in every optimal m-leaf partition satisfies (mq)² |I|³ w(v)→24b/π². The assertion is uniform along such sequences, including both ends. The two adjacent lengths at an interior fraction are asymptotically equal."
requires: [T-OPTIMAL-MESH, T-MARGINAL, L-SHIELD, L-END-SPLIT, L-RESPONSE, L-TIP, T-CONSTANT]
---

# A common local law at rational points

[Order and accuracy](main-asymptotic.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-MARGINAL](thm-increment-limit.md) · [L-SHIELD](lem-shielding.md) · [L-END-SPLIT](lem-end-split.md) · [L-RESPONSE](lem-boundary-response.md) · [L-TIP](lem-tip-weights.md) · [T-CONSTANT](thm-leading-constant.md)

Let $P$ be any optimal $m$-leaf partition. For a reduced fraction
$v=a/q$ with $q=o(\sqrt m)$ the [mandatory splits](thm-optimal-mesh.md#the-two-ideals)
ensure that $v$ is a vertex for large $m$. Use the density $w$
from [L-RESPONSE](lem-boundary-response.md#the-density) and
$b=\lim m(s_\infty-s_m)>0$. For each incident leaf $I$ we prove

$$
\boxed{\displaystyle
 |I|=\left(\frac{24b}{\pi^2 w(v)}\right)^{1/3}
              (mq)^{-2/3}(1+o(1)).} \tag{1}
$$

In the interior the coefficient comes from two touching disks.
At the ends it comes from a disk tangent to a side carrying a
different boundary value. The same expression holds in both
cases.

## Initial estimates

Let the other denominator of $I$ be $r$. The two bounds on
$W(q,r)$ in [T-OPTIMAL-MESH](thm-optimal-mesh.md) give

$$
r/q\to\infty,\qquad r\asymp m^{2/3}q^{-1/3},\qquad
A=|I|\asymp(mq)^{-2/3}.
$$

Indeed $q+r\ge c\sqrt m$ for a leaf. Its parent has denominators
$q,r-q$, with $W$ comparable to that of the leaf, and is a
split. Consequently $\epsilon_0=q^2A=q/r\to0$. Splitting $I$
shrinks its incident length to $A'=A/(1+\epsilon_0)$ and
makes a side leaf of length $O(q^2 A^2)=o(1/m)$. Conversely
the sibling of $I$ has that same order of length. It is a
leaf since a split requires length at least $c/m$ by (4) of
T-OPTIMAL-MESH. We can therefore undo the last split on this
branch, with relative change in $A$ tending to zero.

## Interior scaling

Suppose $0<v<1$, and take the right leaf for $I$, reflecting
if necessary. Let the opposite length divided by $A$ tend
along a subsequence to $\rho\in(0,\infty)$, possible by the
initial bounds. Put $\zeta=v+A z$ and use the balanced tip
$h=h_P$. The distance $e$ from $v$ to the global ends is
at least $1/q$, so $A/e\to0$. The limiting domain in this
coordinate is

$$
\mathcal D_\rho=\mathbb H\setminus(K_{[-\rho,0]}\cup K_{[0,1]}) .
$$

We justify discarding every other obstacle at this scale.
Use the [sum over small denominators](thm-optimal-mesh.md#a-useful-scale-and-a-sum-over-small-denominators)
with $M\ge c m$. For fixed $D_0>1$ the sum (2) there up to
$D=D_0 q$ is $O_{D_0}((q/\sqrt m)^{8/3})=o(1)$.
For any interval in that sum the distance from its indicated
endpoint to $v$ is at least $1/(D_0 q^2)\gg A$, and its
length is $o(1)$ times this distance. Thus the sum in the
[shielding estimate](lem-shielding.md#one-obstacle) for these
intervals still tends to zero at $\zeta=v+A z$ for $z$ in a
compact subset of $\mathbb H$. Intervals with smaller
denominator above $D_0 q$ have lengths at most
$C D_0^{-2/3} A$. Their contribution to the sum is
$O(D_0^{-2/3})$ on the compact set by integration over their
disjoint bases. Send $D_0$ to infinity. This also proves that
all other rescaled obstacles disappear on compact subsets of
the upper half-plane. The estimates persist if we undo the
last split on either branch, since that only removes a side
interval and changes the incident length by a relative $o(1)$.

Write $g_h(v)$ and $d_h(v)$ for the normal derivatives of the
smooth Green function and the smooth weighted payoff in the
log coordinate at $v$. By the Green flux formula
$g_h=2\pi p_h$, with $p_h$ the smooth exit density. The
[corner charts](lem-shielding.md#uniform-estimates-on-the-closed-arc)
give uniformly

$$
g_h(v)\asymp e,\qquad d_h(v)\asymp 1/e,\qquad
g_h(v)d_h(v)=2 w(v)+o(1).
$$

For the last formula use convergence of the normalized maps
in the squared coordinates and the half-plane Poisson formula.
The factor in $p_h$ from the pole converges uniformly, and
the factors of $e$ in the product cancel as in the
[weight calculation](lem-boundary-response.md#the-density).
Divided by $A g_h(v)$ and $A d_h(v)$ respectively, the smooth
functions at $v+A z$ tend to $\operatorname{Im}z$ on compact
sets. Taylor errors after division are $O(A/e)$ there, since
the second derivatives are bounded for the Green function and
$O(e^{-2})$ for the payoff by reflection.

For the corresponding functions **after** removal of the row,
the normalized limits are both

$$
Y_\rho(z)=\operatorname{Im}z-
 V_{K_{[-\rho,0]}\cup K_{[0,1]}}(z)
$$

with the [flat potential](def-flat-capacity.md). Indeed the
other obstacles have vanishing relative effect as just proved.
The two incident disks contribute a bounded change after
normalization by the maximum of the smooth data there.
Any subsequential limit is harmonic, vanishes on the two
arcs and the remaining real axis, and differs from height
by a bounded function. The zero data follow by domination
by the smooth functions at the real axis and reflection
on the two arcs. For varying radii use the exact scaling of
each disk about zero when reflecting near its open arc.
Bounded uniqueness follows by stopping in a growing
half-disk, since the probability of reaching its outer arc
tends to zero. This proves the limits and convergence of first
derivatives on compact subarcs. The same argument works with
the incident disk shrunk to $A'$ and no new side leaf, using
$A'$ as scale and observing that the opposite ratio still
tends to $\rho$.

## The variation with two disks

Use the Green flux calculation of
[L-END-SPLIT](lem-end-split.md#integrating-across-the-moving-arc)
on the semicircle $\Gamma$ on $[0,1]$. Its displacement factor
in the inward normal is $x=\operatorname{Re}z$.
Write $\epsilon=1-A'/A\sim q^2A$.
In the old exit density the leading factor is
$A g_h(v)/(2\pi)$ times $\partial_{\rm in}Y_\rho$.
In the new weighted payoff on the old arc it is
$\epsilon A d_h(v)$ times $x\partial_{\rm in}Y_\rho$.
Both normalized quantities are uniformly bounded. For the
density compare the old Green function in an annulus around
the disk with the logarithmic barrier used in L-END-SPLIT,
now of size $O(A g_h(v))$. For the payoff the smaller disk
can be at distance at most $\epsilon A$ from the old arc.
Escape to a fixed multiple of $A$ before hitting it costs
$O(\epsilon)$ by the tangent disk estimate, and the smooth
payoff after escape is $O(A d_h(v))$ since $A/e\to0$.
The new side leaf costs $O(q^4 A^4)=o(q^2 A^3)$ by the
single-interval estimate.

Apply dominated convergence and the
[balance identity](lem-end-split.md#a-useful-balance-identity).
Both individual increases are bounded by constant multiples
of the weighted gain before restoring the side leaf. The
resulting balanced gain is

$$
s(P_{\rm split})-s(P)
 =w(v) q^2 A^3\big(F(\rho)+o(1)\big),\qquad
F(\rho)=\frac1\pi\int_\Gamma x
        (\partial_{\rm in}Y_\rho)^2\,ds . \tag{2}
$$

The same formula gives the cost of undoing the last split,
by using the slightly larger leaf as the starting leaf for
(2). All limiting arguments just used apply to that sequence,
and the tip still tends to $H$.

The function $F$ is positive and nonincreasing. Enlarging
the left disk decreases $Y_\rho$ by comparison, so its inward
derivative decreases on the fixed right arc. Positivity follows
from the positive harmonic function on the interior and zero
data on this arc. At $\rho=1$ the conformal map

$$
G(z)=\frac{\pi}{2\sin(\pi/(2z))}
$$

takes the domain to $\mathbb H$, with $G(z)=z+O(1/z)$ at
infinity. In fact $1/z$ fills the lower half-strip with real
part between $-1$ and $1$ and sine maps the rescaled strip
onto the lower half-plane. Its imaginary part after applying
the full map $G$ is $Y_1$ by bounded uniqueness. With
$z=1/(1-it)$, $G(z)=\pi/(2\cosh(\pi t/2))$ and
$ds=x\,dt$, so

$$
F(1)=\frac1\pi\int_0^\infty
  \left(\frac{d}{dt}\frac{\pi}{2\cosh(\pi t/2)}\right)^2dt
=\frac{\pi^2}{24}.
$$

## The two lengths must agree to first order

Adding a split gains at most $s_{m+1}-s_m$, and undoing one
costs at least $s_m-s_{m-1}$. By [T-MARGINAL](thm-increment-limit.md)
both bounds equal $(b+o(1))/m^2$. Thus (2) and its counterpart
on the left give

$$
m^2w(v)q^2 A^3 F(\rho)\to b,\qquad
m^2w(v)q^2 A^3 \rho^3 F(1/\rho)\to b.
$$

If $\rho>1$, then $F(\rho)\le F(1/\rho)<\rho^3 F(1/\rho)$.
The reverse contradiction holds for $\rho<1$. Hence $\rho=1$
on every subsequence and the expression for $F(1)$ proves (1)
in the interior.

## Endpoints and maximum mesh

At zero, [L-END-SPLIT](lem-end-split.md) gives coefficient
$d_0=(1-\lambda)\pi\gamma/12$. The density formula at that
quadrant gives $w(0)=2(1-\lambda)\gamma/\pi$ by letting
$x\downarrow0$. Thus $d_0=\pi^2 w(0)/24$. The law at zero
is exactly the [first branch limit](thm-increment-limit.md#identifying-the-price).

At one use the reflected coordinate
$(1-\bar\zeta)/(2-\bar\zeta)$ with unit scale at one. The
upper side becomes vertical, and the interval $[1-A,1]$
gives a half-disk of length $A/(1+A)$. Its next length is
$A/(1+2A)$. The side intervals still have height $O(x^2)$
at horizontal distance $x$ from the corner in this chart.
Thus the [scaled corner proof](lem-end-split.md#a-scaled-corner)
applies verbatim with upper weight $\lambda$ in place of
$1-\lambda$, and the same relative shrink asymptotic to $A$.
The coefficient is $\lambda\pi\gamma_1/12=\pi^2 w(1)/24$,
where $\gamma_1$ is the Green coefficient in this quadrant.
The two-sided comparison by T-MARGINAL proves (1) there too.

In particular the largest leaf has a sharp constant,

$$
\lim_{m\to\infty} m^{2/3}\max_{I\in P}|I|
=\max_{v=a/q\in[0,1]\ {\rm reduced}}
  \left(\frac{24b}{\pi^2 q^2 w(v)}\right)^{1/3}.
$$

The maximum on the right is attained since $w$ is bounded
below by a positive constant. For the upper limit apply (1)
to bounded denominators. Leaves with both denominators
tending to infinity have $m^{2/3}|I|\to0$ by
[the mesh bound](thm-optimal-mesh.md#a-useful-scale-and-a-sum-over-small-denominators).
Testing any fixed rational gives the lower limit.
