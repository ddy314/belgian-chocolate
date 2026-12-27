# Controller order near the unrestricted threshold

[Research map](../main.md) · [Definitions](def-stabilization.md) · [Structure](main-structure.md) · [Fixed-order computation](main-fixed-order.md)

## Target

Determine the loss under an order cap, its leading constant and
the least order needed for a prescribed accuracy. Identify the
limiting distribution of splits and the effect of another degree.

## Current Result

For the [strict inverse](goal-rate.md#inverse-formulation)
$N(\varepsilon)$ the [same exact constant](thm-leading-constant.md)
occurs in both directions. With [explicit power remainders](thm-power-saving.md),

$$
\begin{aligned}
n(\delta^*-\delta_n^*)&=\mathcal C+O(n^{-1/384}),\\
\varepsilon N(\varepsilon)&=\mathcal C+O(\varepsilon^{1/384}),\\
\mathcal C&=\frac{\delta^*}{2}\kappa^2
\left(\int_{-1}^1\sqrt{\frac{1-u/c}{(1-u^2)(u^2+\alpha^2)}}\,du\right)^2 .
\end{aligned}
$$

Here $\alpha=\delta^*/\sqrt{1-(\delta^*)^2}$, $c>1$ is the
[marked slit tip](lem-tip-weights.md), and $\kappa$ is a
[universal integral](def-cell-energy.md) independent of the
plant. The formula has [rational enclosures](lem-constant-evaluation.md)
to arbitrary precision. The [geometric factor](thm-circular-bits.md)
$\delta^* J^2/2$ can be evaluated in time polynomial in the
number of precision bits. The [elementary bounds](lem-flat-bounds.md)
give $3/\pi\le\kappa\le3\sqrt2/\pi$.

The [marginal law](thm-increment-limit.md) gives
$m^2(\delta_{2m+2}^*-\delta_{2m}^*)\to\mathcal C/2$.
The [odd increments](thm-parity.md) vanish for every $m\ge4$.
There is also an independent [analytic proof for large orders](thm-odd-plateau.md).
Near-optimal even trees have a common
[limiting vertex distribution](thm-leading-constant.md#where-the-splits-concentrate).
The [mesh theorem](thm-optimal-mesh.md) locates all possible
splits of exact optimizers between two explicit types of cutoff.
The [local law](thm-rational-law.md) gives the sharp leading
lengths next to all reduced fractions of denominator $o(\sqrt m)$,
including the two endpoints.

## Proof Routes

1. The [finite tree formula](thm-tree.md) reduces each even
   order to a [balanced domain](def-balance.md). The
   [exit estimates](lem-exit-cost.md) and [weighted mesh](lem-farey-mesh.md)
   give the [two-sided rate](goal-rate.md), also recovering the
   [unrestricted threshold](thm-global.md).
2. [Open the slit tip](lem-tip-weights.md) to determine the two
   weights for freezing its position. The cost of a short row
   is then its [half-plane capacity](def-flat-capacity.md)
   times a [response density](lem-boundary-response.md).
3. Introduce a price per split. Use [Farey sampling](lem-farey-sampling.md)
   and a [mesh tail estimate](lem-mesh-tail.md) to compare the
   global minimum to [flat cell minima](def-cell-energy.md).
   The [price theorem](thm-price-limit.md) controls the errors
   in both directions, including the thin ends of the triangle.
4. Two [secant inequalities](thm-leading-constant.md#from-prices-to-a-fixed-budget)
   recover a fixed budget. Perturbing the local price gives the
   distribution. A [uniform counting error](lem-farey-error.md),
   [cell distortion](lem-cell-distortion.md) and [boundary estimates](lem-effective-response.md)
   give the [power saving](thm-power-saving.md).
5. For individual steps use the [upper bound for a split](lem-split-upper.md)
   and [a lower bound by hitting and escaping](thm-even-increment.md).
   Each split gains strictly more in log height on a finer
   tree, even [after rebalancing](thm-split-interaction.md).
   At odd orders use the two [projections](lem-parity-pencil.md)
   in a common tree domain as in the [plateau proof](thm-odd-plateau.md).
6. Compute the [first split gain at the attachment](lem-end-split.md)
   by mapping a scaled corner to a half-plane. Compare small
   budget changes there with [interior block costs](lem-block-margins.md)
   to [identify the marginal price](thm-increment-limit.md).
   [Neighboring arc bounds](lem-shielding.md) then give the
   [two cutoffs](thm-optimal-mesh.md#the-two-ideals) and the
   [two-disk calculation](thm-rational-law.md#the-variation-with-two-disks)
   gives the common rational-point law.

## Obstructions

Two adjacent disks interact on the scale of their own capacities.
The [sortable sum of squares](lem-flat-bounds.md) bounds the
constant but does not determine it. The cell integral retains
all interactions within each block. Also, differencing a leading
asymptotic with a small power remainder alone cannot justify a
two-sided estimate of individual even increments.

## Next Steps

Determine a second term for the even subsequence. The
[alternating increments](thm-increment-limit.md#consecutive-differences)
exclude a common second-order coefficient for both parities.
How does the discrete choice of cuts at denominators comparable
to $\sqrt m$ affect the next term?
