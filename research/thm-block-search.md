---
id: T-BLOCK-SEARCH
status: proved
statement: "At cap 2m all trees within m⁻³ of the optimum squared height can be covered and enumerated with possible extra trees in exp(Oη(m^(94/153+η))) deterministic bit time, for every η>0. The list can be streamed in polynomial space. Its size bound comes from a quadratic penalty on spatial counts and also gives a width-2⁻ᵖ interval and an attaining approximation in that time times poly(m,p)."
requires: [L-BLOCK-MODULUS, L-PRICED, T-PRICE-DEFECT, L-PRICE-GAP, T-OPTIMAL-MESH, T-SPLIT-INTERACTION, T-TREE-BITS, T-SEARCH, T-TREE, T-TREE-FACTORS, L-SPLIT-UPPER]
---

# A smaller search by prescribing counts in blocks

[Fixed orders](main-fixed-order.md) · [L-BLOCK-MODULUS](lem-block-modulus.md) · [L-PRICED](lem-priced-oracle.md) · [T-PRICE-DEFECT](thm-price-defect.md) · [L-PRICE-GAP](lem-price-gap.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-TREE-BITS](thm-tree-bits.md) · [T-SEARCH](thm-tree-search.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-SPLIT-UPPER](lem-split-upper.md)

Write $G(P)=\alpha(P)^2$, $G_m=\max_{|P|=m}G(P)$,
$V(\mu)=\max_P (G(P)-\mu|P|)$. We seek a list containing
every tree in
$$
 \mathcal A_m=\{P: |P|=m,\ G(P)\ge G_m-m^{-3}\}.
$$
The interaction lower bound permits using spatial counts as
penalties while keeping a submodular minimization problem.
The costs of finding the centers and of enumerating the
trees will both be included.

## A finite bracket and a measured deficit

At $m\ge2$ take the [first bracketing price](thm-price-defect.md#supporting-prices-and-a-finite-bracket)
$\mu$ of T-PRICE-DEFECT, or a matching price if available.
Let $S$ be its computed lower bound on $G_m$ there,
$U_\mu$ the upper bound on $V(\mu)$. Use the rational numbers
$$
 E=\frac{U_\mu+\mu m-S+m^{-3}}\mu,\qquad e_0=m^{-6}.
$$
Every tree in $\mathcal A_m$ has excess at most $E$ in
$$
           C(P)=|P|-G(P)/\mu,\qquad C_*=-V(\mu)/\mu .
$$
In particular $E\ge0$. For all large $m$,
$$
 \mu\asymp m^{-2},\qquad E\ll_\eta m^{-8/51+\eta}.             \tag{1}
$$
This uses the cost bound at the first bracketing price
itself, including the numerical errors. In case of a match
it follows already from the matching tree.

Take the pricing oracle of [L-PRICE-GAP](lem-price-gap.md)
at $2\mu,\mu/2$, with error at most
$\min(2^{-40}m^{-14},2^{-36}(\mu/2)^2)$.
Denote its two trees by $L,U$ in that order.
If $E<1/4$, then
$$
           L\subseteq P\subseteq U\qquad(P\in\mathcal A_m).
                                                               \tag{2}
$$
Indeed if $P\vee L$ has larger size than $P$, at price
$2\mu$ the value $G-\text{price}\cdot|\cdot|$ at $P$
exceeds that at $P\vee L$ by at least $\mu(1-E)$.
By [supermodularity](thm-split-interaction.md) the tree
$P\wedge L$ would beat $L$ by at least this much.
For the other inclusion use $P\wedge U$ at price $\mu/2$
and the margin $\mu(1/2-E)$. Both contradict the errors.

At the bounded exceptional inputs where no bracket exists,
$2\mu>1$, $E\ge1/4$, or $|L|<2$, use all $m$-leaf trees.
Likewise use all trees in the case of a failed positive
bound indicated below. These fallbacks impose no cutoff
chosen from an asymptotic constant. The case $m=1$ is direct.
For all large $m$ the trees $L,U$ are optimal at their own
counts by L-PRICE-GAP. Their counts are comparable to $m$
by the price asymptotics of T-PRICE-DEFECT, so they satisfy
the two mesh bounds at scale $\sqrt m$ by
[T-OPTIMAL-MESH](thm-optimal-mesh.md).

## The penalized minimum

Let $K$ be the least integer at least one with
$$
                    K^3\ge m^2(E+e_0).
$$
We have $K\le m$ in the indicated range. Apply
[L-BLOCK-MODULUS](lem-block-modulus.md) to $L,U,K$.
Write $\mathcal B$ for the blocks, $s=\#\mathcal B$, and
$\theta$ for the returned bound. In case $\theta=0$ use
the fallback above. There are only boundedly many such
inputs by (2) of that lemma. If $s=0$ return $L$.
For each block $B$ let $n_B(P)$ be the number of free
splits in $P$ belonging to it.

Enumerate every integer vector $z$ with $0\le z_B\le\# B$.
For that vector minimize
$$
         F_z(Q)=C(Q)+\tau\sum_{B\in\mathcal B}(n_B(Q)-z_B)^2,
 \qquad \tau=\theta/4,\qquad L\subseteq Q\subseteq U.          \tag{3}
$$
For any two trees on this interval, $a_B,b_B$ as in
L-BLOCK-MODULUS, the sum of their two quadratic terms
increases by $2\tau\sum_B a_B b_B$ upon taking union
and intersection. The sum of their two costs $C$ decreases
by at least $\theta\sum_B a_B b_B$. Hence $F_z$ is
submodular on the interval, which is the set of ideals
of the free splits with the induced order.

A tree $Q_z$ within $e_0$ of the minimum can be found in
polynomial bit time. To spell out the extension to arbitrary
subsets let $N=\#(U\setminus L)$ and
$M=10(1+|U|+2^{28}/\mu+N^2)$. By the
[uniform bound](lem-split-upper.md#an-effective-range)
and $\theta\le1$, subtracting $M$ per selected free split
makes $F_z$ decreasing on ideals. For a subset $A$ put
$A^\circ$ equal to its largest contained ideal and use
$$
 f_z(A)=F_z(L\cup A^\circ)-M\#A^\circ+M\#A .
$$
This is submodular by monotonicity of the decreasing
part, preservation of intersections by the interior and
inclusion of the union of interiors in the interior of the
union. Replacing any subset by its interior does not
increase $f_z$. Its absolute value is at most $M(N+2)$,
which is polynomial in $m$. Scale to $[-1,1]$ and apply
the [prefix algorithm](lem-priced-oracle.md#approximate-evaluations-suffice)
with the correspondingly scaled tolerance. Evaluations
use [T-TREE-BITS](thm-tree-bits.md) and rational operations.
The construction acts on the true submodular objective with
bounded errors, without requiring submodularity of rounded
values.

## A radius certificate and enumeration

Fix any $P\in\mathcal A_m$ and take its actual counts for $z$.
Write $Q=Q_z$. By (3),
$$
 C(Q)+\tau\sum_B(a_B-b_B)^2
       \le C(P)+e_0\le C_*+E+e_0,
$$
with $a_B,b_B$ now counting opposite differences of $P,Q$.
By (1) of L-BLOCK-MODULUS and the global lower bound $C_*$
applied to their union and intersection,
$$
           4\tau\sum_B a_B b_B\le 2E+e_0.
$$
Since $(a+b)^2=(a-b)^2+4ab$, Cauchy–Schwarz gives
$$
 \#(P\mathbin{\triangle}Q)
 \le\sqrt{s\sum_B(a_B+b_B)^2}
 \le\sqrt{s(3E+2e_0)/\tau}.                                  \tag{4}
$$
This is a **computable** radius. It makes no assumption that
the tree best at the prescribed count is best at some
single price.

For each $z$, try all subsets of the $N$ free splits with
cardinality at most the ceiling of the last square root.
Toggle that subset in $Q_z$ and keep exactly the legal
$m$-leaf trees with count vector $z$. Thus the enumeration
has no repetitions, and (4) proves it includes every
member of $\mathcal A_m$. This uses the finite split
interval in place of the general [forest bound](thm-tree-search.md#counting-the-remaining-ordered-systems).
At all sufficiently large $m$ the rational bounds satisfy
$$
 N=O(m),\qquad s=O(K\log(m+1)),\qquad \tau\gg K^2/m^2 .
$$
Hence (4) is $O(K\sqrt{\log(m+1)})$, since
$m^2(E+e_0)\le K^3$. The number of vectors is at most
$(N+1)^s$. The number of subsets tried at each center
is at most $(N+1)^{1+\lceil\sqrt{s(3E+2e_0)/\tau}\rceil}$.
Including all calculations above, the deterministic bit
time is therefore
$$
 \exp\big(O(K\log^2(m+1))\big)
       =\exp\big(O_\eta(m^{94/153+\eta})\big)                  \tag{5}
$$
for every fixed $\eta>0$ by (1), decreasing $\eta$
in that estimate first. The entire procedure can be
streamed in polynomial space by enumerating the bounded
counts, one center and one subset at a time.

By [T-TREE](thm-tree.md) and
[T-TREE-FACTORS](thm-tree-factors.md) this gives a list
of ordered systems containing every exact solution after
orientation and normalization. Threshold approximation and
output of a tree within $2^{-p}$ cost (5) times a polynomial
in $m,p$ by evaluating each candidate with sufficiently many
guard bits. To pick a winner exactly from the list with
ordinary binary output one still needs exact comparisons.
