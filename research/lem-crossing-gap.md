---
id: L-CROSSING-GAP
status: proved
statement: "Suppose m-leaf P,Q are both within m⁻⁵ of the maximum height at center zero and satisfy the right and left change hypothesis of T-ONE-CROSSING. Then c(Q)−c(P) and Y′_P(0)−Y′_Q(0) are both ≫m^(−7/2). Their height curves intersect at a unique real center in (−1,1), within O(m^(7/2)|α(P)−α(Q)|) of zero."
requires: [T-ONE-CROSSING, L-TURN-DISTORTION, T-OPTIMAL-MESH, T-INCREMENT, L-SHIELD, L-END-SPLIT, T-SPLIT-INTERACTION, L-TREE-GERMS]
---

# A polynomial slope difference, even for a tie

[Structure](main-structure.md) · [T-ONE-CROSSING](thm-one-crossing.md) · [L-TURN-DISTORTION](lem-turn-distortion.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-INCREMENT](thm-even-increment.md) · [L-SHIELD](lem-shielding.md) · [L-END-SPLIT](lem-end-split.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-TREE-GERMS](lem-tree-germs.md)

Use the right change $P$ and left change $Q$ of
[T-ONE-CROSSING](thm-one-crossing.md). Suppose they have
$m$ leaves and both $\alpha$ values are within $m^{-5}$
of the best such height. We first work at $x=0$, including
**exactly equal** heights. All constants below are absolute,
for sufficiently large $m$.

## Mesh bounds and a partial opening

Both trees obey
$$
 W(q,r)=1/(qr(q+r)^2)\le C/m^2\quad\text{on leaves},\qquad
 W(q,r)\ge c_0/m^2\quad\text{on splits}.
$$
Indeed in [the optimal mesh proof](thm-optimal-mesh.md)
one uses optimality only to bound the gain of a split above
and the cost of undoing a terminal split below. The same
bounds follow by [T-INCREMENT](thm-even-increment.md)
with the extra $O(m^{-5})$ error. The two ideal inclusions
therefore hold for every full intermediate tree between
the intersection and union. A split varied on the path
satisfies $W\asymp m^{-2}$. Even the tips in partial
steps tend uniformly to the circular tip, by bracketing
the probabilities at fixed tips between the full domains.

Write $\ell=1/(qr)$, $q\le r$ after reflection,
$\theta=q/(q+r)$ and $e$ for the distance of such an
interval to the nearer global end. Then
$$
 \ell^2\theta\asymp m^{-2},\qquad
 \ell(e+\ell)\gg m^{-3/2}.                                  \tag{1}
$$
For the second bound use $\ell\gg m^{-1}$ and $q\ll\sqrt m$.
If $q>1$, its endpoint is at least $1/q$ from either end.
If $q=1$, then $\ell\asymp m^{-2/3}$.

The following two facts hold for any fixed short patches
in the middle of the old semicircle, with horizontal
coordinates in $[0.49,0.51]$ in units of that interval.
The second uses two patches separated by fixed positive
distances from the tips of the relevant cuts.

* The harmonic measure of any such patch of fixed positive
  relative width on the full old arc is $\gg\ell(e+\ell)$.
  The same lower bound holds on its old bank as long as the
  patch is still cut. One can keep just the first exits of
  the fully closed domain with the same radial tip.
* Move the cut, opening a portion containing such a patch
  with fixed relative clearance from both the initial and
  final cut tips. The gain in balanced height is
  $\gg\ell^2\theta$, with all other lower attachments fixed
  and full.

Here are details for the uniformity of these bounds. Use
[the sum over smaller denominators](thm-optimal-mesh.md#a-useful-scale-and-a-sum-over-small-denominators)
with the present $m$ in place of $M$, since all leaf
weights are $O(m^{-2})$. Its subsequent shielding proof
applies to *any* leaf with $W\asymp m^{-2}$, even if not
the largest. At height $\ell$ above the midpoint the
Green function is $\gg\ell(e+\ell)$ and the weighted payoff
for the two targets is $\gg\ell/(e+\ell)$ by
[L-SHIELD](lem-shielding.md). These estimates hold for
the fully closed lower row at any radial tip tending to
the limiting tip. The [Green function hitting argument](thm-even-increment.md#hitting-and-escaping)
gives the first assertion, moving within a fixed-size
rectangle in rescaled coordinates.

For the second assertion keep the old radial tip. The
new payoff on the opened patch is $\gg\theta\ell/(e+\ell)$
by [the small child argument](thm-optimal-mesh.md#a-lower-bound-linear-in-the-smaller-fraction).
Indeed on the patch the distance from the larger child
disk is at least $\theta/5$ in the rescaled coordinates.
The disk tangent from above used in that argument may
have its fixed radius reduced below one tenth of the
clearance from the remaining cut. Place its center along
the normal away from the larger child at radius minus
a sufficiently small constant times $\theta$. It misses
both children and the cut, and connects to the point over
the midpoint by a bounded chain of interior disks. Harnack
inside this disk gives the factor $\theta$. Thus stopping
at the old bank patch gives the product bound. Both individual
gains are nonnegative and the [tip comparison](lem-end-split.md#a-useful-balance-identity)
retains a fixed positive fraction upon balancing. That
comparison applies also with these lower cuts since the tip
neighborhood stays fixed and the probabilities converge
there by bracketing.

## Uniform comparison as the center varies

Keep all full and partial lower attachments fixed for now
and vary $x$ over $[-1/8,1/8]$. The height, turn $c$ and
inverse velocity coefficient $b$ stay in compact positive
ranges as in [L-TREE-GERMS](lem-tree-germs.md#the-marked-family).
For the upper bound on $c$ use the two-leaf upper bank
at the same radial tip. The tip stays in a compact interior
range by the two-leaf and unit disk comparisons, since
the ray probabilities at the solution stay away from zero.
For the lower bound on $c$ use (1) of L-TURN-DISTORTION.
The velocity for fixed lower cuts is
$V_x(t)=b(t^2-1)/(t-c)$ as each stationary cut value
removes its pole. Thus $|V_x'(t)|\ll1$ on $[-1,1]$.
It follows that for two interior turns $k<l$ their
distance $l-k$ is comparable to its value at zero center,
by the mean value theorem and $k'=V_x(k)$, $l'=V_x(l)$.
The same argument applies to $1-k^2$.

A partial opening gain at fixed other attachments is
also comparable at these centers. Write $dY_k>0$ for
the differential from opening at $k$ alone, choosing
the tip to preserve $x$. Its velocity field has the form
$$
 (t^2-1)\left(\frac{B}{t-c}+\frac{A}{t-k}\right).
$$
Evaluating at $Z=x+iy$, multiplying by $(Z-c)/(Z^2-1)$
and taking imaginary parts gives
$$
 dY_k=A\,\frac{y(c-k)|Z^2-1|^2}{|Z-k|^2 B_*},\qquad
 B_*=(c-x)(1-x^2)+(c+x)y^2.                                \tag{2}
$$
Thus $A\asymp dY_k$ and $|B|\ll dY_k$.
If the cut value in the old side chart is $\xi$ and the
map in that chart is $g$, then
$A=|d\xi|/((1-k^2)|g''(k)|)$. When $x$ varies with
$\xi$ fixed, $\partial_x\log|g''(k)|=-2V_x'(k)$ by
the transport equation as in T-SPLIT-INTERACTION.
This proves the claimed comparability, independent of
the cut position, so it also holds for integrated gains.
Moreover $|dc|\ll dY_k$ in a single opening by the
constant term and residue of the field at $c$:
$-3/(c-1)\le D\le0$ by
[the square-root argument](thm-split-interaction.md#a-bound-at-the-radial-turn),
which is independent of balance.

## Integrating the turn inequality

Suppose now that at any $|x|\le1/8$ the heights differ by
at most $m^{-4}$. Use the rectangle of T-ONE-CROSSING.
Follow the level of the **lower** height, trimming a final
part of the higher side's last step. This suffices since
a full step gains $\gg m^{-2}$ by the patch argument at
zero and the comparison just proved. During the trimming
$c$ moves by $O(m^{-4})$.

Take the first opening step of the right change, with
the cut starting at the left endpoint in partition order.
Follow its opening until the tip reaches horizontal
position $0.500$ from the right. This whole portion
is on the level path: even if the right change is trimmed
in this same step, a further patch, say
$[0.491,0.492]$, would still contribute $\gg m^{-2}$
from this position to full opening. Throughout the portion
under consideration the old bank patch $[0.495,0.496]$
lies **between** the two tips in segment order. If the
turns there are $k<l$, the first bound and the bounded
Poisson density at zero center, followed by the uniform
comparison, give
$$
 l-k\gg\ell(e+\ell)\gg m^{-3/2}.
$$

Comparing the residue at $k$ in (2) of T-ONE-CROSSING
to that of the field in the preceding section gives
$$
 K\,dt=\frac{(l-k)B_*}{y|Z^2-1|^2}\,dY_k .
$$
Here $t$ parametrizes the path. Thus by (3) of that
theorem $-dc\gg(l-k)dY_k$. On this same portion
$\int dY_k\gg m^{-2}$. To see this, first compare each
partial gain to the one at zero center with the same
cut positions. There the partial gain in $\log\alpha$
is at least the one when **all** left changes are absent.
This follows by integrating the
[positive mixed derivative](thm-split-interaction.md#sign-and-integration)
on each rectangle of partial steps and taking limits at
the boundaries. Equivalently the difference of the two
log heights with a fixed second attachment and without
it is nondecreasing as the first opens, so its derivative
is nonnegative at interior points. With all left changes
absent, the patch $[0.505,0.506]$ proves the required
lower bound. Integrate first on compact subintervals and
take endpoint limits by monotonicity.

Outside this portion $c$ continues to decrease. Restoring
the trimmed part costs at most $O(m^{-4})$, proving
$$
 c(Q)-c(P)\gg m^{-7/2},\qquad
 Y'_P(x)-Y'_Q(x)\gg m^{-7/2}.                              \tag{3}
$$
For the second inequality use (1) of T-ONE-CROSSING,
the compact parameter ranges, and the $O(m^{-4})$
height difference.

## The real root

At zero $\Delta=|\alpha(P)-\alpha(Q)|\le m^{-5}$.
Move toward the left if $Y_P-Y_Q$ is positive and toward
the right if negative. Until reaching zero the absolute
difference cannot increase by (3). It decreases with
speed at least a constant times $m^{-7/2}$ and hence
vanishes within $O(m^{7/2}\Delta)=o(1)$. If already
equal the root is at zero. Uniqueness on $(-1,1)$ is
[T-ONE-CROSSING](thm-one-crossing.md).

The result locates a real crossing for such a pair.
It gives no lower bound on the distance of this root
from the prescribed center when the root is nonzero.
