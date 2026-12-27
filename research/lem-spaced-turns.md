---
id: L-SPACED-TURNS
status: proved
statement: "In T-FOUR-BLOCKS suppose the rows AC,BD satisfy the two mesh bounds at scale √m. Keep C closed. For any B,D steps at scaled midpoint distance L the kernel of L-TURN-MONGE is O(m²/L²), uniformly in every partial opening. The sum of these bounds times m⁻² over one list with the other step fixed is O(1)."
requires: [L-TURN-MONGE, T-FOUR-BLOCKS, T-TWO-SPLIT-SIZE, L-CROSSING-GAP, L-CONTACT-COST, L-PAIR-CHANGES, L-SHIELD, T-OPTIMAL-MESH]
---

# A bound when a whole changed leaf stays between the two openings

[Structure](main-structure.md) · [L-TURN-MONGE](lem-turn-monge.md) · [T-FOUR-BLOCKS](thm-four-blocks.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [L-CROSSING-GAP](lem-crossing-gap.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-PAIR-CHANGES](lem-pair-changes.md) · [L-SHIELD](lem-shielding.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md)

Use [the four forests](thm-four-blocks.md) and let $I$
be the common base. Suppose $AC,BD$ have both mesh bounds
at $R=\sqrt m$. Then so do all full intermediate trees,
including $I$, by the two ideals in
[T-OPTIMAL-MESH](thm-optimal-mesh.md). A free split is
one in any of the four changes. Its scaled weight is bounded
above and below by positive constants. Every such full step
in $g=\log\alpha$ has gain comparable to $m^{-2}$ with any
other coordinates fixed, even at partial positions. Indeed
bracket the other coordinates at full steps, use the positive
interaction of [L-TURN-MONGE](lem-turn-monge.md), and apply
[the two full gain bounds](thm-two-split-size.md#integrating-the-derivative).
All balancing tips approach the circular one uniformly as in
that proof.

Keep $C$ closed, with all other parameters free. Let $i,j$
be steps of $B,D$, respectively, at scaled midpoint distance
$L$ in units of $1/m$. Denote the turn kernel by $K_{ij}$
while both are in progress. We prove
$$
  K_{ij}\ll m^2/L^2,\qquad
  \sup_i\sum_{j\in D} L_{ij}^{-2}
      +\sup_j\sum_{i\in B} L_{ij}^{-2}\ll1 ,                 \tag{1}
$$
where $L_{ij}=L$ for the indicated pair. Constants may
depend on the mesh bounds. The condition on $C$ leaves
at least one entire unchanged base leaf between $B,D$,
and that leaf itself is large enough to be split.

## Distance and number of steps

All lengths here are scaled by $m$, integer denominators
divided by $R$. Each of the base leaves changed in one of
the forests has length $l\gg1$. With smaller denominator
$p$ we have $p\ll1$ and $l\asymp p^{-2/3}$.
The number of steps inside it is $O(l^2)$.
Indeed for $p$ small all steps retain $p$ and the other
denominator can increase in steps of $p$ only up to
$O(p^{-1/3})$, as in [L-PAIR-CHANGES](lem-pair-changes.md).
For $p$ bounded below, a split bound gives bounded depth.

Choose a smaller endpoint in each changed base leaf,
breaking ties arbitrarily. For a $B$ leaf and a $D$ leaf
these endpoints are distinct by the separation by $C$.
If their denominators are $p,r$, the determinant bound
and disjointness give, for steps anywhere inside the two
leaves at distance $L$,
$$
       \frac1{pr}\le L+C(p^{-2/3}+r^{-2/3}).
$$
Since $p,r$ are bounded above, the rightmost term can be
absorbed when $1/p+1/r$ is large, giving
$$
 L\gg1,\qquad l_i+l_j\ll L^{2/3}                            \tag{2}
$$
for the two **base** lengths. The lower bound on $L$
uses also the intervening leaf of length $\gg1$.
For a fixed step of one forest all opposite base leaves
with a step at distance in $[L,2L]$ are within $O(L)$ of
that step, so their total length is $O(L)$. Their steps
therefore number $O(L^{5/3})$. Sum $O(L^{-1/3})$ dyadically
to obtain the last assertion of (1).

## Segment distance between the turns

Write $d=L/m$ and let $e$ be the **unscaled** distance of
the midpoint of step $i$ to the nearer global end.
For the two turn coordinates $k,l$,
[the smooth upper estimate](thm-two-split-size.md#two-positions-on-the-segment)
gives $1-kl\ll(e+d)^2$. It uses only the physical location
of the bottom up to those tips, and is unchanged in the
presence of another partial opening. We show
$$
                         |k-l|\gg d(e+d).                    \tag{3}
$$
If $L$ is bounded take the intervening old base leaf in $C$.
Its length in physical units is comparable to $d$.
Its central arc has harmonic mass $\gg d(e+d)$ by the
[patch estimate](lem-crossing-gap.md#mesh-bounds-and-a-partial-opening)
on the base row at the same radial tip. The end distance
plus the length is comparable to $e+d$, since it is within
$d$ of the first midpoint. Keep its first exits, which
still hit this arc with all other coordinates as stated.

For $L$ sufficiently large, (2) puts the middle third of
the interval between midpoints outside both base leaves.
Take an interval of length $c_0 d$ there, with end distance
comparable to $e+d$. At a patch above it of height a sufficiently
small fixed multiple of $d$ the smooth Green function from
the pole is $\gg d(e+d)$ by the squared corner charts of
[L-SHIELD](lem-shielding.md#uniform-estimates-on-the-closed-arc).
The sum of the relative losses on all base disks there is
$O(L^{-2/3})$. Here is a direct check.

Measure scaled distances from the chosen smaller endpoint
of the first base leaf. In dyadic distance bands of
radius $S$ the sum of squared scaled lengths of nonincident
leaves is $O(S+S^{4/3})$ by
[(3) of L-CONTACT-COST](lem-contact-cost.md#contacts-and-all-the-other-disks).
Its proof works with the endpoint denominator bounded by
a fixed constant instead of one, or use a fixed dilation.
The two incident leaves cost $O(1+p^{-4/3})=O(L^{4/3})$
in squared length by (2) and the leaf bound. Distances from
the patch to midpoints in any such band are $\gg S+L$
in scaled units, using its height for $S=O(L)$. Consequently
the whole relative loss is at most a constant times
$$
             L^{-2/3}+\sum_S\frac{S+S^{4/3}}{(S+L)^2}
                          \ll L^{-2/3}.
$$
In particular the patch is outside every base disk when
$L$ is large. Apply the single-obstacle estimate of L-SHIELD
and the union bound.

By domain inclusion the same Green lower bound holds with
the partial openings. The
[small disk argument](thm-two-split-size.md#two-positions-on-the-segment)
now gives exit mass $\gg d(e+d)$ between the tips.
In that argument stop when the bottom including a remaining
cut is reached. Every such first exit over the chosen
interval is between the tips. The bounded segment density
converts the mass to (3). Since by (1) of L-TURN-MONGE and
the two polynomial tables $K_{ij}\asymp(1-kl)/(k-l)^2$,
this proves (1).
