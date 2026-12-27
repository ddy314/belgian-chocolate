---
id: L-PREFIX-RANK
status: proved
statement: "On an ordered universe of N elements, let a family of equal-size sets have the unique cyclic maximum and minimum property of T-PREFIX-RETURN for each distinct pair. If all prefix count differences have magnitude at most h, its size is at most (1+N(N+1))^(2h). For size-m trees within m⁻⁸ of optimal squared height the family has exp(Oη(m^(94/255+η))) members for every η>0."
requires: [T-PREFIX-RETURN, T-LOCAL-ORDER, T-OPTIMAL-MESH]
---

# Counting a family by the levels of its prefix differences

[Fixed orders](main-fixed-order.md) · [Structure](main-structure.md) · [T-PREFIX-RETURN](thm-prefix-return.md) · [T-LOCAL-ORDER](thm-local-order.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md)

## A matrix of transitions into levels

Consider a family $\mathcal F$ of subsets of
$\{1,\ldots,N\}$ of the same size. For $P,Q\in\mathcal F$
let
$$
 s_i(P)=|P\cap\{1,\ldots,i\}|,\qquad d_i=s_i(P)-s_i(Q).
$$
Assume the cyclic maximum and minimum of $d$ are each
unique for every distinct pair, **after omitting zero
steps** as in T-PREFIX-RETURN. Suppose $|d_i|\le h$
for all pairs and all $i$, where $h$ is an integer.
We claim
$$
                 |\mathcal F|\le (1+N(N+1))^{2h}.           \tag{1}
$$

For $j=1,\ldots,h$ form the matrix $M_j$ with rows
and columns indexed by $\mathcal F$, whose $(P,Q)$
entry counts upward steps ending at level $j$. It has
rank at most $N(N+1)$ over the reals. Indeed each entry
is the sum over $1\le i\le N$, $0\le r\le N$ of
$$
    [\,i\in P,\ s_i(P)=r+j\,]\,[\,i\notin Q,\ s_i(Q)=r\,].
$$
Each term is a column times a row. If the maximum
difference is positive, there is exactly **one** upward
step ending at this maximum since it occurs just once
after deleting zero steps. A negative minimum gives the
same assertion in the transposed matrix. At least one
case holds for any different pair.

Let $\mathbf J$ be the all-ones matrix. The entrywise
product of $\mathbf J-M_j$ and $\mathbf J-M_j^{\,t}$
over $1\le j\le h$ is therefore the identity. Its diagonal
is one since there are no steps there. Entrywise products
have rank at most the product of the ranks, by expanding
in rank-one terms. This proves (1). In particular a bounded
prefix spread gives only polynomially many sets, even if
their symmetric differences can be large.

## Spatial grouping of the trees

Let $\mathcal A$ be all size-$m$ trees within $m^{-8}$
of the optimal $G=\alpha^2$. Order the possible split
positions by the midpoint of their parent intervals,
breaking ties consistently. The [mesh bounds](thm-optimal-mesh.md)
apply as in [T-LOCAL-ORDER](thm-local-order.md).
We need only $N=m^{O(1)}$ potential splits: their integer
denominators $q,r$ satisfy $qr(q+r)^2\ll m^2$.
For any pair of trees the difference word in this order
is identical to the one in mediant order. Indeed all
differences within a leaf of the intersection have the
same sign and both coordinates stay strictly inside that
leaf. Thus [T-PREFIX-RETURN](thm-prefix-return.md) gives
the hypothesis of (1) for large $m$.

Write $x_i\in[0,m]$ for scaled midpoint positions.
By (1) of T-LOCAL-ORDER, for every $\nu>0$,
$$
 \sum_{i\in P\setminus Q,\ j\in Q\setminus P}
            |x_i-x_j|^{-2}\ll_\nu m^{-8/51+\nu}             \tag{2}
$$
for every $P,Q\in\mathcal A$. The change of length units
by a factor bounded above and below is harmless.

Here is an adaptive grouping using (2). It is only for
counting, and does not require access to $\mathcal A$ in
the [enumeration algorithm](thm-prefix-search.md).
Fix an integer $H\ge1$. Start with one class and one
active interval $[0,m]$. At depth $t$ each current class
has some active dyadic intervals of length $m/2^t$,
and the count in each is fixed in this class. Earlier
intervals already frozen also have their counts fixed.
Use half-open intervals with the rightmost endpoint
included at the global end.

Choose one reference $Q$ per current class. For $P$ in
the class, let $h_I$ count $P\setminus Q$ in an active
interval $I$. It also counts $Q\setminus P$ there.
By (2), summing the pairs inside individual intervals,
$$
       \sum_{I\ {\rm active}} h_I^2
                    \ll_\nu m^{2-8/51+\nu}4^{-t}.            \tag{3}
$$
Mark the intervals with $h_I>H$. Record their identities
and the count of $P$ in the left half of each. Group all
$P$ according to this record. Within a resulting subclass
freeze every unmarked interval and use just the halves of
the marked ones as the next active intervals.
Both child counts are now fixed within the subclass.

On any frozen interval, the count of every prefix of
that interval differs from its value for the reference
at freezing by at most $H$. Thus for any two trees of
the resulting class it differs by at most $2H$. Later
reference changes do not affect this fact. Equation
(3) forces termination by depth $O(\log m)$.
At a final class the whole prefix difference also has
magnitude at most $2H$: all the complete intervals before
the current one have equal counts in both trees.
By (1) such a class contains at most $m^{O(H)}$ trees.

The number of marks along any branch at depth $t$ is
bounded by the smaller of $2^t$ and
$C_\nu m^{2-8/51+\nu}4^{-t}/H^2$. Summing these geometric
bounds at their crossover gives
$$
  O_\nu\!\left((m^{2-8/51+\nu}/H^2)^{1/3}\right)
$$
marks throughout the branch. Each takes $O(\log m)$
bits to record, and even recording the number at each
depth costs only $O(\log^2 m)$ further bits. The references
may be fixed separately at each internal class before
coding its children. No reference index is needed in
the records. This bounds the number of final classes.

Use $H=\lceil m^{94/255}\rceil$, since
$5\cdot94/255=2-8/51$. Combining the two bounds and
using $\nu$ sufficiently small for the given $\eta>0$
yields
$$
             \boxed{|\mathcal A|\le
              \exp(O_\eta(m^{94/255+\eta})) .}               \tag{4}
$$
The bound counts all exact ties. It also controls a
neighborhood small enough for the cyclic assertion but
still wide enough to be searched at logarithmic precision.
