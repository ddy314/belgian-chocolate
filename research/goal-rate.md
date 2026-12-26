---
id: G-RATE
status: blocked
statement: "Determine sharp asymptotic bounds on δ*−δ_n* for the degree caps of D-STABILIZATION. A first missing step here is a degree-dependent lower bound on the gap."
requires: [D-STABILIZATION, T-GLOBAL]
---

# Order cost of approaching the threshold

[Route](main-asymptotic.md) · [D-STABILIZATION](def-stabilization.md) · [T-GLOBAL](thm-global.md)

For $0<\varepsilon<\delta^*$, define

$$
N(\varepsilon)=\min\{n\ge1:\exists\,\delta\in F_n,\ \delta>\delta^*-\varepsilon\}.
$$

The global theorem ensures existence. By the defining property of the supremum and nesting, $N(\varepsilon)\le n$ exactly when $\delta^*-\delta_n^*<\varepsilon$. The strict inequality avoids an assumption about attainment.

A construction bounds $N$ from above. A uniform obstruction for all controllers up to a given order bounds it from below. Compare both using the same degree convention.
