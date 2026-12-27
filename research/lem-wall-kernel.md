---
id: L-WALL-KERNEL
status: proved
statement: "In a window of L-FAN-TRANSPORT keep any two terminal positions k≍N fixed. The change in a wall marginal due to exterior splits at signed scaled distances D with Z⁻¹≪|D|≪Z^(−1−b) is the sum of the exterior gains times γᵥ aᵢ(D⁻²+βᵢ D⁻³+O(Z^(2/3) D⁻²)), with γᵥ≍1, aᵢ the initial wall gain and one common βᵢ=O(Z^(−2/3)). The bound is uniform over the order of insertion as in (1)."
requires: [L-FAN-TRANSPORT, L-ARM-VARIATION, L-CENTER-KERNEL, T-TWO-SPLIT-SIZE, T-SPLIT-INTERACTION, L-RESPONSE, L-PRICE-TRANSFER, L-CONTACT-COST, L-TIP]
---

# The first two powers of distance in the marginal interaction

[Structure](main-structure.md) · [L-FAN-TRANSPORT](lem-fan-transport.md) · [L-ARM-VARIATION](lem-arm-variation.md) · [L-CENTER-KERNEL](lem-center-kernel.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-RESPONSE](lem-boundary-response.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-TIP](lem-tip-weights.md)

Use the notation of L-FAN-TRANSPORT and let the terminal
positions $k$ belong to the box in L-ARM-VARIATION.
Gains are increments of
$$
      F=R^4 G/\Phi'(s_\infty),\qquad G=\alpha^2 ,
$$
the negative of $U$ there up to a constant. Starting at the
initial exterior $E_0$ insert exterior changes from the
window parent first, keeping $k$ fixed. For a split $e$
let $g_e$ be its gain at this insertion and $D_e$ the
**signed** distance of its base midpoint from $v$, positive
to the right, in units of $R^{-2}$. Write $d=|D_e|$.
Let $a_i$ be the initial gain of the terminal step from
$k$ to $k+\mathbf e_i$ at $E_0$. The increment $I_{ie}$
in this gain when adding $e$ satisfies
$$
 I_{ie}=\gamma_v a_i g_e
    \big[D_e^{-2}+\beta_i D_e^{-3}+O(Z^{2/3}d^{-2})\big]
       \qquad (Z^{-1}\ll d\ll Z^{-1-b}).                     \tag{1}
$$
Here $\gamma_v\asymp1$ can be fixed for the whole window,
independent of $i,k$. The number $\beta_i=O(Z^{-2/3})$
may depend on $k,i$ but is the same for all $e$ including
both sides. All estimates hold for any parent-first order.
For other exterior changes $0\le I_{ie}\ll d^{-2}$ by
[T-TWO-SPLIT-SIZE](thm-two-split-size.md), since
$d\gg Z^{-1}$ and a wall base has length $O(Z^{-2/3})$.
All intermediate trees have the two mesh bounds by the
uniform box and monotonicity of the weight.

## Positions of the turns in a common coordinate

Use the smooth marking $f$ of [L-RESPONSE](lem-boundary-response.md#the-density).
On the unit square of partial openings of the two splits
write $k_i,l_e$ for their real turn positions. We claim,
with $t=1/(zd)$ and $r_0=R^2$,
$$
\begin{aligned}
 r_0(k_i-f(v))&=O(Z^{-2/3}),\\
 r_0(l_e-f(v))&=f'(v)D_e+
 O\left(1+t^{-2/3}\log R+Z^{-4/3}/d+d^2/R^2\right).
                                                               \tag{2}
\end{aligned}
$$
Only the second line requires $d\ll Z^{-1-b}$. In this
band $t\gg Z^b$ and $t\ll1$ in the sense of a bounded
upper limit. The error on that line divided by $d$ is
$O(Z^{2/3})$.

Here are the harmonic measure details. Compare the bottom
mass up to a turn, including the whole adjacent ray, with
the smooth mass up to the reference point $x=v$ or
$x=v+D_e/R^2$. Including the ray avoids a jump at the
global end. The heights $\alpha$ and balancing tips differ
from the smooth ones by $O(R^{-2})$ by
[L-PRICE-TRANSFER](lem-price-transfer.md#a-difference-estimate)
and bracketing the fixed-tip losses for partial openings.
For the tip bound use the smooth first probability with
nonzero tip derivative, or the first probability's lower
slope on rows in [L-ARM-VARIATION](lem-arm-variation.md#freezing-the-tip-for-a-whole-box-of-positions).
Changing this tip in the smooth mass also costs $O(R^{-2})$:
the probability of hitting the exposed part is
$O(\sqrt{|\Delta h|})$ and the probability there of changing
the label is $O(\sqrt{|\Delta h|})$ by opening the tip,
as in [L-TIP](lem-tip-weights.md#the-weights-at-the-tip).
The two banks have identical labels. The marked Poisson
density on the segment is bounded above and below and
depends smoothly on $\alpha$.

For comparison at the same tip use the row before the two
partial attachments. A base of scaled length $l$ at scaled
midpoint distance $D$ from the reference point contributes
at most
$$
                       C l^2/(l+D)
$$
to the mass discrepancy multiplied by $R^2$. In fact the
probability of reaching its disk is $O(l/R^2)$ by the
[single-disk bound](lem-boundary-response.md#the-density).
For $D\ge 2l$ the smooth probability there of the opposite
label is $O(l/D)$ by the half-plane Poisson formula: the
reference is in a fixed compact interior interval and
the other jump stays away from the bottom. The same
estimate is uniform for the nearby smooth tips by reflection
in fixed interior disks and the corner charts. For a disk
carrying the reference turn charge the full $O(l)$.
This stopping argument also applies to partially attached
triangles: both banks and all possible new sides are inside
the old disk and have the same label except in the disk
of the indicated turn. A continuous path to another base
after entering such a partially opened triangle must exit
that triangle through its open side. Equivalently the
estimate can be made at the actual exit, which must be on
a portion contained in the same closed disk for the
corresponding label. Each disk is charged only its hit
probability.


For $x=v$ the two incident leaves cost $O(Z^{-2/3})$.
Sum the other terms by
[(3) of L-CONTACT-COST](lem-contact-cost.md#contacts-and-all-the-other-disks),
using $\sum M(u)/u\ll\log R+Z^{4/3}R^{2/3}\ll\log R$
over dyadic $u$. For $x=v+D_e/R^2$ the incident leaves
cost $O(Z^{-4/3}/d)$. Among the other leaves those whose
midpoints are at distances between $d/2$ and $2d$ from
$v$ have lengths $O(t^{-2/3})$ by the determinant bound
and the leaf bound. Summing $l^2/(l+D)$ for these costs
$O(t^{-2/3}\log R)$ by disjointness, first taking all
$D=O(t^{-2/3})$ together. For the rest use the same dyadic
sum about $v$ as before. Taylor expansion of $f$ proves (2).

## One common offset for the wall

Fix a partial opening $u$ of wall $i$, using the same
[cut coordinate](thm-split-interaction.md#two-cuts)
throughout. The change of its turn under insertion of
one exterior split, in units multiplied by $R^2$, is
$O(1/d)$. Indeed $|k_i-l_e|\gg d/R^2$ by (2) on the
main band. For $d$ larger we have $d\ge R$ for large $R$,
since $b>\nu/2$. Apply
[(2) of T-TWO-SPLIT-SIZE](thm-two-split-size.md#two-positions-on-the-segment),
using the first line of (2) here to keep $k_i$ in a compact
interior interval. In the [velocity formula](lem-center-kernel.md#differentiating-at-a-lower-turn)
the derivative of $k_i$ per unit $\log\alpha$ is
$O(R^2/d)$. Each move changes $\log\alpha$ by $O(R^{-4})$
also for this partial wall, by inclusion between the closed
and open trees with at most two extra steps.
The total $O(\sum 1/d)$ is $O(\log R)$ as above, since a
changing initial exterior leaf has $O(l^2)$ changes at
comparable distance. Consequently we can write
$$
 R^2(k_i-f(v))=f'(v)\,B_i(u)+O(\log R),\qquad |B_i(u)|\ll Z^{-2/3},
$$
using the turn at the initial exterior for $B_i$. Here
$f'$ is bounded away from zero. This comparison extends
through fully attached or removed exterior cuts by
continuity of the marking at the fixed partial wall.

In the same velocity formula the derivative of the radial
turn $c$ with respect to $\log\alpha$ is bounded. Therefore
$c$ throughout differs by $O(R^{-2})$ from its value $c_0$
on the first window row, by monotonicity of $\alpha$ on
nested parts of the motion and the mesh bounds. For changes
of $k$ use the common lower grid corner and at most two
nested parts.

## The two derivatives

Write $u,w$ for the increasing opening coordinates of $i,e$.
Use $K$ in the notation of [L-CENTER-KERNEL](lem-center-kernel.md),
at center zero. Then
$$
 \frac{F_{uw}}{F_u F_w}=\frac{\Phi'(s_\infty)}{2G R^4}(K+2).
$$
The double pole in (4) there has positive smooth coefficient
at the diagonal in our compact interior region. Evaluate
this coefficient at $k_i=l_e=f(v)$, $c=c_0$ and
$G=G_\infty$, and multiply by
$\Phi'(s_\infty)/(2G_\infty f'(v)^2)$ to define $\gamma_v$.
The variation of the coefficient and the relative
contribution of the simple pole and regular terms are
$O(d/R^2)=O(Z^{2/3})$. Hence the last display is
$$
         \gamma_v\left[D_e^{-2}+2B_i(u)D_e^{-3}
                                  +O(Z^{2/3}d^{-2})\right],
$$
since $B_i(u)^2/d^2\ll Z^{2/3}$. All bounds are uniform
in the open square.

In the integral replace $F_u F_w$ by the product of the
initial wall derivative (at $E_0$) and the exterior
derivative before attaching the wall step. Both derivatives
only decrease by [supermodularity on partial cuts](thm-split-interaction.md#sign-and-integration).
More precisely they are nondecreasing under any other
attachment in these same cut coordinates. To compare at
an endpoint use the same inequality for increments on
subintervals, then continuity and differentiation there.
Their product integral is bounded above by the product
of the two upper edge increments by the argument of
[T-TWO-SPLIT-SIZE](thm-two-split-size.md#integrating-the-derivative).
The wall increment has changed from $a_i$ by $O(Z)$
by (2) of L-FAN-TRANSPORT and the pair bound. The exterior
increment differs from $g_e$ by $O(d^{-2})$. Both initial
gains are comparable to one by that same two-split proof.
Thus the integral of the nonnegative product difference
is $O(Z)$. Exhaust the square from the interior. The lower
product integrates to $a_i g_e$, and the average of
$2B_i(u)$ against the initial wall derivative divided by
$a_i$ defines $\beta_i$. This yields (1).
