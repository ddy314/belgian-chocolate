---
id: T-CIRCUIT-SEARCH
status: proved
statement: "At cap n, exact selection including ties costs exp(O(n^(767/768) log(n+1))) elementary integer operations and signs. A separate bit implementation takes 2^O(n) time and polynomial space simultaneously. With n in unary and a rational parameter in binary, strict and relaxed feasibility are in the counting hierarchy."
requires: [T-TREE-CIRCUITS, T-SEARCH, T-POWER, T-FIXED, T-TREE, T-TREE-FACTORS, L-SPLIT-UPPER, T-ODD-EQUALITY, T-COMMON, L-CLOSURE]
---

# Exact search with elementary integer operations

[Fixed orders](main-fixed-order.md) · [T-TREE-CIRCUITS](thm-tree-circuits.md) · [T-SEARCH](thm-tree-search.md) · [T-POWER](thm-power-saving.md) · [T-FIXED](thm-fixed-order.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [T-ODD-EQUALITY](thm-odd-equality.md) · [T-COMMON](thm-common-selector.md) · [L-CLOSURE](lem-closure.md)

Use $n$ as size, as for writing a controller of degree $n$.
The output is a winning algebraic selector and a relaxed
extremizer given by its ordered factors, or the direct
real-algebraic output at bounded exceptional orders.
Three different statements follow from the same comparison.

## Counting additions, subtractions, multiplications and signs

Use the [screen](thm-tree-search.md#the-finite-algorithm)
and [power bound](thm-power-saving.md#error-in-the-finite-search).
At even cap $2m$ generate at most

$$
C_n=\exp(O(n^{767/768}\log(n+1)))
$$

trees, counting repetitions. The bit work of producing
these trees is bounded by the same expression. Keep a
running winner, comparing each challenger to it by
[T-TREE-CIRCUITS](thm-tree-circuits.md). Each comparison
uses polynomial construction work, polynomially many
elementary integer operations and two signs. No tests on
unknown real algebraic inputs are needed. To list all
winners repeat the generation and compare with the final
winner. To avoid duplicates output a tree only from its
first containing ball. Within a ball use the exact deleted
and added sets given by intersection with the center, so
each tree is generated once there.

For odd caps use the [uniform procedure](thm-fixed-order.md#the-exact-selection),
using the [explicit range](lem-split-upper.md#an-effective-range)
if necessary. On a plateau covered by [T-ODD-EQUALITY](thm-odd-equality.md)
the even extremizer works unchanged. The direct
[common selector](thm-common-selector.md) is needed only
at bounded orders. As in T-FIXED, ordinary real elimination
there has a potentially very large absolute cost. All
preliminary bit operations can themselves be implemented
with elementary integer operations on bits. This proves
the $C_n$ **operation count**, including the exact comparison
stage. Allowing a rational decision parameter of $l$ bits
adds at most a polynomial factor in $l+1$.

The integers need not have polynomial bit lengths. For an
unconditional bit bound we give a second implementation
which also controls working storage.

## Polynomial space and singly exponential bit time

The screen is polynomial in time and space. The remaining
trees can be streamed in polynomial space, since a subset
of splits, a distribution of sizes and the forest shapes
in [the generation rule](thm-tree-search.md#counting-the-remaining-ordered-systems)
can each be visited by depth-first traversal. Retain just a
winner and the current comparison, writing the output
separately.

Here is an elementary space bound for the signs. Suppose
a given integer circuit has value $X$ with $|X|<2^B$.
We can use $B=2^{O(n)}$ given in binary with $O(n)$ bits
by [the grid calculation](thm-tree-circuits.md#iterating-the-point-and-the-inverse).
Indeed a polynomial upper bound on the initial grid exponent
and the bit lengths of the initial constants can also be
read from the construction, and subsequent grid exponents
grow by a factor of five per step. With a rational decision
input the bound acquires a polynomial factor in $l+1$.

Put $K=4(B+2)$. For every prime up to $K$ take
its largest power $q$ at most $K$. Their product $M$ is the
least common multiple of $1,\ldots,K$ and exceeds $4|X|$.
Indeed every $\binom Kj$ divides $M$, since in the
factorial valuation formula each power of a prime contributes
at most one after subtraction. Hence $M\ge2^K/(K+1)$.
Also $M\le K^K$.

Stream the prime powers, for example by trial division.
Compute the residues

$$
r_q=\big(X\,(M/q)^{-1}\bmod q\big)\in[0,q)
$$

using only small integers. Evaluate the circuit modulo $q$,
form $M/q$ modulo $q$ by another pass over the powers and
invert by the Euclidean algorithm. All residues zero certify
$X=0$. Otherwise the fractional part of $\sum_q r_q/q$
is $X/M$ for positive $X$ and $1+X/M$ for negative $X$
by the Chinese remainder identity. These lie respectively
below $1/4$ and above $3/4$.

Truncate each summand downward to
$L=4K\operatorname{bits}(K)$ binary fractional places.
The total error is at most $K2^{-L}<1/(2M)$, too small
to cross an integer or to change which half contains
the fractional part. Compute just the first fractional
bit of this sum, working from place $L$ back to place one,
carrying the integer quotient by two to the next column.
The bit at place $j$ of $r_q/q$ is the parity of
$\lfloor 2^j r_q/q\rfloor$, available by reducing
$2^j r_q$ modulo $2q$. Use repeated squaring. Each column
recomputes the residues and the carry never exceeds $K$.
This takes time polynomial in $K$ and the circuit size,
with space polynomial in $\log K$ and the circuit size.
Thus the full search takes $2^{O(n)}$ bit time and
polynomial space simultaneously. The small-modulus passes
are optional and incur exponential work for large $B$.
The elementary operation count above uses the circuits
directly.

## Rational feasibility in the counting hierarchy

This consequence does not require even the screen.
For unary $n$ and rational $0<\delta<1$, at an even cap
guess one ordered tree with $n/2$ leaves, described by
its preorder internal-node and leaf bits. By
[T-TREE](thm-tree.md) strict feasibility is equivalent
to some such value being **larger** than $\delta$.
Relaxed feasibility uses **at least** by
[L-CLOSURE](lem-closure.md). Both comparisons, including
the distinction at equality, use polynomial time with
a PosSLP oracle. Odd caps in the explicit plateau range
reduce to the preceding even cap. For the bounded remaining
orders isolate the fixed algebraic threshold as in T-FIXED.
Comparison with a rational then takes polynomial time in
its bit length, by evaluating a defining square-free
polynomial in an isolating interval.

This puts both decision problems in
$\mathsf{NP}^{\mathsf{PosSLP}}$. By
[Allender et al., Theorem 1.4](../docs/REFERENCES.md#integer-circuits)
the oracle belongs to a fixed level of the counting
hierarchy. One further majority level suffices, since an
existential guess is a majority test after adding a block
of always-accepting paths equal in size to the original
block. Here the counting hierarchy starts from polynomial
time and adds a fixed number of strict-majority polynomial
time oracle levels.

The statement also gives a direct upper bound for questions
about ties. For example, whether there are two different
maximizing ordered trees at a given even cap is in the same
hierarchy. Guess two distinct trees and require that neither
is beaten by **any** third tree. This uses one existential and
one universal block with the same elementary comparison,
hence at most two further majority levels. A direct
padding for the universal test on
$N=2^k$ paths is to add **one** accepting and $N-1$
rejecting paths. Among $2N$ paths strict majority then
means that all $N$ original paths accept. Invalid encodings
are ignored in this test. These are decision bounds. They
give no polynomial bit-time algorithm for the exact threshold.
