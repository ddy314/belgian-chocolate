# Resuming the fixed-order problem

[PR 1](https://github.com/dongxuelian2/belgian-chocolate/pull/1) · [Research map](../main.md) · [Verification guide](RUNNING.md) · [Workflow](../AGENTS.md)

The work is a collection of written proofs. No formalization
or search software is required for the current deliverable.
Continue on `proof/charles-boston` while PR 1 is open. After
merge, start from current main. Check the diff and open PRs
before integrating further work. Start a fresh research note
under [drafts](../drafts/README.md) for new arguments.

## Where to start

Read the [fixed-order guide](../research/main-fixed-order.md),
the [structure guide](../research/main-structure.md) and the
[threshold table](../research/index-thresholds.md). The next
unresolved odd cap in the table is **21**. For a general
proof, start at [the phase test](../research/lem-phase-hull.md)
and [the pencil identities](../research/thm-pencil-residues.md).
The last mathematical changes are grouped by subject in commits
`7eb11ea` (comparisons), `42fd797` (closure and hull)
and `093deff` (the two end projections and residues).
The links below work independently of commit history.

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
| Select an exact threshold at any cap | [T-COMMON](../research/thm-common-selector.md) uses both parities, accounts for common factors and reconstructs a relaxed triple. [L-CLOSURE](../research/lem-closure.md) gives strict witnesses below the threshold. |
| Describe the extremizers | [Even classification](../research/thm-lift-equality.md), [failure of the literal odd restriction](../research/fail-odd-display.md), [odd rule from nine](../research/thm-odd-tree.md) and [common factors in a tie](../research/thm-odd-structure.md#the-corrected-specification). |
| Determine the first-order constant | [T-CONSTANT](../research/thm-leading-constant.md), [power saving](../research/thm-power-saving.md), [adjacent even increments](../research/thm-increment-limit.md) and [evaluation](../research/lem-constant-evaluation.md). The formula is independent of the finite thresholds. |
| Avoid listing all ordered trees | [T-SEARCH](../research/thm-tree-search.md) screens the split sets. [T-CIRCUIT-SEARCH](../research/thm-circuit-search.md) gives a subexponential count of integer operations and signs. [T-PROFILE](../research/thm-profile-search.md) avoids tree lists at prescribed accuracy. |
| Check finite results | [Even winners through 20](../research/thm-even-twenty.md) and [all six odd ties from 9 to 19](../research/thm-odd-nineteen.md) are computer-assisted. The general proofs do not depend on these finite lists. |

## Open question 1 · Last odd improvement

The known improving odd orders are $1,3,5,7$. All six checked
orders $9,11,\ldots,19$ tie the preceding even threshold,
with no primitive maximizer. The [eventual theorem](../research/thm-odd-plateau.md)
and [classification](../research/thm-odd-equality.md) apply
whenever the stated gap test passes, unconditionally for
[$m\ge10^{52}$](../research/lem-split-upper.md#an-effective-range).
The claim that every odd cap from nine is a tie remains open.
An exact selector for each order does not establish this claim.

### First concrete continuation

1. For a fixed tree strictly above the preceding even value,
   use the [coefficient hull](../research/thm-coefficient-simplex.md)
   at height $\beta=\alpha_{2m}$ via its [limiting vertices](../research/thm-cancellation-edges.md#limiting-vertices).
   The whole [closed component](../research/thm-closed-simplex.md)
   keeps the common factor. An interior point of a lost-degree
   edge is not a new tree. Check **both** endpoint losses
   when scaling maps down to $\beta$.
2. Apply [L-PHASE-HULL](../research/lem-phase-hull.md).
   Failure of this sufficient exclusion leaves a candidate.
   Use the [joint mark comparison](../research/lem-mark-frontier.md)
   or the [odd determinant](../research/thm-odd-tree.md#use-in-exact-selection)
   for survivors. For order 21 the two tree sizes are 10 and 11.
   A new finite result needs certified coverage of all challengers,
   including ties, and exact error margins.
3. For an order-independent argument use [L-PENCIL-ENDS](../research/lem-pencil-ends.md)
   and [T-PENCIL-RESIDUES](../research/thm-pencil-residues.md).
   In particular $k(\infty)>l(\infty)>0$. The sign matters.
   The stationary combination $M(t)$ is negative throughout
   the segment and $D(t)$ has positive residues at the fixed
   marks. In the third combination $N(t)$ retain the term
   $2\alpha^2/(\delta(t^2+\alpha^2))$. Setting
   $h(i\alpha)=l(i\alpha)$ would incorrectly remove it.

### Unverified direction left at the stopping point

The following is a research lead only. No proof depends on it.
Try to reduce the phase comparison to the two end losses and
the two slots facing each interior ear. At a fixed height set
$I_X=\sum_{x\in X}\arctan(x/\alpha)$ for the real marks of
color $X$, with multiplicities. Start with the
[transfer of a gap](../research/lem-mark-frontier.md#comparing-motions)
from $k$ to $z$, $k<z$. Check the normalization of the field
of velocities against the change of $\log p$ for the leading
numerator coefficient $p$. The candidate field is

$$
\frac{(1-t^2)(t^2+\alpha^2)}{(c-t)(t-k)(t-z)} .
$$

For an end loss try the formal place $-1$ or $1$ and
cancel the corresponding factor. For consecutive slots
the intervening marks miss at least one color unless
the slots face an ear. Try to prove monotonicity of
$I_H$ across such consecutive vertices, using the equality
of changes of $I_K,I_L$ and the correction from the
nonreal pair for $I_H$. In passing to the bottom use
continuous real angles or justify any choice of branch.
To compare with a primitive pencil one must bound the
difference between $h(i\alpha)$ and $l(i\alpha)$ via
$V_0'(i\alpha)$ in [the nonreal pole calculation](../research/thm-pencil-residues.md#the-two-nonreal-poles).
The prescribed phase applies directly to $K,L$ only.

An exploratory floating-point calculation on the 52 trees
of the finite comparison left rows $(M,i)=(5,5),(7,61)$
in the zero-based order of [the odd table](../research/thm-odd-nineteen.md).
These two cases are already covered there by the certified
displacement argument. This experiment neither certifies the
reduction nor settles any higher order.

## Open question 2 · Exact bit cost

The bound on the number of candidates and on integer operations
is $\exp(O(n^{767/768}\log(n+1)))$. Individual integers may
have exponentially many bits. The available simultaneous
bounds are $2^{O(n)}$ bit time and polynomial working space.
Direct real elimination is restricted to bounded exceptional
odd orders with a large absolute constant. No polynomial or
subexponential total exact bit bound has been established.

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

On Windows use `python.exe` for Python 3. The launcher checks
the map, local links, headers, dependencies and the order-six
arithmetic. It does not validate the analytic proofs or
replay the larger certificates. The [verification guide](RUNNING.md)
and individual nodes contain the independent replay steps.

On the original working machine only, the ignored build
directory may still contain the following scratch calculations.
They are outside the PR and are not required by the proofs.
A fresh checkout should use the written procedures.

| Local command from the repository root | Purpose |
|---|---|
| `python.exe build/exact_tree_replay.py 10` | Rebuild the even centers through ten leaves. This rewrites generated center files. |
| `python.exe build/axisshort.py verify` | Replay the finite odd comparisons using the local centers and auxiliary data. |
| `python.exe build/pencilcheck.py` | Numerical checks of the affine combination on the seventh-order example. |
| `python.exe build/hermite_phase.py` | Explore the proposed reduced phase test on the existing 52 rows. This is floating-point exploration. |

Keep new experiments separate from trusted dependencies.
Record exact arithmetic and the domain checked in the owning
node before using a finite conclusion in another proof.
