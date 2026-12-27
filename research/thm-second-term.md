---
id: T-SECOND-TERM
status: proved
statement: "For the full proper class, δ*−δₙ*=𝒞/n+𝒟/n^(4/3)+Oη(n^(−3/2+η)) for every η>0 on both parities, where 𝒟=2π cos(πs∞)g₂ B^(4/3)ℒ(w^(1/3))<0, B=κ∫√w and ℒ is the reduced-fraction finite part. The strict inverse satisfies N(ε)=𝒞/ε+𝒟𝒞^(−1/3)ε^(−2/3)+Oη(ε^(−1/2−η))."
requires: [D-STABILIZATION, T-TREE, T-CONSTANT, T-PRICE, L-CONTACT-COST, L-RESPONSE, T-FAREY-SECOND, T-PRICE-SECOND, L-PRICE-TRANSFER, L-PHYSICAL-SHARP, L-PHYSICAL-PRICE, L-PINNED-ARMS, L-DISK-CHANGE, L-SECOND-SIGN]
---

# The second term in the order loss

[Order and accuracy](main-asymptotic.md) · [D-STABILIZATION](def-stabilization.md) · [T-TREE](thm-tree.md) · [T-CONSTANT](thm-leading-constant.md) · [T-PRICE](thm-price-limit.md)

[Contact cost](lem-contact-cost.md) · [Density](lem-boundary-response.md) · [Finite part](thm-farey-second.md) · [Priced expansion](thm-price-second.md) · [Price transfer](lem-price-transfer.md) · [Physical cells](lem-physical-sharp.md) · [Length sums](lem-physical-price.md) · [Incident lengths](lem-pinned-arms.md) · [Local losses](lem-disk-change.md) · [Sign](lem-second-sign.md)

Use the [circular response density](lem-boundary-response.md)
$w$ of L-RESPONSE. It is positive and smooth on $[0,1]$ by the
squared corner charts and removal of the endpoint factors.
Put

$$
B=\kappa\int_0^1\sqrt w,\quad
g_2=\frac32(\pi^2/24)^{1/3},\quad
D=2g_2\mathcal L(w^{1/3}).
$$

Here $g_2$ is the [cost per side of a touching pair](lem-contact-cost.md).
For a smooth $\psi$, the functional of
[T-FAREY-SECOND](thm-farey-second.md) is

$$
\mathcal L(\psi)=\lim_{Y\to\infty}\left[
\frac{\psi(0)+\psi(1)}{2}
+\sum_{2\le q\le Y}q^{-4/3}
\sum_{\substack{1\le a<q\\(a,q)=1}}\psi(a/q)
-\frac9{\pi^2}Y^{2/3}\int_0^1\psi(x)\,dx\right].
$$

Both constants in the expansion are independent of the
finite-order thresholds. The [strip estimate](lem-second-sign.md)
gives $D<0$, so the second power has a nonzero coefficient.
In the notation of T-CONSTANT, for every fixed $\eta>0$,

$$
\boxed{\displaystyle
\delta^*-\delta_n^*=\frac{\mathcal C}{n}
 +\frac{\mathcal D}{n^{4/3}}+O_\eta(n^{-3/2+\eta}),\qquad
\mathcal C=\frac{\pi\cos(\pi s_\infty)}2 B^2,\quad
\mathcal D=\pi\cos(\pi s_\infty)D B^{4/3}.} \tag{1}
$$

The two endpoint half weights in the finite part come from
the physical corners. Counting two independent flat half-disks
at a rational point would give a different coefficient.

By [T-PRICE-SECOND](thm-price-second.md), with
$g(P)=s_\infty-s(P)$ and $\Pi(R)=\min_P(R^4g(P)+|P|)$,

$$
\Pi(R)=BR^2+D R^{4/3}+O_\eta(R^{1+\eta}).
$$

## Passing from a price to exactly $m$ leaves

Here is a short argument sufficient for the two terms, independent
of the finer [estimate on the defect](thm-price-defect.md).
Work first with
$$
 \Pi_F(R)=\min_P(F(P)+|P|),\qquad F(P)=R^4 D(P)
$$
at the smooth fixed tip. Its value differs from $\Pi(R)$ by
$O(1)$ by [L-PRICE-TRANSFER](lem-price-transfer.md). Its minimizing
counts increase weakly from one to infinity with $R$. On compact
price intervals only finitely many trees can be active. Thus
there is $R=R_m$ and a pair of active trees $P_-,P_+$ with
counts bracketing $m$, allowing equality. The count estimate of
T-PRICE-SECOND gives $R_m\sim\sqrt{2m/B}$. We need no nesting
at different sizes.

Use lengths scaled by $R^2$ and denominators divided by $R$.
Both rows have the [two mesh bounds](lem-physical-sharp.md#mesh-and-small-denominators).
They contain the Farey cut at integer denominator $\lfloor cR\rfloor$
for a fixed sufficiently small $c>0$, by the leaf bound. At any
common cut vertex form two rows $U,V$ by exchanging the parts
to its right. These are legal and preserve the sum of counts. We
claim
$$
 |F(U)+F(V)-F(P_-)-F(P_+)|\ll R^{2/3}+\log(2R).              \tag{2}
$$
At a global end this is automatic. At an interior vertex $v$,
write $A_\pm,B_\pm$ for the hit indicators on the two sides in
the two old rows. By expanding the indicators of the unions,
the left side is bounded by the integral of
$|A_--A_+|\,|B_--B_+|$ for paths in the smooth domain weighted
by the final payoff times $R^4$.

Consider hits on a pair of disks on opposite sides. Group the
larger midpoint distance from $v$ in dyadic bands $[d,2d)$.
The two midpoints are at least $d$ apart. On either side the
bases lie within $4d$ of $v$. At $d\le1$ their squared lengths
sum to $O(d^2)$ by disjointness, so the two-hit
[bound (2)](lem-contact-cost.md#contacts-and-all-the-other-disks)
gives a summable $O(d^2)$ per band.
At $d\ge1$ at most one rational point here has scaled denominator
less than $t=c_1 d^{-1/2}$ for small fixed $c_1$, by determinant
separation. Omitting the disks incident to this point, the
[local squared lengths](lem-physical-price.md#rows-used-in-the-comparison)
sum to $O(d+t^{-4/3})=O(d)$. The boundedly many exceptional
disks have squared lengths $O(\min(d^2,R^{4/3}))$ by the leaf
bound. Thus the total from pairs containing an ordinary disk
is at most a constant times
$$
 \sum_{\substack{1\le d\ll R^2\\d\ \mathrm{dyadic}}}
    \frac{d(d+\min(d^2,R^{4/3}))}{d^2}
 \ll \log(2R)+R^{2/3}.
$$
If both disks are exceptional the common point is necessarily
$v$. Count these cases just once. On the left a hit on such a
disk with a miss on the other entire left row lies in the hit
difference of the two nested disks at $v$. Their lengths are
$O((R/q)^{2/3})$ for integer denominator $q$ of $v$, and differ
by $O(1)$ by [L-PINNED-ARMS](lem-pinned-arms.md), since the two
rows have bounded priced excess also for $\Pi$. By the local
[single-disk estimate](lem-disk-change.md#a-local-cost-with-bounded-absolute-error)
their individual costs are $w(v)/4$ times squared length with
error $O(1)$, so the difference is $O(R^{2/3})$. This proves (2).

It follows that each hybrid has fixed-tip priced excess
$O(R^{2/3})$, since the other has nonnegative excess. As the cut
moves across one common cell with integer denominators $q\le r$
one has $r\gg R$. Follow the branch retaining $q$. Every side
tree has bounded depth and beyond other denominator $CR$ it
is trivial, both by the split bound. Thus the count in the
cell is the number of steps plus $O(1+R/q)$. For $z=q/R$ small,
the lengths $A_\pm\asymp z^{-2/3}$ at the $q$ end differ by
$O(1)$ by L-PINNED-ARMS, also at an outside end. The numbers of
steps therefore differ by
$z^{-2}|A_-^{-1}-A_+^{-1}|\ll z^{-2/3}$ by
[(5) of L-CONTACT-COST](lem-contact-cost.md#optimizing-the-two-incident-lengths).
For $z$ bounded below all counts are bounded.
Every cut move thus changes the count by $O(R)$. At a crossing
of $m$ take the smaller count and refine arbitrarily to $m$,
which only decreases $D$. The result still obeys
$D=O(R^{-2})$, so [L-DISK-CHANGE](lem-disk-change.md#second-order-error-for-balancing)
transfers it back to the balanced price at cost $O(1)$.
Consequently
$$
 0\le g_m-\frac{\Pi(R_m)-m}{R_m^4}\ll m^{-3/2},
 \qquad g_m=\min_{|P|=m}g(P).                                \tag{3}
$$

## Returning to the plant

Test the price at
$R_0=\sqrt{2m/B}$ to get

$$
g_m\ge\frac{B^2}{4m}+D\left(\frac B{2m}\right)^{4/3}
         +O_\eta(m^{-3/2+\eta}).
$$

Conversely use (3). With $u=R_0^2/R_m^2\sim1$ the two terms in the upper bound
are

$$
\frac{B^2}{4m}\big(1-(u-1)^2\big)
 +D\left(\frac B{2m}\right)^{4/3}u^{4/3}.
$$

The change from $u=1$ in the second summand is at most
$C m^{-4/3}|u-1|$ in absolute value. Completing the square
bounds the combined increase by $O(m^{-5/3})$.
This proves the matching upper bound, for either sign of $D$.

By T-TREE, $\delta_{2m}^*=\sin(\pi(s_\infty-g_m))$.
Taylor expansion has error $O(m^{-2})$, proving (1) for
$n=2m$. Monotonicity between consecutive even caps gives
the same expansion at odd caps, independently of the finite
parity certificates. Indeed replacing $n$ by $n\pm1$ in
the two displayed terms changes them by $O(n^{-2})$.

Finally for the [strict inverse](goal-rate.md#inverse-formulation)
let $k=N(\varepsilon)$. Then
$\delta^*-\delta_k^*<\varepsilon\le\delta^*-\delta_{k-1}^*$.
The two bounds have the same first two terms in $k$.
Multiplying by $k$ first yields
$k=(\mathcal C/\varepsilon)(1+O(\varepsilon^{1/3}))$.
Substituting this estimate in the correction gives

$$
\boxed{\displaystyle
N(\varepsilon)=\frac{\mathcal C}{\varepsilon}
 +\mathcal D\,\mathcal C^{-1/3}\varepsilon^{-2/3}
 +O_\eta(\varepsilon^{-1/2-\eta}).}
$$
