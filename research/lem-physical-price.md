---
id: L-PHYSICAL-PRICE
status: proved
statement: "For g(P)=s∞−s(P) let Π(R)=min_P (R⁴g(P)+|P|). With w from L-RESPONSE, ψ=w^(1/3) and the unsmoothed vertex sum 𝒮 of T-FAREY-SECOND, Π(R)=𝒮(R)−(g₁−g₂)(ψ(0)+ψ(1))R^(4/3)+O(R^(19/15))."
requires: [L-END-DISK, L-CONTACT-COST, T-FAREY-SECOND, L-CELL-TOLL, L-CELL-DISTORTION, L-RESPONSE, L-EFFECTIVE-RESPONSE, L-SHIELD, L-END-SPLIT, T-RATIONAL-LAW, T-OPTIMAL-MESH, T-PRICE, T-CONSTANT]
---

# Returning from flat cell costs to the slit

[Order and accuracy](main-asymptotic.md) · [L-END-DISK](lem-end-disk.md) · [L-CONTACT-COST](lem-contact-cost.md) · [T-FAREY-SECOND](thm-farey-second.md) · [L-CELL-TOLL](lem-cell-toll.md) · [L-CELL-DISTORTION](lem-cell-distortion.md)

Use [L-RESPONSE](lem-boundary-response.md),
[L-EFFECTIVE-RESPONSE](lem-effective-response.md),
[L-SHIELD](lem-shielding.md) and
[L-END-SPLIT](lem-end-split.md) for the physical estimates.
Use [T-PRICE](thm-price-limit.md), [T-CONSTANT](thm-leading-constant.md),
[T-OPTIMAL-MESH](thm-optimal-mesh.md) and
[T-RATIONAL-LAW](thm-rational-law.md) for the minimizing meshes.

Put $Q=\lfloor R^{11/20}\rfloor$. In the logarithmic collar
use **scaled** lengths $R^2|I|$ and scaled denominators $q/R$.
In this proof $q,r,j$ without a scaling factor are integers.
Write $F$ for the fixed-tip loss of L-RESPONSE multiplied by
$R^4$. Thus a single scaled length $l$ costs $O(l^2)$. Put
$\psi=w^{1/3}$.

For each block $B$ of the Farey cut $Q$ let $x_B$ be its
mediant. The independent minimum in this block, in scaled
lengths, is $E(w(x_B);q/R,r/R)$ in the notation of D-CELL.
Denote the sum of these minima by $M_Q$. We first prove

$$
\begin{aligned}
\Pi(R)=M_Q
 &-2(g_1-g_2) R^{4/3}
       \sum_{2\le q\le Q}\frac{A_q}{q^{4/3}}\\
 &-(g_1-g_2) R^{4/3}(\psi(0)+\psi(1))
   +O(R^{19/15}). \tag{1}
\end{aligned}
$$

Here $A_q$ is the reduced numerator sum of T-FAREY-SECOND.
The calculation retains all the flat interactions within a block.

## Rows used in the comparison

An optimizer for $\Pi(R)$ has $m\sim B_0R^2/2$ leaves, where
$B_0=\kappa\int_0^1\sqrt w$, by T-PRICE and the
[secants of T-CONSTANT](thm-leading-constant.md#from-prices-to-a-fixed-budget)
at $t=R^{-2}$. At its own count it is a fixed-count optimizer.
Consequently the [two bounds on W](thm-optimal-mesh.md#the-two-ideals)
in scaled denominators are
$W\le C$ for leaves and $W\ge c>0$ for splits. The same
holds for the independent minima by
[L-CONTACT-COST](lem-contact-cost.md#uniform-bounds-on-leaves).
Ancestors used to reach the cut have $W\ge4(R/Q)^4$.
All these rows include the cut since any missing split at
denominator at most $Q$ would imply a leaf with
$W\ge4(R/Q)^4$.

For a cut vertex of scaled denominator $z=q/R$ an incident
length is comparable to $z^{-2/3}$ by the two bounds on $W$,
as in L-CONTACT-COST. The same comparison rows will also be
used after changing the ends of the incident branches as in
[that lemma](lem-contact-cost.md#optimizing-the-two-incident-lengths).
The leaf and split bounds still hold with changed constants.
Indeed the new final denominators stay comparable to $z^{-1/3}$,
the weight decreases along a branch, and the new side leaves
are short. In these rows the scaled mesh is $O(R^{2/3})$.
Within a subinterval of scaled length $L$, the squared lengths
of leaves contained there and with both scaled denominators
at least $u\le1$ sum to at most

$$
C(L+u^{-4/3}). \tag{2}
$$

Use lengths at most one when both denominators exceed one.
For smaller denominator in $[v,2v)$, $v\le1$, use
$O(1+Lv^2)$ endpoints and squared lengths $O(v^{-4/3})$
as in (3) of L-CONTACT-COST, then sum dyadically.
In particular the full sum is $O(R^2)$ by $u=1/R$.
For each of these rows the scaled balanced loss and $F$
differ by $O(R)$ by the
[rebalancing estimate](lem-effective-response.md#rebalancing).

## Local approximation with a moving distance to an end

In this paragraph use physical lengths. For a block of length
$l$ at distance $e>0$ to the nearer end, $l/e$ small, and
any subrow $K$ in it, the unscaled loss satisfies

$$
R^{-4} F(K)=w(x)C(K)(1+O((l/e)^{2/3})),\qquad x\text{ in the block}. \tag{3}
$$

Here $C$ uses the same physical lengths. We detail the uniformity
near the ends. In the
[local comparison](lem-boundary-response.md#uniform-local-approximation)
take outer radius $c e$ with small absolute $c>0$. The smooth
payoff on the row is $d(x)y(1+O(l/e))$, because $d(x)\asymp1/e$
by the two positive weights and the corner charts, and its
second derivatives are $O(e^{-2})$ by reflection. The proof
there gives the difference from the flat height potential
$O(C(K)y/e^2)$ inside half the outer radius. The normalized
Poisson kernel at $x$ is $y/(\pi r^2)+O(y/e^2)$ on radius $r$
by [the analytic remainder estimate](lem-effective-response.md#shrinking-the-compact-interval).
The two remaining relative errors are $O(l/r+r^2/e^2)$.
Take $r=(le^2)^{1/3}$, proving (3). The same estimate with
scaled capacities and scaled $F$ follows by homogeneity.

Consider all cut blocks other than the first and last. With
$p_0=\min(q,r)$ their scaled lengths are at most
$2R^2/(Q p_0)$. At the endpoint with denominator $p_0$ let
$j$ be the smaller distance of its numerator to $0,p_0$.
Then $j\ge1$ and $l/e\ll1/(Qj)$ since the other denominator
exceeds $Q/2$ or equals $Q/2$. There are at most four such
blocks per $p_0,j$. By (2), (3) and subadditivity the total
error in replacing any subrows by their flat costs with
multiplier $w(x_B)$ is at most a constant times

$$
\sum_{p_0\le Q}\sum_{1\le j\le p_0}
 (Qj)^{-2/3}\left(\frac{R^2}{Q p_0}+(R/p_0)^{4/3}\right)
\ll R^2 Q^{-4/3}+R^{4/3}Q^{-2/3}\log(2Q)
=O(R^{19/15}). \tag{4}
$$

## The two outside blocks

Temporarily set aside the incident disk at the global end.
In $[0,1/Q]$ the other leaves are in branches on
$[1/(j+1),1/j]$, $Q\le j<k$ for the final denominator $k$.
For $j\ge R$ all these branches together cost $O(R)$ even
before subdivision by the sum of their squared lengths.
In both the physical and flat problems we can discard them
from an energy estimate at this cost. Leaf counts are kept.

For $Q\le j<R$ apply (3) on each branch with $l/e=1/j$.
By (2) the scaled squared lengths there sum to $O((R/j)^2)$.
Replacing the local multiplier by $w(x_B)$ costs a further
relative $O(1/Q)$. The total error is
$O(R^2 Q^{-5/3}+R^2Q^{-2})$. To separate the branches for this
argument, charge pairs of leaves in different branches to
their first separating split on the path from $1/Q$ to $1/k$.
For each new vertex of denominator $j+1$ up to $R+1$, (4) of
L-CONTACT-COST including also its incident pair by the single
cost gives $O((R/(j+1))^{4/3}+1)$. Thus the total interaction
error on either problem is $O(R^{4/3}Q^{-1/3}+R)$.
The same estimates hold at the other end by reflection of
the Farey intervals. We have proved (4) with an $O(R^{19/15})$
total error also on both outside blocks after omitting the
two global incident disks.

For an isolated global incident disk of scaled length $A$ at
$v=0$ or $1$, its physical cost in scaled units is

$$
F(K_A)=(\pi^2 w(v)/48+O(A/R^2)) A^2. \tag{5}
$$

This is the [isolated corner estimate](lem-end-disk.md).


## Comparing the minima

At all vertices of the cut simultaneously stop each incident
branch as in (5) of L-CONTACT-COST, at the first other
denominator reaching $\eta z^{-1/3}$ in scaled units.
The stops are inside their respective cut blocks. The two
tails in any one block are disjoint, since their lengths are
$O(z^{-2/3})$ at each endpoint whereas the block length is
the reciprocal of the product of two denominators at most
$Q/R$. The total energy of their side leaves is $O(Q^2)$
in either problem. Set those leaves aside, retaining their
counts by the exact progression formula.

In the full physical energy, keep each pair of incident disks
at an interior cut vertex together. All other interactions
between different blocks cost in total at most

$$
C\sum_{q\le Q} q (R/q)^{1/3}
 =O(R^{1/3}Q^{5/3})=O(R^{19/15}). \tag{6}
$$

Indeed each crossing pair has a unique first separating
split with denominator at most $Q$. Use
[the nonincident bound](lem-contact-cost.md#contacts-and-all-the-other-disks)
there. To separate incident disks also from the rest of
their own block, use the same-side estimate preceding (4)
of that proof. This again costs at most (6) for the physical
and independent flat problems. The estimates can be summed
by the two-hit union bound, grouping the paired disks into
one event. Removing the short side leaves before making these
estimates can only decrease the upper bounds.

At a cut vertex $v$ of denominator $q\ge2$, use (3) on the
pair with multiplier $w(v)$. The length to end-distance ratio
is $O(R^{-4/3}q^{1/3})$. The aggregate error is
$O(R^{4/9}Q^{8/9})$ by summing $(R/q)^{4/3}$ times the
two-thirds power of this ratio with at most $q$ vertices
per denominator. In the independent problem the multiplier
for either single incident disk can be replaced by $w(v)$
with error $O(R^{4/3}Q^{-1/3})$ in total, using the maximum
cut length $1/Q$. At the global ends use (5).

Consequently in the two objectives all the cost outside the
tails is the same up to $O(R^{19/15})$ by (4) and the outside-block
estimates. It depends only on the portions kept fixed. The
counts on the tails contribute $1/(z^2 A)$ per incident
length $A$ plus a common term independent of $A$. The
independent energy there is $w(v)A^2/4$. The physical
energy is $w(v)C(A,B)$ at a pair and $\pi^2 w(v)A^2/48$
at an end. The [minima of these expressions](lem-contact-cost.md#optimizing-the-two-incident-lengths)
are $g_1\psi(v)z^{-4/3}$ per side in the independent problem
and $g_2\psi(v)z^{-4/3}$ per side in the physical one.
Rounding to available lengths costs $O(1)$ per vertex.

For the lower bound on $\Pi$ start with its minimizing row,
keep the outside portions, and test the independent problem
with its rounded minimizing tails. Bound the original tails
from below by their continuous minima. For the upper bound
start with the independent minimizing rows, test the physical
problem with its rounded minimizing tails and use the reverse
lower bound on the old tails. Both comparisons justify the
same formula (1), without having to match outer optimizers.

### A bound for a row close to the price minimum

One further consequence will be useful for a prescribed count.
Suppose a row satisfies the two scaled mesh bounds above and
its balanced priced cost is at most $\Pi(R)+O(R^{19/15})$.
Use the same stops and for each side at a cut vertex $v$
of scaled denominator $z$ write $A_v$ for its incident length
and $A_v^*=(24/(\pi^2 w(v)))^{1/3} z^{-2/3}$.
Then, summing over sides with their multiplicity,

$$
\sum (A_v-A_v^*)^2\ll R^{19/15}. \tag{7}
$$

Indeed retest on this very row with the minimizing rounded
tails. All error bounds above are $O(R^{19/15})$ or smaller,
including $R^2Q^{-4/3}$ in (4). The continuous physical
tail cost dominates the sum of
$1/(z^2 A)+\pi^2 w(v)A^2/48$ over the sides by the
[reflected pair inequality](lem-contact-cost.md#optimizing-the-two-incident-lengths).
Each function has minimum at $A_v^*$ and second derivative
bounded below by a positive constant. The rounded joint
trial attains the sum of these minima up to $O(Q^2)$.
Subtract the retest from the given row and use its priced
excess to obtain (7).

## Summing the cell differences

In a cell of denominators $q,r$ put
$H_w(q,r)=E(w;q/R,r/R)-1$. The definition of $J$ with the
[scaling of the cell](def-cell-energy.md#integrating-the-cost)
says that $J$ for a common multiplier $w$ is the parent
$H_w$ minus its two child values. Throughout the subtree take
the multiplier at each node's own mediant. The change at a
child of a parent with $l=q+r$ is $O(l^{-2})$ since the
two mediants are Farey neighbors with denominators $l$ and
at least $l$. This costs at most $O(l^{-2})$ times that
child's $H_w$, by testing the minimizing row in each direction.
Indeed the capacity part of the cost is bounded by $H_w$.

For $q\le l$ the following uniform estimate suffices,

$$
H_w(q,l)\ll R^2/(ql)+(R/q)^{4/3}.
$$

For $l\le R$ use [the thin-end estimate](lem-cell-distortion.md#the-thin-ends).
For $q\le R<l$ follow the branch with denominator $q/R$
until the other entry reaches $(R/q)^{1/3}$ if necessary.
There are $O((R/q)^{4/3})$ steps and each side costs $O(1)$,
with the last disk costing $O((R/q)^{4/3})$. If $q>R$
the unsplit bound suffices. Summing over both children of
every parent with $l>Q$ thus costs

$$
O\left(\sum_{l>Q}\frac1{l^2}
 \left(\frac{R^2\log(2l)}l+R^{4/3}\right)\right)
 =O(R^{19/15}).
$$

At a final depth tending to infinity, the sum of the remaining
$H_w$ tends to zero at fixed $R$ by the unsplit bound and
vanishing mesh. There are $O(Q^2)$ initial leaf charges.
Therefore $M_Q$ is, up to $O(R^{19/15})$, the sum defining
$\mathcal S(R)$ restricted to $q+r>Q$.
By (2) of L-CELL-TOLL the omitted sum, where the fan is one,
equals

$$
-2(g_1-g_2)R^{4/3}\sum_{2\le q\le Q} A_q q^{-4/3}
 +O(Q^2+R^{1/3}Q^{5/3}).
$$

Substitution in (1) proves

$$
\boxed{\Pi(R)=\mathcal S(R)-
 (g_1-g_2)(\psi(0)+\psi(1))R^{4/3}+O(R^{19/15}).}
$$
