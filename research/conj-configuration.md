---
id: Q-CONFIGURATION
status: conjectured
statement: "Even-cap version of Charles–Boston Conjecture 7.1: for every even n≥2, δ_n* is quasi-admissible at degree at most n via the factor family in Charles–Boston (5.2)–(5.4)."
requires: [D-STABILIZATION]
---

# The Charles–Boston conjecture

[Route](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [Original paper](../docs/REFERENCES.md#cb)

The header isolates the even-cap research target. Conjecture 7.1 in the source asks whether an algebraically specified quasi-stable triple can realize the optimum for every degree budget. Equations (5.2)–(5.4) give the following family.

$$
\begin{aligned}
x(s)&=(s^2+2\delta s+1)\prod_i(s^2+A_i)^{j_i},\\
y(s)&=k\prod_i(s^2+B_i)^{m_i},\\
z(s)&=s^c\prod_i(s^2+C_i)^{\ell_i}.
\end{aligned}
$$

Here $A_i,B_i,C_i\ge0$, $k$ is real and nonzero, multiplicities are positive integers and $c\ge0$ makes $\deg z=\deg x+2$. The degree inequalities and $a_\delta x+by=z$ still have to hold. The multiplicity lists encode [Figure 1](index-candidates.md).

## Scope check

The displayed $x$ has even degree at least two. In particular it supplies no triple at cap one. The source's all-orders wording therefore requires care. Treat the even-cap version, the literal displayed family and any extension for odd degrees as separate questions. Record the precise family when presenting a counterexample.

The existential assertion concerns at least one optimal configuration. Characterizing every extremizing sequence or proving uniqueness would be stronger.
