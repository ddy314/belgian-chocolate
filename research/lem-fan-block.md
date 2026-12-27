---
id: L-FAN-BLOCK
status: proved
statement: "For a dyadic run of L nodes on a flat fan with larger denominators comparable to Z, the sum of the regular remainders K₀ has H¹ norm O(L min(Z^(−7/6),Z^(−2))) in log scale and offset. The exponent 7/6 improves to 1 under the comparable-cell bound (1)."
requires: [L-FLAT-REMAINDER, L-FLAT-WALLS, L-CONTACT-COST, L-CELL-TOLL, L-CELL-DISTORTION, D-CELL]
---

# Two first derivatives on a run of a fan

[Order and accuracy](main-asymptotic.md) · [L-FLAT-REMAINDER](lem-flat-remainder.md) · [L-FLAT-WALLS](lem-flat-walls.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-CELL-TOLL](lem-cell-toll.md) · [L-CELL-DISTORTION](lem-cell-distortion.md) · [D-CELL](def-cell-energy.md)

Write $E(p,r)=E(1;p,r)$, $H=E-1$ and
$K_0=J-P+2(g_1-g_2)\omega(p+r)(p+r)^{-4/3}$ as in
L-FLAT-REMAINDER, now showing the two denominators instead
of log scale and angle. The improvement in this lemma assumes
$$
 E(p,r)=\frac{\kappa}{pr}+O(r^{-4/3}),
      \qquad r/2\le p\le r,\quad r\downarrow0 .              \tag{1}
$$
The preliminary version uses no such hypothesis. We will
obtain (1) by applying that version first.

For $L\ge1$ an integer, $Z>0$, $s$ in a fixed bounded interval
and $0\le t\le1$ put
$$
 p=(Z/L)e^s,\qquad r_j=p(j+t),\qquad
 F(s,t)=\sum_{L\le j<2L} K_0(p,r_j).
$$
We prove
$$
 \|F\|_{H^1}\ll
 \begin{cases}
 L Z^{-7/6}& Z\le1\text{ unconditionally},\\
 L Z^{-1}& Z\le1\text{ assuming (1)},\\
 L Z^{-2}& Z\ge1.
 \end{cases}                                                \tag{2}
$$
The estimates include bounded smooth cutoffs in $s$.
All supremum and Lipschitz bounds used below are at most
polynomial in $L,Z+1/Z$. Summing the test and its reflection
in $t=1/2$ gives a periodic Lipschitz function in $t$.

## The count inside a whole fan

Here and below a minimizing count may be either choice at
a tie. Use $0<p\le r\ll1$, and let $n(p,r)$ be such a count.
Set $d=(1/2)^{1/3}$. The two bounds we need are
$$
\begin{aligned}
 n(p,r)&=d p^{-4/3}+O(1/(pr)),\\
 n(p,r)&=d p^{-4/3}+\kappa/(2pr)+O(p^{-1}r^{-2/3})
                                   \quad\text{assuming (1)}. \tag{3}
\end{aligned}
$$
The term $d p^{-4/3}$ is needed even when $p$ is
arbitrarily small compared with $r$.

Follow the branch retaining $p$ to its last leaf, writing
$u=r+jp$ for the successive other denominators. There are
$d p^{-4/3}-r/p+O(p^{-1/3})$ steps by L-FLAT-WALLS.
The side intervals cut off have denominators $(u,u+p)$.
Choose a fixed small $c_0>0$. Past $u=c_0$ each side
interval has boundedly many leaves by the split bound of
L-CONTACT-COST, and there are no subdivisions for $u$
sufficiently large. Hence the **extra** count over one
leaf per step from all these later intervals is $O(1/p)$.

On the side intervals $u<c_0$ sum the excesses of the
actual separate costs over their separate minima. We claim
this sum is at most
$$
 C\sum_{u<c_0} u^{-4/3}\ll p^{-1}r^{-1/3}.                  \tag{4}
$$
Indeed separate them successively, starting at $r$,
keeping the remaining terminal cell as one piece.
The interaction at each separation is bounded by
$O(u^{-4/3})$ by [the contact estimate](lem-contact-cost.md#contacts-and-all-the-other-disks)
including the two incident leaves. Replace these side
intervals by their individual minimizers with the terminal
cell unchanged. In the trial omit all interactions across
these separations for an upper bound. Optimality of the
original row proves (4). This counts any interaction within
the terminal cell only as part of its unchanged cost.

The sum of the side minima is $O(1/(pr))$ by
[L-CELL-DISTORTION](lem-cell-distortion.md#the-thin-ends).
Since capacity is nonnegative this proves the first formula
in (3). For the second, change the leaf price on these
side intervals to $\lambda=1\pm r^{1/3}$. By scaling and
(1) the sum of the minima at this price is
$$
 \kappa\sqrt\lambda\, S+O(p^{-1}r^{-1/3}),\qquad
 S=\sum_{u<c_0}\frac1{u(u+p)}
       =\frac1{pr}+O(1/p).
$$
Indeed the cost at price $\lambda$ is
$\lambda E(\lambda^{1/4}u,\lambda^{1/4}(u+p))$.
Use the actual rows as trials at both prices and (4) at
price one. Subtract and divide by $r^{1/3}$ to obtain
the count $\kappa S/2+O(p^{-1}r^{-2/3})$ there.
Subtracting the baseline one leaf per step on this initial
part changes it by $O(1/p)$. This proves (3). For a
single comparable side cell under (1) the identical two
secants give
$$
 n(u,u+p)=\frac{\kappa}{2u(u+p)}+O(u^{-5/3})
       \quad (p\le u\to0).                                \tag{5}
$$
Without (1) we use $n(u,u+p)\ll u^{-2}$.

## The sum of scale derivatives

On the whole band the size bound and integrated variation
of [L-FLAT-REMAINDER](lem-flat-remainder.md) give
$$
 \|F\|_\infty+\int (|F_s|+|F_t|)\,ds\ll L A(Z),\qquad
 A(Z)=\min(Z^{-1/3},Z^{-4}).
                                                               \tag{6}
$$
In fact the arguments in that lemma are
$\log(p+r_j)$ and $1/(1+j+t)$. A $t$ derivative has
coefficients $O(1/L)$ in its radial and weighted angular
directions.

Let $Z$ be small. The key improvement over estimating
each summand separately is the exact identity
$$
 \sum_{L\le j<2L}J(p,r_j)=
 H(p,r_L)-H(p,r_{2L})-\sum_{L\le j<2L} H(r_j,r_{j+1}).        \tag{7}
$$
For either cell $E$ at a simultaneous log scale change,
$\partial_s E=4(n-E)$ almost everywhere. The two endpoint
counts in (7) have the **same** $d p^{-4/3}$ term by (3),
and under (1) their area terms cancel the sum in (5) since
$$
 \frac1{p r_L}-\frac1{p r_{2L}}=
       \sum_{L\le j<2L}\frac1{r_j r_{j+1}} .
$$
The combination of the $E$ values follows from (7) itself
and $|J|\ll Z^{-4/3}$. Both elementary subtractions in
$K_0$ cost at most $O(L Z^{-4/3})$ in the derivative.
Thus
$$
 |F_s|\ll L Z^{-a},\quad a=2\ \text{or, under (1),}\ a=5/3.
$$
By (3) of L-FLAT-REMAINDER the sum of its nonnegative
$N_1$ terms over the run is at most
$O(|F_s|+L Z^{-1/3})$. The other derivative in that same
estimate therefore gives $|F_t|\ll L Z^{-a}$ too.
This reasoning is at almost every pair $(s,t)$ since
each individual change of coordinates has nonzero Jacobian.


## Larger denominators

When $Z$ is bounded below we have
$|F_s|+|F_t|\ll L$. For the radial derivative first
use (7). The side cells have $O(1)$ cost and count.
The combination of $E$ values is $O(L)$ since the
$J$ values are bounded. The two endpoint counts differ by
$O(L)$ as well. Indeed if $p$ is small and
$r_{2L}\le\eta p^{-1/3}$ as in L-FLAT-WALLS, both counts
are $d p^{-4/3}+O(L)$ by that lemma: all side intervals
of the two cells start at denominators bounded below,
only $O(1/p)=O(L)$ have further splits, and
$r_j/p=O(L)$ at either end. Otherwise $p^{-1/3}\ll Z$
or $p$ is bounded below. The unsplit cost
$1+O(p^{-2}Z^{-2})$ is $O(L)$, since
$L\asymp Z/p$ and $p Z^3\gg1$.

For the $t$ derivative the two end cells of (7) each cost
$O(L+p^{-4/3})$. In the small-$p$ case just considered
this follows by following the $p$ branch to the stated
stop, or to a comparable final denominator, using single
side disks. In all other cases the unsplit estimate suffices.
The relative derivative of each active capacity in $t$
is $O(1/L)$ by the length comparison, because relative
denominator derivatives are $O(1/L)$. Hence (7) costs at
most $O(L)$, since $p^{-4/3}/L\ll L$ in this range.
The clipped elementary terms also have bounded derivatives
per node. This proves the claimed Lipschitz bounds.

Multiplying the supremum derivative estimates by their
$L^1$ bounds in (6) gives for small $Z$ a squared norm
$O(L^2 Z^{-a-1/3})$ and for large $Z$ a squared norm
$O(L^2 Z^{-4})$. The size term itself also satisfies these
bounds. This proves (2).
