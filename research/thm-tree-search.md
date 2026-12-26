---
id: T-SEARCH
status: proved
statement: "At cap 2m a deterministic polynomial bit-time preprocessing returns polynomially many split-set balls containing every maximizing tree. Their maximum radius is o(m), giving exp(o(m)) ordered algebraic selectors in total. The same bound covers all sequences with balanced loss within m⁻³ of the optimum."
requires: [T-TREE, T-TREE-FACTORS, L-TIP, T-PRICE, T-CONSTANT, L-INCLUSION, L-EVALUATE, L-PRICED]
---

# Finding all candidate trees in subexponential search

[Structure](main-structure.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-TIP](lem-tip-weights.md) · [T-PRICE](thm-price-limit.md) · [T-CONSTANT](thm-leading-constant.md) · [L-INCLUSION](lem-inclusion-motion.md) · [L-EVALUATE](lem-harmonic-evaluation.md) · [L-PRICED](lem-priced-oracle.md)

Measure the distance between two trees by the number of splits
belonging to exactly one. The two tree operations $\vee,\wedge$
take the union and intersection of their split sets. In particular

$$
\operatorname{dist}(P,Q)=|P\vee Q|-|P\wedge Q|
$$

in leaf counts. We will bound both counts by evaluating priced
minima at nearby prices. The procedure needs no knowledge of the
asymptotic constant, the balanced circular tip, or a modulus of
convergence in the asymptotic theorem.

## The finite algorithm

Take $m\ge2$, $u=m^{-4}$ and the [clipped ground set](lem-priced-oracle.md#a-finite-ground-set-and-the-clipping-error)
with $N\le m^8$ splits. Use the following rational grids.

* For $h$ cover $[2^{-12},1-2^{-12}]$ including the endpoints
  with spacing at most $(u/4096)^2$, using a uniform subdivision
  of the least sufficient size.
* For $\theta$ use $i/m$, $0\le i\le m$.
* For $t$ use $j/m^2$, $0\le j\le m^2$.

For each $h,\theta$ put $G=-\theta A_P(h)-(1-\theta)B_P(h)$
as a function of $P$. For every $t$ use [L-PRICED](lem-priced-oracle.md)
to obtain a tree $Q_t$ and rational numbers satisfying

$$
L_t\le\min_{\rm ground} F_t\le F_t(Q_t)\le U_t,\qquad
U_t-L_t\le u,\qquad F_t(P)=G(P)+t^2|P| .
$$

Dependence on $h,\theta$ is suppressed. Obtain a rational lower
bound $S\le s_m$ by taking the largest certified lower bound
for $s(Q_t)$ over all returned trees with at most $m$ leaves,
including also the one-leaf tree. For each use the largest
lower endpoint for $\min(A,B)$ over the tip grid, with each
evaluation of width at most $u$. This loses at most $2u$ by
[L-EVALUATE](lem-harmonic-evaluation.md). Refinement justifies
using trees with fewer leaves.

Retain only tips for which an upper bound of width $u$ on
$\min(A_\infty(h),B_\infty(h))$ is at least $S-m^{-3}-u$.
For any $m$-leaf tree $P$ with $s(P)\ge s_m-m^{-3}$ there is
a retained tip within one grid step of $h_P$. For that tip,
**every** $\theta,t$ satisfies, with $P_0$ the clipped tree,

$$
F_t(P_0)\le T_t:=-S+1001m^{-3}+u+t^2m . \tag{1}
$$

Indeed the grid step changes the probabilities by at most $u$
and clipping by at most $1000m^{-3}$. Its price does not increase.

## A certified radius at a retained tip

For any $\theta$ and any three grid parameters $t_-<t<t_+$ put

$$
V=T_t+U_t-L_t,\qquad
l=\max\left(1,\left\lceil\frac{L_{t_+}-V}{t_+^2-t^2}\right\rceil\right),
\qquad
r=\min\left(N+1,\left\lfloor\frac{V-L_{t_-}}{t^2-t_-^2}\right\rfloor\right).
$$

Each of $P_0\vee Q_t$ and $P_0\wedge Q_t$ has objective at most
$V$ at $t$. In fact submodularity bounds the sum by $T_t+U_t$,
and each is bounded below by $L_t$. For any tree with objective
at most $V$, evaluation at $t_+$ and $t_-$ bounds its leaf count
between $l$ and $r$. Hence

$$
\operatorname{dist}(P,Q_t)
\le (r-l)+(m-l). \tag{2}
$$

The first term bounds the distance from $P_0$ to $Q_t$ and the
second covers all removed splits since $|P_0|\ge l$. In particular
there is no need to forbid deep splits in the actual optimum.

Discard the tip if any choice gives $T_t<L_t$, $l>m$ or $r<l$.
Otherwise keep one ball with the smallest radius (2) over all
choices, centered at the corresponding $Q_t$. Thus every required
tree belongs to at least one output ball. The grid sizes, ground
set and reciprocal accuracies are polynomial in $m$, so the bit
cost up to and including these rational tests is polynomial.

## Why the radii are small

We give the asymptotic argument separately from the validity of
the finite certificates. Put $B=\kappa\int_0^1\sqrt w$ as in
[T-CONSTANT](thm-leading-constant.md). Use
$\lambda,H,D$ from [L-TIP](lem-tip-weights.md).
Suppose $m t\to c>0$, $\theta\to\lambda$, and the tips satisfy

$$
|A_\infty(h)-s_\infty|+|B_\infty(h)-s_\infty|=O(1/m). \tag{3}
$$

Then the two bounds on the clipped minimum satisfy

$$
L_t,\ U_t=-s_\infty+Bt+o(1/m),\qquad
t|Q_t|\longrightarrow B/2. \tag{4}
$$

Here and below the two bounds have the same expansion.
We justify replacing the fixed-tip objective before using the
price theorem.

First $h\to H$ by strict monotonicity. Between $h$ and $H$
the change of $A_P$ is at most the change of $A_\infty$ in
absolute value. Stop on the newly exposed interval as in
[L-INCLUSION](lem-inclusion-motion.md#how-far-can-the-common-tip-be-from-balance).
The exit measure there and the upper exit probability after
exposure are both dominated by the circular ones by domain
inclusion. The change of $B_P$ is bounded by twice that of $A_P$
by the same lemma. These changes are $O(1/m)$ uniformly.

For a sequence with $D(P)=O(1/m)$ the mesh tends to zero.
The [tip expansion](lem-tip-weights.md#the-weights-at-the-tip)
applies to $h,H$ in either order. It only requires both tips
to approach $H$ and vanishing mesh. Thus their weighted change
with weights $\lambda,1-\lambda$ is $o(1/m)$. Both individual
losses at $H$ are $O(1/m)$, so replacing $\lambda$ by $\theta$
also costs $o(1/m)$. Consequently

$$
G(P)+s_\infty=D(P)+o(1/m). \tag{5}
$$

Conversely $G(P)+s_\infty\le O(1/m)$ implies $D(P)=O(1/m)$
by the uniform changes and the positive limiting weights.

Test the clipped minimum on a clipped optimizer for $D+t^2|P|$.
It has $O(m)$ leaves before clipping by [T-PRICE](thm-price-limit.md),
so the clipped error in $D$ is $O(m^{-3})$ and (5) applies.
This gives the upper half of (4). For the lower half use the
converse just noted on $Q_t$ and compare with the unrestricted
minimum of $D+t^2|P|$. In particular $Q_t$ is within $o(t)$
of that unrestricted minimum, giving the leaf count by the
[secant argument](thm-leading-constant.md#from-prices-to-a-fixed-budget).

To see how good $S$ is, take grid points closest to $H,\lambda$
and $(1+\epsilon)B/(2m)$ for fixed $\epsilon>0$. Condition (3)
holds by the tip modulus, and (4) gives fewer than $m$ leaves
eventually. By (5) and [L-TIP](lem-tip-weights.md) their balanced
gap is $(1+\epsilon)B^2/(4m)+o(1/m)$. Letting
$\epsilon\downarrow0$ and using [T-CONSTANT](thm-leading-constant.md)
proves

$$
S=s_\infty-B^2/(4m)+o(1/m). \tag{6}
$$

All retained tips now satisfy (3) uniformly by their filter and
the factor-two comparison of the tip changes for the circular
domain. That comparison uses only the symmetric one-leaf domain,
so it applies also to the circle.

Finally choose grid points nearest to $\lambda$ and to
$t=B/(2m)$, $t_\pm=(1\pm\epsilon)B/(2m)$ with fixed
$0<\epsilon<1$. By (4) and (6), $V=-s_\infty+Bt+o(1/m)$.
For every surviving tip this gives

$$
l/m\ge 2/(2+\epsilon)+o(1),\qquad
r/m\le 2/(2-\epsilon)+o(1).
$$

These estimates hold along **any** sequence of surviving tips.
Let $\epsilon\downarrow0$. Since the algorithm takes the smallest
certified radius, the maximum output radius is $o(m)$.

## Counting the remaining ordered systems

For a center within radius $k=o(m)$ of an $m$-leaf tree the center
has at most $m+k$ splits. Discard centers failing this numerical
test. Delete at most $k$ splits in all possible ways, checking
the ideal condition, then graft forests with at most $k$ new
splits onto the remaining leaves. Every tree in the ball occurs
by first taking the intersection with the center. The deletion
choices are bounded by $\sum_{j\le k}\binom{m+k}{j}$. Allocating
the new splits to the leaves costs at most
$\binom{m+2k+1}{k}$ choices by stars and bars, with at most
$4^k$ shapes for each by the binary tree count. Retain only
trees of the required size and distance. The logarithm of the
work per ball is

$$
O\left(\log m+k\log\left(2+\frac{m}{k}\right)\right)=o(m)
$$

with zero second term for $k=0$. This includes writing the trees
and testing the conditions. There are polynomially many centers.

Consequently one can **write down** in $\exp(o(m))$ bit operations
a maximum of $\exp(o(m))$ [unique ordered selectors](thm-tree-factors.md)
for the exact even answer. Each has polynomial description size.
The same enumeration with [L-EVALUATE](lem-harmonic-evaluation.md)
approximates the answer within absolute error $\epsilon$ in
$\exp(o(m))\operatorname{poly}(1/\epsilon)$ bit operations.
Exact comparison of the algebraic selectors is a separate cost.
The search bound does not assume polynomial separation between
unequal tree values.
