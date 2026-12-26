# Controller order near the unrestricted threshold

[All topics](../main.md) · [Definitions](def-stabilization.md)

## Target

Quantify [the gap and the required order](goal-rate.md) as the target parameter approaches the unrestricted endpoint.

## Current Result

The [global theorem](thm-global.md) describes the feasible interval. Nested degree budgets imply $\delta_n^*\to\delta^*$. [Cheng's certificate](../docs/REFERENCES.md#cheng) gives one finite benchmark at degree 72.

## Proof Routes

- **Construction.** Track the rescaling radius, the minimum margins for the three nonvanishing conditions and the polynomial approximation error in the disk proof. Translate approximation degree back to controller degree.
- **Converse.** Derive a degree-dependent obstruction for rational interpolants near the extremal disk map. Account for poles approaching the boundary.

## Obstructions

Nonattainment by any single controller does not by itself exclude a sequence of fixed degree approaching the endpoint. Qualitative approximation also leaves the required degree unspecified.

## Next Steps

First test whether a compactness argument for bounded-degree rational interpolants gives a strict gap at each fixed degree. Separately extract an explicit degree bound from one construction.
