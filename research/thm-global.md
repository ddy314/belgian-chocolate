---
id: T-GLOBAL
status: proved
statement: "Ji, Wang and Yu, Theorem 1.1: the union of F_n over n≥1 is (0,δ*), with δ*=cos(πd*/2), where d* is the harmonic measure of the lower semicircle at zero in the balanced slit domain of that theorem."
requires: [D-STABILIZATION]
---

# Unrestricted stabilization threshold

[Route](main-asymptotic.md) · [D-STABILIZATION](def-stabilization.md) · [Source](../docs/REFERENCES.md#jwy)

This is an external theorem from the cited preprint. Its definition of the balanced slit domain fixes the normalization of $d_*$, which is distinct from the order-six algebraic number $d$.

[Liu](../docs/REFERENCES.md#liu) reports $\delta^*\approx0.987237027$. The decimal is a numerical evaluation. For arguments requiring exact comparisons, use the harmonic-measure formula with a certified enclosure.

At the critical disk parameter the normalized holomorphic interpolant is unique by Theorem 2.1 of Ji, Wang and Yu. The finite-controller endpoint is excluded. The [finite-cover argument](goal-rate.md) recovers the value of the supremum and gives two-sided bounds on the gap at each degree.
