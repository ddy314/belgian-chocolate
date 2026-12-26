---
id: T-ODD-EQUALITY
status: proved
statement: "Whenever m≥4 and the sufficient gap test for the odd plateau holds, every relaxed maximizer at cap 2m+1 is, up to reversal and scale, a preceding even maximizer times a common quasi-stable polynomial of degree at most one. Thus the classification holds for every sufficiently large m."
requires: [T-PLATEAU, L-PENCIL, L-PENCIL-CANCEL, L-SUPERLEVEL, L-INCLUSION, L-REAL-COLLAR, T-LIFT-EQUALITY]
---

# All extremizers on the eventual plateaus

[Structure](main-structure.md) · [T-PLATEAU](thm-odd-plateau.md) · [L-PENCIL](lem-parity-pencil.md) · [L-PENCIL-CANCEL](lem-pencil-cancellation.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [L-INCLUSION](lem-inclusion-motion.md) · [L-REAL-COLLAR](lem-real-collar.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Suppose $m\ge4$ and, with the notation of [T-PLATEAU](thm-odd-plateau.md),

$$
s_{m+1}-s_m\le\frac{10^{-12}}{(m+2)\alpha_{2m+2}^4}.
$$

The two thresholds coincide. Multiplying an even maximizer by
any nonzero quasi-stable polynomial of degree at most one gives
a relaxed odd maximizer. We show this exhausts the possibilities,
allowing normalization and reversal.

Orient an odd maximizer positively. If its parity pencil has
cancellation at an interior parameter, the result follows from
[L-PENCIL-CANCEL](lem-pencil-cancellation.md). Otherwise all the
maps for $0<r<1$ are full degree in one component by the
[full-degree assertion at equality](lem-superlevel-tree.md#including-the-preceding-level-at-full-degree).
Its tree $P$ satisfies

$$
0\le s(P)-s_m\le s_{m+1}-s_m
\le\frac{10^{-12}}{(m+2)\alpha_{2m}^4}.
$$

For any $0<r<r'<1$, apply [L-INCLUSION](lem-inclusion-motion.md)
and [L-REAL-COLLAR](lem-real-collar.md) as in the
[common-side proof](thm-odd-plateau.md#opposite-signs-versus-a-common-side).
The unreduced numerators $P_r,P_{r'}$ differ in sign on a
set of length at most $3/20$ in the segment.

Let $r\downarrow0$, $r'\uparrow1$, still using the unreduced
polynomials. Their limiting leading coefficients are positive,
so the signs converge off a finite set. The limiting disagreement
length is at most $3/20$. The [sign identity](lem-parity-pencil.md#an-exact-sign-displacement)
uses only the two rows, the nonnegative residues and the fixed
quadratic, all valid before cancellation at the two ends.
It forces disagreement length at least $\pi/4$. This contradiction
establishes the classification.

The preceding even maximizers themselves are given by
[T-LIFT-EQUALITY](thm-lift-equality.md). In particular no new
primitive relaxed maximizer occurs at any odd order passing
the test. The theorem leaves open the possibility of other
types of equality at orders where this sufficient test fails.
