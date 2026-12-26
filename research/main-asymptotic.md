# Controller order near the unrestricted threshold

[Research map](../main.md) · [Definitions](def-stabilization.md) · [Structure](main-structure.md)

## Target

Determine the cost in controller order of approaching $\delta^*$.

## Current Result

[The gap is of order $1/n$](goal-rate.md) and the least sufficient
order is of order $1/\varepsilon$. This analysis also recovers the
[unrestricted threshold](thm-global.md) by a limit of finite covers.
[Cheng's certificate](../docs/REFERENCES.md#cheng) gives a numerical
benchmark at order 72.

## Proof Routes

1. Use the [extreme segment maps](thm-segment-max.md) to cut the
   lower half-plane into finitely many regions. Two central regions
   determine a slit. The remaining ones attach by reflection.
2. [Balance the exit probabilities](def-balance.md). The
   [tree formula](thm-tree.md) identifies $\delta_{2m}^*$ with
   the largest balanced parameter among partitions with $m$ leaves.
3. The [exit estimates](lem-exit-cost.md) give a lower bound for
   every partition and an upper bound in terms of its interval
   lengths. The [weighted mesh](lem-farey-mesh.md) realizes the
   required upper bound. [G-RATE](goal-rate.md) combines the estimates
   and treats odd caps by nesting.

## Obstructions

A finite optimum leaves the circular lower boundary unresolved
between adjacent vertices. The error near the two ends has a
different weight from the error in the middle. The proof estimates
both exit probabilities at the same fixed tip before rebalancing.

## Next Steps

Does $n(\delta^*-\delta_n^*)$ converge? Determining the limit would
require a sharper estimate of the cost of a single subdivision and
of its effect on the balanced tip.
