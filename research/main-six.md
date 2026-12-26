# The sixth-order threshold

[Research map](../main.md) · [Definitions](def-stabilization.md) · [Sources](../docs/REFERENCES.md)

## Target

Decide [Q-SIX](conj-six.md) for all $\deg y\le\deg x\le6$.

## Current Result

The feasible interval is $(0,d)$ where $d\approx0.962973955961027$
is the largest real root of $16d^6-16d^4+1=0$.
The [known construction](con-order-six.md) supplies the lower bound.
The [matching upper bound](conj-six.md) covers every proper numerator.
For comparison, [Ji, Wang and Yu](../docs/REFERENCES.md#jwy), Example 6.1,
give the upper bound $\sqrt{11/12}$ for constant numerators at
denominator degree six.

## Proof Routes

1. [Orient the gain](lem-closure.md#reversal) in the closure.
   [Project onto odd powers](lem-odd-part.md) to obtain three
   polynomials with nonnegative coefficients and nonpositive real roots.
2. Use three coefficient sums and the quadratic discriminant in
   [Q-SIX](conj-six.md). This part needs no complex uniformization.
3. For equality in the original variables, apply
   [T-LIFT-EQUALITY](thm-lift-equality.md). The normalized limits
   are the known witness and its reversal, each rescaled to $x(1)=1$.
4. [T-LINEAR-STABILITY](thm-linear-stability.md) gives a two-sided
   estimate. The coefficient distance to the nearer of these two
   limits has order $d-\delta$.

## Obstructions

The constant-numerator phase equation does not cover variable
numerators. Taking odd parts after multiplication by $a_\delta(-s)$
retains the full numerator range and handles repeated imaginary roots.

## Next Steps

Find the sharp asymptotic upper constant for coefficient distance
divided by $d-\delta$ with $x(1)=1$. Determine how the corresponding
constants depend on the cap in the general even-order theorem.
