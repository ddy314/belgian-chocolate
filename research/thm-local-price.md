---
id: T-LOCAL-PRICE
status: proved
statement: "At any supporting price μ of Gₘ=max α², or the first computed bracketing price, every size-m winner beats all smaller trees at price μ(1−m^(−σ)) and all larger ones at μ(1+m^(−σ)), for every 0<σ<118/255 and m sufficiently large. In particular (Gₘ₊₁−Gₘ)/μ=1+Oσ(m^(−σ)). Two exact supporting-price searches at these offset prices enclose every winner by inclusion."
requires: [T-PRICE-DEFECT, L-PRICE-SPLICE, T-SPLIT-INTERACTION, T-OPTIMAL-MESH, L-PRICE-GAP, T-PRICE-COUNT, T-SECOND-TERM, T-TREE]
---

# A price bound proportional to the number of changed leaves

[Fixed orders](main-fixed-order.md) · [Structure](main-structure.md) · [T-PRICE-DEFECT](thm-price-defect.md) · [L-PRICE-SPLICE](lem-price-splice.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [L-PRICE-GAP](lem-price-gap.md) · [T-PRICE-COUNT](thm-price-count.md) · [T-SECOND-TERM](thm-second-term.md) · [T-TREE](thm-tree.md)

Let $G(P)=\alpha(P)^2$, $G_j=\max_{|P|=j}G(P)$ and
$V(\mu)=\max_P(G(P)-\mu|P|)$. Take any supporting price
of $G_m$ or the first computed price in the bracket of
[T-PRICE-DEFECT](thm-price-defect.md), allowing an exact
count match. Thus $\mu\asymp m^{-2}$ and with
$$
 D(j)=(V(\mu)+\mu j-G_j)/\mu
$$
we have $D(j)\ge0$ for all positive $j$, and
$D(m)\ll_\eta m^{-8/51+\eta}$ for every $\eta>0$. A
price at which the oracle returns a size-$m$ winner has
these properties by [L-PRICE-GAP](lem-price-gap.md)
and the same scale argument.

We prove for every $\eta>0$ that
$$
 G_j-G_m\le\mu(j-m)+C_\eta\mu |j-m|\,m^{-118/255+\eta}
 \qquad(j\ge1).                                               \tag{1}
$$
The estimate is useful for very small cardinality changes,
including single insertions or deletions.

## A symmetric trial at nearby sizes

For $m/2\le j\le2m$ and $1\le h\le 4m^{26/85}$,
$$
 D(j+h)+D(j-h)-2D(j)\ll m^{-2/3}h^{5/3}.                     \tag{2}
$$
Indeed start from an actual winner at $j$, under the
[two mesh bounds](thm-optimal-mesh.md) at the scale
$R\asymp\sqrt m$ of this price. Take the first $h$
distinct interior vertices in order of reduced denominator.
All their scaled denominators are $O(\sqrt h/R)$.
Move the right terminal branch at each vertex forward
by one step, or at each backward by one. The
[centered cost test](lem-price-splice.md#distributing-the-remaining-integer-error)
uses just the mesh bounds, the uniform wall interpolation
and submodularity. Its upper bound for the sum of the two
cost changes is $O(h(\sqrt h/R)^{4/3})$. At each new count
using the best tree can only reduce that sum. The constant
in the definition of $D$ cancels, proving (2).

## From nonnegativity to a bound on both slopes

Put $H=\lceil m^{26/85}\rceil$. For $|j-m|\ge H$,
$D(j)\ge0$ already gives (1). Otherwise put $v=j-m\ne0$
and double $v$ until $H\le 2^k|v|<2H$.
At each step apply (2) at $m+2^i v$, with $h=2^i|v|$:
$$
 D(m+2^{i+1}v)-D(m)
 \le 2[D(m+2^iv)-D(m)]+C m^{-2/3}|2^iv|^{5/3}.
$$
Divide by $2^{i+1}|v|$ and sum over $0\le i<k$.
Nonnegativity at the final point gives
$$
 \frac{D(j)-D(m)}{|v|}
 \ge-\frac{D(m)}H-C' m^{-2/3}H^{2/3}
 \ge-C_\eta m^{-118/255+\eta}.
$$
This proves (1).
Using the other side of (1) in the symmetric sum at $m$
gives also
$$
 |G_{m+v}-G_m-\mu v|
  \ll_\eta\mu |v|\,m^{-118/255+\eta},\qquad |v|\le H.             \tag{3}
$$
In particular the increment from $m$ to $m+1$ has this
relative accuracy at any such price.


## Bracketing the split sets themselves

Take $\rho=m^{-\sigma}$ for a fixed $0<\sigma<118/255$.
For all large $m$, any winner $P$ at $m$ beats each
strictly larger tree by at least $\rho\mu/2$ in
$G-\mu(1+\rho)|\cdot|$. It beats every strictly smaller
tree by that margin at price $\mu(1-\rho)$. These are
immediate from (1).

Let $L,U$ be maximizing trees at the higher and lower
prices, respectively, allowing additive errors less than
$\rho\mu/2$. Then
$$
                        L\subseteq P\subseteq U             \tag{4}
$$
for **every** winner $P$ at $m$. Indeed if $L$ had a split
absent in $P$, the priced value of $P\vee L$ at the higher
price is below that of $P$ by at least the indicated
margin. By [supermodularity](thm-split-interaction.md),
$L\wedge P$ would then beat $L$ by at least the same margin.
For the lower price use $U\wedge P$ first and $U\vee P$
second. Rational offsets comparable to $\rho$ and polynomial
precision suffice in [the pricing algorithm](lem-price-gap.md).
The conclusion also holds for size-$m$ rows with $G$ within
$m^{-3}$ of $G_m$ if the oracle errors are at most $\rho\mu/4$,
by retaining that additional error in the two inequalities.

## An explicit rate for the adjacent even increment

For $R^4=\Phi'(s_\infty)/\mu$ the two bracketing counts
have bounded excess in $J_G$ and enclose $m$, including
a possible match at $m$. By [T-PRICE-COUNT](thm-price-count.md),
$$
 m=BR^2/2+O_\eta(m^{29/39+\eta}).
$$
Consequently, for $a=\Phi'(s_\infty) B^2/4$,
$$
 \mu=a/m^2+O_\eta(m^{-2-10/39+\eta}).
$$
This, (3) and
[the tree formula](thm-tree.md) give
$$
 \delta^*_{2m+2}-\delta^*_{2m}
       =\mathcal C/(2m^2)+O_\eta(m^{-2-10/39+\eta}).
$$
The leading coefficient follows by the smooth change of
coordinate at the limit as in [T-SECOND-TERM](thm-second-term.md). These bounds still allow skipped
counts at a price switch.
