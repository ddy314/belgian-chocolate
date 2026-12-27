---
id: T-OPTIMAL-MESH
status: proved
statement: "With W(q,r)=1/(qr(q+r)²), every split of an optimal m-leaf tree has W≥c/m² and every leaf has W≤C/m². Thus a mandatory and an allowed split ideal of linear size enclose every optimizer. Its mesh is Θ(m^(−2/3)), its maximum denominator and depth are Θ(m^(2/3)), and it contains all fractions of denominator at most c′√m."
requires: [L-SHIELD, L-END-SPLIT, T-INCREMENT, T-MARGINAL, L-FLAT-BOUNDS, T-TREE]
---

# Two explicit shapes enclosing all optimal meshes

[Order and accuracy](main-asymptotic.md) · [L-SHIELD](lem-shielding.md) · [L-END-SPLIT](lem-end-split.md) · [T-INCREMENT](thm-even-increment.md) · [T-MARGINAL](thm-increment-limit.md) · [L-FLAT-BOUNDS](lem-flat-bounds.md) · [T-TREE](thm-tree.md)

For a leaf with denominators $q\le r$, allowing reflection, put

$$
\ell=\frac1{qr},\qquad \theta=\frac{q}{q+r},\qquad
W(q,r)=\frac1{qr(q+r)^2}=\ell^2\theta(1-\theta).
$$

Here $W$ is half the [additive split gain](lem-flat-bounds.md#sorting-the-gains).
It decreases strictly on descent. We use it for both a necessary
split and a forbidden split test, up to constant factors. It
need not give the correct order of individual choices.

## A useful scale and a sum over small denominators

For a fine optimal partition put $M^{-2}=\max_{\rm leaves} W$.
Then $M\to\infty$. If a leaf has smaller denominator $p$ and
length $l$, then

$$
p^2 l^3/4\le W\le p^2l^3,\qquad
l\le 4^{1/3} M^{-2/3}p^{-2/3}. \tag{1}
$$

At a maximizing leaf of length $\ell$ and smaller denominator
$q$, the reverse bound $\ell\ge M^{-2/3}q^{-2/3}$ holds too
and $q\le\sqrt M$. Write $v$ for its endpoint of denominator $q$.

For any reduced $v$ of denominator $q$ the following summation
estimate holds. Write $v_I$ for the endpoint of smaller
denominator $p_I$ at leaf $I$. Then for $D\ge1$,

$$
\sum_{p_I\le D,\ v_I\ne v}
  \frac{|I|^2}{|v_I-v|^2}
 \le C M^{-4/3}\big(q^2D^{2/3}+D^{8/3}\big). \tag{2}
$$

Indeed on $P\le p_I<2P$ the distinct fractions are separated
by at least $1/(4P^2)$, have distance at least $1/(2Pq)$
from $v$ and occur at most twice. Summing inverse squared
distances outward on each side gives $O(P^2q^2+P^4)$.
Use (1) and sum dyadically.

## A leaf on which a split works well

Take the maximizing leaf and the point
$\zeta=x_0+iK\ell$ above its midpoint, for a large fixed $K$.
In the [shielding estimate](lem-shielding.md#one-obstacle)
the sum of $|I|^2/|\zeta-\operatorname{mid}I|^2$ can be made
arbitrarily small, uniformly for sufficiently fine partitions.

First take $p_I<\mu q$ with small fixed $\mu>0$. There are
none if $\mu q\le1$. Otherwise $v_I\ne v$, and (2) bounds
the sum with denominators $|v_I-v|^2$ by $O(\mu^{2/3})$.
For small enough $\mu$, each $|I|$ is less than a quarter
of that endpoint distance. Also
$\ell/|v_I-v|\le \ell p_I q\le\mu$ since $\ell\le q^{-2}$.
Thus the same bound up to a constant holds at $\zeta$.
For the other intervals (1) gives $|I|\le C_\mu\ell$.
Take $K\ge2C_\mu$. By disjointness and integration of
$((x-x_0)^2+(K\ell)^2)^{-1}$ the remaining sum is
$O(C_\mu/K)$. Choose $\mu$ first and $K$ next.

It follows from [L-SHIELD](lem-shielding.md) that at this
point both $G_P$ and $U_P$, the Green function and weighted
payoff in the partition domain at its own balanced tip,
are at least half their smooth values. With $e$ the distance
of the leaf to the nearer global end we have

$$
G_P(\zeta)\ge c_K\ell(e+\ell),\qquad
U_P(\zeta)\ge c_K\ell/(e+\ell). \tag{3}
$$

Indeed use the [corner estimates](lem-shielding.md#uniform-estimates-on-the-closed-arc)
at $x_0$ with height at most $2K$ times the distance to the
nearer end. A bounded chain of disks inside the strip above
the leaf transfers these lower bounds to $x_0+i\ell$ by
Harnack, just as in [T-INCREMENT](thm-even-increment.md#hitting-and-escaping).

## A lower bound linear in the smaller fraction

The probability from zero of exiting on a fixed short central
part of the old semicircle is at least $c\ell(e+\ell)$.
Use [the Green function hitting argument](thm-even-increment.md#hitting-and-escaping)
at $x_0+i\ell$. Its proof uses only the Green value in (3)
and a fixed scaled rectangle.

After splitting, the weighted payoff at every such central
point is at least $c\theta\ell/(e+\ell)$. Here is a detailed
way to retain the factor $\theta$ even when it is small.
Rescale the interval to $[0,1]$ with larger child $[0,1-\theta]$.
Restrict the old arc to horizontal coordinates $[0.49,0.51]$.
The distance there to the larger child's disk is at least
$\theta/5$ by the squared-distance formula $\theta x$.
The smaller child's height is at most $1/4$. At a point
$z$ of this central arc let $n$ be the unit direction from
the larger child's center to $z$. Place a disk of radius
$1/16$ with center $z+(1/16-\theta/100)n$. Its distance
from the larger child is at least $\theta/5-\theta/100>0$.
It stays above the smaller child and away from the sides
of the strip since $\operatorname{Im}z>0.49$.

The new centers stay a fixed distance above both child arcs
and away from the strip sides. Harnack chains up and across
to $1/2+i$ have bounded length in units of this clearance.
By monotonicity and (3), at the centers the new weighted payoff
is at least $c\ell/(e+\ell)$. Harnack in each disk from its
center to $z$, at distance $\theta/100$ from the circumference,
gives the asserted lower bound.

Stopping on the old arc gives weighted gain at least
$c\ell^2\theta$. By [the balance formula](lem-end-split.md#a-useful-balance-identity)
the balanced gain is at least a fixed positive fraction of
this since both individual changes are nonnegative and both
limiting weights are positive. It is at most
$s_{m+1}-s_m=O(m^{-2})$. Thus every leaf has $W\le C/m^2$.

## The two ideals

Conversely a terminal split costs at least
$s_m-s_{m-1}\ge c/m^2$ to remove. The resulting coarser
partition still has vanishing mesh. The
[linear upper bound](lem-shielding.md#the-smaller-child-enters-linearly)
forces $W\ge c'/m^2$ for this split and hence for all
ancestors. Enlarge constants for the finitely many small
orders. With the strict decrease of $W$ this proves

$$
\{W>C/m^2\}\subseteq\{\text{splits of }P\}
                 \subseteq\{W\ge c'/m^2\}. \tag{4}
$$

Both outside sets have size $\Theta(m)$ by the
[sorted count](lem-flat-bounds.md). The constants here are
existential. The [finite screening procedure](thm-tree-search.md)
requires no values for them.

Since $W\ge4/(q+r)^4$, all mediants with denominator at most
$c''\sqrt m$ occur. On the other hand
$W\le2/(q+r)^3$, so every denominator is $O(m^{2/3})$.
The depth is bounded by the maximum denominator since the sum
of denominators increases by at least one per step. Equation
(1) with $M\ge c m$ gives mesh $O(m^{-2/3})$.
The [left endpoint law](thm-increment-limit.md#identifying-the-price)
gives matching lower bounds for all three quantities.
