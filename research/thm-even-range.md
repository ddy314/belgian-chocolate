---
id: T-EVEN-RANGE
status: computer-assisted
statement: "At every positive even cap through 2048 there is one maximizing ordered tree. From cap 88 through cap 2048, every other tree has log height more than 4 times 10⁻¹¹ below the largest, and the closest pair of first and second places occurs at cap 1224."
requires: [T-TREE, T-TREE-FACTORS, T-LIFT-EQUALITY, T-EVEN-TWENTY, T-CHAIN-TIES, L-CONDITIONAL-CHARGES, T-SPLIT-INTERACTION, L-SPLIT-PRICE, L-HIGH-SPLIT, T-SPLIT-UNIVERSE, L-STRUCTURED-BOX]
---

# A comparison at every even order through 2048

[Structure](main-structure.md) · [Thresholds](index-thresholds.md) · [Verification](../docs/RUNNING.md)

At cap $2m$ use $k=m-1$ splits. For each fixed size, maximizing
$g=\log(\alpha/\sqrt3)$ is equivalent to maximizing the threshold
by [T-TREE](thm-tree.md). One winning ordered tree gives exactly
one oriented monic relaxed maximizer by
[T-TREE-FACTORS](thm-tree-factors.md) and
[T-LIFT-EQUALITY](thm-lift-equality.md). The statement concerns
the full proper class, up to scaling and reversal.

The cases through order 20 use [T-EVEN-TWENTY](thm-even-twenty.md).
The [preceding chain](thm-chain-ties.md) covers 22 through 86.
For the other 981 sizes, $43\le k\le1023$, we apply
[L-CONDITIONAL-CHARGES](lem-conditional-charges.md). Each size is
compared independently. In particular the optimum at the next
size need not be a refinement of the current one.

## Bounding every split outside the first 1110

Use the parent-first [list](../scripts/height_chain.txt) of
$N=2389$ splits. Index it from zero and let $P_j$ consist of
the first $j$. Replay the [height and counting checks](thm-split-universe.md)
using [L-STRUCTURED-BOX](lem-structured-box.md) for each prefix.
They give $s(P_{42})>0.446$ and $dg/ds<22$ over the whole
range. We need a bound for *arbitrary* even competitors here.
The primitive odd hypothesis of T-SPLIT-UNIVERSE is unnecessary
for these two estimates or for its count of fractions.

Let $v$ be a split outside the list. If it is available on a
tree $S$, it remains available on $S\cup P_N$. Its gain in $g$
can only increase by [T-SPLIT-INTERACTION](thm-split-interaction.md).
On this larger tree we can apply the high-level charge $p_v$
in the [counting proof](thm-split-universe.md#counting-the-remaining-sizes)
since the final balanced measure exceeds $0.446$. This uses
[L-SPLIT-PRICE](lem-split-price.md) and
[L-HIGH-SPLIT](lem-high-split.md). The verified equality
$U_{2400}=P_N$ implies
$$
 \lfloor 1/(22\cdot260 p_v)\rfloor-1>2400,
 \qquad \Delta_v g\le22p_v\le 1/(260\cdot2402).
$$
This includes all descendants beyond the counting traversal,
where the global bound alone suffices.

Measure $g$ in units $10^{-16}$, writing $[l_j,u_j]$ for the
outward integer enclosure of $g(P_j)$ in these units.
For $1110\le j<N$ the charge $w_j=u_{j+1}-l_j$ suffices
**in chronological order**. Indeed start with the intersection
with $P_{1110}$, add the other listed splits of the tree in
order, then add unlisted splits. At step $j$ the current base
is contained in $P_j$. This proves (3) of L-CONDITIONAL-CHARGES
with
$$
 p=\max\left(\left\lceil\frac{10^{16}}{260\cdot2402}\right\rceil,
                     \max_{1110\le j<N}w_j\right).
$$
Only this order of addition is needed for (3).

## The remaining comparisons

For $0\le j<1110$ start with the same prefix charges $w_j$.
In $E_j$ put every earlier nonancestor $v_i$ satisfying
$$
 w_i<w_j,\qquad (i+j)|v_i-v_j|\le24
$$
in rational Farey coordinates. These choices affect the cost of
verification only. For every nonempty subset of $E_j$ compute
the conditional charge using the upper endpoint for the child
and the lower endpoint for its base. All trees used in these
differences and in the final comparisons pass the same ordered
ball test as the prefixes.

At count $k$, try a legal set with charge $B(k)$ if available
and also the prefix $P_k$. Use the larger lower endpoint $L_k$.
Check (3) strictly below $L_k-500000$ and enumerate the core
sets with score at least that cutoff. For each size take the
largest lower endpoint among the survivors. For the remaining
trees use the larger of the cutoff and all other surviving
upper endpoints. The required difference is greater than
$400000$ units at every size.

The [program](../scripts/check_even.py) also compares the
two highest intervals at the size of the smallest certified
margin. It checks that their gap is less than $500000$ units
and less than the lower margin at every other size. Thus even
the second place at this size is covered by the cutoff.

## Results and exact selectors

The [replay](../docs/RUNNING.md#even-winners-through-2048)
gives $p=21597314054$ in the stated units. The 116 watched
pairs require 155 conditional differences and 273 additional
tree enclosures beyond the prefixes. There are 1002 components,
65 with at least two vertices and none with more than ten.
The trials use 440 further enclosures and the final comparisons
143. In total 1133 sets clear the cutoffs, at most 11 per size.

At cap 1224 the only two trees that can finish first or second
differ in a single exchange. The outward intervals in the same
units are

| Exclusive split | Lower bound | Upper bound |
|---|---:|---:|
| $19/35$ | 12706927640058266 | 12706927640058551 |
| $4/35$ | 12706927639589745 | 12706927639590030 |

The gap is between $468236$ and $468806$ units. The runner-up's
lower endpoint exceeds both the cutoff and every remaining
upper endpoint. At every other new size the best lower endpoint
exceeds the bound on all competitors by at least $500000$ units.

To reconstruct the exact winner start with the first 42 splits
of [the earlier chain](../scripts/split_chain.txt). Apply the
deletions and insertions in the successive rows of the generated
file `build/even-winners.tsv` as set changes. Sort the resulting
mediants with zero and one and use the
[ordered system](thm-tree-factors.md#the-rule) with its unique
solution above the cutoff. The two endpoints for $g$ in the
file enclose the height of this algebraic selector.

## When the best single refinement first fails

There are 44 steps at which the new optimum omits a split in
the old one. The first is from cap 162 to 164. In fact the
first nine insertions in the earlier chain give exactly the
[winning words through twenty](thm-even-twenty.md#winning-systems)
by the polygon rule. The remaining winners through cap 162
are the successive prefixes of that same chain, by T-CHAIN-TIES
and the checks above. At each such step the unique global winner
is a child of the preceding tree and must be its unique best child.

At 164 the unique winner deletes $13/15$ and adds $5/13,5/14$
to the preceding optimum. This proves the global optimality of
the [alternative in the greedy comparison](fail-greedy.md#witness-and-comparison).
Even a single deletion need not suffice. From 1136 to 1138 the
deletions are $38/41,39/47,16/49$ and the insertions are
$31/40,39/49,29/37,32/41$.

The proof imposes neither nesting nor attainment of a leaf price.
It provides no uniform lower bound for a gap at larger orders.
