---
id: L-PRICE-GAP
status: proved
statement: "Put G(P)=α(P)² and Hμ(P)=G(P)−μ|P| for 0<μ≤1. Any tree P within 2⁻³⁴ μ² of the unrestricted maximum of Hμ is its unique fixed-size winner, with G advantage greater than 2⁻³⁴ μ² over every other tree of that size. One can approximate the unrestricted priced maximum and return a tree within ε in polynomial bit time in 1/μ, 1/ε and the rational input length."
requires: [T-SPLIT-INTERACTION, D-BALANCE, L-SPLIT-UPPER, L-PRICED, T-TREE-BITS]
---

# A finite price test for an exact unique winner

[Fixed orders](main-fixed-order.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [D-BALANCE](def-balance.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [L-PRICED](lem-priced-oracle.md) · [T-TREE-BITS](thm-tree-bits.md)

Use the number of leaves $|P|$ and write

$$
G(P)=\alpha(P)^2,\quad H_\mu(P)=G(P)-\mu|P|,\quad
V(\mu)=\max_P H_\mu(P),\quad 0<\mu\le1.
$$

The maximum exists because $G(P)\le 2^{28}$ by the
[uniform bound](lem-split-upper.md#an-effective-range).
The choice to price the square of the height gives a
quantitative comparison even at a switch of maximizing sizes.

## Two trees of the same size

Suppose $V(\mu)-H_\mu(P)\le \eta=2^{-34}\mu^2$.
For another tree $Q$ of the same size, put $I=P\wedge Q$,
$U=P\vee Q$ and $r=|P|-|I|=|U|-|P|\ge1$, using intersection
and union of split sets. By [logarithmic supermodularity](thm-split-interaction.md),

$$
\begin{aligned}
G(U)G(I)&\ge G(P)G(Q),\\
H_\mu(U)+H_\mu(I)-H_\mu(P)-H_\mu(Q)&\ge
   \frac{(G(P)-G(I))(G(Q)-G(I))}{G(I)}. \tag{1}
\end{aligned}
$$

If $G(Q)\ge G(P)-\eta$, the left side of the second inequality
is at most $3\eta$, but both numerator factors on the right
are at least $r\mu-2\eta\ge\mu/2$. This gives
$3\eta\ge 2^{-30}\mu^2$, impossible. Thus

$$
G(P)-G(Q)>2^{-34}\mu^2 .
$$

In particular a tree found to the indicated **priced**
accuracy already gives the exact ordered optimum at its
own size. The implication uses no separation estimate for
unrelated algebraic numbers.

## A polynomial calculation with rational errors

The following implementation certifies the hypothesis over the
infinite set of finite trees. Given rational $\mu$, restrict
the possible splits to intervals of length greater than
$l=2^{-60}\mu$. These form a finite ideal with at most
$l^{-2}$ elements by the denominator product. Collapsing a
subtree on an interval of length at most $l$ changes each
probability at each fixed tip in the balancing range by at
most $1000 l$ by the [clipping estimate](lem-priced-oracle.md#a-finite-ground-set-and-the-clipping-error).
The same bound holds for $s$ by bracketing at the old tip,
or by maximizing the smaller probability over tips.
The derivative of $\tan^2(\pi s)$ is at most
$2\pi\,2^{14}(1+2^{28})<2^{46}$ over the range. Thus a
nontrivial collapse gains at least $\mu/2$ in $H_\mu$.
Every exact priced maximizer belongs to the finite ideal.

Apply the [approximate submodular minimum calculation](lem-priced-oracle.md#approximate-evaluations-suffice)
to $-H_\mu$, extending to arbitrary subsets by using the
largest ideal inside the subset for $-G$ and charging for all
selected elements. This extension is submodular since $-G$ is
decreasing and submodular, the interior of an intersection is
the intersection of the interiors and the interior of a union
contains the union of the interiors. Divide the objective by
$2^{28}$ before that calculation so the bounded part lies in
$[-1,0]$. Use [T-TREE-BITS](thm-tree-bits.md) for evaluations,
including the fixed bounded change to $G$.
Taking the requested error there to be $\epsilon/2^{28}$
gives a tree $P$ and rational bounds

$$
L\le H_\mu(P)\le V(\mu)\le U,\qquad U-L\le\epsilon. \tag{2}
$$

The running time is polynomial in the rational input length,
$1/\mu$ and $1/\epsilon$. In particular $\epsilon\le\eta$
requires only polynomial bit time in $1/\mu$ and the input
length. A certificate is unconditional whenever it succeeds,
including at small orders.
