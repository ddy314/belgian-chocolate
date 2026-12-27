---
id: T-UNIQUE-ORDERS
status: proved
statement: "For every η>0 and sufficiently large M, at least Ωη(M^(5/7−η)) distinct m∈[M,2M] have a unique maximizing ordered tree at cap 2m, separated from all competitors in squared height by Ω(M⁻⁴). One can find that many orders and solve each exactly in deterministic polynomial bit time in M."
requires: [T-MANY-UNIQUE, L-ARM-VARIATION, L-SLOPE-PACKING, L-RATIO-PRODUCT, L-ARM-RATIOS, L-PRICE-GAP, T-TREE, T-TREE-FACTORS, T-LIFT-EQUALITY]
---

# More exact orders by following several rational vertices

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [T-MANY-UNIQUE](thm-many-unique.md) · [L-ARM-VARIATION](lem-arm-variation.md) · [L-SLOPE-PACKING](lem-slope-packing.md) · [L-RATIO-PRODUCT](lem-ratio-product.md) · [L-ARM-RATIOS](lem-arm-ratios.md) · [L-PRICE-GAP](lem-price-gap.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

We use the very same [polynomial list](thm-many-unique.md#a-polynomial-list)
as for the first branch. A [larger count](thm-window-orders.md)
is obtained using second-order time approximations.
The present proof needs only total variation.
No near coincidences of
transcendental quantities need to be recognized by the
algorithm. The point of following several vertices is
to obtain many changes in their two incident lengths
and to bound how often these changes occur simultaneously.

Use $R=\sqrt M$ and set
$$
 Q=\lfloor R^{1/7}\rfloor,\quad Z=Q/R,\quad N=Z^{-4/3},
 \qquad \Delta=Q^{-6}\log^4(2Q).
$$
Take the time $\tau$, the wall coordinates $k$, the
slopes $\lambda_v$ and the vectors $r_v,D_v$ of
[L-ARM-VARIATION](lem-arm-variation.md). In particular
$Z\asymp Q^{-6}$, $N\asymp Q^8$, $\tau$ ranges over an
interval of length $\asymp N$, consecutive steps in
$\tau$ are $o(\Delta)$ and
$$
 k=\lambda_v\tau\mathbf1+D_v+O(1),\qquad
     \operatorname{Var}D_v\ll NZ\log^2(2/Z)=o(N\Delta).
                                                               \tag{1}
$$
Use a subfamily $\mathcal V$ of
[L-SLOPE-PACKING](lem-slope-packing.md) with at least
$\gg_\epsilon Q^{2-\epsilon}$ vertices for a small
$\epsilon>0$. We track both walls at every such vertex.
The slopes are bounded above and below by positive
constants.

## Removing transitions with large local variation

For each $v$ count a transition by the time of its first
entry, using primes for the next entry. Its step is
$h=k'-k\in\mathbb Z_{\ge0}^2$ by nesting. There are
$\asymp N$ steps with multiplicities $h_1+h_2$, by (1)
and the time range. On any interval of times of length
$T$, possibly a single point, the sum of multiplicities is
$$
                  O(1+T+\nu(I)),
$$
where $\nu$ puts mass $|D'_v-D_v|$ at each transition
time. This follows by telescoping $k$ and using (1) at
the two ends, allowing one time step past the last time.

Discard transition times lying in any interval $I$
with
$$
                  \nu(I)>\Delta(1+|I|).
$$
This loses $o(N)$ steps counted with multiplicity. To see
this, for each discarded time take one offending closed
interval, then select disjoint intervals by decreasing
length, skipping any that meet one already selected.
The triples of the selected intervals cover all discarded
times. The selected sum of $1+|I|$ is at most
$\nu(\mathbb R)/\Delta=o(N)$. When applying the
multiplicity bound to the triples, take the disjoint
components of their union. The number of components and
their total length are $o(N)$, and the total variation
on them is at most $\nu(\mathbb R)$. This proves the loss bound.

Call a remaining transition with $h\ne0$ good at $v$.
Then $|D'_v-D_v|\le\Delta$, $|h|\ll1$, and there are
$\gg N$ good transitions at $v$. Between any two good
times a distance $T$ apart we have
$$
             |D_v(\tau_2)-D_v(\tau_1)|\le\Delta(1+T).        \tag{2}
$$
It is important to retain this bound for **all** time
spans, including unusually short consecutive returns.

## Comparing two changes

At a good transition apply (5) of L-ARM-VARIATION with
$h$ at the start and $-h$ at the next entry. The new
$r_v$ differs by $O(\Delta)$ and the allowed test errors
are $o(\Delta)$. We obtain
$$
 \left|h^t A\left(k-\lambda_v\tau\mathbf1-D_v+
                           \tfrac12 h\right)\right|\ll\Delta.
                                                               \tag{3}
$$
Here $h^t A\mathbf1=3(h_1+h_2)\ge3$.

Take a pair $v,w\in\mathcal V$, possibly identical, and
put $K=Q^2$. Consider simultaneous good transitions in
any time interval of length $K$. At each vertex classify
them by $h$ and by $k_2-k_1$. This gives only a bounded
number of joint classes. Indeed the two wall coordinates
are each in a fixed translate of the integers, and their
difference by (1),(2) varies by $O(1+\Delta K)=O(1)$
among the chosen times. No estimate of its absolute
integer part is needed.

At two different times in the same class, a distance
$T$ apart, the increase of the earlier $k$ to the later
$k$ at $v$ is $B\mathbf1$ for a **positive integer**
$B$. This uses that the earlier good transition increases
at least one coordinate and both are nondecreasing.
At $w$ write the increase as $A_0\mathbf1$.
Subtract (3) at the two times and use (2). It follows that
$$
     |B-\lambda_v T|+|A_0-\lambda_w T|\ll\Delta(1+T).
$$
Thus $B\asymp T$ and
$$
         |\log(\lambda_w/\lambda_v)-\log(A_0/B)|\ll\Delta.  \tag{4}
$$

Let $b_{vw}$ be the minimum of $K$ and the positive
denominators $B\le K$ satisfying (4) with a sufficiently
large fixed implied constant and some positive $A_0$.
In each class time gaps are $\gg b_{vw}$, also when the
actual $B$ exceeds $K$. A time interval of length $K$
has at most $O(1+K/b_{vw})$ simultaneous good transitions.
Covering the full time range, with $N\gg K$, gives
$$
        \#\{\text{simultaneous good transitions}\}
                     \ll N/b_{vw}.                          \tag{5}
$$
By [L-RATIO-PRODUCT](lem-ratio-product.md) applied to
the separated logarithms of the slopes,
$$
     \sum_{v,w\in\mathcal V}b_{vw}^{-1}
          \ll |\mathcal V|^2/K+O_\epsilon(Q^{2+\epsilon})
          \ll_\epsilon Q^{2+\epsilon}.                      \tag{6}
$$

## Distinct counts

Let $a_j$ count vertices with a good change at transition $j$.
By (5),(6),
$$
 \sum_j a_j\gg_\epsilon N Q^{2-\epsilon},\qquad
 \sum_j a_j^2\ll_\epsilon N Q^{2+\epsilon}.
$$
By Cauchy–Schwarz the number of different transitions
with a good change is at least
$$
 c_\epsilon NQ^{2-3\epsilon}
          \gg_\epsilon M^{5/7-3\epsilon/14}.
$$
Choose $\epsilon>0$ small enough for the asserted $\eta$.
Each such transition strictly increases the total count
by nesting. Distinct such transitions give different
returned sizes in $[M,2M]$.
At every one of these sizes [L-PRICE-GAP](lem-price-gap.md)
certifies a unique ordered winner and squared-height gap
$\gg M^{-4}$. The [tree rule](thm-tree.md) and
[ordered factors](thm-tree-factors.md) specify the exact
threshold and controller. By [T-LIFT-EQUALITY](thm-lift-equality.md)
the relaxed triple is unique up to scale and reversal.
The grid is polynomial in $M$ in bit time and we can
simply return all its distinct winning entries in the
indicated range.

## An alternative without the surface counting theorem

One can use the [elementary ratio bound](lem-arm-ratios.md)
instead of L-SLOPE-PACKING and L-RATIO-PRODUCT at a loss
in the exponent. Use $Q=\lfloor R^{10/199}\rfloor$,
$Z=Q/R\asymp Q^{-18.9}$, $\Delta=Z\log^4(2Q)$ and
$K=Q^{5/3}$. Use **all** vertices of L-ARM-RATIOS.
The same argument gives (1)–(5). For $B\le K$, (4)
implies $|B\lambda_w/\lambda_v-A_0|\ll K\Delta
\ll Q^{-86/5}$. Thus (6) becomes $O_\epsilon(Q^{7/3+\epsilon})$.
The count is $\gg_\epsilon NQ^{5/3-\epsilon}$, which
is $\gg M^{27/40}$ on taking $\epsilon=1/1200$.
Neither bound applies automatically to the sizes skipped
at price changes.
