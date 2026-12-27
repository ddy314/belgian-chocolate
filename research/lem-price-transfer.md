---
id: L-PRICE-TRANSFER
status: proved
statement: "Let G=tan²(πs), R⁴=G′(s∞)/μ. For nested rows under the two scaled mesh bounds differing by h splits, the change in (G∞−G)/μ differs from that of R⁴D by O(h/R²). Rows within bounded normalized excess at price μ minimize R⁴D+count up to O(1)."
requires: [L-DISK-CHANGE, L-CONTACT-COST, L-SHIELD, L-TIP, L-PRICE-GAP, T-OPTIMAL-MESH, T-CONSTANT, L-EFFECTIVE-RESPONSE]
---

# Transferring differences between the two prices

[Order and accuracy](main-asymptotic.md) · [Fixed orders](main-fixed-order.md) · [L-DISK-CHANGE](lem-disk-change.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-SHIELD](lem-shielding.md) · [L-TIP](lem-tip-weights.md) · [L-PRICE-GAP](lem-price-gap.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-CONSTANT](thm-leading-constant.md) · [L-EFFECTIVE-RESPONSE](lem-effective-response.md)

Write $\Phi(s)=\tan^2(\pi s)$, $G(P)=\Phi(s(P))$,
$G_\infty=\Phi(s_\infty)$ and $R^4=\Phi'(s_\infty)/\mu$.
The two objectives used here, with price one per leaf, are

$$
J_G(P)=\frac{G_\infty-G(P)}{\mu}+|P|,\qquad
J_F(P)=F(P)+|P|,\quad F(P)=R^4 D(P).
$$

Throughout this node and the local estimates below use
lengths $R^2 |I|$ and denominators $p=q/R$. The two mesh
bounds are $W(p,r)=1/(pr(p+r)^2)\le C$ on leaves and $W\ge c$
on splits, with positive fixed constants. In particular the
unscaled $D$ is $O(R^{-2})$ by
the [pair and single cost bounds](lem-contact-cost.md#contacts-and-all-the-other-disks).
Indeed the sum of squared scaled lengths of leaves with both scaled
denominators above one is at most $R^2$. For smaller denominator
in $[z,2z)$ with $1/R\le z\le1$ there are $O(R^2 z^2)$ possible
endpoints, each incident to at most two leaves. The leaf bound on
$W$ gives length $O(z^{-2/3})$, so the sum is $O(R^2 z^{2/3})$
per dyadic range. Sum and use the union bound for single hits.
By [L-DISK-CHANGE](lem-disk-change.md#second-order-error-for-balancing)
and Taylor expansion this gives, on every such row,

$$
J_G=J_F+O(1)=R^4(s_\infty-s(P))+|P|+O(1). \tag{1}
$$

The three unrestricted minima also differ by $O(1)$. For
$J_G$ and the balanced objective, comparison with a best tree
at size nearest $R^2$ bounds each minimum by $O(R^2)$ by
[T-CONSTANT](thm-leading-constant.md). Thus each active size
is comparable to $R^2$, using the positive first coefficient
and strict inequality from the limit at every fixed size.
The same holds for $J_G$ within bounded excess. The exact
minimizers are best at their own count and satisfy the two
mesh bounds by [T-OPTIMAL-MESH](thm-optimal-mesh.md).
For $J_F$ the minimum likewise exists and is $O(R^2)$
by (1). Its optimizer has $D=O(R^{-2})$, so the two analytic
estimates giving (1) apply also there, without a mesh hypothesis.
This proves the claim on the minima. In particular any row
with the stated mesh bounds and $J_G$ within $O(1)$ of minimum
can be retested against **arbitrary** rows in $J_F$ at cost $O(1)$.

## A difference estimate

If $P\subset Q$ in split sets, both under the mesh bounds,
and $h=|Q|-|P|$, then

$$
J_G(Q)-J_G(P)=J_F(Q)-J_F(P)+O(h/R^2). \tag{2}
$$

Indeed at fixed circular tip $H$, the two exit probabilities
increase by $O(h/R^4)$ by the [split bound](lem-shielding.md#the-smaller-child-enters-linearly).
Insert splits in parent-first order. Their scaled weights
are bounded above by the leaf bound on $P$ and monotonicity
of $W$. The smaller child fraction times the squared length
is between $W$ and $2W$.

Here are details of the balance error in this comparison.
For a row $T=P,Q$ and tip $u$ write $a_T(u),b_T(u)$ for
the linear coefficients at the opened slit tip of the upper
probability $A_T$ and one minus the bank probability $B_T$.
The opening is $\xi=\sqrt{w+u}$ in the disk coordinate $w$.
Uniformly for tips tending to $H$ these two
coefficients stay in a compact positive interval and are
Lipschitz in $u$, by the [opened-disk proof](lem-disk-change.md#second-order-error-for-balancing).
That argument compares two slit lengths for the same outer
boundary. Its fixed opened disks, reflection and Harnack
chains work unchanged on fine rows. At $H$ the coefficients
of $P$ differ from the smooth ones by $O(R^{-2})$ by positivity
and the fixed-tip losses. Those of $P,Q$ differ by $O(h/R^4)$,
by the same argument on their nested domains.
At any common $u$ in this neighborhood the same difference
bound follows by [L-SHIELD](lem-shielding.md) and the identical
positive harmonic comparison. It suffices throughout to take
$|u-H|\ll R^{-2}$, since both balancing tips are in this range
by [L-EFFECTIVE-RESPONSE](lem-effective-response.md#rebalancing).

For clarity one can compare the **row increments** directly.
At fixed $u$ put $\Delta A(u)=A_Q(u)-A_P(u)$ and similarly
$\Delta B$. For two tips $u_1<u_2$ in the indicated range,

$$
|\Delta A(u_2)-\Delta A(u_1)|+
|\Delta B(u_2)-\Delta B(u_1)|
\ll |u_2-u_1|h/R^4 . \tag{3}
$$

To prove it stop at the exposed segment in the longer-slit
domains, as in [L-TIP](lem-tip-weights.md#the-weights-at-the-tip).
The measure of that segment is $O(\sqrt{u_2-u_1})$.
The difference of its exit measures is nonnegative by
inclusion, with mass $O(\sqrt{u_2-u_1}\,h/R^4)$.
Indeed for the larger domain at $u_1$ its probability of
exit on that segment, on any of the changed bottom arcs, is
at most $C\sqrt{u_2-u_1}$ times its weighted payoff. Compare
outside a small fixed disk around the tip. On the circle
the former probability is $O(\sqrt{u_2-u_1})$ by opening
the tip into a half-plane and using its Poisson kernel.
The weighted payoff has a fixed positive lower bound there
by interior convergence and reflection on the banks, or by
comparison with a fixed smaller domain. On the remaining
outer boundary the first probability is zero. Stopping at
the first exit from the smaller domain, the integral on
the changed arcs of the larger-domain weighted payoff is
$O(h/R^4)$ by the fixed-tip increment estimate. This proves
the mass bound.
On the exposed segment itself the two short-slit payoffs are
$O(\sqrt{u_2-u_1})$ and their differences are
$O(\sqrt{u_2-u_1}\,h/R^4)$ by positivity, Harnack and reflection
at the short tip. These two estimates in the stopping identity
prove (3).

At the balanced tip of $P$ we now have the same two increments
as at $H$ up to $O(h/R^6)$. Balancing $Q$ combines them with
the actual tip weights $\lambda+O(R^{-2}),1-\lambda+O(R^{-2})$
by the first part of the proof and the odd expansion in
[L-DISK-CHANGE](lem-disk-change.md). This gives

$$
s(Q)-s(P)=D(P)-D(Q)+O(h/R^6).
$$

Since both balanced losses are $O(R^{-2})$, Taylor's formula
for $\Phi$ proves (2). The preceding display gives (2)
verbatim with $J_G$ replaced by
$J_s=R^4(s_\infty-s)+|P|$.
