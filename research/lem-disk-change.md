---
id: L-DISK-CHANGE
status: proved
statement: "The balanced loss is D+O(D²) for the fixed-tip loss D. At scale R² on rows satisfying the scaled optimal mesh bounds, a disk incident to a small scaled denominator z, shrunk by a fraction η at that vertex, changes its scaled interaction with all nonincident disks by O(1+ηz^(−1/3)). For two opposite incident disks simultaneous hit changes cost O(η₁η₂z^(−4/3))."
requires: [L-RESPONSE, L-EFFECTIVE-RESPONSE, L-TIP, L-SHIELD, L-CONTACT-COST, L-END-DISK, D-FLAT]
---

# How much of a long disk's interaction changes?

[Order and accuracy](main-asymptotic.md) · [L-RESPONSE](lem-boundary-response.md) · [L-EFFECTIVE-RESPONSE](lem-effective-response.md) · [L-TIP](lem-tip-weights.md) · [L-SHIELD](lem-shielding.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-END-DISK](lem-end-disk.md) · [D-FLAT](def-flat-capacity.md)

Use the circular domain at its balanced tip and its fixed
positive weights from L-TIP. Use scaled lengths $R^2|I|$,
scaled denominators $q/R$ and multiply losses by $R^4$.
Write $F$ for this scaled fixed-tip loss. We use the
nonnegative measure on paths given by $R^4$ times the
final boundary payoff times the original probability.
Thus a hit event has measure $F(K)$ by stopping.

## Second-order error for balancing

In unscaled units, as $D(P)\to0$,

$$
s_\infty-s(P)=D(P)+O(D(P)^2). \tag{1}
$$

Here are the refinements of the
[tip estimate](lem-effective-response.md#rebalancing).
Put $v=|h_P-H|=O(D)$ as there. The change of either of
the two smooth tip probabilities at a common argument a
fixed distance from the tip is $O(v)$. Stop on the exposed
piece in the longer-slit domain. The probability of reaching
it is $O(\sqrt v)$ by the square-root coordinate and the
Poisson kernel on the diameter. For example the whole domain
after opening lies in a right half-plane and the piece maps
to a diameter segment of length $2\sqrt v$.
The payoff after exposure is also $O(\sqrt v)$ by the
uniform reflected expansion. For the banks use one minus
their probability, which vanishes there.

On a fixed small semicircle in the opened coordinates the
horizontal change of arguments adds $O(v)$ by reflection.
The linear coefficient at the opened tip thus changes by
$O(v)$ between the two smooth domains. The difference
between the row and smooth coefficients at a common tip is
$O(D)$ by the same positive harmonic function argument as
in L-EFFECTIVE-RESPONSE. Here the two probability losses at
the common tip are $O(D)$ by the preceding smooth estimate
and the domination of tip changes used there.
Finally each vanishing probability in the opened right
half-disk is odd across the vertical diameter. Its expansion
along the positive real radius has no quadratic term.
The relative error in its linear approximation on the exposed
interval is therefore $O(v)$, since both limiting derivatives
are positive. Thus the [weights in the balance identity](lem-tip-weights.md#the-weights-at-the-tip)
differ from the fixed ones by $O(D)$. Both unscaled individual
losses are $O(D)$, giving (1).

## Notation for the disks

Suppose the row satisfies $W(p,r)=1/(pr(p+r)^2)\le C$
on leaves and $W\ge c>0$ on splits in **scaled**
denominators. All constants below can depend on these
bounds. Let $v$ be a vertex of scaled denominator
$z=q/R\le z_0$ for a sufficiently small fixed $z_0$.
Its incident lengths are comparable to $L=z^{-2/3}$ by
[L-CONTACT-COST](lem-contact-cost.md#optimizing-the-two-incident-lengths).
We also allow changes of those lengths to any others in
fixed comparable ranges. Each incident disk extends in one
direction along the bottom. We write $E_A$ for the event
of hitting the disk of scaled length $A\asymp L$ but never
hitting its nested disk of length $(1-\eta)A$, with the
same endpoint at $v$.

The other disks in each estimate are drawn from a bounded
number of rows satisfying the stated mesh bounds.
For nonincident disks, neither endpoint is $v$. The
[dyadic mass bound](lem-contact-cost.md#contacts-and-all-the-other-disks)
from that vertex applies, so those within midpoint distance
$C_0L$ have total squared lengths $O(z^2 L^3)=O(1)$
for any fixed $C_0$. Take $z_0$ small enough that
$C_0 L\le1/z$ and sum (3) there over dyadic scales.
The sum of squared lengths divided by squared midpoint
distances from $v$ over **all** nonincident disks is $O(z)$.

## A changed hit and another distant hit

For a nonincident disk of length $B$ and scaled midpoint
distance $d>C_0L$ from $v$ we have

$$
\operatorname{mass}(E_A\ \text{and a hit of }B)
             \ll \eta A^2 B^2/d^2. \tag{2}
$$

We detail both orders of hitting. In the following probability
bounds write $a=A/R^2$ and $e$ for the physical distance of
its base to the nearer global end. Hitting the outer disk
from the starting point has probability $O(a(e+a))$ by the
[corner estimate](lem-shielding.md#the-smaller-child-enters-linearly).
From a point of its arc, escaping a distance $a/2$ without
hitting the inner disk or exiting has probability $O(\eta)$.
Indeed the point is within $O(\eta a)$ of the smaller disk,
so use an internally tangent full disk of radius $a/16$ and
compare with the logarithmic potential in the annulus up
to twice its radius. For $\eta$ bounded below use probability
one. At escape the remaining payoff $U$ is at most
$C a/(e+a)$ by the smooth estimates of L-SHIELD. If $e$
is small compared with $a$, simple boundedness suffices.
The same bound applies to separate payoffs since the fixed
weights are positive. In these arguments reaching a portion of
the tangent disk below the real line already requires an exit.

The escape point can be just to the right of $x=1$ in the
logarithmic coordinate. The far-obstacle argument in L-SHIELD
still applies throughout that small corner. Indeed, put
$d=|\zeta-1|$ there. The squared corner chart gives the same
lower bound $U\gg |\operatorname{Im} f|/d^2$ and the same
distance bound to a bottom mark as in (2) of L-SHIELD,
by factoring the difference of squares in the closed quadrant.
For bottom marks away from the corner use compactness. The
upper estimate on the target disk is unchanged. This proves
the required far-obstacle bound also at such an escape point.

If $A$ is hit first, the later hit of $B$ requires this
escape when $C_0$ is large. The disk $B$ stays a distance
comparable to $d$ from $v$ in scaled units. Indeed the
[small-denominator bound](lem-contact-cost.md#contacts-and-all-the-other-disks)
gives smaller denominator $\ge1/(4zd)$ and hence
$B\ll (zd)^{2/3}$ if that denominator is at most one,
while $B\le1$ otherwise. We can therefore ensure $B\le d/4$.
At escape the payoff on paths subsequently hitting $B$
is at most $C(B/d)^2 U$ by L-SHIELD. Multiplication gives
(2) in this order.

For the reverse order we need, at a first hit of $A$, the
upper bound $C\eta a/(e+a)$ on the remaining payoff subject
to missing the inner disk. For an interior vertex $e\gg a$
and escape a fixed multiple of $a$ before a nonzero exit
is necessary. The same annulus argument applies, taking
a smaller fixed radius if needed. At a global end write
$p$ for horizontal distance from $v$ in units of $a$.
On the outer arc the squared distance to the inner center
minus the squared radius is $\eta p$ in these units.
Thus the distance to the inner disk is $O(\eta p)$ for
small $\eta$. Escape a distance $pa/2$ is necessary before
reaching a nonzero label. The same annulus at scale $pa$
gives $O(\eta)$ uniformly. Now from a point of disk $B$
the probability of a subsequent hit of $A$ times the
upper bound $C a/(e+a)$ is $O((A/d)^2 U)$ **at that point**.
This is precisely the [one-obstacle comparison](lem-shielding.md#one-obstacle)
for the weighted payoff, whose proof uses that constant
as its upper bound on the target disk. Multiply by $\eta$
and stop first on $B$, whose cost is $O(B^2)$. This proves
(2) in the second order.


Summing (2) and using the near-disk bound gives

$$
\operatorname{mass}(E_A\ \text{and a nonincident hit})
 \ll 1+\eta L^2 z=1+\eta z^{-1/3}. \tag{3}
$$

For two opposite incident disks of lengths $A,B\asymp L$
at the same interior vertex, we also have

$$
\operatorname{mass}(E_A\cap E_B)\ll\eta_A\eta_B L^2. \tag{4}
$$

In fact after an outer hit on $A$ at horizontal distance
$pa$ from the vertex, one must move at least $pa/2$ to
hit $B$. The scale-$pa$ comparison just proved gives
probability $O(\eta_A)$ of this move without hitting the
inner disk. At the hit on $B$ the expected final payoff
subject to missing its inner disk is $O(\eta_B a/(e+a))$
by comparability of lengths and end distances. Multiply
by the first hit probability as above and sum both orders.

## A local cost with bounded absolute error

For an interior vertex and its two incident disks alone,

$$
F(K_A\cup K_B)=w(v)\,C(A,B)+O(1), \tag{5}
$$

where $C(A,B)$ is the [capacity of the touching pair](lem-contact-cost.md#optimizing-the-two-incident-lengths).
The two-thirds power in the general block approximation can
be improved for this shape. Work in physical coordinates
about $v$, with $e_0=\min(v,1-v)\ge1/q$. Normalize the
smooth marked map $f$ of [L-RESPONSE](lem-boundary-response.md#the-density)
to $J(t)=(f(v+t)-f(v))/f'(v)$, taking the upper half-plane
on the row side. On $|t|\le c_0 e_0$ the corner charts give

$$
J(t)=t+O(t^2/e_0),\qquad 1/J(t)=1/t+O(1/e_0)
$$

with the corresponding inverse estimates, by Taylor expansion
and the inverse function theorem on the scaled disk.
Put $a_0=L/R^2$, so $a_0/e_0\ll z^{1/3}/R$.
The right disk has equation $\operatorname{Re}(1/t)\ge R^2/A$
and the left the analogous negative inequality.
Thus the image pair lies between the original pair multiplied
about zero by $1\pm C a_0/e_0$ for a fixed sufficiently
large $C$. The inverse estimate gives the inner inclusion.
By monotonicity, the height potential of the image is
sandwiched by those of the two homothetic pairs, whose
capacities agree to relative $O(a_0/e_0)$.

The transformed payoff on these disks is
$d(v)\operatorname{Im}(J(t))(1+O(a_0/e_0))$ by Taylor expansion,
where $d(v)$ is the inward derivative of L-RESPONSE. The
original pole in the $J$ plane is at distance bounded below
from zero. The half-plane [far field](def-flat-capacity.md#far-field-and-continuity)
for both bounding height potentials there has relative error $O(a_0)$,
and the Poisson density at zero is exactly $p(v)$ since
$J'(0)=1$. Multiplication gives
$w(v)=\pi p(v)d(v)$. The resulting absolute error after
scaling is $O(L^2 a_0/e_0)=O(1/(Rz))=O(1)$ as claimed.
At a global end the isolated disk costs
$\pi^2 w(v) A^2/48+O(1)$ directly by
[L-END-DISK](lem-end-disk.md),
since $A^3/R^2=O(1)$ there.
