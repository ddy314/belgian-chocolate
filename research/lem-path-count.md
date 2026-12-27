---
id: L-PATH-COUNT
status: proved
statement: "In an ordered path graph of D states at positions in [0,1], edges encoding legal leaves of length ≥1/B, suppose all paths with fixed ends, length and exterior encode m-leaf trees within ε=o(m⁻²) of optimal squared height. For B polynomial in m, the number of different trees is at most exp(O((log²(m+1)+(m⁴ε)^(1/3)) log(2mD)))."
requires: [L-INDEPENDENT-CHANGES, D-BALANCE]
---

# Counting trees by the intervals that admit another path

[Fixed orders](main-fixed-order.md) · [L-INDEPENDENT-CHANGES](lem-independent-changes.md) · [D-BALANCE](def-balance.md)

Each state of a finite graph has a position in $[0,1]$.
Directed edges go strictly to the right and represent a
legal [Farey leaf](def-balance.md) between the positions
of their endpoints. Several states may have the same
position. Suppose there are $D$ states and every edge has
physical length at least $1/B$, where $B=m^{O(1)}$.

Fix two states and a path length in edges. Suppose every
such directed path between them completes with the same
fixed outside leaves to an $m$-leaf partition with
$G\ge G_m-\epsilon$, $\epsilon=o(m^{-2})$. We count only
distinct **partitions**, regardless of their path multiplicity.

## Subpaths that can change

Fix one path for each such partition. For each closed
dyadic interval $I\subset[0,1]$ take the consecutive
portion of this path of all edges lying wholly in $I$.
If there are no such edges, do nothing. Otherwise record
its two end states and its edge count as its data.
Call $I$ ambiguous along this path if some other path
with the same data has a different list of leaf intervals.
The other path is entirely inside $I$ since positions
increase. A different state sequence yielding exactly the
same leaves is immaterial.

At a fixed depth $t$, the ambiguous intervals along **one**
path yield independent choices. Indeed each changed portion
can replace the old one in the path, preserving its end
states and edge count. The portions share no edges, and
at any shared endpoint the states are exactly the same.
Every combination still gives an allowed full path, so all
its completed trees obey the same height bound. By
[L-INDEPENDENT-CHANGES](lem-independent-changes.md) the
number of ambiguous intervals there is at most
$$
     \min\{2^t,C(\log(m+1)+m^4\epsilon\,4^{-t})\}.           \tag{1}
$$

There is no ambiguity once $2^{-t}<1/B$. The sum of (1)
along the chosen path over all depths is therefore
$$
                 O\big(\log^2(m+1)+(m^4\epsilon)^{1/3}\big).
                                                               \tag{2}
$$
For the second term split the sum where $2^{3t}$ reaches
$m^4\epsilon$, using just the decreasing bound if it starts
below one.

## A code for each partition

Start with the given data at the root. At a node with
known data the question of ambiguity is determined by
the graph and these data alone. If there is only one
possible leaf list, stop here. Otherwise record how
the path passes the midpoint of $I$.

* If an edge straddles the midpoint, record its two states.
  This edge belongs to neither child.
* If the path touches the midpoint at a state, record that
  state. If the whole path stays strictly on one side,
  record which side.

Record also the edge count on each side, and use a fixed
order for descending to the two nonempty child portions.
This determines all the child data, including when a path
starts or ends at the midpoint. The portions are exactly
the subpaths defined above, since no edge not contained
in a parent interval can lie in one of its children.
A node record uses $O(\log(2mD))$ bits. Decoding needs
no efficiency requirement: with these records one can
recover all the leaves, taking any valid path on each
unambiguous portion.

This proves that the number of different completed
partitions is at most
$$
 \exp\!\left(O\left(
 \big(\log^2(m+1)+(m^4\epsilon)^{1/3}\big)\log(2mD)
                         \right)\right).                    \tag{3}
$$
In particular a graph of quasipolynomial size representing
only $O(m^{-4})$-near winners also describes at most
quasipolynomially many distinct trees. A width bound on
the graph alone would not give this assertion for paths
of length proportional to $m$.
