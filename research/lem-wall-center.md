---
id: L-WALL-CENTER
status: proved
statement: "For an interior vertex in a mesh-bounded row with bounded J_G excess, use p=q/R small and terminal coordinates k₋,k₊ on the left and right. At fixed total 2H≍p^(−4/3) set d=(k₊−k₋)/2. For bounded d, increasing d by one costs w(v)(π/(2H))⁴/(2p⁴) times d+1/2−w′(v)/(4q²w(v))+O(√p) in the scaled loss (G∞−G)/μ. The estimate is uniform, even near the ends."
requires: [L-FAN-MOMENTS, L-PRICE-TRANSFER, L-RESPONSE, L-ARM-PRECISION, L-END-CURVATURE]
---

# The center favored by a pair of terminal walls

[Structure](main-structure.md) · [L-FAN-MOMENTS](lem-fan-moments.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-RESPONSE](lem-boundary-response.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [L-END-CURVATURE](lem-end-curvature.md)

Use the extended row, the two normalized fields and the
periodic coordinate $w$ of [L-FAN-MOMENTS](lem-fan-moments.md).
We also use $w(v)$ for the smooth response density, always
with its argument displayed. Now put walls back at
horizontal positions $-k_-,k_+$ and set
$$
 H=(k_++k_-)/2\asymp N=p^{-4/3},\qquad
 d=(k_+-k_-)/2,\qquad \omega=\pi/(2H).
$$
All positions are in the allowed box for the terminal
changes of [L-ARM-PRECISION](lem-arm-precision.md),
so the moving ends pass only unsplit cells. In particular
the two walls in $w$ give the same domain as in $z$
at grid positions. Denote the scaled balanced loss by
$B(d)=(G_\infty-G)/\mu$ at a grid position of this center,
with $\mu=\Phi'(s_\infty)/R^4$. For $d$ bounded and $H$
fixed we will prove
$$
 B(d+1)-B(d)=\frac{w(v)\omega^4}{2p^4}
   \left(d+\tfrac12-\frac{w'(v)}{4q^2w(v)}+O(\sqrt p)\right).
                                                               \tag{1}
$$
In particular the scale of the prefactor is $1/N$.

We compare the fixed-tip losses by continuously translating
the two vertical walls **in the periodic coordinate**.
We need control at the scale of the second sine coefficient,
including the change caused by the presence of both walls.

## Negative powers after cutting off the strip

For the normalized payoff or Green function denote the
extended field by $U$ and the field with walls by $U_d$.
In the common half-annulus $K/2<|w-d|<H$, with $K=C_2/p$
as before and $C_2$ sufficiently large, odd reflection
gives a harmonic Laurent series in $w-d$. Write $A_{j,d}$
for its coefficients of $\operatorname{Im}(-(w-d)^{-j})$,
$j\ge1$. The reflected function is single-valued and odd,
so there is no logarithm. We claim
$$
 A_{1,d}=1+O(p),\qquad A_{2,d}=\sigma_U-d+O(\sqrt p),
 \qquad |A_{j,d}|\le C^j K^{j-2}\quad(j\ge2).               \tag{2}
$$
The infinite field has these bounds by (3) of L-FAN-MOMENTS
and translation by a bounded distance. We show that the
negative coefficients in the correction $V=U-U_d$
are at most $C^j K^j/H^2$.

Indeed $0\le V\le C/H$ throughout the wall domain.
This follows by stopping on the two new walls and (2)
of L-FAN-MOMENTS. For the Green function the pole cancels.
On the **original inverted chart** $z$ take a semicircle
of radius $H/3$ about zero. Extend the data of $V$ on it
by zero below the graph, then let $V_0$ be their ordinary
harmonic extension to the half-disk with zero data on the
diameter. On $|z|\le H/4$ this function extends oddly and
has gradient $O(H^{-2})$ by interior estimates.

Choose an absolute large $r_0$ such that outside
$|z|=r_0$ and up to the semicircle the domain is simply
above the graph of height at most one. On $|z|=r_0$
the function $V$ is $O(H^{-2})$. To see this, let $b$
be its supremum there. In the rest of the domain inside
that cut its supremum is at most $b$, since all other data
are zero there and the singularity at the original pole
is removable. On $|z|=2r_0$ we have
$$
                        V\le \theta b+C H^{-2},\qquad \theta<1 .
$$
In fact the probability of reaching the inner semicircle
in the upper half-plane is at most a fixed $\theta<1$
from twice its radius, and the probability of first
reaching the large outer one is $O(1/H)$. Both are
ordinary half-disk estimates by inversion. The supremum
on the second cut is at least $b$ by comparison in the
whole inner region, giving the bound. This argument
uses the maximum principle through the pole, without
a prescribed value there.

Throughout $r_0\le|z|\le H/3$ above the graph,
$$
                         |V-V_0|\ll H^{-2}.
$$
The inner circle has this bound, the outer circle has
zero difference, and on the graph $V_0=O(H^{-2})$ by
its gradient bound near the diameter away from the
outer circle. For precision near the outer endpoints
one may instead compare on the half-disk of radius $H/3$
using the following boundary estimate. On the circular
arc within height $H/20$ of the real axis one has
$V(z)\ll y/H^2$ since $V\le U\le U_0^{\rm sm}$,
where $U_0^{\rm sm}$ is the normalized smooth field in
(2) of L-FAN-MOMENTS. On the remainder use $C/H$.
Hence $V_0\ll y/H^2$ throughout by comparison with a
multiple of $y$. This supplies the graph bound everywhere.

On the two semicircles $|w-d|=K,2K$ we may replace
$V_0(z)$ by $V_0(w)$ at cost $O(H^{-2})$, by the
bounded coordinate displacement and the interior gradient
bound. This last function has only positive powers about
$d$. Taking each sine coefficient at the two radii and
eliminating the positive power gives the claimed
$O(C^j K^j/H^2)$ bound. Since $K^2/H^2\ll p^{2/3}$,
(2) follows.


## Evaluating the gradients on the two verticals

For $W=w-d$ use the sine map in the half-strip
$|\operatorname{Re}W|<H$, $\operatorname{Im} W>0$.
Let $P_j(W)$ be the coefficient of $u^{j-1}$ in
$$
 \operatorname{Im}\frac{-\omega\cos(\omega u)}
                      {\sin(\omega W)-\sin(\omega u)}
$$
for real $u$ near zero. The expression before taking the
imaginary part has principal term $-1/(W-u)$, with
jointly regular remainder near $W=u=0$. Hence $P_j$
has just the one negative term
$\operatorname{Im}(-W^{-j})$ and vanishes on all three
sides away from the source. In the region beyond a
sufficiently large multiple of $K$ we have
$$
                   U_d=\sum_{j\ge1} A_{j,d} P_j(W).
$$
For details, use the analytic kernel before taking the
imaginary part. On $|W|\le cH$ its regular remainder
is $O(1/H)$ for $|u|\le2cH$ for small fixed $c$.
The negative parts converge when $|W|$ is above the
coefficient radius in (2). For $|W|\ge cH$ use
$|u|\le c'H$ with $c'$ small in terms of $c$ and
the kernel bound $O(\exp(-\omega\operatorname{Im}W)/H)$,
by scaling. Cauchy's estimate thus gives convergence
there, including for normal derivatives by differentiation.
The difference extends across the removed half-disk by
its positive Laurent part, is zero on the entire strip
boundary and tends to zero at the upper end. It is zero
by the maximum principle.

At $W=\pm H+iy$ put $v_y=\omega y$. The generating
function for the inward derivatives is
$$
 \omega^2\,\frac{\cos(\omega u)\sinh v_y}
                    {(\cosh v_y\mp\sin(\omega u))^2}.
$$
The even and odd parts here refer to the two choices
of **wall**. After removing the common factor
$D_y=\omega^2\sinh v_y/\cosh^2 v_y$, the inward derivative
of $U_d$ is
$$
 A_{1,d}+O(K/H^2)
       \ \pm\ \left(\frac{2\omega A_{2,d}}{\cosh v_y}
                              +O(K^2/H^3)\right).           \tag{3}
$$
The first error, common to the two signs, starts with $j=3$,
the second, antisymmetric, with $j=4$. Indeed after factoring
out $D_y$ the kernel is uniformly bounded on a complex
$u$ disk of radius $cH$. Apply (2) and sum the two series.
The parity is needed since a bound on the sum of both errors
alone would be too large in the comparison.

## Translating both walls

Let $\mathcal D(d)$ be the scaled fixed-tip loss $R^4D$.
Use the two fields, with smooth normal slopes $a_U,a_G$.
Their product is $2w(v)$ by [the density formula](lem-boundary-response.md#the-density).
Let $L_\pm$ denote the product of their two normalized
inward derivatives at the right and left walls respectively.
Then
$$
           \mathcal D'(d)=-\frac{w(v)}{\pi p^4}
                                \int_0^\infty(L_+-L_-)\,dy.  \tag{4}
$$
Here is a direct justification. For a positive increment
$\Delta$ take the common domain, with right wall from
the old domain and left wall from the new one. The change
of the unnormalized payoff is harmonic with zero data
apart from these verticals. On the right it equals the
new payoff at distance $\Delta$ from its wall, on the left
minus the old one at that distance. Integrate against
the inward Green derivatives of the common domain divided
by $2\pi$. The density times arclength is conformally
invariant. Dividing by $\Delta$ gives the two inward
derivatives with the indicated signs in the limit. To
check continuity, the same strip series apply also in
the common domain, whose width changes by $\Delta$.
All fields converge locally as the walls move: in nested
domains the difference is bounded by the supremum of the
larger field on the extra cuts, $O(\Delta)$ for fixed $H$
by the differentiated strip kernels. For the Green function
cancel the common pole. Bracket nonnested domains by nested
ones. Odd reflection at common real arcs and the two
coefficient circles now give continuous coefficients.
The wall derivatives and boundary quotients are dominated
by $C_H e^{-\omega y/2}$ by the same kernels on a narrow
vertical strip. Negative increments work identically.
Undo the normalizations and use $R^4/q^4=p^{-4}$ to get
(4).

By (2),(3),
$$
 L_+-L_-=4\omega D_y^2
 \left(\frac{\sigma_U+\sigma_G-2d}{\cosh v_y}+O(\sqrt p)\right).
$$
The relative error scale uses $K^2/H^2\ll p^{2/3}$.
Now
$$
 \int_0^\infty\frac{\sinh^2 v}{\cosh^5 v}\,dv
   =\pi/4-3\pi/16=\pi/16,\qquad
 \frac{\sigma_U+\sigma_G}{2}=\frac{w'(v)}{4 q^2 w(v)},
$$
the latter by differentiating the product of slopes.
Hence
$$
 \mathcal D'(d)=\frac{w(v)\omega^4}{2p^4}
           \left(d-\frac{w'(v)}{4q^2w(v)}+O(\sqrt p)\right).
$$
Integrate from $d$ to $d+1$ and use the
[balanced difference estimate](lem-price-transfer.md#a-difference-estimate)
at the two grid positions, comparing through the row with
both shorter walls. The two steps cost $O(R^{-2})$ of
transfer error, and $NR^{-2}=p^{2/3}/q^2\ll\sqrt p$.
This proves (1). In particular an absolute change in the
first sine coefficient of order $p$ produces no uncertain
translation of order $Np$ in the allocation between the sides.
