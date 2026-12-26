---
id: F-ODD-DISPLAY
status: proved
statement: "The displayed even factor family in Charles–Boston (5.2)–(5.4), used literally at all caps, cannot attain δ_n* at n=1,3,5,7. More generally it attains δ_(2m+1)* for m≥1 exactly when δ_(2m+1)*=δ_(2m)*."
requires: [D-STABILIZATION, L-CLOSURE, Q-CONFIGURATION, T-SMALL, T-FIVE, T-SEVEN]
---

# The obstruction at odd caps

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [Q-CONFIGURATION](conj-configuration.md) · [T-SMALL](thm-small.md) · [T-FIVE](thm-five.md) · [T-SEVEN](thm-seven.md)

The displayed equations in [Charles and Boston](../docs/REFERENCES.md#cb)
force $\deg x$ even and at least two. They give nothing at cap one.
At cap $2m+1\ge3$ every proper triple of that form already fits cap
$2m$. Its parameter is at most $\delta_{2m}^*$ by
[L-CLOSURE](lem-closure.md), and [Q-CONFIGURATION](conj-configuration.md)
attains this bound within the displayed family.

In particular at cap three the family is nonempty, yet its best value
is $\sqrt3/2$, strictly below $\cos(\pi/8)$ by
[T-SMALL](thm-small.md). Caps [five](thm-five.md) and
[seven](thm-seven.md) likewise improve strictly on the preceding
even cap.

This refutes only the all-caps reading restricted to (5.2)–(5.4).
The broader idea of specifying boundary factors also permits other
strictly stable factors, as in the [all-caps theorem](thm-all-caps.md).
