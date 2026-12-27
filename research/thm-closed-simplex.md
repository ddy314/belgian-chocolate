---
id: T-CLOSED-SIMPLEX
status: proved
statement: "In T-SIMPLEX one can include the preceding even level for any tree strictly above it, by retaining the monic pair before cancellation. The compactified bottom level is a closed topological simplex. Its lost-degree set consists of disjoint whole edges, simultaneously straight edges of its coefficient hull. Each other point has full degree. The entire compactified component is a cone."
requires: [T-SIMPLEX, T-CANCELLATION-EDGES, L-VARIATION, L-SUPERLEVEL]
---

# Keeping the preceding level in the simplex

[Structure](main-structure.md) · [T-SIMPLEX](thm-component-simplex.md) · [T-CANCELLATION-EDGES](thm-cancellation-edges.md) · [L-VARIATION](lem-variation.md) · [L-SUPERLEVEL](lem-superlevel-tree.md)

Use $m\ge4$, $d=m+2$ and the closure for one fixed tree
as in [T-CANCELLATION-EDGES](thm-cancellation-edges.md).
The level at the bottom is $\delta_{2m}^*$, strictly below
the value of the tree. Keep the common factor at degree
loss. We give a single chart that works down to this level.

In the [slot coordinates](thm-component-simplex.md#slots)
replace each $L$ by $D=L/(1+L)$, including the end losses.
Use $D=1$ at $L=\infty$. At full degree below the top use
$D/\sum D$ as the simplex coordinates. On each level above
the bottom these work just as in T-SIMPLEX. The change of
each positive coordinate is strictly increasing with
positive derivative, so the proper local inversion near
zero and the ray continuation apply verbatim. In particular
there is just one point of a given direction at every
intermediate level.

## Continuity at a lost degree

Consider the [segment](thm-cancellation-edges.md#all-points-of-the-segment-occur)
for an old leaf with extreme marks $a<a'$ of colors
$A,B$. Denote the third color by $C$, the reduced old map
by $f_0$ and the extra factor by $t-b$.

First let $a<b<a'$. Only two slot distances are positive
in the limiting lists. In order the local word consists
of the old $A$ group, extra $A,C,B$ at $b$, and the old
$B$ group. The gap critical points on either side tend
to $b$. Indeed, in the chart vanishing at $A$ the absolute
value on the old side increases strictly from $a$ toward
$b$ with nonzero derivative, by
[L-SUPERLEVEL](lem-superlevel-tree.md#every-remaining-critical-point-is-real).
This holds at every fixed point of $(a,b)$ for the nearby
maps as well, by convergence there. The critical point
is the unique maximum in that gap. Apply the same argument
from $a'$ in the $B$ chart.

In a neighborhood of $b$ the approximants have the form

$$
f_\nu(t)=h_\nu(t)\frac{t-p_\nu}{t-r_\nu},
$$

where $p_\nu,r_\nu$ are the extra zero and pole and
$h_\nu\to f_0$ analytically, nonvanishing there.
At either gap critical point $k_\nu$,

$$
\frac{p_\nu-r_\nu}{k_\nu-r_\nu}
=-(k_\nu-p_\nu)\frac{h_\nu'(k_\nu)}{h_\nu(k_\nu)}\to0 .
$$

Thus both critical values converge to $f_0(b)$. All
other slots close away from $b$ and have $D\to0$.
On the two slots use $L_A=|g_A(f_0(b))|$ and
$L_B=|g_B(f_0(b))|$ for the vanishing charts of T-SIMPLEX.
These are positive and finite. Their bounded coordinates
vary in opposite directions, the first strictly increasing
and the second strictly decreasing. This follows because
the old side misses the third color and each value chart
is real fractional linear with pole in the three colors.

At the end $b=a$ let the old $A$ multiplicity be $j$.
There is one extra $B$ approaching $a$ from the right
of all $j+1$ nearby marks of color $A$, by the
[collision word](thm-cancellation-edges.md#what-a-collision-can-look-like).
The critical point $k$ of the gap from this extra $B$
to the old $B$ tends to $a$, by the same fixed-point
derivative argument from $a'$. In a value chart sending
$A,B$ to zero and infinity, respectively, the nearby
maps have the form

$$
G(t)=h(t)\frac{\prod_{i=1}^{j+1}(t-a_i)}{t-r},
\qquad a_1\le\cdots\le a_{j+1}<r<k,
$$

where $r$ is the extra $B$ and $h$ and $1/h$ are
uniformly bounded and analytic near $a$. At $k$ use

$$
\frac1{k-r}=\frac{h'(k)}{h(k)}
             +\sum_{i=1}^{j+1}\frac1{k-a_i}.
$$

Multiplication by the product gives $G(k)\to0$ since
$j\ge1$. Between the $a_i$ the quotient
$|(t-a_{j+1})/(t-r)|$ is at most one, so the closing
$A$ slots see $G\to0$ uniformly too. This proves the
limiting assertions also at this end, with only $D_B$
positive and computed at the value $A$, possibly giving
$D_B=1$. All other closing slots are away from the
collision or are end losses. Reflect the argument for
$b=a'$.

This proves continuity of the bounded coordinates along
arbitrary sequences from above, and along the segment
itself. The finitely many segments are disjoint.
The normalized coordinates carry each segment bijectively
onto the closed edge joining its two slots. In particular
at no bottom point do all coordinates vanish.

## Inversion on the bottom

Every direction occurs there by compactness, taking the
limits of points with that direction from higher levels.
A full-degree bottom point lies on a smooth local branch
in the same direction up to higher levels. Indeed the
positive slots are local coordinates by the
[residue calculation](thm-component-simplex.md#local-coordinates-and-strict-monotonicity),
valid at full degree here by [L-SUPERLEVEL](lem-superlevel-tree.md#including-the-preceding-level-at-full-degree).
For the bound on the outside critical point one can
also take limits from above, since the critical point
remains simple. Decreasing the radius increases the level.
Consequently two distinct full-degree bottom points
cannot have the same direction.

Distinct lost-degree points have distinct directions by
the segment parametrization and the disjointness of the
vertex pairs. To exclude a full-degree point in the same
direction, take the local continuation at that point.
In the relative interior of this edge both slots are
positive. The continuation then works for all nearby
directions on the edge and all sufficiently close higher
levels, with convergence to that full-degree point as
direction and level approach the prescribed pair. But
[the degree-adding variation](thm-cancellation-edges.md#all-points-of-the-segment-occur)
approaches each interior segment point using just these
two slots and with directions converging to its direction.
This contradicts uniqueness above the bottom. At the two
ends the [single-slot limits](thm-cancellation-edges.md#limiting-vertices)
already give the assertion.

Thus the normalized coordinates give a continuous bijection
on the compact bottom level, hence a homeomorphism. Use
them with the level and identify the entire top simplex
to the tree as in T-SIMPLEX. This proves the cone statement.
No identification of different trees by cancellation has
been made. In particular the geometric segment and the
topological edge refer to the same unreduced pairs.
