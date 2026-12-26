# Selecting a threshold at an arbitrary cap

[Research map](../main.md) · [Structure](main-structure.md) · [Asymptotics](main-asymptotic.md) · [Thresholds](index-thresholds.md)

## Target

Given a positive integer $n$, determine $\delta_n^*$ and the
whole strict feasible set for [all proper numerators](def-stabilization.md).
Produce a limiting controller and a strict one at each smaller
positive parameter. Avoid exponential enumeration of ordered
trees and of boundary root patterns.

## Current Result

The [uniform procedure](thm-fixed-order.md) gives an exact
algebraic selector, recovers a relaxed witness and decides
strict feasibility by $\delta<\delta_n^*$. Its simplest
version for either parity is a [single pair of stages](thm-common-selector.md).
Choose the three real root lists, then solve a linear residue
test. At fixed $d=\lceil n/2\rceil+1$ the even order allows one
additional support point in each row. Common entries, roots
at zero, missing degrees and both gain signs are covered.

| Requested output | Bound |
|---|---|
| Exact description at any cap | [One polynomial system](thm-common-selector.md#size-and-interpretation) with $O(n^2)$ arithmetic gates and no pattern list |
| Additive error $O(n^{-1-1/384})$ | [Polynomial bit time in $n$](thm-power-saving.md#error-in-the-finite-search) |
| Certified width $2^{-p}$ | [Dynamic programming](thm-profile-search.md) in $\operatorname{poly}(\log(n+1))\exp(O(p^4))$ bit operations |
| One tree and its normalized controller to $p$ bits | [Polynomial bit time in $n,p$](thm-tree-bits.md) |
| Certified width $2^{-p}$ at high precision | [Candidate evaluation](thm-exact-bits.md) in $\exp(O(n^{767/768}\log n))\operatorname{poly}(n,p)$ bit operations |
| Exact maximum of uniquely specified tree values | [Subexponential generation](thm-tree-search.md) and [explicit bound](thm-power-saving.md) $\exp(O(n^{767/768}\log n))$ on the number of exact comparisons, with direct elimination only at bounded odd orders |
| Exact selection using integer operations and signs | [Subexponential operation count](thm-circuit-search.md) $\exp(O(n^{767/768}\log(n+1)))$ |
| Exact selection with ties, including precision | [Singly exponential bit bound](thm-exact-bits.md#resolving-equality) $2^{O(n)}$, also achievable in [polynomial space](thm-circuit-search.md#polynomial-space-and-singly-exponential-bit-time) |

The [cost convention](thm-fixed-order.md#cost-conventions)
distinguishes representing the exact answer, comparing algebraic
numbers and approximating to a requested width. The first row
is a description size. It gives no polynomial running time for
quantifier elimination.

## Proof Routes

1. [Compactness and a strict perturbation](lem-closure.md)
   identify the endpoint and recover an actual proper controller
   at every smaller parameter. For the endpoint use the
   [parity selector](thm-common-selector.md) directly or the
   [colored polygon](thm-tree-factors.md) at even orders.
2. Use the [threshold table](index-thresholds.md) through twenty-two.
   For other odd orders first try the [rational gap test](thm-fixed-order.md#the-exact-selection)
   on two neighboring even orders. It succeeds eventually by
   the [plateau theorem](thm-odd-plateau.md). An
   [unconditional cutoff](lem-split-upper.md#an-effective-range)
   also works. At other orders the same three-list selector
   decides the answer, including equality. The
   [odd polygon rule](thm-odd-tree.md) is an alternative for
   analyzing individual configurations from cap nine. The
   [mark displacement criterion](lem-odd-displacement.md)
   can exclude whole trees using one or two gaps at a time.
   The [phase criterion](lem-phase-hull.md) uses only
   single-slot limits at the preceding even threshold.
3. To screen the even candidates, minimize a
   [priced submodular cost](lem-priced-oracle.md) at neighboring
   prices. The [price limit](thm-price-limit.md) controls the
   leaf counts of the union and intersection with an actual
   maximizer. This gives [computable radii](thm-tree-search.md#a-certified-radius-at-a-retained-tip)
   in the space of split sets and [subexponential size](thm-tree-search.md#counting-the-remaining-ordered-systems)
   for the remaining lists.
4. For a specified width one can bypass the lists altogether.
   Use [local linear constraints](lem-cylinder-grid.md) for the
   two probabilities on a cylinder. Along each vertical cut,
   [reflection or decay in a cusp](lem-column-profiles.md)
   gives a short description of the transmitted values.
   [Match successive intervals](thm-profile-search.md#matching-successive-intervals)
   by reachability, retaining the least number of leaves.
5. For high precision on an individual tree, [truncate the
   channels](lem-cusp-cover.md) and [fit local harmonic
   polynomials](lem-harmonic-bits.md). Their overlap estimates
   control the error by the maximum principle. Recover the
   [real marks and coefficients](thm-tree-bits.md) from the
   separate exit probabilities. A [quadratic polynomial
   system and deformation](lem-tree-separation.md) give a
   sufficient precision even for certifying equality.
6. For exact comparisons use the [conditioning bound](lem-tree-conditioning.md)
   to start a [simultaneous iteration](thm-tree-circuits.md)
   for the ordered solution and its inverse Jacobian.
   The [integer search](thm-circuit-search.md) separates the
   cost of constructing circuits from the bit cost of signs.

## Obstructions

Submodularity at fixed price does not directly impose a fixed
leaf count. Balancing two probabilities also changes the tip.
Even the exact best single refinement [fails by 82 leaves](fail-greedy.md),
so no chain of nested optima suffices. The ball proof retains
all necessary ties. The dynamic program handles narrow cusps
and changing boundary labels by separate estimates.

## Next Steps

Can the [precision bound](lem-tree-separation.md#a-uniform-comparison-precision)
be reduced to $2^{o(n)}$ bits for the screened candidates?
That would give a subexponential bit bound for the full exact
selection. A direct comparison from triangulations could also
bypass worst-case algebraic separation.
