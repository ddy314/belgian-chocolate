# Fixed-order stabilization · Research map

Start with the [definitions](research/def-stabilization.md).
The [compactness lemma](research/lem-closure.md) proves that each
strict feasible set is an open interval and specifies how to
handle limits at a degree cap. The
[odd-part projection](research/lem-odd-part.md) is shared by all
three routes.

| Target | Result | Further question |
|---|---|---|
| [Charles–Boston configurations](research/main-structure.md) | [Every even cap](research/conj-configuration.md), [odd-cap obstruction](research/fail-odd-display.md) and [sharp replacement](research/thm-odd-structure.md) | Which [ordered trees](research/thm-tree-factors.md) maximize the balanced parameter beyond order twenty? |
| [Order six](research/main-six.md) | [Exact lower](research/con-order-six.md) and [upper](research/conj-six.md) bounds for the full class and a [linear distance bound](research/thm-linear-stability.md) | What is the sharp constant for the distance to the two limits? |
| [Order versus accuracy](research/main-asymptotic.md) | [Sharp order of the gap](research/goal-rate.md) via [finite covers](research/thm-tree.md) | Does the rescaled gap have a limit? |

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
