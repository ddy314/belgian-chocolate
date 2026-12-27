---
id: T-MANY-UNIQUE
status: proved
statement: "For every large M one can find in deterministic polynomial bit time at least (c+o(1))M^(2/3) distinct m in [M,2M] with a certified unique maximizing ordered tree at cap 2m and output each exact winner. Here c=(2^(2/3)−1)(d₀/b)^(1/3)>0. Their squared heights exceed every competitor by Ω(M⁻⁴)."
requires: [L-PRICE-GAP, L-END-CURVATURE, L-END-SPLIT, T-SPLIT-INTERACTION, T-OPTIMAL-MESH, T-MARGINAL, T-CONSTANT, T-TREE, T-TREE-FACTORS, T-LIFT-EQUALITY]
---

# Many exact and unique even winners in every dyadic interval

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-PRICE-GAP](lem-price-gap.md) · [L-END-CURVATURE](lem-end-curvature.md) · [L-END-SPLIT](lem-end-split.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-MARGINAL](thm-increment-limit.md) · [T-CONSTANT](thm-leading-constant.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

We use a price for each additional leaf. Only a subsequence
of the sizes has to occur at that price. We count it by
following the first branch, whose normalized increments
have small variation between consecutive steps.

## A polynomial list

As in L-PRICE-GAP write
$G(P)=\alpha(P)^2=\Phi(s(P))$, $\Phi(s)=\tan^2(\pi s)$,
$H_\mu(P)=G(P)-\mu |P|$, and $G_j=\max_{|P|=j}G(P)$.
Put $G_\infty=\Phi(s_\infty)$,
$b=\lim j(s_\infty-\max_{|P|=j}s(P))>0$ and
$B_1=b\Phi'(s_\infty)>0$. By [T-CONSTANT](thm-leading-constant.md),

$$
G_\infty-G_j\sim B_1/j .
$$

Consequently every exact priced maximizing size satisfies
$j\sim\sqrt{B_1/\mu}$ as $\mu\downarrow0$. Indeed testing
at the nearest integer first bounds $j$ above and below by
constant multiples of $\mu^{-1/2}$. On this scale the
normalized cost converges to $u+u^{-1}$ with
$u=j\sqrt{\mu/B_1}$. The same conclusion holds for errors
$o(\sqrt\mu)$, uniformly by taking arbitrary sequences.

For each integer $M\ge2$ take all multiples of $M^{-10}$ in
$[M^{-3},M^{-1}]$, in decreasing order. At each price run the
[finite oracle](lem-price-gap.md#a-polynomial-calculation-with-rational-errors)
with error $\epsilon=2^{-40}M^{-14}$. The returned tree is
the unique winner at its own size by L-PRICE-GAP.
The sizes are nondecreasing, since adding the two optimality
inequalities for consecutive prices gives
$(\mu_i-\mu_{i+1})(|P_i|-|P_{i+1}|)\le2\epsilon$.
The price step exceeds $2\epsilon$. The computation takes
polynomial bit time in $M$.

Keep just the sizes in $[M,2M]$ and their trees, omitting
duplicates. For large $M$ the first and last retained sizes
are $(1+o(1))M$ and $(2+o(1))M$. For each fixed $1<u<2$
the grid point nearest $B_1/(uM)^2$ gives size $(u+o(1))M$,
and one can take $u$ arbitrarily near each endpoint. At all
retained sizes $\mu\asymp M^{-2}$, giving gap
$\gg M^{-4}$ by L-PRICE-GAP. One can if desired enforce
this bound with a fixed computable constant by retaining
only prices between two rational multiples of $M^{-2}$
strictly bracketing $[B_1/4,B_1]$.

### Consecutive distinct entries are nested

At a change of size in this range take the last grid price
for the smaller tree $P$ and the next for the larger tree $Q$.
The optimum $V(\mu)$ changes by $O(M^{-9})$ between the two
prices since both exact maximizing sizes are $O(M)$. Thus
both trees are within $O(M^{-9})$ of maximizing at the first
price. If incomparable, both differences
$G(P)-G(I),G(Q)-G(I)$ from the intersection are at least
$\mu-O(M^{-9})$. The second inequality of
[L-PRICE-GAP](lem-price-gap.md#two-trees-of-the-same-size)
uses only modularity of the size, so also applies here.
Its left side is $O(M^{-9})$ and its right side
$\gg M^{-4}$, impossible. Thus $P\subset Q$ in split sets.
The proof imposes no nesting condition on the omitted sizes.

## Counting changes in the first branch

Let $K=M^{2/3}$. Write $k(P)$ for the denominator of the
end of the first leaf. Uniformly over this list,
[T-MARGINAL](thm-increment-limit.md#identifying-the-price) gives

$$
k(P)=(d_0/b)^{1/3}|P|^{2/3}(1+o(1))\asymp K .
$$

Use the same truncation $L=\lfloor\eta K\rfloor$ with
fixed small $\eta>0$ for every tree on the list, so that
$k(P)/L$ stays in a compact subset of $(1,\infty)$.
All side intervals of the first branch beyond $L$ are
unsplit for large $M$. In fact their lengths are $O(K^{-2})$
and [T-OPTIMAL-MESH](thm-optimal-mesh.md#the-two-ideals)
requires a split to have length $\gg M^{-1}$.
After truncation the mesh still tends to zero.

Write $P(j)$ for that same exterior with the first branch
continued to $j$, and set

$$
a_P(j)=j^3\big(G(P(j+1))-G(P(j))\big).
$$

Uniformly over the indicated compact range, the
[first difference](lem-end-split.md) and
[second difference](lem-end-curvature.md) give

$$
a_P(j)=d_0\Phi'(s_\infty)+o(1),\qquad
a_P(j)-a_P(j-1)=o(1/K). \tag{1}
$$

Indeed the terms of order $1/j$ from differencing $j^3$
and from the second difference cancel.


For each consecutive pair $P,Q$ in the shortened list put
$k=k(P), l=k(Q)$. If $k=l$, then
$a_Q(l)\ge a_P(k)$ by nesting and
[supermodularity](thm-split-interaction.md) applied to the
next first-branch split. If $l>k$, test one more split at
$P$ and undo the last at $Q$ at their consecutive grid prices
$\mu,\mu-M^{-10}$. The two near-optimality inequalities give

$$
a_P(k)\le k^3(\mu+\epsilon),\qquad
a_Q(l-1)\ge(l-1)^3(\mu-M^{-10}-\epsilon).
$$

Using (1) once at $Q$ yields for some fixed $c_1>0$

$$
a_Q(l)-a_P(k)
 \ge\frac{c_1(l-k-1)}K-o(1/K)-O(M^{-8}).
$$

There are $O(K)$ transitions with $l>k$. Sum over all
transitions including the nonnegative ones. The left side
telescopes to $o(1)$ by (1). Hence

$$
\sum (l-k-1)_+=o(K).
$$

The total change in $k$ is
$(2^{2/3}-1)(d_0/b)^{1/3}K+o(K)$ by the first and last
sizes. All except $o(K)$ of these units give different
transitions. This proves the stated lower bound for the
number of **distinct sizes** found.

For cap $2m$ use the [tree formula](thm-tree.md) and
[ordered system](thm-tree-factors.md) as the exact output.
Uniqueness of the relaxed triple is up to scaling and reversal
by [T-LIFT-EQUALITY](thm-lift-equality.md).
The statement is about the limiting optimum. It does not
assert attainment by a strictly stable triple, uniqueness at
all intermediate sizes or a positive density of the listed sizes.
