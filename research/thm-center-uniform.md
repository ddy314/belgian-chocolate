---
id: T-CENTER-UNIFORM
status: proved
statement: "Let Y_P(x) be the height of the marked tree at −1<x<1. For Y and Y², every admissible split gain above the two-leaf tree and every two-tree supermodularity difference are comparable to their values at zero, uniformly. At every such center successive maxima differ by Θ(m⁻²), and m-leaf trees within o(m⁻²) of the maximum have W=O(m⁻²) on leaves and W=Ω(m⁻²) on splits."
requires: [L-CENTER-KERNEL, L-CROSSING-GAP, L-TREE-GERMS, T-ONE-CROSSING, T-TWO-SPLIT-SIZE, T-OPTIMAL-MESH, L-SPLIT-UPPER, L-FLAT-BOUNDS, L-SHIELD, D-BALANCE, T-TREE]
---

# Uniform comparison of increments and interactions at moving centers

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-CENTER-KERNEL](lem-center-kernel.md) · [L-CROSSING-GAP](lem-crossing-gap.md) · [L-TREE-GERMS](lem-tree-germs.md) · [T-ONE-CROSSING](thm-one-crossing.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [L-FLAT-BOUNDS](lem-flat-bounds.md) · [L-SHIELD](lem-shielding.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md)

Use the marked height $Y_P(x)$, where $x$ ranges over
$(-1,1)$ and $Y_P(0)=\alpha(P)$. All constants in this
proof are uniform on this whole interval. It is enough
to work with trees containing the two-leaf tree.

## Termwise comparison

Vary $x$ with the lower cuts and all their values fixed.
The inverse velocity is
$$
 V_x(s)=b(s^2-1)/(s-c),\qquad b=\frac{d(c)}{B(c)}
$$
in the notation of [L-CENTER-KERNEL](lem-center-kernel.md).
In fact $\operatorname{Re}V_x(Z)=1$ determines $b$.
The bounds in that lemma give fixed positive upper and
lower bounds on $b$. In particular $|V_x'|\ll1$ on
$[-1,1]$. Each lower turn $k$ moves by $k'=V_x(k)$.
The other poles are absent because their critical values
are fixed. Thus for two turns the distances
$|k-l|,1\pm k,1\pm l$ are all comparable to their values
at zero by integration, using that $V_x$ fixes the endpoints.

As in [L-CROSSING-GAP](lem-crossing-gap.md#uniform-comparison-as-the-center-varies),
if $F$ denotes the map in the chart of a cut, then
$\partial_x\log|F''(k)|=-2V_x'(k)$. Its opening derivative
of $g=\log Y$ with respect to absolute variation of the cut
value is
$$
               1/\big(H(k)|F''(k)|\big)
$$
by the residue comparison in L-CENTER-KERNEL. We have
$H(k)\asymp1-k^2$. Hence each opening derivative of $Y$
or $Y^2$ is comparable at $x$ and zero. The comparison for
any single split follows by integration.

Moreover $1-kl$ is half the sum of
$(1-k)(1+l)$ and $(1+k)(1-l)$, so the normalized positive
mixed derivatives of $Y$ in L-CENTER-KERNEL are comparable
too. The same is true for $Y^2$ by the product rule.
Integrate the mixed derivatives over any rectangle of two
cuts, exhausting the open square as in
[T-TWO-SPLIT-SIZE](thm-two-split-size.md#integrating-the-derivative).
It follows by telescoping on the grid from the intersection
to the union that for $F=Y$ or $Y^2$,
$$
 F_{P\vee Q}(x)+F_{P\wedge Q}(x)-F_P(x)-F_Q(x)
 \asymp F_{P\vee Q}(0)+F_{P\wedge Q}(0)-F_P(0)-F_Q(0).
                                                               \tag{1}
$$
These quantities vanish exactly for comparable trees.
For incomparable trees the intersection contains at least
the two-leaf tree. No shape condition is needed for (1).
In particular under the two mesh bounds the inverse-square
sum of T-TWO-SPLIT-SIZE works for every center.

## Increment and mesh bounds

Set $M_m(x)=\max_{|P|=m}Y_P(x)$. For any tree on
$m+1$ leaves, $m\ge2$, one can delete a terminal split
at cost $O(m^{-2})$ at zero by
[the terminal split bound](lem-split-upper.md#choosing-a-terminal-split)
and the derivative of the tangent on the compact range.
By the termwise comparison,
$$
              0<M_{m+1}(x)-M_m(x)\ll m^{-2}.                 \tag{2}
$$
Strictness is by the two target probabilities in
[T-ONE-CROSSING](thm-one-crossing.md#varying-the-center).

Consider any $m$-leaf tree $P$ whose deficit at $x$ is
$o(m^{-2})$, allowing $x$ to vary with $m$. The mesh tends
to zero. Otherwise some fixed leaf survives along a
subsequence, since only finitely many possible leaves exceed
a fixed length. Its gain at zero is at least its positive
gain when all splits other than its necessary ancestors are
absent, by (1). At $x$ this contradicts (2).

Use $W(q,r)=1/(qr(q+r)^2)$ in integer denominators. For
any fine tree, at a leaf of maximum $W$ the balanced gain
at **zero** is $\gg W$. Indeed the
[shielding and escape proof](thm-optimal-mesh.md#a-leaf-on-which-a-split-works-well)
uses only maximality of that weight and vanishing mesh up
to its last upper comparison with the next optimum. Its
tip tends to the circular one by [D-BALANCE](def-balance.md)
and the single-disk estimates of [L-SHIELD](lem-shielding.md).
By [the sorted count](lem-flat-bounds.md#sorting-the-gains)
the maximum leaf weight is at least $c_0 m^{-2}$: for
$c_0$ sufficiently small the set above this threshold
has more than $m-1$ members and the first missing split on
a path down to any missing member is a leaf.

Moving back to $x$, the maximal-weight split therefore
gains $\gg m^{-2}$. For a maximizing row this proves
the lower bound matching (2). For all the rows under
consideration (2) gives the leaf upper bound $W\ll m^{-2}$.
Every terminal split now costs $\gg m^{-2}$ to delete by
the lower bound in (2) at the preceding count and the
deficit assumption. By uniform comparison the same deletion
at zero costs $\gg m^{-2}$. The coarsened mesh still
vanishes, so the [linear upper bound](lem-shielding.md#the-smaller-child-enters-linearly)
forces $W\gg m^{-2}$ on that split and hence on every split.
The estimates also apply to $Y^2$ because heights are bounded
above and bounded away from zero. This proves the uniform
assertions.
