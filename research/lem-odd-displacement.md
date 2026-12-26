---
id: L-ODD-DISPLACEMENT
status: proved
statement: "A primitive odd maximum at cap 2m+1≥9 requires a tree P with m+1 leaves above δ₂ₘ*. For each color K,L the sum of the rightmost marks at one endpoint-fixed map minus the sum of the leftmost marks at another must have supremum greater than 47/48 over that tree's levels strictly above δ₂ₘ*. The two sums may be bounded by disjoint pairs and singletons using L-MARK-FRONTIER."
requires: [T-ODD-TREE, L-MOVING, L-PENCIL, L-PENCIL-CANCEL, L-SUPERLEVEL, T-SIMPLEX, L-MARK-FRONTIER, T-EIGHT]
---

# A displacement test for an odd maximum

[Structure](main-structure.md) · [T-ODD-TREE](thm-odd-tree.md) · [L-MOVING](lem-moving-root.md) · [L-PENCIL](lem-parity-pencil.md) · [L-PENCIL-CANCEL](lem-pencil-cancellation.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [T-SIMPLEX](thm-component-simplex.md) · [L-MARK-FRONTIER](lem-mark-frontier.md) · [T-EIGHT](thm-eight.md)

Orient a primitive maximum at $2m+1\ge9$ positively.
For $0<\eta<1$ the parity pencil has full degree, including
in a tie by [L-PENCIL-CANCEL](lem-pencil-cancellation.md).
It lies in one [tree component](lem-superlevel-tree.md#including-the-preceding-level-at-full-degree).
By [T-ODD-TREE](thm-odd-tree.md) both endpoints stay
marked. By [L-MOVING](lem-moving-root.md) each run has
one moving mark and the rest are fixed. At least one gap
is open for a generic parameter since the end multiplicities
exceed one. The tree value is therefore strictly greater
than $\delta_{2m}^*$. For equality of the pencil level
with $\delta_{2m}^*$ use the local increase at an open gap
as in [the limiting argument](lem-mark-frontier.md#limiting-samples).
At a higher level use [T-SIMPLEX](thm-component-simplex.md).

For a color $C=K,L$ and direction $\sigma=\pm1$, set

$$
U_C^\sigma(P)=\sup_f\sum_{v:\,C_v=C}\max_{t\text{ in run }v}(\sigma t),
$$

where $f$ ranges over the maps of this tree with both
endpoints fixed and $\delta>\delta_{2m}^*$. Allow the
unsplit tree. Let $x_v(\eta)$ be the moving mark in run
$v$. It decreases strictly as $\eta$ increases. For
**each** of the two colors we have

$$
\begin{aligned}
U_C^+(P)+U_C^-(P)
&\ge\sum_{v:\,C_v=C}\big(x_v(0)-x_v(1)\big)\\
&\ge\alpha\arctan(1/\alpha)>\frac{47}{48}. \tag{1}
\end{aligned}
$$

For the first line use ordered limits of the unreduced
rows, approximating any interior pencil map at the lower
level from above as just explained. For the second,
off the finite set of limiting roots the signs of the
two polynomials of that color can disagree only on the
union of the intervals swept by the moving marks.
Their leading coefficients are positive and the fixed
entries have identical signs at both ends. The
[exact sign identity](lem-parity-pencil.md#an-exact-sign-displacement)
gives weighted disagreement integral $\arctan(1/\alpha)$
with density $\alpha/(\alpha^2+t^2)\le1/\alpha$. This
calculation uses the unreduced parity ratios, their
positive residues and the evaluation at $i\alpha$, all
valid even if an end map cancels. Finally
$\arctan u>u-u^3/3$ for $u>0$ and
$\alpha>4$ by [T-EIGHT](thm-eight.md).

Thus **one** color with an upper bound of $47/48$ suffices
to exclude the tree. Runs of that color are nonadjacent.
For either direction count the fixed final endpoint as
$1$ if present. Partition the remaining targets arbitrarily
into singletons and pairs, using independent partitions
in the two directions. Sum the corresponding upper bounds
of [L-MARK-FRONTIER](lem-mark-frontier.md#a-two-mark-bound).
Each bounds the indicated summands simultaneously over
the required superlevel. The method uses only one-gap
and two-gap maps and allows cancellations at the lower
limit.
