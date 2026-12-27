---
id: T-FLAT-SECOND
status: proved
statement: "Uniformly for a,b in compact positive intervals, E(1;a/R,b/R)=κR²/(ab)+C(a,b)R^(4/3)+Oη(R^(1+η)) for every η>0. The coefficient C is the explicit sum of the two one-sided endpoint terms and the interior reduced-fraction finite part in (1)."
requires: [D-CELL, T-FAREY-SHARP, T-FAREY-SECOND, L-FLAT-REMAINDER, L-CELL-TOLL, L-CONTACT-COST]
---

# The second term for a flat cell

[Order and accuracy](main-asymptotic.md) · [D-CELL](def-cell-energy.md) · [T-FAREY-SHARP](thm-farey-sharp.md) · [T-FAREY-SECOND](thm-farey-second.md) · [L-FLAT-REMAINDER](lem-flat-remainder.md) · [L-CELL-TOLL](lem-cell-toll.md) · [L-CONTACT-COST](lem-contact-cost.md)

Let $a,b$ range over a compact positive interval,
$D(x)=a(1-x)+b x$ and $\psi=D^{-4/3}$.
With the finite part of [T-FAREY-SECOND](thm-farey-second.md)
and the two coefficients of [L-CONTACT-COST](lem-contact-cost.md),
put
$$
 C(a,b)=2g_2\mathcal L(\psi)+(g_1-g_2)(a^{-4/3}+b^{-4/3}).
                                                               \tag{1}
$$
These constants are bounded on this range by the uniform
tail estimate for the finite part. We prove
$$
 E(1;a/R,b/R)=\frac{\kappa R^2}{ab}+ C(a,b)R^{4/3}
                              +O_\eta(R^{1+\eta}).             \tag{2}
$$
In particular, for a fixed pair $p,r$ with $r/2\le p\le r\to0$,
a leaf price $\lambda$ and capacity multiplier $w$, both in compact
positive intervals, the minimum is
$$
 \frac{\kappa\sqrt{\lambda w}}{pr}+
 \lambda^{2/3}w^{1/3} C(p/r,1)r^{-4/3}
                           +O_\eta(r^{-1-\eta}).               \tag{3}
$$
This is (2) with $R=(w/\lambda)^{1/4}/r$, multiplied by $\lambda$.

## Changing the two endpoint factors

Use log averages with $R'=Re^{hv}$ and $h=R^{-1/2}$ or twice
this width. The [reduction for comparable denominators](thm-farey-sharp.md#recovering-the-hypothesis-for-the-second-pass)
gives an absolutely convergent sum of $J$ for the cell
$E(1;a/R',b/R')-1$. It replaces the two endpoint factors
$D$ by their value at the mediant $x$ of denominator $c$.
This gives precisely the sum $\mathcal S(R')$ with weight
$D^{-4}$. We improve the error in that replacement by
using the angular variation after convolution.

In fact on a dyadic band with smaller integer denominator
$q\asymp X$, $c\asymp Y$, there are $O(XY)$ nodes and
each relative change is $O(1/(XY))$. By the clipped
formula of [L-CELL-TOLL](lem-cell-toll.md), the cost in
the elementary part $P$ is $O(1)$ per band. The sum of
the denominators remains $c D(x)/R'$ exactly, so the
entire contact singularity is unchanged. For $K_0$
the normalized angle changes from $\theta_0$ to $\theta_1$
with
$$
 \left|\int_{\theta_0}^{\theta_1}
                  \frac{d\theta}{\theta(1-\theta)}\right|
       \ll1/(XY),
$$
since this is the change in the logarithm of the ratio.
By [(2) of L-FLAT-REMAINDER](lem-flat-remainder.md)
the integral of its absolute angular derivative over the
logarithmic scale is bounded by
$C A(Y/R)/(\theta(1-\theta))$ with
$A(u)=\min(u^{-1/3},u^{-4})$.
The averaged change on this band is therefore
$O(h^{-1} A(Y/R))$ in total. To justify the integrated
derivative formula one may first integrate on the fixed
compact angular interval between these two positive angles.
The test there is locally Lipschitz. Fubini and the
$O(1/h)$ bound on the convolution kernel apply directly.

Per band this costs $O(R^{5/6})$ or less. There are
$O(\log^2 R)$ bands through $Y\le R^4$ and the absolute
tail estimate from T-FAREY-SHARP still applies.
Now use the final error in [that theorem](thm-farey-sharp.md)
and $I(D^{-4})=\kappa/(ab)$. This proves (2) after averaging.
The price is concave as a function of $R^4$, so the
[same two averages](thm-farey-sharp.md#recovering-the-hypothesis-for-the-second-pass)
give the pointwise result, with an additional cost $O(R)$.
