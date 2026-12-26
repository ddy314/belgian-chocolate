# The Belgian chocolate problem at fixed order

For the plant

$$
P_\delta(s)=\frac{s^2-1}{s^2-2\delta s+1},\qquad 0<\delta<1,
$$

how large can $\delta$ be for a stable minimum-phase controller
of order at most $n$? The numerator is arbitrary subject to
properness. Write $\delta_n^*$ for the supremum and $\delta^*$
for its limit.

**[Fixed-order guide](research/main-fixed-order.md)** · [Research map](main.md) · [Conventions](research/def-stabilization.md) · [Threshold table](research/index-thresholds.md) · [Bibliography](docs/REFERENCES.md)

For the next research session, see the [handover](docs/HANDOVER.md).

## Determining the answer at a given order

Strict feasibility holds precisely on
[$(0,\delta_n^*)$](research/lem-closure.md). The
[common selector](research/thm-common-selector.md) gives an
exact algebraic specification for every $n$. It uses three
real root lists and a linear test. The only change between
the two parities at fixed list sizes is one additional allowed
support point in each row. Reconstruction gives a limiting
triple and a strict controller at every smaller positive parameter.

The [fixed-order procedure](research/thm-fixed-order.md)
uses [subexponential candidate generation](research/thm-tree-search.md)
and a polynomial-time enclosure in the order. For a prescribed
width $2^{-p}$ there is a separate [dynamic program](research/thm-profile-search.md)
using $\operatorname{poly}(\log(n+1))\exp(O(p^4))$ bit operations.
At high precision [each tree](research/thm-tree-bits.md) takes
polynomial bit time in $n,p$. There are at most
$\exp(O(n^{767/768}\log n))$ candidates to compare.
[Exact comparisons](research/thm-tree-circuits.md) reduce to
signs of short integer circuits. The [full search](research/thm-circuit-search.md)
uses subexponentially many integer operations and signs.
A separate implementation uses polynomial space and $2^{O(n)}$
bit operations. Whether the total bit cost can be made
subexponential remains open.

## Structure and parity

* At every even cap the [Charles–Boston factor family](research/conj-configuration.md)
  attains the endpoint in the quasi-stable class.
  [All relaxed maxima](research/thm-lift-equality.md) have that
  form up to scaling and reversal. A [colored polygon](research/thm-tree-factors.md)
  gives one ordered algebraic system per tree. Every tree gives
  a [strict local maximum](research/thm-linear-stability.md).
* The §5 restriction [fails at odd orders including 3, 5 and 7](research/fail-odd-display.md).
  At every improving odd order all maximizers have
  [exactly $n$ strictly left-half-plane roots](research/thm-odd-structure.md)
  in total. From order nine a [second rule on the same polygon](research/thm-odd-tree.md)
  determines all boundary multiplicities at primitive maxima.
  Their [end projections](research/lem-pencil-ends.md) retain full
  degree and satisfy [joint residue identities](research/thm-pencil-residues.md).
* Every even order improves strictly on its predecessor. The
  [first tie is at nine](research/thm-nine.md), followed by ties
  at [11, 13, 15, 17 and 19](research/thm-odd-nineteen.md) and
  [at every odd cap from 21 to 85](research/thm-chain-ties.md).
  The proof bounds the [motion of the roots](research/lem-odd-displacement.md)
  on a [simplex of maps](research/thm-component-simplex.md).
  From cap 21 the [angle comparison](research/thm-ear-angles.md)
  reduces to [pruning ears](research/thm-pruned-angles.md) and bounding their slots. A primitive
  maximum also gives [ordered quadratic projections](research/lem-ordered-slopes.md).
  For all sufficiently large $m$ one has [$\delta_{2m+1}^*=\delta_{2m}^*$](research/thm-odd-plateau.md),
  and all relaxed maximizers there are [even maximizers times
  a common factor of degree at most one](research/thm-odd-equality.md).
  The last improving odd order is not identified.

## Exact asymptotics

With $N(\varepsilon)$ the least sufficient order for a strict
parameter above $\delta^*-\varepsilon$, the
[leading constant](research/thm-leading-constant.md) and the
[marginal law](research/thm-increment-limit.md) give

$$
\lim_{n\to\infty} n(\delta^*-\delta_n^*)
=\lim_{\varepsilon\downarrow0}\varepsilon N(\varepsilon)
=\lim_{m\to\infty}2m^2(\delta_{2m+2}^*-\delta_{2m}^*)
=\mathcal C.
$$

The [formula for $\mathcal C$](research/main-asymptotic.md)
combines a universal half-plane capacity integral with the geometry
of the [unrestricted domain](research/thm-global.md). It admits
[certified evaluation](research/lem-constant-evaluation.md) independently
of the finite thresholds. The [geometric factor](research/thm-circular-bits.md)
takes polynomial bit time in the requested number of bits.
There is a [power remainder](research/thm-power-saving.md)
in the first two limits and a [sharp local length law](research/thm-rational-law.md)
at rational vertices of optimal trees.

## Finite results and checks

[Order six](research/conj-six.md) has threshold the largest real
root of $16d^6-16d^4+1=0$, about $0.962973955961027$.
The [comparison through order twenty](research/thm-even-twenty.md)
gives a unique winning tree at each even order in that range,
with [improvements at twelve and twenty](research/con-improvements.md).
In particular $0.9808727246213234<\delta_{20}^*<0.9808727246213235$.
[At order 22](research/thm-twenty-one.md) the winning tree is again
unique, with $0.98148774141431063097<\delta_{22}^*<0.98148774141431063098$.
A [chain comparison](research/thm-chain-ties.md) gives the unique
winning tree at every even order through 86. For example,
$0.985787153982702759<\delta_{86}^*<0.985787153982702760$.
An [integer certificate](research/fail-greedy.md) shows that
best single refinements fail by 82 leaves and gives strict
witnesses at caps 72 and 164.

These are written proofs with separate computer-assisted finite
comparisons. The [running guide](docs/RUNNING.md) describes what
the following command checks. See [AGENTS.md](AGENTS.md) for
the research workflow.

~~~sh
python3 run.py check
~~~
