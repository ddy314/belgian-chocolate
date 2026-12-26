# The sixth-order threshold

[All topics](../main.md) · [Definitions](def-stabilization.md) · [Sources](../docs/REFERENCES.md)

## Target

Decide [Q-SIX](conj-six.md) for the full degree cap $\deg y\le\deg x\le6$.

## Current Result

[The boundary witness](con-order-six.md) gives $\delta_6^*\ge d\approx0.962973955961027$. [Ji, Wang and Yu](../docs/REFERENCES.md#jwy), Example 6.1, bound the degree-six denominator, constant-numerator subclass by $\sqrt{11/12}$ and exhibit a feasible pair of degrees $(6,6)$ above $0.96295$. This comparison settles the benefit of a variable numerator at that order.

## Proof Routes

1. **Upper bound.** At a zero $\zeta$ of $a_\delta$, the relation $z(\zeta)=b(\zeta)y(\zeta)$ constrains the coefficients of both $z$ and $y$. Test those constraints against the alternating zeros of the real and imaginary parts of $x(i\omega)$.
2. **Counterexample.** Search outside the [specified configuration](conj-configuration.md). For an improvement, provide exact coefficients or certified intervals, a strict comparison with $d$ and Hurwitz certificates for all three polynomials.

## Obstructions

For nonconstant $y$, the phase of $y(\zeta)$ varies. The constant-numerator coefficient equation in the literature needs a replacement. A normalization of $x$ alone leaves both gain signs to consider. Repeated imaginary roots occur in the limiting witness.

## Next Steps

Derive a necessary condition valid across the full degree range. Check it on the boundary witness, lower degrees and both gain signs. Its first decisive test is whether it excludes every $\delta>d$ under strict stability.
