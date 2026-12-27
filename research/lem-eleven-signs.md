---
id: L-ELEVEN-SIGNS
status: computer-assisted
statement: "In the five boxes of L-ELEVEN-RANGES, under strict ordering and positivity of the original squared frequencies, the boundary determinant and its frequency derivatives cannot vanish simultaneously outside three indicated small boxes."
requires: [L-ELEVEN-RANGES, T-ODD-TREE, L-BOUNDARY-RANK]
---

# Stationary determinant tests at cap eleven

[Structure](main-structure.md) · [L-ELEVEN-RANGES](lem-eleven-ranges.md) · [T-ODD-TREE](thm-odd-tree.md) · [L-BOUNDARY-RANK](lem-boundary-rank.md)

Here is the integer subdivision certificate used for
[order eleven](thm-eleven.md). It takes no algebraic input
other than the [five rational boxes](lem-eleven-ranges.md#the-boxes).
The stopping rule keeps three small boxes around rank losses.
These receive a separate sign test in the theorem.

## The polynomials

Use $B=2\delta$, $T=B^2$, $u=s^2$, $h_i=u+a_i$.
Take the boundary factors and strict degrees in the following
table from [T-ODD-TREE](thm-odd-tree.md).

| Row | $B_x$ | $B_y$ | $B_z$ | $(k_x,k_y,k_z)$ |
|---:|---|---|---|---|
| 21 | $h_1^2$ | $h_2$ | $s^9h_0$ | $(7,2,2)$ |
| 14 | $h_0^2h_2$ | $h_1$ | $s^{11}$ | $(5,4,2)$ |
| 16 | $h_0^3$ | $h_1^2$ | $s^9$ | $(5,2,4)$ |
| 19 | $h_1^3$ | $h_2$ | $s^9h_0$ | $(5,4,2)$ |
| 15 | $h_0^2h_2$ | $h_1^2$ | $s^9$ | $(5,2,4)$ |

Use the $14$-by-$14$ matrix $M$ with rows indexed by
$s^0,\ldots,s^{13}$ and columns given in three groups by

$$
s^j(s^2-Bs+1)B_x,\qquad s^j(s^2-1)B_y,\qquad -s^jB_z,
\qquad 0\le j\le k_i .
$$

Within each group use increasing $j$. In $\det M$ all powers
of $B$ are even. Replace $B^2$ by $T$ and divide out the
monomial indicated below. In row 21 also replace $a_0$ by
$1/x_0$ and multiply by $x_0^3$. All operations preserve
simultaneous vanishing of the determinant and its derivatives
in the frequency coordinates on their required open range,
by the chain rule. Write $F$ for the resulting polynomial in
the box coordinates, $T$ last.

| Row | Divisor | Degrees separately | Nonzero monomials |
|---:|---|---|---:|
| 21 | $a_1^3$ | $3,11,3,4$ | 446 |
| 14 | $1$ | $11,5,6,3$ | 999 |
| 16 | $a_0^9$ | $9,6,3$ | 127 |
| 19 | $a_1^2$ | $3,13,5,3$ | 622 |
| 15 | $a_0^3$ | $9,6,6,3$ | 510 |

For example these data can be reproduced by polynomial
determinants using subsets of rows. Start with 1 at the
empty set. Append each column in turn. From a set $S$
append an unused row $i$ multiplying its current contribution
by the column entry at $i$ and $(-1)^{\#\{r\in S:r>i\}}$.
Sum at the resulting set. The final contribution is the
determinant by permutation expansion.

## Three small boxes

Divide both the center and radius vectors by $10^5$. Use
closed intervals, with $T$ last.

| Row | Center | Radii |
|---:|---|---|
| 16 | $130108,53453,379860$ | $10,10,10$ |
| 19 | $255219,130108,53453,379860$ | $10,10,200,10$ |
| 15 | $130108,53453,44754,379860$ | $200,10,10,10$ |

## Subdivision rules

Use the tensor Bernstein coefficients $f$ of $F$ on the
current box, at the displayed separate degrees. Use affine
coordinates from zero to one on each side. In one dimension
the basis in degree $n$ is $\binom{n}{j}v^j(1-v)^{n-j}$.
To reproduce $f$ initially, on $[A,C]$ the $j$th coefficient
for the power $x^i$ is

$$
\frac{1}{\binom ni}
\sum_{l=\max(0,i+j-n)}^{\min(i,j)}
\binom jl\binom{n-j}{i-l} A^{i-l}C^l.
$$

This follows by expanding $(A(1-v)+Cv)^i$ and multiplying
by $(1-v+v)^{n-i}$. Apply along each axis. Throughout one may
multiply the whole array by any common positive integer.

A sign test means that **all** entries are strictly positive
or all strictly negative. Test in the following order at each
node, leaving the tree of subdivisions at the first success.

1. **Small box.** Accept for later testing if contained in
   the indicated small box for this row.
2. **Order.** Except in row 21 discard if the upper end
   of some frequency coordinate is at most the lower end
   of the next frequency coordinate.
3. **Value.** Discard if $f$ passes the sign test.
4. **Derivative.** Take first forward differences along each
   frequency axis. Discard if any one of these arrays passes
   the sign test.
5. **Combination.** For each frequency axis of degree $n$ use
   the array with entries
   $$
   j(f_j-f_{j-1})+(n-j)(f_{j+1}-f_j),
   \qquad 0\le j\le n ,
   $$
   with all other indices fixed and zero-multiplier terms
   omitted. Form $A$ with these arrays flattened as rows,
   followed by the flattened $f$. Put
   $$
   v=\operatorname{adj}(AA^\mathsf{T})A\mathbf1 .
   $$
   Discard if $v^\mathsf{T}A$ passes the sign test.

The tests are sufficient because the Bernstein basis is
nonnegative and sums to one. The first differences times
$n$ represent derivatives in the unit coordinates in degree
$n-1$. The displayed arrays elevate them to degree $n$.
The last test therefore uses a linear combination of the
required zeros. No assumption on the rank of $AA^\mathsf{T}$
is necessary. Equivalently compute each entry of $v$ as
the determinant replacing that column of $AA^\mathsf{T}$
by $A\mathbf1$.

If none succeeds, bisect in the axis maximizing
$n\max|f_{j+1}-f_j|$, **including** the last axis $T$,
breaking ties by the earliest axis. Use both closed children.
In each line of the chosen axis start with the degree-$n$
list, record its leftmost and rightmost entries, then replace
the list by successive pairwise averages. Repeat to a singleton,
recording it too. The left records in forward order and right
records in reverse order give the two child lists by binomial
expansion. All arithmetic is rational. For integer lists,
one can instead take sums at each step and multiply the
records at step $l$ by $2^{n-l}$, starting at step zero.

## Arithmetic totals

Start at depth zero. The following table gives the total
visited nodes including internal ones, maximum depth and
counts at the five stopping tests, in order. These instructions
and the boxes give finite replication bounds. Require that
no node at the displayed maximum depth needs another split.

| Row | Nodes | Depth | Small box | Order | Value | Derivative | Combination |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 21 | 41 | 8 | 0 | 0 | 4 | 11 | 6 |
| 14 | 22903 | 30 | 0 | 1740 | 2598 | 2756 | 4358 |
| 16 | 169 | 34 | 3 | 0 | 19 | 22 | 41 |
| 19 | 3287 | 56 | 53 | 0 | 138 | 465 | 988 |
| 15 | 12871 | 60 | 191 | 0 | 639 | 1521 | 4085 |

The sum of the five counts in each row equals half the
node count rounded up. This covers the entire initial boxes,
including their faces. By [L-BOUNDARY-RANK](lem-boundary-rank.md#at-a-maximum)
the sign exclusions apply at every primitive maximum. Only
the three small boxes remain.
