---
id: L-PENCIL-CANCEL
status: proved
statement: "At n=2m+1, m≥1 and δ=δ₂ₘ*, a loss of projected degree at any interior member of the parity pencil forces the whole triple, up to scale and reversal, to be an even extremizer times a common quasi-stable factor of degree at most one."
requires: [L-PENCIL, D-FIBERS, T-SEGMENT-MAX, T-LIFT-EQUALITY, T-COMMON]
---

# Rigidity of a cancellation inside the pencil

[Structure](main-structure.md) · [L-PENCIL](lem-parity-pencil.md) · [D-FIBERS](def-three-fibers.md) · [T-SEGMENT-MAX](thm-segment-max.md) · [T-LIFT-EQUALITY](thm-lift-equality.md) · [T-COMMON](thm-common-selector.md)

Take the positive orientation and the notation of
[L-PENCIL](lem-parity-pencil.md) with $\delta=\delta_{2m}^*$.
Work with the unreduced polynomial pair $(P_r,R_r)$,
before monic normalization, so the coefficients are affine
in $r$. At every $0\le r\le1$ both leading coefficients are
positive, since the underlying entries evaluated at $u=1$
are positive. The third polynomial $R_r-P_r$ has the two
prescribed nonreal roots. Use the [list description](thm-common-selector.md)
even if the lists share entries.

Suppose there is cancellation at some $0<r_0<1$. The reduced
map $f$ is optimal at cap $2m$ by [D-FIBERS](def-three-fibers.md).
By [T-SEGMENT-MAX](thm-segment-max.md) it has degree $d-1$,
so the canceled factor is a single $t-b$, $b\in[-1,1]$.
The reduced map has a pole at $-1$, a zero at $1$, and just
one extra critical point $c>1$.

## Four zeros and at most two finite poles

Use a dot for the $r$ derivative at $r_0$. For each of the
three affine entries $B_r=P_r,R_r,R_r-P_r$,

$$
\frac{\dot B}{B_{r_0}}=\frac{q-1}{1-r_0+r_0 q}
$$

where $q=k,l,h$, respectively, is the corresponding parity ratio
in [T-COMMON](thm-common-selector.md). The quotient has only
simple poles and is regular at both endpoints. Indeed each
nonconstant $q$ has strictly negative derivative on the real
axis off its poles by its positive residues. Zeros of $B_{r_0}$
apart from the fixed conjugate pair are real. At a pole of $q$
the displayed expression is regular, and finite values of $q$
at either endpoint are nonnegative by the limit from $u>0$.

Consider the rational function

$$
V=\frac{\partial_r(P_r/R_r)|_{r_0}}{f'}.
$$

At a real mark of the reduced map take the local value coordinate
$f,1-f$ or $1/f$ vanishing there. In any of the three choices
$V$ is the ratio of its logarithmic variation to its logarithmic
$t$ derivative. The numerator has at most a simple pole by the
preceding calculation. The denominator has a simple pole, so
$V$ is regular and even vanishes at the two endpoints. The
simple one-points $\pm i\alpha$ do not move, giving two more
zeros. Its only possible finite poles are simple ones at $c$
and at $b$ if $b$ was not a reduced mark. At infinity $V=O(t)$
by the simple zero there for all $r$. Four distinct zeros are
impossible for such a nonzero function. Hence $V=0$.

## The common multiplier

The vanishing derivative of the quotient of two affine entries
means that their ratio is constant in $r$ as a rational function.
Thus the odd and even rows give the same reduced map.
Let $(H_*,K_*,L_*)$ be the inverse triple for that map.
At $r=0,1$ each unreduced polynomial pair in $t$ is its reduced
pair times a common linear factor, up to scale. Undoing the
change to $u$ converts this multiplier to a common polynomial
of degree at most one in $u$, including the possible constant
case when the lost root is $t=1$. The same holds for the third
entry by subtraction. Consequently

$$
(x,a_\delta(-s)y,a_\delta(-s)z)
=J(s)(H_*(s^2),K_*(s^2),L_*(s^2)),\qquad \deg J\le3 .
$$

Since $K_*$ has only real nonpositive roots, evaluating at
the roots of $a_\delta(-s)$ forces this quadratic to divide $J$.
The quotient has degree at most one and is quasi-stable because
it divides $y$. This gives the asserted common multiple of the
[even extremizer](thm-lift-equality.md).
