---
id: L-PERIODIC-ROW
status: proved
statement: "For a row of K unit cells with initial denominators t,t in each, satisfying the mesh bounds and monotone by inclusion within a bounded number of blocks, the absolute discrepancies between local flat fluxes and the capacities per period of the individual cells sum to O(t² log(2K)). A single split changes the flux in a different cell j at distance l by O(t⁴/l²)."
requires: [D-FLAT, L-CONTACT-COST, L-FAN-WINDOW, L-END-CURVATURE, L-FLAT-WALLS]
---

# Capacity per unit cell and the error of local periodicity

[Order and accuracy](main-asymptotic.md) · [Structure](main-structure.md) · [D-FLAT](def-flat-capacity.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-FAN-WINDOW](lem-fan-window.md) · [L-END-CURVATURE](lem-end-curvature.md) · [L-FLAT-WALLS](lem-flat-walls.md)

Use a translate of the integer grid. Put an ordinary Farey
tree $P_j$ in each unit cell $[j,j+1]$ of a finite run.
Use the flat height
$$
       Y_P(z)=\operatorname{Im}z-V_P(z)
$$
above the resulting semicircles, with the potential of
[D-FLAT](def-flat-capacity.md), and zero inside their disks.
The same definition by first exit applies to a periodic
row. For the arcs of cell $j$ use the local flux
$$
       e_j(P)=\frac1\pi\int_{\text{arcs of }j}
                  \operatorname{Im}z\,\partial_n Y_P(z)\,|dz| ,
                                                               \tag{1}
$$
where the derivative points into the upper domain.
For an empty cell take zero. Write $C(A)$ for the capacity
of a **finite** row and $c(A)$ for (1) in one cell of the
periodic repetition of a single tree $A$.

## Flux and normalization

For a finite row,
$$
                      C(P)=\sum_j e_j(P).                     \tag{2}
$$
Indeed extend the height by zero below the graph. Its
distributional Laplacian in the upper half-plane is
$\partial_n Y_P$ times arclength on the arcs, by Green's
formula. The upper bound $Y_P\le y=\operatorname{Im}z$
and comparison with the height for a single disk give
$0\le\partial_nY_P\le 2$ on each open arc. This last bound
follows from the single-disk potential. In Green's formula
with the test $y$ one can omit neighborhoods of real
vertices by smooth cutoffs at radii $\delta,2\delta$:
after two derivatives the cost is $O(\delta^2)$ per
vertex from $Y_P\le y$. The outer semicircle contributes
$\pi C(P)$ by the first angular sine coefficient of
$Y_P$, which is $r-C(P)/r$. This proves (2) and shows
$e_j\ll\sum \ell^2$ for the actual arc diameters in $j$.

On the periodic row the horizontal mean of $Y_P$ above
height one is $y-b$ for a constant $b$, since the
difference from $y$ is bounded and has affine mean.
The same calculation on one period gives
$$
                         b=\pi c(A).
$$
In particular for the unsplit cell let $c_\infty=c(A)>0$.
In the [periodic coordinate](lem-end-curvature.md#a-strip-with-a-movable-wall)
for this row, with the verticals at grid lines fixed,
$$
                  g(z)=z-i\pi c_\infty+O(e^{-2\pi y})
                                  \qquad(y\ge1).              \tag{3}
$$
Indeed $\operatorname{Im}g=Y_P$ by bounded harmonic
comparison, and $g-z$ has a removable singularity in the
exponential coordinate at infinity, with purely imaginary
limit by reflection. For any $A$ we have
$$
            c(A)=\lim_{l\to\infty}l^{-1} C(A^l).
$$
To see this, the height on a fixed cell tends to its
periodic value when the distance to both ends tends
to infinity. Use monotonicity and stopping, or compare
in a rectangle where the rows agree. Odd reflection
then gives convergence of derivatives on any open
subarc, and the bound by two gives convergence of (1).
Take averages using (2). In particular $c$ is decreasing
and submodular in the split set, by the corresponding
facts for $C$ on the repeated rows.

## Periodic optimization

For $u>0$ choose a minimizing tree in
$$
    f(u)=\min_A \big(n(A)+u^{-4}c(A)\big),\qquad
    c(u)=c(A),\qquad n(u)=n(A),                               \tag{4}
$$
where $n$ counts leaves. We use the least minimizing
split set, by submodularity. The notation $c(\cdot)$
uses a positive argument for the optimizing value,
a tree argument for a specified cell.
A minimum exists since the count is bounded by testing
one cell. On any compact positive interval the candidate
set can be taken finite. The minimizing split sets
are decreasing with $u$: multiply by $u^4$ and test
union at the lower $u$ and intersection at the higher
one. Thus $c(u)$ is nondecreasing. It equals
$c_\infty$ for sufficiently large $u$.

Use a size parameter $0<t\le C_0$ on a run of cells.
Give each unit cell starting denominators $t,t$, adding
at each insertion. Its **unit** lengths are $t^2$
times lengths in the mesh bounds with weight
$W(p,r)=1/(pr(p+r)^2)$. For $u\asymp t$, (4) satisfies
the mesh bounds
$$
                 W\le C\ \text{on leaves},\qquad
                 W\ge c_0>0\ \text{on splits}.               \tag{5}
$$
For the split bound, a terminal split saves at most
$t^4 W$ even in isolation. Deleting the split in every
copy and taking the limit proves the bound. For a leaf
of maximum $W$, use the [maximal leaf proof](lem-contact-cost.md#uniform-bounds-on-leaves)
in a finite repeated row. It gives a saving at least
$c_1 t^4 W$ for splitting it in any one copy. The same
determinant property holds across the whole run: the
unit grid has ordinary rational endpoints, and in mesh
units separations are multiplied by $t^{-2}$.
Submodularity gives at least the sum of these savings
when refining every copy at once. Take the limit and
use optimality to prove the leaf bound.

For any cells satisfying (5),
$$
 n(P_j)\ll t^{-2},\qquad \sum_{\ell\text{ in }j}\ell^2\ll t^2,
       \qquad \max_{\ell\text{ in }j}\ell\ll t^{4/3},         \tag{6}
$$
and each of the two end lengths is $\asymp t^{4/3}$.
These are the [cell count](lem-fan-window.md)
and the [length bounds](lem-contact-cost.md). Explicitly,
in each dyadic class of smaller mesh denominator
$s\in[t,C]$ there are $O(1+s^2/t^2)$ vertices by
determinant separation. Each can be retained for
$O(s^{-4/3})$ steps by (5); leaves with such an endpoint
have $\ell\ll t^2 s^{-2/3}$ and there are at most two
per vertex. The remaining shorter leaves have
$\ell\ll t^2$ and disjoint bases. At either end apply
both bounds (5) to the last position and the preceding
step. For $t$ bounded below all the claims follow from
bounded depth, including for an unsplit cell. In
particular $c(u)\ll u^2$ as $u\to0$.

## Influence of a different cell

Consider a single split in cell $i$ between rows under
(5), with all other cells unchanged. Then for $j\ne i$,
$$
          0\le e_j(P_{\rm new})-e_j(P_{\rm old})
                   \ll t^4/(i-j)^2.                         \tag{7}
$$
For $|i-j|\ge2$ the bound has an extra factor $t^2$
up to a fixed constant. Also the mass of paths that
lose a hit by the split in $i$ and hit **any** old disk
in $j$ is $O(t^4/(i-j)^2)$ in the
[reversible capacity measure](lem-flat-walls.md#a-finite-reversible-measure).

Here are details of the estimates. Let the old arc
in $i$ have diameter $l$, center $a$, smaller child
fraction $\theta$. We have $\theta l^2\ll t^4$ by (5)
on the old leaf. The drop of the single-obstacle
potential when retaining just the larger child, divided
by $y$, is nonnegative and at most
$$
          C\theta l^2/(|z-a|^2+l^2).                        \tag{8}
$$
Outside the old disk differentiate the single-disk
formula as the diameter decreases from $l$ to
$(1-\theta)l$ with one end fixed. There the distance
to the moving center is comparable to $|z-a|+l$.
Inside the old disk the formula for the new disk
truncated at one gives $O(\theta)$ for the difference.
By stopping at the old disk, (8) bounds the change
of $Y_P$ divided by $y$ as well.

For an arc of diameter $l'$ in $j$ with center $b$,
set $d=|b-a|$. On the arc and in an annulus about $b$
with radii $l'/2,(1+\epsilon_0)l'/2$, the bound in
(8) is $O(t^4/d^2)$ for a small fixed $\epsilon_0>0$.
Indeed even in adjacent cells the distance of $a$
from their common grid line is $\gg t^{4/3}$ by
(6), whereas $l'\ll t^{4/3}$. In particular
$d-l'/2\gg d$ for adjacent cells. At a point of
height $y$ on the target arc take a ball of radius
$c_2 y^2/l'$. For small fixed $c_2$ it stays over
the open base of that disk: the distance to either
end in horizontal projection is at least $y^2/l'$.
On its outer side the change of the height is harmonic,
zero on the arc and $O(yt^4/d^2)$. Reflection in the
arc and the gradient estimate on a smaller ball give
a normal derivative bound $O(l't^4/(y d^2))$. This
argument allows the two disks to be tangent.
Multiplying by $y$ and integrating gives $O(t^4(l')^2/d^2)$.

The same last bound holds for the two-hit mass with
this target disk. By reversal it suffices to charge
the hit on that disk first. Its mass is at most $(l')^2/4$
and the conditional future weight of the lost hit is
bounded by (8), by stopping at this hit as in
[L-FLAT-WALLS](lem-flat-walls.md#shrinking-one-incident-disk).
For nonadjacent cells sum using (6). For adjacent cells
$\sum(l')^2/d^2\ll1$, since $l'\ll t^{4/3}$ and $d\gg
t^{4/3}$, by summing lengths in dyadic distance bands.
This proves (7) and the two-hit bound.

For replacement of an **entire** distant cell at $i$ by
another or by the empty cell, we will also use
$$
         |\Delta e_j|\ll t^4/(i-j)^2\qquad(|i-j|\ge2).
                                                               \tag{9}
$$
Sum the single-disk bound for all arcs of $i$ instead
of (8), and use (6) in both cells. For adjacent cells
use the bound $O(t^2)$ on the flux. All the derivative
estimates also apply on passage to periodic tails by
the same limiting argument as for (2).

## A sum of absolute errors

Suppose now there are $O(K)$ cells with $K\ge1$, satisfying
(5), and in each of a bounded number of consecutive blocks
the split sets are nested in increasing or decreasing
order. Then
$$
         \sum_j |e_j(P)-c(P_j)|\ll t^2\log(2K).              \tag{10}
$$
For fixed $j$ compare to its periodic repetition by
first changing the other cells in its own block and
then changing the exterior, using finite approximations.
If $i$ is in the block, (7) gives cost
$O(t^4 |n(P_i)-n(P_j)|/(i-j)^2)$ by a nested change.
All steps have the mesh bounds by monotonicity of
the weight on descendants. Sum first at a fixed
separation $l$: the absolute count differences sum
to $O(lt^{-2})$ by telescoping and (6).
For cells across a block end there are only $O(l)$
pairs per separation up to $K$ and $O(K)$ beyond.
Use (9) and the adjacent bound to finish (10).

Finally let $a_j$ on a finite run of $O(K)$ cells
satisfy $|a_j-a_i|\le B|j-i|/K$. For a single split
in $i$, (2),(7) give
$$
 \left|\Delta\sum_j a_j e_j-a_i\Delta C\right|
                   \ll B t^4\log(2K)/K .                    \tag{11}
$$
The difference uses no estimate on the change in the
split's own cell. This saves a factor of $K$ in testing
a translation of an ordered run.
