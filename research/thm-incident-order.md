---
id: T-INCIDENT-ORDER
status: proved
statement: "For all large m, at every vertex the incident split sets of all m-leaf trees within m⁻³ of the best squared height form a chain. At an interior vertex a/q with q≤c√m, among those trees the count on each side is fixed by the sum. The two terminal neighboring denominators differ by less than q, except that for q=2 the right one can also exceed the left one by 2."
requires: [L-WALL-CENTER, L-MIDPOINT-SLOPE, T-ONE-STEP, T-LOCAL-ORDER, T-LOCAL-PRICE, L-PRICE-TRANSFER, T-PRICE-DEFECT]
---

# A common order on all splits incident to a vertex

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-WALL-CENTER](lem-wall-center.md) · [L-MIDPOINT-SLOPE](lem-midpoint-slope.md) · [T-ONE-STEP](thm-one-step.md) · [T-LOCAL-ORDER](thm-local-order.md) · [T-LOCAL-PRICE](thm-local-price.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [T-PRICE-DEFECT](thm-price-defect.md)

For a reduced vertex $v$ call a split incident if its
**parent interval** has endpoint $v$. Take all the trees
$\mathcal A_m$ of [T-LOCAL-ORDER](thm-local-order.md),
i.e. with $m$ leaves and $G\ge G_m-m^{-3}$. We prove
that for all sufficiently large $m$, any two of them have
comparable sets of incident splits at **every** vertex.

On just one side this is automatic, since the successive
splits retaining $v$ form a path. Thus only interior vertices
present in both trees need attention. At a supporting price
of [T-PRICE-DEFECT](thm-price-defect.md) let $R\asymp\sqrt m$
be the scale. At $v=a/q$ set $p=q/R$, $N=p^{-4/3}$,
$k_*=(\pi^2 w(v)/24)^{1/3}N$. The terminal coordinates
$k_-,k_+$ are the neighboring denominators divided by $q$,
on left and right respectively. They increase in unit steps
as the path on each side is extended.

## The small denominators determine the allocation

For $q\le c_0 R^{1/3}$ with $c_0>0$ sufficiently small,
put
$$
     2H=k_-+k_+,\qquad d=(k_+-k_-)/2,\qquad
     \sigma=\frac{(\log w)'(v)}{4q^2}.
$$
Let $\bar a$ be the inverse of $a$ modulo $q$ between
one and $q-1$. The two grids are $\mathbb Z+\bar a/q$
on the left and $\mathbb Z-\bar a/q$ on the right, by
the determinant identities. In particular $2H$ is an integer.
We claim the following precise allocation rule,
$$
             d=\text{the point nearest to }\sigma
               \text{ in }\mathbb Z-\bar a/q-H.               \tag{1}
$$
Indeed for $q\ge3$ every midpoint of two consecutive points
of this grid has distance at least $1/(2q)$ from zero, since
$2\bar a/q$ is not integral. By [L-MIDPOINT-SLOPE](lem-midpoint-slope.md)
we have $|\sigma|\le1.97/(4q)$. For $q=2$ the same lemma
gives $0<\sigma<7/16$, while the midpoints are integral
or half-integral. In all cases every such midpoint has
distance at least $c_1/q$ from $\sigma$, with a fixed $c_1>0$.

All trees under consideration have bounded scaled price
excess and the mesh bounds. Both walls have positions
$k_*+o(N)$ by [T-ONE-STEP](thm-one-step.md#exterior-changes-are-smaller-than-a-unit-curvature).
Move the walls at fixed $H$ from the proposed position to
either of its immediate neighbors. These moves are legal
with the original exterior, since all intervening side
intervals are unsplit. For the scaled balanced loss on this
fixed exterior, [L-WALL-CENTER](lem-wall-center.md)
gives a positive increase $\gg1/(qN)$ on either move.
Indeed its error inside the parentheses is $O(\sqrt p)$
and $q\sqrt p\le c_0^{3/2}$. Use the extension of the
**original** tree in that lemma, independent of the proposed
position.

The same lower bound holds for $F=R^4 D$ by
[L-PRICE-TRANSFER](lem-price-transfer.md#a-difference-estimate),
since one step on each side costs $O(R^{-2})$ in transfer
error, and $qN\le R^{4/3}$. Between the proposed and
original positions, including the adjacent tests, the
interpolated $F$ is strictly convex along this line by
[(3) of T-ONE-STEP](thm-one-step.md#a-strict-diagonal-bound).
The proof there uses only $k_\pm=k_*+o(N)$ throughout the
box and the fixed exterior. Thus every further step away
from the proposed position costs at least as much in $F$,
hence still $\gg1/(qN)$ in balanced loss by the same transfer.
If the original position differs, it can be improved at
the same count by more than the allowed scaled error
$m^{-3}/\mu=O(R^{-2})$. This proves (1).

For $q\ge3$ the rule chooses the point nearest zero, so
the two neighboring denominators differ by less than $q$.
For $q=2$ it chooses $0$ or $1/2$ according to the grid,
so the right denominator minus the left is zero or two.
In particular there is no freedom to reflect the unequal
allocation at the middle vertex. As $2H$ increases by one
the two grids for $d$ differ by a half-step. Their nearest
points to $\sigma$ differ by exactly $1/2$ in absolute
value, so one wall increases by one and the other stays
fixed. Iteration proves comparability for any two totals.

## Extending the exact allocation rule to $q\le c\sqrt m$

Take $c_0 R^{1/3}\le q\le c_4 R$ with $c_4$ a small constant.
We show that the allocation (1) holds here as well. First
$d$ is bounded. Indeed use the closest grid point to zero
and a bounded number of steps on either side of it.
By L-WALL-CENTER a step away from zero once $|d|\ge2$
in this bounded range costs $\gg1/N$. The convexity and
transfer argument above excludes any more distant point.
The same reasoning works for the small denominators.

Use the four individual retests $k\mapsto k\pm e_i$ on the
two coordinates. The $J_G$ changes are bounded below by
$-O(m^{-\sigma_0})$ by [T-LOCAL-PRICE](thm-local-price.md)
for $4/9<\sigma_0<118/255$, absorbing the $O(m^{-1})$
near-winner error. This is $o(1/N)$ because
$1/N\gg R^{-8/9}$. The two changes for a given coordinate
sum to $(a_1+o(1))/k_*$ by the Hessian in T-ONE-STEP
and L-PRICE-TRANSFER, where
$$
       a_1-b_1=3,\qquad a_1+b_1=3\pi^2/8 .
$$
The difference between the costs of the two **insertions**
therefore has absolute value at most $(a_1+o(1))/k_*$.

But these two new positions have the **same** total
$2H+1$ and center coordinates $d\pm1/2$. Thus by
L-WALL-CENTER the difference, right insertion minus
left insertion, is
$$
 \frac{2(a_1+b_1)+o(1)}{k_*}
                         \big(d-\sigma+O(\sqrt p)\big),
$$
using $H+1/2=k_*+o(N)$ and $k_*^3=\pi^2 w(v)/(24p^4)$.
Consequently
$$
          |2d-2\sigma|\le\frac12+\frac4{\pi^2}+o(1)<0.91.    \tag{2}
$$
All the errors tend uniformly to zero as $p$ tends to zero
and $m$ increases in this range. Fix $c_4$ sufficiently
small. This proves (1) and hence the same inclusion for
the whole range. For $q\ge3$ it means the final two paths
are initial segments of the joint ordering by increasing
neighboring denominator. For $q=2$ resolve equal
denominators by taking the right step first.

The bound (2) also holds along **any** mesh-bounded rows
of $J_G$ excess $O(R^{-2})$ at interior vertices with
$p\to0$, even at fixed $q$. Indeed in the boundedness
argument the allowed loss is $O(R^{-2})=o(1/N)$, and
the same error suffices in the four individual retests.
Once (2) holds, for any fixed $\rho<1/2-4/\pi^2$ and
$$
       \|2\bar a/q+2\sigma\|_{\mathbb R/\mathbb Z}\le\rho ,
$$
the signed difference $2d$ is forced independently
of the total, for sufficiently small $p$ and large $R$.
All other grid differences are at distance at least
$1-\rho$ from $2\sigma$. This also covers vertices
approaching either end of the whole interval.

## The remaining denominators

If $c_2\le p\le C$ with $C$ fixed, each exclusive incident
split has a parent whose scaled length is bounded. Indeed
its weight is bounded above by that of a leaf of the other
tree containing it. With $p$ in this compact interval,
this bounds the other scaled denominator below. So any two
such midpoints are a bounded scaled distance apart and
[T-LOCAL-ORDER](thm-local-order.md) applies. If $p>C$,
one of the neighbors at the creation of $v$ has denominator
at least $q/2$ since the two sum to $q$. The split lower
weight bound precludes any step on that side for large
enough $C$. This finishes the proof.

The order asserted here may still have opposite orientations
at two distinct vertices. In particular this argument does
not yet compare any two disjoint changes globally.
