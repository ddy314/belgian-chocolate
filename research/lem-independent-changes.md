---
id: L-INDEPENDENT-CHANGES
status: proved
statement: "Suppose all combinations of two distinct equal-count choices on each of b disjoint intervals of length L in [0,1] give m-leaf trees within ε=o(m⁻²) of the optimal squared height. Then b=O(log(m+1)+m⁴ ε L²). In a sufficiently separated subfamily, outside O(log m) choices the sum of squares of their one-sided split differences is O(m⁴ ε L²)."
requires: [T-TWO-SPLIT-SIZE, T-OPTIMAL-MESH, T-INCREMENT, T-TREE]
---

# How many independent changes can a near winner have?

[Fixed orders](main-fixed-order.md) · [Structure](main-structure.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-INCREMENT](thm-even-increment.md) · [T-TREE](thm-tree.md)

Write $G(P)=\alpha(P)^2$, $G_m=\max_{|P|=m}G(P)$ and
use split sets for intersections and unions. A **choice**
on an interval $I$ is a pair of different partitions of
the same subinterval $[v,w]\subset I$ into the same number
of legal leaves, to be used with unchanged leaves outside
$[v,w]$. We allow the endpoints of adjoining intervals
to coincide. Suppose there are $b$ choices on intervals of
length $L$ with disjoint interiors, and all $2^b$ combinations
with the specified outside leaves give $m$-leaf trees with
$G\ge G_m-\epsilon$, where $\epsilon=o(m^{-2})$.

For choice $i$, let $h_i\ge1$ be the number of its first
partition's interior vertices missing in the second. It
also counts the opposite difference. These are exactly
the numbers of exclusive splits in the two directions,
since each non-endpoint vertex of a full tree corresponds
to one split at that mediant. Every such split has its
**parent interval** contained in $[v,w]$. If it extended
past an endpoint of $[v,w]$, that endpoint would be strictly
inside the parent interval and would force the split in
both trees by the ancestor rule. This also shows that
either local intersection or local union of the choices is
possible, independently of all other choices.

## Keeping the count unchanged

Consider first a subfamily whose intervals in increasing
order have gaps at least $K L$, for an absolute constant
$K$ to be chosen. Write $J$ for its index set, numbered
in this order. We claim there is $J_0\subset J$ with
$$
 |J\setminus J_0|\le\log_2(m+1),\qquad
              \sum_{i\in J_0}h_i^2\ll m^4\epsilon L^2.       \tag{1}
$$

Choose a subset $J_0$ of maximum cardinality admitting
signs $\sigma_i\in\{1,-1\}$ with
$$
                    \sum_{i\in J_0}\sigma_i h_i=0 .
$$
The empty subset is allowed. On the complement all subset
sums are distinct. A collision, after deleting the common
indices, would enlarge $J_0$. Since $\sum_{i\in J}h_i<m$,
the first bound follows.

Take $P,Q$ using opposite choices precisely on $J_0$ and
the same choices everywhere else. Make two new trees $R,S$.
On $J_0$, use the local union in $R$ and intersection in
$S$ when $\sigma_i=1$. When $\sigma_i=-1$ reverse these
assignments. Keep every common split. Then
$$
 |R|=|S|=m,\qquad R\vee S=P\vee Q,\qquad R\wedge S=P\wedge Q.
                                                               \tag{2}
$$
In particular there is no price error or relaxation of the
cardinality constraint in the comparison.

## Comparing two interaction sums

By [T-INCREMENT](thm-even-increment.md), the
[mesh proof](thm-optimal-mesh.md) applies to $P,Q$.
In fact the allowed error in a single insertion and in
undoing a terminal split is $o(m^{-2})$. All trees between
the intersection and union obey the resulting bounds
since the weight decreases down the tree. Thus we can
apply [T-TWO-SPLIT-SIZE](thm-two-split-size.md) at scale
$\sqrt m$ to **both pairs**, including $R,S$ for which
near optimality is unknown.

In physical units, if $x_e$ is the midpoint of the parent
interval of split $e$, put
$$
 D(U,V)=G(U\vee V)+G(U\wedge V)-G(U)-G(V)
 \asymp m^{-4}\sum_{e\in U\setminus V,\ f\in V\setminus U}
                      |x_e-x_f|^{-2}.                        \tag{3}
$$
For $P,Q$ keep only pairs internal to each choice. This gives
$$
 D(P,Q)\ge c_0 m^{-4} L^{-2}\sum_{i\in J_0} h_i^2 .
$$
For $R,S$ there are **no** internal pairs. Each interval
carries $2h_i$ changes all of one sign. Hence
$$
 D(R,S)\le C_0 m^{-4}(K L)^{-2}
       \sum_{i\ne j\in J_0}\frac{4 h_i h_j}{(i-j)^2}
 \le C_1 m^{-4}(K L)^{-2}\sum_{i\in J_0} h_i^2 ,
$$
using $2h_i h_j\le h_i^2+h_j^2$ and summability. Fix
$K$ large enough that $C_1/K^2\le c_0/2$.
From (2), optimality at the single count $m$, and the two
original deficits,
$$
 2\epsilon\ge G(R)+G(S)-G(P)-G(Q)
             =D(P,Q)-D(R,S).
$$
This proves (1).

Finally color the original intervals by their indices
modulo $\lceil K\rceil+2$ in left-to-right order. Each color
satisfies the gap requirement, and one may fix the other
choices arbitrarily. Summing (1) and using $h_i\ge1$ gives
$$
             b\ll\log(m+1)+m^4\epsilon L^2.                  \tag{4}
$$
In particular a band of width $O(m^{-4})$ permits only
$O(\log m)$ separate binary choices of a common spatial
scale, even when there are many distinct maximizers.
