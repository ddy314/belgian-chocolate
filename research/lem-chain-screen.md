---
id: L-CHAIN-SCREEN
status: proved
statement: "Given any finite parent-first split chain and a height cutoff β≥√3, the charges below cover every m-split tree of height at least β. The two-state recursion certifies exclusion of all trees using a split outside the chain without enumerating them or assuming any nesting of optimizers."
requires: [T-SPLIT-INTERACTION, L-SPLIT-PRICE, T-TREE]
---

# Testing a whole budget against a chain

[Structure](main-structure.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-SPLIT-PRICE](lem-split-price.md) · [T-TREE](thm-tree.md)

A tree with $m$ splits has $m+1$ leaves. Its split set is
ancestor-closed. Use
$g(S)=\log(\alpha(S)/\sqrt3)$, so $g(\varnothing)=0$ by
[the one-leaf construction](thm-tree.md). Take any chain
$P_0=\varnothing\subset P_1\subset\cdots\subset P_N$
adding one split at a time, and put
$G=\log(\beta/\sqrt3)$. Use charges $w_v$ satisfying

$$
w_v\ \ge\
\begin{cases}
g(P_i)-g(P_{i-1}),&\{v\}=P_i\setminus P_{i-1},\\[2mm]
\pi(\beta+1/\beta)C_v/[qr(q+r)^2],&v\notin P_N.
\end{cases} \tag{1}
$$

Here $q,r$ are the denominators of the two endpoints
of the split, and $C_v$ is the global or local numerator
from [L-SPLIT-PRICE](lem-split-price.md).

Every tree $S$ reaching $\beta$ satisfies
$\sum_{v\in S}w_v\ge G$. Indeed use the
[additive bound](thm-split-interaction.md#a-bound-from-any-chain)
on $S\cap P_N$. From there add the remaining splits of $S$
in parent-first order, stopping at the first crossing.
Until that crossing $dg/ds=\pi(\alpha+1/\alpha)$ is at
most $\pi(\beta+1/\beta)$. On the final step use just the
part up to the cutoff. This also proves the assertion if
the intersection already reaches the cutoff.

## Excluding the complement

Fix any $p>0$ and subtract $p$ from every charge.
Each rooted subtree has two upper bounds $I,O$ for the
sum of the adjusted charges. The first allows only listed
splits, including the empty choice. The second requires
at least one unlisted split. For a listed root of adjusted
charge $a$ and children indexed $1,2$ use

$$
I=\max(0,a+I_1+I_2),\qquad
O=a+\max(I_1+O_2,O_1+I_2,O_1+O_2).
$$

At an unlisted root use $I=0$ and
$O=a+\max(I_1,O_1)+\max(I_2,O_2)$. These recursions follow
by distinguishing whether the root is used. They drop the
size constraint. At an unlisted node where the global bound
in (1) with $C_v=8$ is below $p$, use that bound minus $p$
as $O$. All descendants are unlisted and their adjusted
charges can be taken nonpositive since $qr(q+r)^2$ increases
down every path. This stopping rule is finite, by boundedness
of both denominators in the remaining region. Rounding all
charges up to integer multiples of a fixed unit and taking
$p$ on that grid preserves the argument.

If $O<G-mp$ at the root interval $[0,1]$, no $m$-split tree
using any unlisted split can reach $\beta$.

## Testing the finite set

Sort the listed splits by nonincreasing charge. Select indices
in strictly increasing order, maintaining the remaining count
$k$ and the residual required sum. If the next $k$ largest
charges still available sum to less than this residual,
the whole branch can be omitted. At $k=0$ retain sets with
nonpositive residual and check all parent constraints.
One may round the initial required sum down. This covers
every tree reaching the cutoff, including equalities.
The prefix used as cutoff can be **any** feasible tree of
the preceding size. The bound makes no assumption that it
wins, or that it survives at the next size.
