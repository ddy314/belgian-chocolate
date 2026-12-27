---
id: T-PRICE-DEFECT
status: proved
statement: "For G_m=max_{|P|=m} α(P)² and g_m=s∞−max_{|P|=m}s(P), the gaps to the supporting prices for both objectives are O(m^(−2−γ)), for every 0<γ<8/51. In polynomial bit time one obtains certified intervals of this width for G_m and the threshold, and an m-leaf tree to this accuracy. At any supporting price the optimal scaled length at a/q equals the continuous arm prediction up to O((q/R)^(1/3) log(2R/q)+m^(−γ/2))."
requires: [L-PRICE-GAP, L-PRICE-SPLICE, L-PRICE-TRANSFER, L-CHANGE-WINDOW, L-ARM-PRECISION, T-CONSTANT, T-OPTIMAL-MESH, T-TREE-BITS, T-TREE, T-SPLIT-INTERACTION]
---

# A power saving over the cost of one leaf

[Order and accuracy](main-asymptotic.md) · [Fixed orders](main-fixed-order.md) · [L-PRICE-GAP](lem-price-gap.md) · [L-PRICE-SPLICE](lem-price-splice.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-CHANGE-WINDOW](lem-change-window.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [T-CONSTANT](thm-leading-constant.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-TREE-BITS](thm-tree-bits.md) · [T-TREE](thm-tree.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md)

Put $\Phi(s)=\tan^2(\pi s)$, $G(P)=\Phi(s(P))$ and
$g(P)=s_\infty-s(P)$. Use
$$
 G_m=\max_{|P|=m} G(P),\qquad g_m=\min_{|P|=m} g(P),
$$
$$
 V(\mu)=\max_P(G(P)-\mu|P|),\qquad
 \Pi(R)=\min_P(R^4g(P)+|P|).
$$
For every fixed $0<\gamma<8/51$ we have
$$
\begin{aligned}
0\le\inf_{\mu>0}\big(V(\mu)+\mu m\big)-G_m
 &\ll m^{-2-\gamma},\\
0\le g_m-\sup_{R>0}\frac{\Pi(R)-m}{R^4}
 &\ll m^{-2-\gamma}. \tag{1}
\end{aligned}
$$
There is a deterministic polynomial bit algorithm to produce
an interval for $G_m$ of this width and a tree attaining its
lower bound or better. The [tree formula](thm-tree.md) gives
the same width for the stabilization threshold at cap $2m$.
The tree construction does not need $\gamma$ as an input.

## Supporting prices and a finite bracket

At any positive price the active set is finite, and only a
finite number of trees can be active on each compact price
interval. Indeed the height is bounded and each leaf costs
a positive amount. Minimizing counts for $\Pi(R)$ increase
weakly with $R$, by the two minimizing inequalities.
They start at one, and every active size satisfies
$$
 |P|\sim B R^2/2,\qquad B=\kappa\int_0^1\sqrt w
$$
by [T-CONSTANT](thm-leading-constant.md#from-prices-to-a-fixed-budget).
Consequently for each large $m$ there exists $R_m$ with two
active sizes bracketing $m$, possibly equal. Every such $R_m$
attains the supremum in (1), by comparing affine functions
of $R^{-4}$. Conversely every supporting price must bracket
$m$, by the local one-sided slopes.

For $G$, put $a=\Phi'(s_\infty) B^2/4>0$.
Then $G_\infty-G_j\sim a/j$. At a price $\mu\to0$ every tree
within $o(\sqrt\mu)$ of $V(\mu)$ has size $j\sim\sqrt{a/\mu}$.
Testing at the nearest integer first bounds $j$ above and
below by constant multiples of $\mu^{-1/2}$, then the
comparison reduces to minimizing $u+1/u$ with
$u=j\sqrt{\mu/a}$. Thus a supporting price for $G_m$ exists
by the same argument and satisfies $\mu\sim a/m^2$.

For a finite construction with $m\ge2$ take all multiples of
$m^{-10}$ in $[m^{-3},m^{-1}]$, in decreasing order.
Apply [L-PRICE-GAP](lem-price-gap.md#a-polynomial-calculation-with-rational-errors)
at accuracy $\epsilon=2^{-40}m^{-14}$, getting
$P_\mu,L_\mu,U_\mu$ with
$$
 L_\mu\le G(P_\mu)-\mu|P_\mu|\le V(\mu)\le U_\mu,
 \qquad U_\mu-L_\mu\le\epsilon .
$$
Each returned tree is its unique fixed-size winner.
The counts cannot decrease since the price step exceeds
$2\epsilon$. If a tree of size $m$ occurs, it gives the
exact winner. Otherwise the sizes bracket $m$ for all large
$m$. Use two consecutive ones bracketing $m$ when available.
Both prices are then asymptotic to $a/m^2$, and at the first
of them both trees are within $O(m^{-9})$ of $V(\mu)$,
since the relevant counts are $O(m)$.

The two trees are nested for all large $m$. In fact for
incomparable $P,Q$, by [supermodularity](thm-split-interaction.md)
the gain in the sum of their priced values upon passing to
their union and intersection is at least
$$
\frac{(G(P)-G(I))(G(Q)-G(I))}{G(I)},\qquad I=P\wedge Q .
$$
Each numerator factor would be at least $\mu-O(m^{-9})$
by pricing $I$, contradicting the $O(m^{-9})$ upper bound
on this gain. This is the [same inequality](lem-price-gap.md#two-trees-of-the-same-size)
as for equal sizes. The same nesting holds at an exact switch.

## The resulting error

Work at the first bracketing price or at an exact support
for $G_m$. Write $R^4=\Phi'(s_\infty)/\mu$, so $R\asymp\sqrt m$.
Either bracketing row has the [two mesh bounds](thm-optimal-mesh.md#the-two-ideals)
by optimality at its own count. Its excess in
$J_G=(G_\infty-G)/\mu+|P|$ is $O(m^{-7})$, hence $O(R^{-2})$.
The [window bound](lem-change-window.md) gives
$|Q|-|P|=O_\eta(R^{58/39+\eta})$ for arbitrarily small $\eta>0$.
By [L-PRICE-SPLICE](lem-price-splice.md) there is a tree
$T$ of count $m$ with
$$
V(\mu)+\mu m-G(T)\ll_\eta\mu R^{-16/51+\eta}\ll_\gamma m^{-2-\gamma}.
\tag{2}
$$
This proves the first inequality pair in (1) and the
estimate at the computed price. An exact count match already
has (2).

For the other price it suffices to start at an exact
$G$ support. Take $P$ at the smaller active count $k$.
By convexity of $\Phi$ on the positive range and the
supporting inequality, every row $U$ satisfies
$$
\Phi'(s(P))(s(U)-s(P))\le G(U)-G(P)\le \mu(|U|-k).
$$
Thus $P$ minimizes the balanced cost at
$r^4=\Phi'(s(P))/\mu$. At a size-$m$ optimum Taylor's formula
for the inverse of $\Phi$ and (2) give
$$
0\le g_m-\frac{\Pi(r)-m}{r^4}
 \ll m^{-2-\gamma}+\mu^2(m-k)^2\ll m^{-2-\gamma}.
$$
Here the inverse is smooth on a fixed neighborhood of the
limiting height and $m-k=O_\eta(R^{58/39+\eta})$.
This proves (1). Both nonnegativities follow by testing
the prices on a size-$m$ winner.

## Computing the tree and the interval

When the computed bracket is nested, go through the
prefixes of the changed leaves in the construction of
L-PRICE-SPLICE. In each splice, to make up a difference of
$h$ leaves, try the one-step increases or decreases of the
right branches of the first $h$ interior reduced fractions
in denominator order, breaking ties by increasing numerator.
Check that the positions exist, the moves are legal and
the result has $m$ leaves. Include a returned exact count
match if present, and always include the size-$m$ first
branch as a fallback. The list has polynomial size and
contains the tree from (2) for all sufficiently large $m$.
Use [T-TREE-BITS](thm-tree-bits.md) to enclose the $G$ values
to width at most $\epsilon$, with a fixed bounded change
of output coordinate. The largest lower endpoint $S$ and
the least of $U_\mu+\mu m$ enclose $G_m$ for every $m$
and have the asserted width by (2). All operations use
polynomial bit time in $m$. The one-leaf case is direct.
No asymptotic constants are needed for correctness or
as inputs to the procedure.

Finally let $R_m$ be any supporting scale for the balanced
price. By (1) every fixed-count winner has excess
$O(m^{-\gamma})$ in $R_m^4g+|P|$. Apply
[L-ARM-PRECISION](lem-arm-precision.md#applying-the-price-tests)
to see that for $z=q/R_m$ sufficiently small, each incident
leaf $I$ at $v=a'/q$ satisfies
$$
 R_m^2 |I|=\left(\frac{24}{\pi^2 w(v)}\right)^{1/3}z^{-2/3}
        +O\left(z^{1/3}\log(2/z)+m^{-\gamma/2}\right).
$$
The analogous conclusion holds with $R^4=\Phi'(s_\infty)/\mu$
at any exact $G$ support, or at the first computed bracket
price. This uses (2) directly in $J_G$.
