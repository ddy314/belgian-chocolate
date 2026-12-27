---
id: T-ONE-BALL
status: proved
statement: "For every η>0 at cap 2m deterministic polynomial bit time gives a single certified split-set ball of radius Oη(m^(29/39+η)) containing all winning trees, and an m-leaf tree within Oγ(m^(−2−γ)) for each 0<γ<8/51 of the threshold. The ball also covers all trees within m⁻³ of the maximum squared height. Its candidate count is exp(Oη(m^(29/39+η)))."
requires: [L-PRICE-GAP, T-PRICE-DEFECT, T-PRICE-COUNT, T-TREE-BITS, T-SPLIT-INTERACTION, T-TREE, T-TREE-FACTORS, T-SEARCH]
---

# A single ball from balanced prices

[Fixed orders](main-fixed-order.md) · [L-PRICE-GAP](lem-price-gap.md) · [T-PRICE-DEFECT](thm-price-defect.md) · [T-PRICE-COUNT](thm-price-count.md) · [T-TREE-BITS](thm-tree-bits.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-SEARCH](thm-tree-search.md)

As in [L-PRICE-GAP](lem-price-gap.md), take
$G(P)=\Phi(s(P))$ with $\Phi(s)=\tan^2(\pi s)$ and
$V(\mu)=\max_P(G(P)-\mu|P|)$. Here $|P|$ is the leaf
count and $G_m=\max_{|P|=m}G(P)$. Use the [tree formula](thm-tree.md).
We do not assume that some optimizing price realizes the
desired count.

## Finite construction

For $m\ge2$ use the [price grid and bracket](thm-price-defect.md#supporting-prices-and-a-finite-bracket)
of T-PRICE-DEFECT. Call the computed trees $Q_\mu$, their
bounds $L_\mu,U_\mu$ and the common accuracy
$\epsilon=2^{-40}m^{-14}$. The
[prefix and count adjustment](thm-price-defect.md#computing-the-tree-and-the-interval)
there gives a rational lower bound $S$ on $G_m$ and a tree
of size $m$ attaining that bound or better. If a returned
priced tree has count $m$, it is already the exact unique
winner by L-PRICE-GAP. We can still make the following
radius calculation for all near winners.

For every interior grid price $\mu$ and any grid points
$\mu_-<\mu<\mu_+$ put

$$
Z=S-m^{-3}-\mu m-\epsilon,\quad
l=\max\left(1,\left\lceil\frac{Z-U_{\mu_+}}{\mu_+-\mu}\right\rceil\right),
\quad
r=\left\lfloor\frac{U_{\mu_-}-Z}{\mu-\mu_-}\right\rfloor .
$$

Use the ball of radius $r-l$ about $Q_\mu$ in symmetric
difference of split sets. To see its validity suppose
$|P|=m$ and $G(P)\ge G_m-m^{-3}$. By
[supermodularity](thm-split-interaction.md) the two trees
$P\vee Q_\mu$ and $P\wedge Q_\mu$ have sum of priced values
at least $S-m^{-3}-\mu m+V(\mu)-\epsilon$.
Each is bounded above by $V(\mu)$, so each is bounded
below by $Z$. Evaluating their priced values at $\mu_\pm$
now puts both counts in $[l,r]$. The distance is the
difference of the counts. Return just the smallest radius,
allowing also the trivial ball of radius $m-1$ at the
one-leaf tree. The case $m=1$ is direct. These instructions
are finite and polynomial in bit time, with no asymptotic
parameters to estimate.

## Size of the ball

Use a matching price or the first bracketing price $\mu$
of [T-PRICE-DEFECT](thm-price-defect.md#the-resulting-error).
For all large $m$ this is an interior grid price with
$\mu\asymp m^{-2}$. From the bound at this price itself,
$$
 V(\mu)+\mu m-S=O_\gamma(\mu m^{-\gamma})\quad(0<\gamma<8/51).
$$
Put $R^4=\Phi'(s_\infty)/\mu$. The bracketing counts at
$\mu$ both have bounded scaled excess and enclose $m$.
By [T-PRICE-COUNT](thm-price-count.md),
$$
 m=B R^2/2+O_\eta(m^{29/39+\eta}).
$$
Choose grid points $\mu_\pm$ with
$|\mu_\pm-\mu|\asymp \mu m^{-10/39}$. The scaled main term
at either offset changes by $O(m^{29/39})$. Hence every
exact maximizing count $k_\pm$ there is
$m+O_\eta(m^{29/39+\eta})$ by the same estimate.

The priced optimum satisfies
$V(\mu_\pm)\le V(\mu)+(\mu-\mu_\pm)k_\pm$ by testing its
tree at $\mu$. Moreover $V(\mu)-Z=O(\mu)$, including the
finite allowances for near winners and numerical errors.
Thus the finite secant formulas give
$l\ge k_+-O(m^{10/39})$, $r\le k_-+O(m^{10/39})$.
The procedure takes the smallest certified radius so its
single ball has radius $O_\eta(m^{29/39+\eta})$. No knowledge
of the constants in these estimates is needed.

Finally the [forest enumeration](thm-tree-search.md#counting-the-remaining-ordered-systems)
in this ball writes at most
$\exp(O_\eta(m^{29/39+\eta/2}\log(m+1)))\le\exp(O_\eta(m^{29/39+\eta}))$ ordered systems of
[T-TREE-FACTORS](thm-tree-factors.md), with the same bit bound
for generation. With an additional factor $\operatorname{poly}(m,p)$
it encloses the maximum to width $2^{-p}$. This count alone
does not decide between unequally valued trees whose intervals
still overlap.
