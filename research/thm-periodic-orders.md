---
id: T-PERIODIC-ORDERS
status: proved
statement: "For every η>0 and all sufficiently large M, at least Ωη(M^(3/4−η)) distinct m in [M,2M] have a unique maximizing ordered tree at order 2m with squared-height gap Ω(M⁻⁴). A single deterministic algorithm in polynomial bit time in M prints at least this many exact solutions including their ordinary tree words."
requires: [T-MANY-UNIQUE, T-PERIODIC-WALL, L-SLOPE-PACKING, L-CURVED-CLOCKS, L-PRICE-GAP, T-TREE, T-TREE-FACTORS, T-LIFT-EQUALITY]
---

# Counting distinct optimum sizes by a periodic calculation

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [T-MANY-UNIQUE](thm-many-unique.md) · [T-PERIODIC-WALL](thm-periodic-wall.md) · [L-SLOPE-PACKING](lem-slope-packing.md) · [L-CURVED-CLOCKS](lem-curved-clocks.md) · [L-PRICE-GAP](lem-price-gap.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Use the polynomial list of
[T-MANY-UNIQUE](thm-many-unique.md#a-polynomial-list).
During the count retain all repeated rows of sizes in
$[M,2M]$ and the corresponding prices $\mu$.
The trees are nested in split sets and have
$\mu\asymp M^{-2}$. At each entry use
$R=(\Phi'(s_\infty)/\mu)^{1/4}\asymp\sqrt M$.
The rows have both mesh bounds and $J_G$ excess
$O(M^{-12})$ at their corresponding prices.
Define
$$
 Q=\left\lfloor M^{1/8}\log^{-4}(2M)\right\rfloor,\quad
 n=Q^2,\qquad T=(\sqrt M/Q)^{4/3},\qquad \tau=(R/Q)^{4/3}.
$$
The times range across an interval of length $\asymp T$
inside fixed positive multiples of $T$, by the price
asymptotics and the extreme retained sizes in that
theorem. Consecutive times differ by $O(T M^{-8})$.
Here $n\le\sqrt T$ and
$$
                   T^{-1/2}\log^7(2T)=o(1/n).               \tag{1}
$$

By [L-SLOPE-PACKING](lem-slope-packing.md), for any
$\epsilon>0$ take $\gg_\epsilon n^{1-\epsilon}$ interior
vertices $v$ of denominators in $[Q,2Q]$ with slopes
$$
 \lambda_v=(\pi^2 w(v)/24)^{1/3}(Q/q)^{4/3}
$$
in a fixed compact positive interval at spacing $\gg1/n$.
Write $k$ for the terminal pair at $v$ in a row. With
$\Theta,\sigma,A$ as in [T-PERIODIC-WALL](thm-periodic-wall.md),
the target there is
$$
 r=\Theta(\lambda_v\tau)\mathbf1+(-\sigma,\sigma)^t,
                      \qquad k-r=O(1).                      \tag{2}
$$
Thus the change of $k$ across this list has both entries
$\asymp T$, and each transition changes them by a bounded
nonnegative integer vector. Each vertex therefore makes
$\asymp T$ nonzero transitions.

## Necessary conditions for a transition

Fix a vertex. Classify its nonzero transitions by the
vector $h=k'-k$ and the value of $k_+-k_-$ at the
starting row. The latter lies in a fixed translate of
the integers and is bounded by (2), giving a bounded
number of classes on the **whole list**.
Apply the quadratic test (1) of T-PERIODIC-WALL to
$h$ in the starting row, and to $-h$ at the next row.
Optimality up to the stated excess and (1) here yield
$$
       h^t A(k+\tfrac12 h-r)=o(1/n).
$$
In fact the target itself moved by $O(TM^{-8})=o(1/n)$.
Since $h^t A\mathbf1=3(h_-+h_+)\ge3$, in each class
there is a constant $u$ such that every such starting
time satisfies
$$
                    |\Theta(\lambda_v\tau)-j-u|\le 1/n      \tag{3}
$$
for an integer $j$ strictly increasing within the class.
Indeed the starting $k$'s differ by integer multiples of
$\mathbf1$, and between any two occurrences the first
nonzero transition and nesting force a positive multiple.

## The second moment

Write $a_i$ for the number of our selected vertices making
a nonzero transition at list step $i$. We have
$$
         \sum_i a_i\gg_\epsilon n^{1-\epsilon}T,\qquad
         \sum_i a_i^2\ll nT .                                \tag{4}
$$
For the second sum take any ordered pair of vertices with
slopes $\lambda,\mu_1$, and fix one class for each.
By (3) at a simultaneous step with class shifts $u,v$,
$$
 \left\|\Theta((\mu_1/\lambda)\Theta^{-1}(j+u))-v\right\|
                                  \ll 1/n .
$$
The inverse is on the increasing tail and both derivatives
are bounded there. The same $j$ cannot occur twice.
Apply [L-CURVED-CLOCKS](lem-curved-clocks.md) for these
boundedly many choices of shifts. This proves (4).

Each step counted by $a_i>0$ strictly increases the
size and so gives a distinct size. Cauchy–Schwarz gives
at least
$$
           \gg_\epsilon n^{1-2\epsilon}T
                          \gg_\eta M^{3/4-\eta}
$$
such sizes, taking $\epsilon$ sufficiently small in
terms of $\eta$. The same algorithm works for all
$\eta$ since these parameters are used only in counting.
[L-PRICE-GAP](lem-price-gap.md) gives the squared-height
gap and exact uniqueness at every returned size. With
duplicates removed, each returned tree word and the
[ordered polynomial equations](thm-tree-factors.md)
give the exact optimum by [T-TREE](thm-tree.md),
unique up to scaling and reversal in the relaxed class
by [T-LIFT-EQUALITY](thm-lift-equality.md). The computation
of the list never needs the integrals defining $\Theta$.

This count does not assert a positive proportion of all
sizes, nor does it assume a continuous range of sizes at
any one price.
