# Question and scope

In the [structure problem](../research/main-structure.md), is the
maximizing ordered Farey partition unique for every $m$?
Here $n=2m$ is a cap, $m$ counts leaves and $m-1$ counts splits.
[T-TREE](../research/thm-tree.md),
[T-TREE-FACTORS](../research/thm-tree-factors.md) and
[T-LIFT-EQUALITY](../research/thm-lift-equality.md) give the
equivalence with uniqueness of the relaxed extremizer up to scale
and reversal for the full proper class.

## Derivations and tentative claims

Use $g(P)=\log(\alpha(P)/\sqrt3)$. For any parent-first listing
the successive increments of $g$ give simultaneous upper charges
on subsets by [T-SPLIT-INTERACTION](../research/thm-split-interaction.md).
For a target size the cutoff may use a feasible tree of that size.
Several listings may be combined. Keep the original center fixed.

## Proof in progress

The first uncovered cap in [T-CHAIN-TIES](../research/thm-chain-ties.md)
is 88. An all-order argument must exclude every crossing at zero
that can support two maxima, including an exchange of one split.
[T-ONE-CROSSING](../research/thm-one-crossing.md) only determines
the direction of a crossing in the separated case.

## Computations

Use separate scratch experiments to test the proposed implications.
Only bounds with explicit coverage and outward error control can be
used for an exact comparison.

## Failed routes and counterexamples

The price argument misses a positive proportion of sizes by
[T-SKIPPED-ORDERS](../research/thm-skipped-orders.md).
[F-GREEDY](../research/fail-greedy.md) rules out assumptions that
one optimal chain passes through every size.

## Proposed integration

Record uniform implications and finite checks separately. Check the
equality cases, the structure map, the threshold index and the handover.
