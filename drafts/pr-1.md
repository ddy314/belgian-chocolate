# Exact comparisons in the tree search

Working note for PR 1. The large precision required by the
[uniform separation estimate](../research/lem-tree-separation.md)
is a bit count. To compare without one operation per bit,
bound the inverse Jacobian from the ordered gaps, then start
a simultaneous iteration for the point and its inverse from
a polynomial-precision enclosure. Keep the equations
quadratic so the output bit count grows by a fixed factor
per step. Check signs at ties and distinguish the cost
of constructing an integer circuit from evaluating its sign.

For parity, investigate quantitative displacement or an
alternative test using endpoint phase ratios to reduce
the gap between the [finite comparison](../research/thm-odd-nineteen.md)
and the [eventual result](../research/thm-odd-plateau.md).

No trusted statement depends on this file.
