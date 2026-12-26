# Fixed-order stabilization · Research map

Start with the [definitions](research/def-stabilization.md).
The [compactness lemma](research/lem-closure.md) proves that each
strict feasible set is an open interval and specifies how to
handle limits at a degree cap. The
[odd-part projection](research/lem-odd-part.md) is shared by all
the routes below. The [fixed-order guide](research/main-fixed-order.md)
gives a direct route to an exact answer at any cap.
The [handover](docs/HANDOVER.md) records the current boundaries
of the results and the next checks.

| Target | Result | Further question |
|---|---|---|
| [All fixed orders](research/main-fixed-order.md) | [One selector for both parities](research/thm-common-selector.md), [subexponential exact candidate search](research/thm-fixed-order.md) and [dynamic programming at any precision](research/thm-profile-search.md) | Can the [exact bit bound](research/thm-exact-bits.md) be made subexponential? |
| [Charles–Boston configurations](research/main-structure.md) | [Every even cap](research/conj-configuration.md), [odd-cap obstruction](research/fail-odd-display.md), [sharp replacement](research/thm-odd-structure.md), ties [from nine to nineteen](research/thm-odd-nineteen.md) and [from 21 to 85](research/thm-chain-ties.md) | Do the [eventual odd ties](research/thm-odd-plateau.md) extend back to nine? |
| [Order six](research/main-six.md) | [Exact lower](research/con-order-six.md) and [upper](research/conj-six.md) bounds for the full class and a [linear distance bound](research/thm-linear-stability.md) | What is the sharp constant for the distance to the two limits? |
| [Order versus accuracy](research/main-asymptotic.md) | [Exact constant](research/thm-leading-constant.md), [power saving](research/thm-power-saving.md) and [exact adjacent increments in the limit](research/thm-increment-limit.md) | What is the next term on the even subsequence? |

## Reading the results

- For a self-contained short calculation, follow the
  [sixth-order route](research/main-six.md). The other low orders are
  in the [threshold index](research/index-thresholds.md).
- For the general theorem follow the
  [four proof steps](research/main-structure.md#proof-routes).
  That proof uses neither the odd-order calculations at five and
  seven nor the subsequent rate analysis.
- For the [all-caps correction](research/thm-all-caps.md), compare
  the [rank bound](research/lem-boundary-rank.md) with the
  [odd-case lower bound](research/thm-odd-structure.md). Alternatively
  test a single projected map by [linear inequalities](research/thm-odd-lift.md).
- For the leading term follow the [price proof](research/thm-price-limit.md)
  and the [passage to a fixed budget](research/thm-leading-constant.md).
  For a finer scale read the [local law at rational points](research/thm-rational-law.md).
- For the [reported configurations](research/index-candidates.md),
  distinguish the multiplicity lists, actual witnesses and optimality.
  At cap twenty the [worked example](research/con-twenty.md) and
  [Figure 1](research/fail-twenty-row.md) use different lists.
  [Two new witnesses](research/con-improvements.md) improve the
  old entries at twelve and twenty. The [exhaustive comparison](research/thm-even-twenty.md)
  is a separate computer-assisted result.

## Literature by task

- [Charles and Boston](docs/REFERENCES.md#cb), §§5–7, give the
  specification and original quantifiers.
- [Ji, Wang and Yu](docs/REFERENCES.md#jwy), §6, compare numerator
  classes. Their §§3–4 give the balanced domain and monodromy
  argument used as starting points for the finite-order analysis.
- For the disk and unrestricted problem also see
  [Bergweiler and Eremenko](docs/REFERENCES.md#be) and
  [Liu](docs/REFERENCES.md#liu).

[Full bibliography](docs/REFERENCES.md) · [Research workflow](AGENTS.md) · [PR draft template](drafts/README.md) · [Checks and coverage](docs/RUNNING.md)
