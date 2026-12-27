---
id: L-WALL-MATCH
status: proved
statement: "At interior vertices separated from the ends, R^(−5/7)≲p=q/R≪1, the two terminal marginal corrections Bᵢ in (1) on rows under the mesh bounds with bounded J_G excess agree within O(p^(7/5) log²(2/p)). For two such vertices with p′≍p the difference of any two corrections is O((p^(7/5)+p|log(β′/β)|) log²(2/p)), β=p/w(v)^(1/4)."
requires: [L-FAN-MATCH, L-WALL-OFFSET, L-ARM-PRECISION, L-RELATIVE-HITS, L-CONTACT-COST, L-FLAT-WALLS, L-PINNED-ARMS, L-PRICE-TRANSFER]
---

# Matching the terminal marginal costs

[Structure](main-structure.md) · [L-FAN-MATCH](lem-fan-match.md) · [L-WALL-OFFSET](lem-wall-offset.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [L-RELATIVE-HITS](lem-relative-hits.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-FLAT-WALLS](lem-flat-walls.md) · [L-PINNED-ARMS](lem-pinned-arms.md) · [L-PRICE-TRANSFER](lem-price-transfer.md)

Use a fixed closed subinterval of $(0,1)$ for all vertices.
Take the rows and the notation $p,p',\beta,\beta',\Delta$
of [L-FAN-MATCH](lem-fan-match.md), so in particular
$p'\asymp p$. Require
$$
 p\gg R^{-5/7},\qquad p'\gg(R')^{-5/7}.
$$
The rows have the two scaled mesh bounds and bounded
$J_G$ excess at their respective prices. We allow any
pairing of the two sides, by reflection if necessary.

Write $N=p^{-4/3}$,
$k_*=(\pi^2/24)^{1/3}\beta^{-4/3}$ and
$\mathbf1=(1,1)^t$. Let $F_{P,v}(k)$ be the scaled
fixed-tip loss with unchanged exterior and two varying
wall distances $k=(k_1,k_2)$ as in
[L-ARM-PRECISION](lem-arm-precision.md#interpolating-at-one-or-two-walls).
Use its holomorphic interpolation on a box where $k_i/N$
are in a fixed compact positive range, with a margin around
the positions and continuous minima of both rows. Early
stops are taken at sufficiently small fixed multiples of
$N$ to allow this. Define
$$
 \begin{aligned}
 \mathcal C(k)&=C(1/k_1,1/k_2),\\
 E_{P,v}(k)&=F_{P,v}(k)-\beta^{-4}\mathcal C(k),\\
 B_i(P,v)&=-\partial_{k_i} E_{P,v}(k_*\mathbf1).
 \end{aligned}                                               \tag{1}
$$
Here $C$ is the [capacity of two touching disks](lem-pinned-arms.md#lower-and-upper-quadratic-bounds).
The isolated term in (1) includes exactly $w(v)$ times
the capacity at scaled lengths $1/(p^2 k_i)$. Each $B_i$
is $O(p\log(2/p))$ by
[the small analytic remainder](lem-arm-precision.md#the-small-analytic-remainder).
We will show for either choice of $i,j$,
$$
 |B_i(P,v)-B_j(Q,v')|
   \ll (p^{7/5}+p\Delta)\log^2(2/p).                         \tag{2}
$$
In particular this holds for the two sides of one vertex,
with $\Delta=0$. The error then is $o(1/N)$, smaller than
the change of a marginal over one terminal step.

## Truncating both wings

Use the same $K_0=p^{-3/5}$ and $D=p^{-7/5}$ as in
[L-WALL-OFFSET](lem-wall-offset.md), with $p$ taken from
the first row for **both** cutoff positions in the inverted
coordinate. Keep the two wings from positions $K_0+O(1)$
to the terminal walls. In the scaled original coordinate
this is an interval about the vertex, extending distances
comparable to $D$ on both sides. For any two trials of
the walls in our compact ranges, the change of $F_{P,v}$
equals $w(v)$ times the change in flat capacity of the
truncated row, up to
$$
                            O(Np^{7/5}).                     \tag{3}
$$

Indeed the disks that can vary with the trial are supported
within a distance $O(p^{-2/3})$ of the vertex, and have
sum of squared lengths $O(N)$ for either trial by
[the early stops](lem-pinned-arms.md#one-local-comparison).
The effect on this change of omitting the two exterior
rows beyond the cutoffs is at most
$$
 C N\sum_{\text{omitted }l}\frac{l^2}{d_l^2}
   \ll N(D^{-1}+p^{4/3}D^{-2/3})
$$
by the [pair and mass bounds](lem-contact-cost.md#contacts-and-all-the-other-disks),
where $d_l$ is distance to the disk midpoint. To see
the restriction to varying disks, subtract hit indicators
at the two trials. Any nonzero difference caused by omitting
the exterior requires a hit there and also a hit on one of
the varying disks. Next apply
[L-RELATIVE-HITS](lem-relative-hits.md) to the positive
change on moving each wall separately. The grid changes
in a single coordinate are nested, of total absolute cost
$O(N)$ by the single-disk bounds. Physical length of the
support is $O(D/R^2)\ll p^{7/5}$ by hypothesis, and the
distance to the global ends stays bounded below. This
gives (3). All bounds hold in the second row with primed
parameters by comparability.

## Matching the unit cells

Use the full signed inverted coordinate in each truncated
problem, orienting so that the sides to be compared are
on the right. All vertical grid lines on both wings of a
row lie on the **same translate** of $\mathbb Z$: the
two parent denominators add to $q$. Thus some signed
translation $s$, $|s|\le1$, aligns the first grid with the
second across both wings. Choose the cutoffs accordingly.
The positive distances of the two walls change by a
vector $\sigma$ with coordinates $s,-s$ in the appropriate
order. Choose any two trial positions $k,\tilde k$ on the
first grid and the corresponding $k+\sigma,\tilde k+\sigma$
on the second.

For the first row, translating its inverted grid and both
trials changes the **remainder after subtraction** in (3)
by $O(Np^{8/5}\log(2/p))$, meaning here the flat change
minus its isolated-pair part, by L-WALL-OFFSET. In comparing
this translated row to the second one, use the same scale
$p$ in changing back to $X=1/(p^2\bar z)$ in flat coordinates.
Converting its weighted capacity to that of the second
scale thus costs a multiplier $\lambda=(\beta/\beta')^4$
on the first cost, by homogeneity.
All unit cells beyond a sufficiently large fixed multiple
of $1/p$ are unsplit in both rows. The walls now match,
so discrepancies are confined to unit cells on dyadic
bands $K\le |x|\le2K$ in inverted coordinates, for
$K_0/2\le K\le C/p$. Here $x$ is the signed real part,
and fixed enlargements of these bands are harmless.

## The change caused by discrepancies

In each cell compare both trees to their union of split
sets. For a leaf which changes by $n_l$ splits put $l$
equal to its length and $d_l$ to the distance of its
midpoint from the base vertex, in the first flat scale.
For $t=pK$ we have $d_l\asymp1/(pt)$ on the stated band.
It dominates both $l\ll t^{-2/3}$ and the radius
$O(p^{-2/3})$ of the wall changes. The transformed rows
and hybrids have both mesh bounds with fixed constants:
the denominators are obtained by positive combinations
of the unit endpoints, whose scaled values are comparable
in the two configurations.

The effect of this leaf replacement on the difference of
the two trial capacities is at most
$$
                         C N n_l/d_l^2 .                    \tag{4}
$$
Use [the reversible flat path measure](lem-flat-walls.md#a-finite-reversible-measure).
The event requires a hit lost at this leaf and a hit on
one of the varying disks near the vertex. By reversibility
it suffices to bound paths with the latter hit first, with
an extra factor of two. From this first hit, the remaining
mass of paths hitting the old leaf but missing its new
disks, relative to unrestricted remaining mass, is at most
$C n_l/d_l^2$. For bounded $l$ use $n_l\ge1$ and the
single-disk formula. For large $l$ the old disk has been
shortened by a fraction $O(n_l/l^2)$ at its small endpoint.
The difference of the two single-disk formulas gives
the same estimate, by the
[differentiation argument](lem-flat-walls.md#shrinking-one-incident-disk).
The total mass of paths hitting any of the varying disks
is $O(N)$. This proves (4), without assuming that the two
**full** trials are nested.

The sum of $n_l$ on this band, for both comparisons to
the union, is at most
$C t^{-2}(\sqrt K+K\Delta)$ by
[L-FAN-MATCH](lem-fan-match.md), since a signed grid
translation corresponds to an offset of absolute value
at most one on each wing. Substitution in (4) and summation
of the geometric ranges give
$$
 O\left(Np^2\sum_K(\sqrt K+K\Delta)\right)
                       =O(N(p^{3/2}+p\Delta)).
$$
There is no effect here on the isolated-pair subtraction.
Combining these comparisons with (3) proves that on the
first grid the oscillation of
$$
          E_{Q,v'}(k+\sigma)-\lambda E_{P,v}(k)
$$
is $O(N(p^{7/5}+p\Delta))$. The labeling of coordinates
after reflection is understood throughout.

## Differentiating only after the cancellation

Subtract a constant and divide the last expression by $N$.
In variables $k/N$ it is bounded and holomorphic on a
fixed neighborhood of a smaller box by
[L-ARM-PRECISION](lem-arm-precision.md). Its size
$O(p^{7/5}+p\Delta)$ on the real grid holds also between
grid points: each summand before subtraction has first
derivatives $O(p\log(2/p))$ in these normalized coordinates,
and grid spacing is $1/N$. Apply the half-disk estimate
in the same lemma to this **difference**. On a still
smaller real box its first derivatives are
$O((p^{7/5}+p\Delta)\log(2/p))$.

The two normalized equal-wall positions differ, allowing
for the translation, by $O(\Delta+1/N)$. Second derivatives
of each normalized remainder are $O(p\log^2(2/p))$,
applying the half-disk estimate also to each first derivative.
Finally $|\lambda-1|\ll\Delta$. The derivative estimate
therefore gives (2), since dividing the values and
arguments by $N$ leaves first derivatives unchanged.
