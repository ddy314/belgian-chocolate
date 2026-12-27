---
id: T-WINDOW-ORDERS
status: proved
statement: "For every η>0 and sufficiently large M, at least Ωη(M^(11/15−η)) distinct m∈[M,2M] have a unique ordered optimum at cap 2m, with squared-height gap Ω(M⁻⁴). A single deterministic polynomial-bit procedure in M prints at least that many exact solutions including their ordinary tree words."
requires: [T-MANY-UNIQUE, L-ARM-VARIATION, L-SLOPE-PACKING, L-FAN-TRANSPORT, L-WINDOW-QUADRATIC, L-RATIO-LATTICE, L-PRICE-GAP, T-TREE, T-TREE-FACTORS, T-LIFT-EQUALITY]
---

# Distinct optimal orders from short price windows

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [T-MANY-UNIQUE](thm-many-unique.md) · [L-ARM-VARIATION](lem-arm-variation.md) · [L-SLOPE-PACKING](lem-slope-packing.md) · [L-FAN-TRANSPORT](lem-fan-transport.md) · [L-WINDOW-QUADRATIC](lem-window-quadratic.md) · [L-RATIO-LATTICE](lem-ratio-lattice.md) · [L-PRICE-GAP](lem-price-gap.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Use the same [polynomial list](thm-many-unique.md#a-polynomial-list)
as in the [variation-only bound](thm-unique-orders.md).
The extra work is in proving how many distinct entries
the list has. The algorithm need not construct the windows,
the packing or the approximations to the slopes.

Use $4/9<\nu<1/2$, $Q,Z,N,n$ and the windows of
[L-FAN-TRANSPORT](lem-fan-transport.md). By
[L-SLOPE-PACKING](lem-slope-packing.md) choose a set
$\mathcal V$ of vertices with
$$
 |\mathcal V|\gg_\epsilon n^{1-\epsilon},\quad
 \lambda_v\asymp1,\qquad
 |\log\lambda_v-\log\lambda_w|\ge 1/n\quad(v\ne w).
$$
The symbol $n=Q^2$ is a counting parameter in this proof.
Assign a transition to the window of its starting time
using half-open intervals.

## Changes in one window

For each $v$ use its good windows from
[L-WINDOW-QUADRATIC](lem-window-quadratic.md).
At all their grid entries, including the one beyond,
put $t=\tau-\tau_0$, with common $\tau_0$ the first
grid time of this window. The preferred pair is
$$
 r_v(\tau)=r_v(\tau_0)+(\lambda_v\mathbf1+d_v)t
                          +e_v t^2+o(1/n),\qquad
 |d_v|+N|e_v|\ll Z\log^3(2/Z).
$$
The correction to the common linear part varies by
$O(n^2 Z\log^3(2/Z))+o(1/n)=o(1)$ throughout the window
since $\nu<1/2$. Consecutive preferred pairs differ by
$o(1/n)$ by the time steps of L-ARM-VARIATION.
The actual pairs $k$ are nondecreasing and within $O(1)$
of $r_v$. Hence each step $H=k'-k$ is a bounded nonnegative
integer vector, and there are $\asymp n^2$ nonzero steps
at $v$ in a good window by its length. There are
$\asymp N/n^2$ such windows for each vertex.

Classify nonzero steps by $H$ and by $k_2-k_1$ at their
start. Only boundedly many classes occur per vertex and
good window, since the difference lies in a fixed translate
of the integers and varies by $O(1)$ there. Apply
[(5) of L-ARM-VARIATION](lem-arm-variation.md#quadratic-tests)
with $H$ and then $-H$ at the next entry. Its error is
$o(1/n)$. Thus at a time of this class
$$
              H^t A(k+\tfrac12H-r_v(\tau))=o(1/n).
$$
Here $H^t A\mathbf1=3(H_1+H_2)\ge3$.
Subtracting two instances at times $t_1\le t$ gives
$$
 B=x_v(t-t_1)+b_v(t^2-t_1^2)+o(1/n),\quad
 x_v=\lambda_v+\frac{H^t A d_v}{H^t A\mathbf1},
 \qquad b_v=\frac{H^t A e_v}{H^t A\mathbf1},               \tag{1}
$$
where the actual change of $k$ is $B\mathbf1$.
At successive times in the class $B$ is strictly increasing
relative to the first time, by nesting and the first
nonzero step. For any fixed $H$ the $x_v$ have log spacing
at least $1/(2n)$ for large $M$, since
$Z\log^3(2/Z)=o(1/n)$. They are independent of the other
class label.

## Simultaneous changes

Fix a window and two step vectors. For a pair $v,w$ good
there, fix one joint class of simultaneous changes. Use
$t_1$ for its first time. At $v$ take (1), and at $w$
write $A_0,y_w,b_w$ for the corresponding integer, slope
and quadratic coefficient. Put $\xi=y_w/x_v$. Then
$$
 A_0=\xi B+(b_w-\xi b_v)(t^2-t_1^2)+o(1/n).
$$
In the quadratic term we may replace $t$ by
$t_1+B/x_v$. Indeed $|b_v|,|b_w|\ll D$ with
$D=Z\log^3(2/Z)/N$. The extra error is
$O(D n^2(Dn^4+1/n))=o(1/n)$ since $D=o(n^{-4})$.
Consequently
$$
 \left|A_0-\xi B-\lambda(B+u)^2-v_0\right|\le 1/n
$$
for large $M$, with $|\lambda|\ll n^{-4}$,
$|u|\ll n^2$ and $0\le B\ll n^2$. These shifts and
the curvature may depend on the joint class. List the
boundedly many possible difference labels at each vertex
in order, treating missing labels as empty classes.
For fixed label indices and step vectors apply
[L-RATIO-LATTICE](lem-ratio-lattice.md) to the two slope
sets, using arbitrary shifts for empty classes. The bound
on the number of simultaneous changes summed over all
ordered vertex pairs, including the diagonal, is
$O_\epsilon(n^{3+\epsilon})$ in one window.

Let $a_j$ count the vertices making a nonzero change
at transition $j$ in a window good for that vertex.
We have proved
$$
           \sum_j a_j\gg_\epsilon N n^{1-\epsilon},\qquad
           \sum_j a_j^2\ll_\epsilon N n^{1+\epsilon}.
$$
Hence at least $\gg_\epsilon N n^{1-3\epsilon}$ transitions
strictly increase the tree size. They give distinct sizes
in $[M,2M]$, and
$$
 N n^{1-3\epsilon}\asymp M^{(4/3+\nu-3\epsilon\nu)/(2+\nu)}.
$$
Take $\nu$ sufficiently close to $1/2$ and $\epsilon$
sufficiently small. The limiting exponent is $11/15$.

At each size [L-PRICE-GAP](lem-price-gap.md) gives uniqueness
and the stated squared-height gap. The algorithm returns
all distinct list sizes in the range with their tree words
and [exact ordered systems](thm-tree-factors.md), giving
the threshold by [T-TREE](thm-tree.md) and uniqueness
of the relaxed triple up to scale and reversal by
[T-LIFT-EQUALITY](thm-lift-equality.md). This is a lower
bound on the number of solved orders. It gives no control
over which intermediate sizes have multiple optima.
