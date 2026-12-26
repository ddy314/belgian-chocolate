# Resuming the fixed-order problem

[PR 1](https://github.com/dongxuelian2/belgian-chocolate/pull/1) · [Research map](../main.md) · [Verification guide](RUNNING.md) · [Workflow](../AGENTS.md)

The proofs are written in English. The classification of every
order uses both analytic arguments and finite certificates.
Continue on `proof/charles-boston` while PR 1 is open. After
merge, start from current main. Check the diff and open PRs
before integrating further work. Start a fresh research note
under [drafts](../drafts/README.md) for new arguments.

## Where to start

Start with the [parity theorem](../research/thm-parity.md).
The last improving odd order is seven. The theorem classifies
all relaxed maximizing triples at every cap. The
[threshold table](../research/index-thresholds.md) specifies the
individual winners through cap 87. At larger caps the
[fixed-order guide](../research/main-fixed-order.md) gives exact
selection and approximation methods for the even representative.
The [structure guide](../research/main-structure.md) describes
the analytic and computational parts of the proof.

Use the [full class](../research/def-stabilization.md) with
arbitrary proper real numerator and an order **cap**. Keep
strict and relaxed feasibility separate. In the odd problem
$n=2m+1$, the preceding even cap is $2m$, the candidate
polygon has $M=m+1$ leaves and $d=m+2$ vertices. Reading
in increasing segment coordinate $t$ reverses polygon order.
The odd and even rows of a pencil are the ends $r=0,\infty$
in $r=\eta/(1-\eta)$. They are at the same parameter.

## What can be used

| Task | Entry point and scope |
|---|---|
| Select an exact threshold | For $n\ge8$ take the best [ordered tree](../research/thm-tree.md) with $\lfloor n/2\rfloor$ leaves. Use the [low-order selectors](../research/index-thresholds.md#orders-one-through-nine) earlier. [T-COMMON](../research/thm-common-selector.md) is independent of the parity comparison. |
| Reconstruct a controller | Use the [polygon rule](../research/thm-tree-factors.md), [exceptional odd triples](../research/thm-exceptional-odd.md) and [equality cases](../research/thm-parity.md#all-equality-cases). [L-CLOSURE](../research/lem-closure.md) gives strict full-degree witnesses below the threshold. |
| Determine the first-order constant | [T-CONSTANT](../research/thm-leading-constant.md), [power saving](../research/thm-power-saving.md), [adjacent even increments](../research/thm-increment-limit.md) and [evaluation](../research/lem-constant-evaluation.md). The formula is independent of the finite thresholds. |
| Avoid listing all ordered trees | [T-SEARCH](../research/thm-tree-search.md) screens the split sets. [T-CIRCUIT-SEARCH](../research/thm-circuit-search.md) gives a subexponential count of integer operations and signs. [T-PROFILE](../research/thm-profile-search.md) avoids tree lists at prescribed accuracy. |
| Check the parity proof | The [verification guide](RUNNING.md) lists dependencies and expected results for every range. The full replay computes all required enclosures from scratch. |

## Reviewing the classification

1. At an even cap [T-LIFT-EQUALITY](../research/thm-lift-equality.md)
   gives strict improvement and recovers all relaxed maxima.
   At 1, 3, 5 and 7 use [equality in the prefix bounds](../research/thm-exceptional-odd.md).
   Check the bounds on root parameters before assuming full degree.
2. At higher odd caps a [nonprimitive maximum](../research/thm-odd-structure.md#the-corrected-specification)
   reduces to the preceding even cap with at most one degree
   to spare. The key is excluding a primitive maximum **also in a tie**.
   The projections must disagree on a [prescribed length](../research/lem-parity-pencil.md#an-exact-sign-displacement).
   From 9 to 19 use [joint displacement](../research/thm-odd-nineteen.md),
   including inserted ears and two-slot edges.
3. From 21 onward use the [coefficient hull](../research/thm-coefficient-simplex.md)
   with the [limiting vertices](../research/thm-cancellation-edges.md#limiting-vertices)
   at the preceding height. Retain all factors before cancellation.
   [Pruning](../research/thm-pruned-angles.md) bounds each angle
   extreme. The [first chain](../research/thm-chain-ties.md)
   resolves 21 through 85 and identifies the even winners through 86.
4. From 87 onward the [height gap](../research/thm-height-gap.md)
   forces a minimum gain for *every* terminal split. Combining it
   with the [split price](../research/lem-high-split.md) bounds all
   possible vertices by [a finite list](../research/thm-split-universe.md).
   The tail $m\ge120000$ uses a direct estimate. The smaller
   sizes use integer counts and [certified tree values](../research/lem-structured-box.md).
5. For a subset of that list bound its height by the sum of
   [charges from any chain](../research/thm-split-interaction.md#a-bound-from-any-chain).
   This leaves 704 possible sizes. [Angle envelopes](../research/lem-angle-envelopes.md)
   and [branching on optional vertices](../research/thm-high-ties.md)
   exclude every remaining direction. This part needs no list
   of optimal even trees. Uniqueness at every even order remains open.

The [eventual plateau](../research/thm-odd-plateau.md) and its
[equality cases](../research/thm-odd-equality.md) have separate
analytic proofs independent of the finite certificates.

## Open question · Exact bit cost

The parity theorem allows a single even search at every cap
from eight and explicit finite formulas for the earlier cases.
The bound on the number of candidates and on integer operations
is $\exp(O(n^{767/768}\log(n+1)))$. Individual integers may
have exponentially many bits. The available simultaneous
bounds are $2^{O(n)}$ bit time and polynomial working space.
No subexponential total exact bit bound has been established.

Read [the separation estimate](../research/lem-tree-separation.md)
and [the comparison circuits](../research/thm-tree-circuits.md).
One possible next target is separation using only the trees
left after screening. Another is a direct sign comparison
of the special circuits. The [greedy counterexample](../research/fail-greedy.md)
rules out relying on a nested sequence of optimal splits.

## Checks and local experiments

Run from the repository root.

~~~sh
git status --short --branch
python3 run.py check
git diff --check origin/main
~~~

The lightweight check covers links, headers, dependencies,
the arithmetic at six and seven, the mixed derivative and
scalar inequalities used in the parity proof.
For the complete parity calculation follow the
[full replay instructions](RUNNING.md#infinite-range-and-full-replay).
A successful run checks the finite inequalities. The analytic
reductions require mathematical review.

Keep new experiments separate from trusted dependencies.
Record exact arithmetic and the domain checked in the owning
node before using a finite conclusion in another proof.
