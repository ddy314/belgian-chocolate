---
id: F-ODD-DISPLAY
status: proved
statement: "The displayed family in Charles–Boston (5.2)–(5.4) misses the optimum at n=1,3,5,7. At any odd cap n≥3 even the weaker restriction of at most two strictly left-half-plane roots in total attains δ_n* exactly when δ_n*=δ_(n−1)*."
requires: [D-STABILIZATION, L-CLOSURE, Q-CONFIGURATION, T-ODD-STRUCTURE, T-SMALL, T-FIVE, T-SEVEN]
---

# The obstruction at odd caps

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [Q-CONFIGURATION](conj-configuration.md) · [T-ODD-STRUCTURE](thm-odd-structure.md) · [T-SMALL](thm-small.md) · [T-FIVE](thm-five.md) · [T-SEVEN](thm-seven.md)

The displayed equations in [Charles and Boston](../docs/REFERENCES.md#cb)
force $\deg x$ even and at least two. They give nothing at cap one.
At cap $2m+1\ge3$ every proper triple of that form already fits cap
$2m$. Its parameter is at most $\delta_{2m}^*$ by
[L-CLOSURE](lem-closure.md), and [Q-CONFIGURATION](conj-configuration.md)
attains this bound within the displayed family.

There is a stronger obstruction. The discussion just after (5.4)
on [p. 9 of the preprint](https://arxiv.org/pdf/1708.08114v1#page=9)
requires all roots of $y,z$ and all but two roots of $x$ to lie
on the imaginary axis. Even allowing those two exceptional roots
anywhere among $x,y,z$ cannot give an optimum at an odd cap $n\ge3$
that improves on $n-1$. By [T-ODD-STRUCTURE](thm-odd-structure.md)
every maximizing triple then has exactly $n$ strictly left-half-plane
roots. In a tie the preceding even witness suffices.

At cap three the displayed family is nonempty, yet its best value
is $\sqrt3/2$, strictly below $\cos(\pi/8)$ by
[T-SMALL](thm-small.md). Caps [five](thm-five.md) and
[seven](thm-seven.md) likewise improve strictly on the preceding
even cap.

Thus the all-caps reading of Conjecture 7.1 with the §5 root
restriction is false. The broader idea of specifying boundary
factors permits additional strictly stable factors. Indeed the cubic
construction in Charles and Boston, §4, already does so. The
[all-caps theorem](thm-all-caps.md) and the
[odd determinant conditions](thm-odd-structure.md#the-corrected-specification)
give precise replacements.

The [parity theorem](thm-parity.md) settles the condition in
this criterion. The four specified exceptions are exhaustive.
