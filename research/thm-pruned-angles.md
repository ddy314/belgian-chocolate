---
id: T-PRUNED-ANGLES
status: proved
statement: "For m≥10 and an (m+1)-leaf tree above the preceding even cap 2m, its denominator angle range at the preceding height β is bounded by the two directional sums below. These sums use only the tree and each one-ear pruning, including prunings of nonoptimal height. The maximum is attained on a slot immediately before an ear in increasing t order and the minimum immediately after one."
requires: [T-EAR-ANGLES, T-TREE, T-TREE-FACTORS, T-SPLIT-INTERACTION, T-SIMPLEX, T-CANCELLATION-EDGES, L-PHASE-HULL]
---

# Bounding both angle extremes by pruning ears

[Structure](main-structure.md) · [T-EAR-ANGLES](thm-ear-angles.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-SIMPLEX](thm-component-simplex.md) · [T-CANCELLATION-EDGES](thm-cancellation-edges.md) · [L-PHASE-HULL](lem-phase-hull.md)

Let $P$ be the tree, $A$ its height and $\beta=\alpha_{2m}<A$.
For $X=K,L$ write $x_{X,j}$ for its repeated real lists in
increasing $t$ order. Write $I_X(f)$ for the sum of the
arctangents of those entries divided by the height of $f$,
as in [T-EAR-ANGLES](thm-ear-angles.md).
We bound the **change** from $I_X(P)$. This change agrees
for the two colors, since the numerator and denominator
agree at the nonreal one-point and their leading coefficients
are positive. The two changes are continuous along each axis
from the tree and agree modulo $2\pi$, so they agree as real
numbers. This also holds at the limit with unreduced lists.

## Which direction?

In increasing $t$ order write $B,E,D$ for the three vertices
about an ear $E$. For direction $+$ use the slot separating
the last copy of $B$ from its group. For direction $-$ use
the slot separating the first copy of $D$ from its group.
Delete $E$ and subtract one from each neighboring multiplicity
as in [the polygon rule](thm-tree-factors.md#the-rule).
For each color take the pruned tree's list and insert **one**
extra entry at the pruned position of $D$ for direction $+$,
at that of $B$ for direction $-$. Let $y_{X,j}^{E,\sigma}$ be
the resulting ordered lists, with $\sigma=\pm1$.

For either direction, bound the signed change on its slot by

$$
B_{E,\sigma}=\min_{X=K,L}
\left\{\sum_j\max\left(\sigma\arctan\frac{x_{X,j}}\beta,
                       \sigma\arctan\frac{y_{X,j}^{E,\sigma}}\beta\right)
       -\sigma I_X(P)\right\}. \tag{1}
$$

In particular both arctangents inside the maximum use $\beta$.
The term outside uses $A$. The desired range is at most

$$
\max_E B_{E,+}+\max_E B_{E,-}. \tag{2}
$$

A bound on a particular slot can be replaced by the actual
signed change there or any tighter upper bound.

## The full one-cut path

Use the [triangle construction](thm-tree.md#reflecting-the-lower-sides)
with just the last triangle at $E$ cut along part of its old
base, from $B$ for direction $+$ and from $D$ for direction $-$.
This is the [cut family](thm-split-interaction.md#two-cuts)
with one cut. Both endpoints are marked and the developing
map still covers the same triangles once each throughout the
open path. Balancing varies the height continuously and
strictly from $A$ to the pruned height $A_0\le\beta$.
At the starting vertex of the cut, one sector is separated
from all the others. The two copies in real order thus give
exactly the indicated slot. There are no other open slots.
By [T-SIMPLEX](thm-component-simplex.md) this is the axis
on all intermediate levels above $\beta$.

At full deletion the only change of ordered lists from the
pruned tree is the insertion specified above. For example
in direction $+$ the extra $B$ sector and $E$ both end at
the pruned $D$. Indeed the part of the boundary in the
disappearing triangle has harmonic measure tending to zero
since entry requires reaching a shrinking neighborhood of $D$.
The bank on the retained side of the base tends to the old
side from $B$ to $D$, with every truncated open subarc
having the corresponding limiting exit measure. The other
arcs converge as well by the same stopping argument and
continuity of balance. Hence the indicated positions follow
by cumulative harmonic measure and the half-plane Poisson
formula. The extra copy of $D$ is at $D$ itself. This argument
also works when either vertex is an endpoint. It identifies
the limit even for $A_0<\beta$, where the assertion about the
axis above $\beta$ alone would give no such information.

Along the path write $r=-\log\delta$, $T=\alpha^2$, and $k,c$
for the cut and radial turns. By the
[one-cut velocity](thm-split-interaction.md#differentiating-one-gain)
the velocity of a mark $x$ is

$$
\frac{dx}{dr}=\frac{(1-x^2)[T(c+k-x)+ckx]}{(c-x)(x-k)}.
$$

The same interpolation applies with only one cut, since there
is no second moving critical value. The two turns and fixed
ends give a one-dimensional family with variable height,
and a stationary height would give four zeros of a field
with at most two simple poles. Throughout the open path $c>4$
and $T>9$ by the bank comparison and the lower bound for the
pruned tree. The bracket is positive since $T(c-2)>c$.
Each occurrence stays on its assigned side of $k$. Its
position is therefore monotone up to the very end of the cut.
The position at $\beta$ is between its two endpoint positions.
Applying the increasing function $\arctan(x/\beta)$ proves (1).

## Removing the end losses from the test

On either end-loss axis use the same velocity with the formal
value $k=-1$ or $1$ for loss at the left or right end.
Indeed the corresponding factor cancels, leaving only the
possible pole at $c$. The remaining marked endpoint, growth
at infinity and values at $\pm i\alpha$ determine this field.
Here $c>3$ by [T-SIMPLEX](thm-component-simplex.md#the-outside-critical-point).
Direct differentiation gives

$$
\frac{1}{\alpha}\frac{d}{dr}\arctan(x/\alpha)
=\frac{c+k-(1+ck)x}{(c-x)(x-k)}
=\begin{cases}
(c-1)/(c-x),&k=-1,\\
-(c+1)/(c-x),&k=1 .
\end{cases}
$$

Thus the leftmost slot has an angle above the top value and the
rightmost one below. This continues to the
[limiting vertices](thm-cancellation-edges.md#limiting-vertices).
In increasing segment order the only possible downward steps
are the transfers across ears by [T-EAR-ANGLES](thm-ear-angles.md).
The maximum must therefore occur just before one such transfer
and the minimum just after one, proving (2).
A range below $\arctan(1/A)$ excludes a primitive maximum by
[L-PHASE-HULL](lem-phase-hull.md).
