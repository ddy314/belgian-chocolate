# Exact comparison and the single-tree oracle

Working note for the continuation of PR 1 after the fixed-order
integration. No trusted statements depend on this file.

[Exact selection](../research/thm-fixed-order.md) leaves the bit
cost of an ordered comparison separate. Two issues remain.
Bound the algebraic separation uniformly and reach that precision
without enumerating the conjugates.

* Group the equal multiplicities within each color by monic
  polynomials. Represent products by their logarithmic derivatives,
  accumulating the sum of their tails. This should give a square
  quadratic system of linear dimension with an invertible Jacobian
  at the selected point. A deformation by cubics permits a direct
  height bound even in the presence of unrelated singular components.
* In the logarithmic domain every finite boundary vertex is a
  zero-angle cusp. Under inversion its far end is a strip. Cut
  it off with an exponential error and use local harmonic expansions
  elsewhere. Test overlap and boundary data by rational least
  squares. A single average or point comparison can fix the
  unknown value at the upper end of the cylinder.
* Check all boundary labels so the same computation recovers
  positions of the ordered marks from exit probabilities. Preserve
  the [arbitrary-precision dynamic program](../research/thm-profile-search.md)
  for small precision relative to the cap.
