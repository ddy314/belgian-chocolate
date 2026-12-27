---
id: L-CONTACT-COST
status: proved
statement: "For the flat cell E(1;a,b) put z=a+b. Its saving over the two separately optimized children is 2(g₁−g₂)z^(−4/3)+O(z^(−1/3)) as z tends to zero, uniformly in a/b. Here g₁=(3/2)(1/2)^(1/3) and g₂=(3/2)(π²/24)^(1/3). The same estimate holds when a root split is imposed."
requires: [D-CELL, D-FLAT, T-OPTIMAL-MESH, L-SHIELD, L-RESPONSE]
---

# The price of joining two long branches

[Order and accuracy](main-asymptotic.md) · [D-CELL](def-cell-energy.md) · [D-FLAT](def-flat-capacity.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [L-SHIELD](lem-shielding.md) · [L-RESPONSE](lem-boundary-response.md)

All lengths in this calculation are in the units of the flat
problem with unit price per leaf. Denominators can be positive
real numbers. A row begins with two denominators $a,b$ at
distance $1/(ab)$. Each new denominator is the sum of the two
old ones. Write $C$ for half-plane capacity and put

$$
E(a,b)=E(1;a,b),\qquad
E^\times(a,b)=\min_{T\ \mathrm{split\ at\ the\ root}}(|T|+C(K_T)).
$$

The two optimizations on opposite sides of the new vertex give
$E(a,z)+E(z,b)$, where $z=a+b$. Their saving upon joining is

$$
D^\times(a,b)=E(a,z)+E(z,b)-E^\times(a,b)\ge0 .
$$

The sign follows by testing the joined problem on the separate
optimizers and using subadditivity. We estimate this difference
even when one outer denominator is arbitrarily small.

## Uniform bounds on leaves

Use $W(p,r)=1/(pr(p+r)^2)$. In any of the flat minima above,

$$
W\le C_0\quad\text{on leaves},\qquad
W\ge c_0\quad\text{on splits except a prescribed root}. \tag{1}
$$

The constants can be chosen uniformly when the capacity has a
multiplier $w$ in a fixed compact subinterval of $(0,\infty)$.
The upper bound on a split gain is immediate. With length $\ell$
and smaller child fraction $\theta\le1/2$, even with no other
obstacles the decrease is at most
$\ell^2(1-(1-\theta)^2)/4\le W$. Adding outside obstacles
only reduces the decrease by submodularity. Apply this to a
terminal split and then use the decrease of $W$ down the tree.

Here are details of the reverse estimate for a leaf maximizing
$W$. Dilate the row, dividing all denominators by the square
root of the dilation factor, so that this maximum becomes one.
If a leaf has smaller denominator $p$, its length is at most
$4^{1/3}p^{-2/3}$. At the chosen leaf the smaller denominator
$q$ satisfies $q\le1$ and $\ell\ge q^{-2/3}$. Distinct
vertices of denominators $p,r$ have distance at least $1/(pr)$.
Indeed give the two initial points homogeneous columns
$(0,a),(1/a,b)$, add the columns at every insertion, and use
the nonzero integer determinant of any two distinct columns.

Let $Y_K(\xi)=\operatorname{Im}\xi-V_K(\xi)$ outside the row.
At height $L\ell$ over the chosen midpoint, for an absolute
large $L$, we have $Y_K\ge L\ell/2$. To see this, call the
chosen endpoint of denominator $q$ the origin. Among the other
leaves take first those with smaller denominator $p<\mu q$.
Their indicated endpoints on $P\le p<2P$ have separation at
least $1/(4P^2)$, distance at least $1/(2Pq)$ from the origin
and multiplicity at most two. Summing inverse squared distances
and multiplying by the squared-length bound gives
$O(q^2 P^{2/3}+P^{8/3})$. The shifts to midpoints and to the
chosen vertical line change these bounds by at most a constant
for sufficiently small fixed $\mu$, by $\ell\ll q^{-2/3}$
and $p<\mu q$. The dyadic sum is $O(\mu^{2/3})$. All remaining
lengths are $O_\mu(\ell)$. By integration over their disjoint
bases the sum of squared lengths divided by squared distances
to the high point is $O_\mu(1/L)$. Now use the single-disk
formula of D-FLAT. This is the flat version of
[the maximal-leaf argument](thm-optimal-mesh.md#a-leaf-on-which-a-split-works-well).

Harnack's inequality gives $Y_K\gg\ell$ at height $\ell$ over
the midpoint. On the central arc with horizontal coordinate
between $0.49$ and $0.51$ in leaf units its inward normal
derivative is bounded below by a positive absolute constant.
Indeed use an exterior tangent disk of radius $\ell/16$ at
each such point, compare on the concentric annulus of radii
$\ell/32,\ell/16$ with a logarithm and use Harnack on the
inner circle. All the chains here lie over the middle of the
leaf. The exit density from $iT$, multiplied by $T$, tends on
this arc to $\partial_{\rm in}Y_K/\pi$. For the logarithmic
Green function this follows from
$T G_{\mathbb H}(iT,\xi)\to2\operatorname{Im}\xi$ by stopping
on $K$, symmetry of the Green function and reflection on the
arc to pass to derivatives. In this limit the finite row is
fixed. After the split, $Y_{K'}\gg\theta\ell$ on that same
arc by the [tangent disk estimate](thm-optimal-mesh.md#a-lower-bound-linear-in-the-smaller-fraction),
using monotonicity at height $\ell$. Stop on the old row.
The capacity decrease is at least a positive constant times
$\theta\ell^2\ge W$ in the dilated units. Scaling back proves
the lower gain bound at the maximizing leaf, hence (1) since
another split costs one.

## Contacts and all the other disks

The next estimates need only the first bound in (1). They
also apply to the physical fixed-tip loss of L-RESPONSE in
lengths multiplied by $R^2$, denominators divided by $R$
and loss multiplied by $R^4$, for vanishing physical mesh.

For two disjoint bases of lengths $l_i,l_j$ and midpoint
distance $d_{ij}$, the saving from counting both hits only once
is at most

$$
C_1 l_i^2 l_j^2/d_{ij}^2 . \tag{2}
$$

If a length is at least $d_{ij}/2$, use the smaller single
cost. Otherwise stop first on either disk. There the potential
of the other divided by the payoff is $O(l_j^2/d_{ij}^2)$
when $j$ is the other disk. Use the single-disk formula for the
flat payoff $y$ and [L-SHIELD](lem-shielding.md#one-obstacle)
for the physical one. Sum the two orders of hits. For the
flat formula one can stop first in a large half-disk with
payoff $y$ on its outer arc and zero on the diameter, and let
the radius tend to infinity before taking the capacity limit.
Indeed the expected final payoff on paths hitting a given
disk is exactly the height at the hit integrated over those
first hits, by bounded stopping. This also justifies the union
bound for any finite collection of pairs in (2). The physical
payoff is already a bounded final boundary datum.

Consider a vertex of denominator $z\le1$. Measure distances
from it. Omit the at most two incident leaves. In a dyadic
range $d\le|\operatorname{mid} I|<2d$ let $M(d)$ be the sum
of squared lengths of the remaining leaves. Then

$$
M(d)\ll
\begin{cases}
z^2d^3,&d\le 1/z,\\
d+(zd)^{4/3},&d\ge1/z .
\end{cases} \tag{3}
$$

In fact the indicated small denominator of each leaf is at
least $1/(4zd)$ by the determinant bound. Every base lies
within distance $4d$. For the first estimate use $l\le p^{-2}$
and total length $O(d)$. For the second, $p\ge1$ costs $O(d)$.
For $P\le p<2P\le2$ use $O(1+dP^2)$ endpoints, each costing
$O(P^{-4/3})$, and sum from $P\asymp1/(zd)$ up to one.

An incident leaf has length $O(z^{-2/3})$ if $z$ is its
smaller denominator. This is always the case for small enough
$z$ by (1), since $W\ge4/(p+r)^4$. With either incident leaf
the total pair bound (2) against nonincident leaves on the
opposite side is $O(z^{-1/3})$, by
$\sum_d M(d)/d^2=O(z)$. The same estimate holds on its own
side, since a nonincident midpoint then lies beyond its far
end and its distance from the incident midpoint is at least
half its distance from the vertex.

Count nonincident pairs across this vertex only inside the
parent interval in which the vertex was created. One side
has length at most $2/z^2$. For $d\le1/z$ the sum of (2)
with larger midpoint distance in this range is
$O(z^4d^4)$ per dyadic scale by (3). From $1/z$ to $2/z^2$
it is $O(1)$ per scale. Beyond that range it is bounded by
$O(z^{-2}(d+(zd)^{4/3})/d^2)$ per scale, summable with total
$O(1)$. Thus the total across the two children, **except for
the incident pair itself**, is

$$
O(z^{-1/3}+\log(2/z))=O(z^{-1/3}). \tag{4}
$$

If $z$ stays in a compact positive range and is the sum of the
parent denominators, the total across both children is $O(1)$.
For this version a parent denominator may tend to zero.
An incident edge from $z$ to such a denominator $p$ cannot
remain a leaf by (1). All incident lengths are therefore bounded.
Use (3) with changed constants on bounded scales and the same
short-side argument on unbounded scales.

## Optimizing the two incident lengths

Suppose $z$ is small. On either branch from the new vertex the
other denominator progresses by additions of $z$. In a minimum
the last such denominator is comparable to $z^{-1/3}$ by (1)
at the leaf and its parent. Indeed it is first bounded away
from zero by the leaf bound, so its predecessor is comparable
to it. Both branches have already split many times. Their
incident lengths $A,B$ are therefore comparable to $z^{-2/3}$.

Stop the two progressions when they first reach $\eta z^{-1/3}$
for a sufficiently small fixed $\eta>0$. These stops precede
all the optimal ends under discussion. In the two remaining
tails every side interval has length $O_\eta(z^{2/3})$ and
must be a leaf by (1). Their squared lengths sum to $O_\eta(1)$
since there are $O(z^{-4/3})$ of them. On a side starting with
other denominator $r_0$ at its stop, the number of further
splits to obtain length $A$ is exactly

$$
\frac{1}{z^2 A}-\frac{r_0}{z}. \tag{5}
$$

Keep the terms independent of $A,B$ in the cost of the
remaining row, separately on each side. This includes the
one initial leaf at each stop. By (2)–(4) and the estimate
on the side intervals, up to $O(z^{-1/3})$ the part to
optimize is

$$
\frac{1}{z^2 A}+\frac{1}{z^2 B}
 +\begin{cases}
 (A^2+B^2)/4 &\text{separately},\\
 C(K_{[-A,0]}\cup K_{[0,B]}) &\text{jointly}.
 \end{cases} \tag{6}
$$

This comparison can be used in both directions. Take the
outer rows of either optimizer, replace just the tails by the
trial lengths for the other problem, and keep the outer rows
unchanged. The bounds on all leaf weights persist with new
absolute constants for lengths comparable to $z^{-2/3}$,
since the side intervals are short. The outer terms cancel
in each test. Thus no assumption about the stability of the
choices farther away is needed.

Write $C(A,B)$ for the second capacity in (6). Submodularity
applied to the two reflected rows gives
$2C(A,B)\ge C(A,A)+C(B,B)$. At equal lengths,

$$
C(A,A)=\pi^2 A^2/24 .
$$

Indeed $\pi A/(2\sin(\pi A/(2\xi)))$ maps the complement of
the two disks in the half-plane to the half-plane by inversion
and the strip map. Its expansion at infinity is
$\xi+\pi^2 A^2/(24\xi)+O(\xi^{-3})$. The difference of height
and its imaginary part is the bounded potential of D-FLAT.
Thus the continuous minima in (6) occur at equal lengths,
and the separate one-side problems have the form
$1/(z^2 A)+d A^2/2$, with $d=1/2$ or $d=\pi^2/24$.

The optimum is $A=d^{-1/3}z^{-2/3}$ and the minimum is
$(3/2)d^{1/3}z^{-4/3}$. Rounding the split counts in (5)
changes each length by $O(z^{2/3})$. The resulting capacity
error is $O(1)$ even in the joint case by comparison with
two equal disks at the smaller and larger rounded lengths.
Taking $\eta$ small enough includes both trials. We conclude

$$
D^\times(a,b)=2(g_1-g_2)z^{-4/3}+O(z^{-1/3}),\qquad
g_1=\frac32(1/2)^{1/3},\qquad
g_2=\frac32(\pi^2/24)^{1/3}. \tag{7}
$$

For small $z$ the root split is compulsory by (1), so the
same formula holds with $E$ in place of $E^\times$.
With multiplier $w$ the two $g_i$ acquire the common factor
$w^{1/3}$, either by scaling the denominators or directly by
(6). All estimates are uniform for $w$ in a fixed compact
positive interval.
