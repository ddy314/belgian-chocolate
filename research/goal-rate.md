---
id: G-RATE
status: proved
statement: "There are absolute constants 0<c<C such that c/n ≤ δ*−δ_n* ≤ C/n for all n≥1. Equivalently the least order N(ε) for a strictly feasible parameter above δ*−ε is Θ(1/ε) as ε decreases to zero."
requires: [D-STABILIZATION, D-BALANCE, T-TREE, L-EXIT-COST, L-FAREY-MESH]
---

# Order cost of approaching the threshold

[Route](main-asymptotic.md) · [D-STABILIZATION](def-stabilization.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md) · [L-EXIT-COST](lem-exit-cost.md) · [L-FAREY-MESH](lem-farey-mesh.md)

## The two bounds

For $m\ge1$ put $s_m=\max_{|P|=m}s(P)$, where $|P|$ is the
number of intervals. The [tree formula](thm-tree.md) gives
$\delta_{2m}^*=\sin(\pi s_m)$. Every such partition satisfies
$s(\infty)-s(P)\ge c_0/m$ by [L-EXIT-COST](lem-exit-cost.md).
For the other direction, take the [weighted mesh](lem-farey-mesh.md)
with at most $m$ leaves. The upper estimate of
[L-EXIT-COST](lem-exit-cost.md) gives a gap at most $C_0/m$ for this
mesh. If needed refine to $m$ leaves, which only increases $s(P)$.
Thus

$$
c_0/m\le s(\infty)-s_m\le C_0/m.
$$

By nesting the even thresholds tend to $\delta^*$, so this also
proves $\delta^*=\sin(\pi s(\infty))$. This is the
[unrestricted formula](thm-global.md) with lower semicircle measure
$1-2s(\infty)$. The argument here uses the finite domains and gives
an independent passage to this value. On $[0,s(\infty)]$ the
derivative of $\sin(\pi s)$ lies between $\pi\cos(\pi s(\infty))>0$
and $\pi$. This transfers both bounds. Sandwich odd caps between
adjacent even caps, enlarging the upper constant for $n=1$.
The lower bound there follows from cap two.

## Inverse formulation

For $0<\varepsilon<\delta^*$ let

$$
N(\varepsilon)=\min\{n\ge1:\exists\,\delta\in F_n,\
\delta>\delta^*-\varepsilon\}.
$$

Then $N(\varepsilon)\le n$ exactly when
$\delta^*-\delta_n^*<\varepsilon$ by nesting and the definition of
a supremum. In particular

$$
\frac{c}{\varepsilon}<N(\varepsilon)
\le\left\lfloor C/\varepsilon\right\rfloor+1 .
$$

The [leading constant](thm-leading-constant.md) is the same
for the forward gap and this strict inverse. The
[power remainder](thm-power-saving.md) applies to both.
