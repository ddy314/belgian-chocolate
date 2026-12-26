# Reported algebraic configurations

[Structure map](main-structure.md) · [Factor convention](conj-configuration.md) · [Source, Figure 1](../docs/REFERENCES.md#cb) · [Exact thresholds](index-thresholds.md)

Each list gives multiplicities of quadratic factors for the indicated polynomial. The fixed quadratic of $x$ and the power of $s$ in $z$ are implicit. An empty list means an empty product. The decimals are rounded values from the source. Use exact witnesses for strict comparisons.

| Degree of x | x | y | z | Reported parameter |
|---:|---|---|---|---:|
| [4](thm-small.md) | [1] | [] | [] | 0.9510565 |
| [6](con-order-six.md) | [2] | [1] | [] | 0.9629740 |
| [8](thm-eight.md) | [3] | [1] | [1] | 0.9702883 |
| 10 | [3,1] | [2] | [1] | 0.9744993 |
| 12 | [3,2] | [2,1] | [1] | 0.9764615 |
| 14 | [3,2,1] | [2,1] | [2] | 0.9783838 |
| 16 | [3,2,1,1] | [2,2] | [2] | 0.9794385 |
| 18 | [3,2,2,1] | [2,2] | [2,1] | 0.9802345 |
| [20, Figure 1](fail-twenty-row.md) | [4,2,2,1] | [3,2] | [2,2,1] | 0.9808348 |
| [20, worked §5 example](con-twenty.md) | [4,2,2,1] | [3,2] | [2,1,1] | 0.9808348 |

The last two rows transcribe different parts of arXiv v1.
The [polygon argument](fail-twenty-row.md) rules out the Figure 1
pattern as an optimum. The [enclosure](con-twenty.md) certifies
the worked example.

## Corrections and comparisons

The [new witnesses](con-improvements.md) strictly improve the
reported parameters at twelve and twenty. The
[ordering argument](fail-reported-optima.md) excludes all
permutations of the old lists as global optima.

| Degree of x | x | y | z | Strictly feasible parameter |
|---:|---|---|---|---:|
| 12 | [3,1,1] | [2] | [2] | 0.9764743455 |
| 20 | [3,2,2,2] | [2,2,1] | [2,1] | 0.9808727246 |

The [threshold index](index-thresholds.md) gives matching upper
bounds, analytical through eight and by [finite comparison](thm-even-twenty.md)
for the higher even entries. At twenty the worked example ranks
second. At the other even caps in the source table the reported
multiplicity patterns are optimal.

For example, the degree-six entry rounds upward. The exact boundary value is slightly below 0.9629740. A rounded entry alone cannot serve as a strict feasibility certificate.
