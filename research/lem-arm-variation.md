---
id: L-ARM-VARIATION
status: proved
statement: "On the nested price list at scale M, Q=⌊R^a⌋ for fixed 0<a≤1/5 and R=√M, Z=Q/R, and N=(√M/Q)^(4/3), each interior vertex v=a/q with Q≤q≤2Q has wall coordinates within O(1) of λᵥ times a common time plus a vector of total variation O(N Z log² Q). At every bounded jump the two integer walls obey the quadratic tests (5) with error O(Z log² Q)."
requires: [L-ARM-PRECISION, L-PRICE-TRANSFER, L-PINNED-ARMS, L-ARM-RATIOS, T-MANY-UNIQUE, L-PRICE-GAP, L-RESPONSE, L-DISK-CHANGE, T-SPLIT-INTERACTION, L-END-CURVATURE]
---

# Variation of the two preferred wall positions along the price list

[Structure](main-structure.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-PINNED-ARMS](lem-pinned-arms.md) · [L-ARM-RATIOS](lem-arm-ratios.md) · [T-MANY-UNIQUE](thm-many-unique.md) · [L-PRICE-GAP](lem-price-gap.md) · [L-RESPONSE](lem-boundary-response.md) · [L-DISK-CHANGE](lem-disk-change.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-END-CURVATURE](lem-end-curvature.md)

Use the decreasing grid of prices $\mu$ in
[T-MANY-UNIQUE](thm-many-unique.md#a-polynomial-list).
Keep the consecutive entries whose returned sizes lie in
$[M,2M]$, including repeated trees. For all large $M$ they
form a chain in split sets by that theorem and uniqueness
at their sizes. Throughout this node take the **fixed**
scale $R=\sqrt M$ and set
$$
 Q=\lfloor R^a\rfloor\quad(0<a\le1/5),\qquad Z=Q/R,\qquad N=Z^{-4/3}.
$$
Here $a$ is fixed. In particular $Z\ll Q^{-4}$ and $N\gg Q^{16/3}$.
In these units the varying leaf price and a time parameter are
$$
 p=\mu R^4/\Phi'(s_\infty),\qquad \tau=N p^{-1/3}.
$$
Here $\Phi(s)=\tan^2(\pi s)$, $p$ stays in a fixed compact
positive interval, and the increasing time $\tau$ has range
comparable to $N$. Indeed if $a=\lim j(G_\infty-G_j)$,
then $\mu |P|^2\to a>0$ and the extreme returned counts
are asymptotic to $M$ and $2M$. Consecutive grid entries
have $\Delta p=O(R^{-16})$ in absolute value and time
step $O(N R^{-16})$. All returned rows have the same two
mesh bounds at this fixed scale.

For a reduced $v=a'/q$ in the interior with $Q\le q\le2Q$
let $k=(k_1,k_2)$ be its wall positions on the two sides,
in the units of [L-ARM-PRECISION](lem-arm-precision.md#interpolating-at-one-or-two-walls).
These are the adjacent integer denominators divided by $q$.
Each runs on its own fixed translate of the integers.
Write $\mathbf1=(1,1)^t$ and
$$
 \lambda_v=(\pi^2 w(v)/24)^{1/3}(Q/q)^{4/3},
 \qquad k_*=\lambda_v\tau .
$$
The scalar $k_*$ is the equal-wall minimizer of the isolated
continuous cost with leaf price $p$. Uniformly along the list,
$$
 |k-k_*\mathbf1|\ll N Z\log(2/Z). \tag{1}
$$
Apply (3) of L-ARM-PRECISION at the price's own scale
$R p^{-1/4}$, which changes the normalized lengths by fixed
bounded factors. Its normalized excess is $O(M^{-12})$
by [the grid accuracy](lem-price-gap.md), and
$(R p^{-1/4}/q)^{4/3}(\pi^2 w(v)/24)^{1/3}=k_*$.
In particular the total number of wall steps at this vertex
is comparable to $N$ by monotonicity and the time range.

## The correction to the marginal cost

Put $z=q/R$ and let
$$
 C_v(k)=w(v) C\left(\frac{1}{z^2 k_1},\frac{1}{z^2 k_2}\right),
$$
with the [touching-pair capacity](lem-pinned-arms.md#lower-and-upper-quadratic-bounds).
For an exterior $E$ cut at fixed early stops on both sides,
let $F_E(k)$ be the scaled fixed-tip loss $R^4D$.
One pair of early stops works for the whole list because
the bounds on $k/N$ are uniform. Moving one exterior's
walls to the positions of another in the indicated compact
range retains the mesh bounds with fixed changed constants.
Use the same stops so the exteriors form a chain and all
side intervals past them are unsplit.

For this exterior let
$$
 U_E(k)=(G_\infty-G(E,k))R^4/\Phi'(s_\infty).
$$
For the two unit vectors $e_i$ define
$$
 b_i(E,k)=U_E(k)-U_E(k+e_i)-C_v(k)+C_v(k+e_i).
$$
Uniformly in the box we have
$$
 |b_i|\ll Z\log(2/Z),\qquad
 |b_i(E,k+e_j)-b_i(E,k)|\ll N^{-1}Z\log^2(2/Z).             \tag{2}
$$
The first bound follows from (2) of
[L-ARM-PRECISION](lem-arm-precision.md#the-small-analytic-remainder)
and the $O(R^{-2})$ transfer error per step. The same
transfer error **per step** would be too large for the
second bound, so we first freeze a more accurate linear
combination of the two probabilities.

### Freezing the tip for a whole box of positions

Use one reference grid position in the box. Denote its
balanced tip by $h_0$, its common probability by $s_0$
and its weight from the two linear coefficients at the
opened tip by $\lambda_0$ as in
[L-DISK-CHANGE](lem-disk-change.md#second-order-error-for-balancing).
Replace $U_E(k)$ up to an additive constant by
$$
 \widetilde F_E(k)=
 -R^4\,\frac{\Phi'(s_0)}{\Phi'(s_\infty)}
 \big[\lambda_0 A_k(h_0)+(1-\lambda_0)B_k(h_0)\big].
$$
The error in **any one increment** of this replacement
is $O(N/R^4)$. Indeed the box has diameter $O(N)$ steps.
At a common tip the two probabilities change by $O(N/R^4)$
over the box, by the [increment estimates](lem-price-transfer.md#a-difference-estimate)
going through at most two nested parts. The same holds
for the two linear coefficients there. Each balancing
tip therefore differs from $h_0$ by $O(N/R^4)$, by the
uniform positive lower slope of the first probability
proved by stopping on the exposed half-interval at a tip
in the [adjustment argument of L-END-CURVATURE](lem-end-curvature.md#the-adjustment-of-the-tip).
The coefficients are Lipschitz in the tip as in
L-PRICE-TRANSFER. Thus $s$ and the weight computed from
the linear coefficients vary by $O(N/R^4)$ as well.

For a single step the actual balance identity uses these
weights up to $O(R^{-4})$, by the odd tip expansion and
the same argument with one step. By (3) of L-PRICE-TRANSFER
moving its common evaluation tip back to $h_0$ changes
the **unscaled** probability increments by $O(N/R^8)$.
Each increment itself is $O(R^{-4})$. Taylor expansion
of $\Phi$ now proves the asserted $O(N/R^4)$ error in
the scaled increment.

The same [holomorphic interpolation](lem-arm-precision.md#interpolating-at-one-or-two-walls)
applies to $\widetilde F_E$. The tip and weights are fixed
in this box and in the same compact ranges. Each individual
probability is bounded by a fixed multiple of the weighted
one in the first-section estimate. Thus, with positions
divided by $N$ and the value divided by $N$, the difference
from the isolated cost up to a constant is holomorphic
and bounded on a fixed complex neighborhood. It is
$O(Z)$ on the real box. Indeed the increments differ
from those of $F_E$ by $O(R^{-2}+N/R^4)$ by the two
transfers, so after matching at one point the normalized
real-grid error changes by $O(R^{-2})$. Use (1) of
L-ARM-PRECISION and the grid spacing $1/N$ as there.
On a smaller box the first derivatives are
$O(Z\log(2/Z))$ by the half-disk estimate in that lemma.
Applying the same estimate to each derivative, which is
holomorphic and bounded on a smaller complex neighborhood,
gives $O(Z\log^2(2/Z))$ for every second derivative.
Taking finite differences proves (2) since
$N^2/R^4=Z^{4/3}/Q^4=o(Z)$. Start on a larger box
to allow these fixed shrinkages.

### Total variation

For fixed walls $b_i$ is nondecreasing under refinement
of the exterior by [the supermodularity of $G$](thm-split-interaction.md).
To pass from one list entry to the next first
refine the exterior at the old positions, then move the
walls monotonically by unit steps. Their total travel is
$O(N)$, so (2) bounds the entire negative variation of each
$b_i$ by $O(Z\log^2(2/Z))$. The size bound controls the
remaining net change. Thus
$$
 \operatorname{Var} b\ll Z\log^2(2/Z). \tag{3}
$$
The variation is the sum of norms of consecutive differences
over the whole list. Its estimate does not cost a factor
equal to the number of entries.

## Quadratic tests

The function $C_v$ is homogeneous of degree $-2$ in $k$.
At $k_*\mathbf1$ its gradient equals $-p\mathbf1$ and its
Hessian equals $(p/k_*)A$ for a fixed symmetric positive
definite matrix $A$, independent of $v$ and of the price.
These assertions follow by scaling the explicit formula for
$C$ and using the [quadratic minimum](lem-pinned-arms.md#lower-and-upper-quadratic-bounds).
By homogeneity $A\mathbf1=3\mathbf1$.
Use the vector
$$
 D_v=k-k_*\mathbf1-\frac{k_*}{p}A^{-1}
        \big(\nabla C_v(k)+p\mathbf1-b(E,k)\big),\qquad
 r_v=k_*\mathbf1+D_v .
$$
Retaining the exact gradient avoids a second-order error
in the location of the preferred pair. We have
$$
 \sup|D_v|+\operatorname{Var}D_v\ll NZ\log^2(2/Z).            \tag{4}
$$
For the part containing $b$ use (2),(3) and monotonicity
of $k_*/p$, of size $O(N)$. The remaining part is
$k_*$ times a fixed smooth function of $k/k_*$ vanishing
to second order at $\mathbf1$, by homogeneity and the
Hessian formula. The argument has total variation $O(1)$
by monotonicity and size of $k,k_*$ and stays within
$O(Z\log(2/Z))$ of $\mathbf1$ by (1). This proves (4).

At any entry and for each bounded integer vector $h$,
$$
 h^t A(k-r_v)+\tfrac12 h^t A h\ge -O(Z\log^2(2/Z)).              \tag{5}
$$
The bound is uniform on any fixed bounded set of $h$.
Indeed the cost $U_E(k)+p|P|$ changes by at least
$-O(R^4 M^{-14})$ in the trial $k+h$. By (2) the change
of $U_E$ is that of $C_v$ minus $h^t b$ up to
$O(N^{-1}Z\log^2(2/Z))$, summing unit steps in either
direction. The count cost changes by $p\mathbf1^t h$.
The third derivatives of $C_v$ in these ranges are
$O(N^{-2})$. Thus its Hessian at $k$ differs from
$(p/k_*)A$ by $O(N^{-1}Z\log(2/Z))$ using (1).
Taylor expansion with the gradient at $k$ followed by
multiplication by $k_*/p$ gives (5). The combined error
is $O(N R^4 M^{-14}+Z\log^2(2/Z)+N^{-1})=O(Z\log^2(2/Z))$.

In particular (5) for the positive and negative unit
vectors and invertibility of $A$ give
$$
 |k-r_v|\ll1 .                                              \tag{6}
$$
This describes the two integer walls by a common linear
term in time and a correction of small total variation.
The correction itself need not stay within one unit.
