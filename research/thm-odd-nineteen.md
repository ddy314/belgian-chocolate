---
id: T-ODD-NINETEEN
status: computer-assisted
statement: "At each odd order n=9,11,13,15,17,19 one has δₙ*=δₙ₋₁*. Every relaxed maximum is the preceding even maximum times a common nonzero quasi-stable polynomial of degree at most one, up to scaling and reversal."
requires: [T-EVEN-TWENTY, T-TREE-FACTORS, D-FIBERS, L-ODD-DISPLACEMENT, L-MARK-FRONTIER, L-EAR-INSERTION, T-ODD-STRUCTURE]
---

# Six consecutive odd plateaus

[Structure](main-structure.md) · [T-EVEN-TWENTY](thm-even-twenty.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [D-FIBERS](def-three-fibers.md) · [L-ODD-DISPLACEMENT](lem-odd-displacement.md) · [L-MARK-FRONTIER](lem-mark-frontier.md) · [L-EAR-INSERTION](lem-ear-insertion.md) · [T-ODD-STRUCTURE](thm-odd-structure.md)

Write $n=2M-1$ with $5\le M\le10$. We use the
[displacement test](lem-odd-displacement.md). It suffices
to bound the total length of motion of **one** color at a
hypothetical primitive maximum by $47/48$. The maps used
to bound the motion belong to dimensions zero and one at
fixed level. No determinant of a primitive odd triple is
needed. We give the full rational recurrence and checks.

## The surviving trees

Use the zero-based indices and centers of
[T-EVEN-TWENTY](thm-even-twenty.md#generating-the-centers).
Retain just the $M$-leaf rows with smaller
$F=\lfloor10^{12}D\rfloor$ than the first $F$ at $M-1$,
where $D=L(1)/H(1)$ at the center. The two numerical
columns below give the largest retained and smallest
discarded $F$. The preceding first $F$ is strictly between
them with margins greater than $19$ in each case. Thus
these are precisely the trees strictly above the preceding
even maximum, including all possibilities by L-ODD-DISPLACEMENT.

| $M$ | Rows in increasing center $D$ | Last in | First out |
|---:|---|---:|---:|
| 5 | 5, 8, 6, 7 | 232371726643 | 242069597407 |
| 6 | 21, 14, 16, 19, 15 | 201245112222 | 211374987180 |
| 7 | 61, 42, 74, 47, 63, 70, 56, 44, 62, 72 | 185877389194 | 186053658964 |
| 8 | 188, 222, 193, 212, 190, 217, 189 | 171023293524 | 172323661069 |
| 9 | 701, 603, 617, 673, 706, 755, 780, 608, 605, 678, 687, 604 | 162788961694 | 164243348366 |
| 10 | 2291, 2305, 2445, 2033, 2515, 2221, 1991, 2207, 2450, 2296, 2487, 2293, 2501, 2292 | 156548938739 | 156892969293 |

Use color $L$ except for the following $(M,i)$, where
we use $K$.

$$
(5,5),(5,8),(5,6),(7,74),(7,63),(7,62),
(8,193),(8,190),(9,780),(10,2296).
$$

## Which points to evaluate

Number runs $0,\ldots,M$ in **decreasing** $t$, from the
$K$ endpoint $1$ to the $L$ endpoint $-1$. Use the
[corrected multiplicities](thm-tree-factors.md#the-rule)
$j_k$. Write $(k,l)$ for the slot splitting run $k$ into
$l,j_k-l$ in that order. For every run $q$ of the selected
color and each sign $\sigma$ we bound the maximum of
$\sigma t$ there. If $\sigma=+1,q=0$ or $\sigma=-1,q=M$,
take $1$. Otherwise put $k=q$ if $j_q>1$ and $k=q+\sigma$
if $j_q=1$. Use the axis

$$
(k,1)\quad(\sigma=+1),\qquad
(k,j_k-1)\quad(\sigma=-1).
$$

These are exactly the designated slots in
[L-MARK-FRONTIER](lem-mark-frontier.md).
Read the first mark of run $q$ for $+$ and the last for $-$,
then multiply by $\sigma$. In particular the desired mark
can be in a **different** run from the split. Use each
distinct required axis only once per tree.

For the following pairs of runs $q,w$ replace the sum
of their two individual bounds at the indicated sign by
the [edge bound (1)](lem-mark-frontier.md#a-two-mark-bound).
Keep the individual bounds as $U,V$ there. Each entry
$v$ in the last column prescribes the original coordinate $t_q=v/1000$ at the target in $q$, so the
first signed coordinate is $\sigma v/1000$. Use the two
designated slots and take the corresponding target in
$w$ for the second coordinate, again multiplying by $\sigma$.

| $M$ | $i$ | $q$ | $w$ | $\sigma$ | $v$ in order of increasing signed coordinate |
|---:|---:|---:|---:|---:|---|
| 5 | 5 | 0 | 3 | $-$ | $960,920,\ldots,440$ in steps of $-40$ |
| 7 | 61 | 7 | 2 | $+$ | $-640,-440$ |
| 9 | 617 | 4 | 9 | $+$ | $-70$ |
| 10 | 2305 | 1 | 3 | $+$ | $855,890,920$ |
| 10 | 2305 | 5 | 10 | $+$ | $-85,5,100$ |
| 10 | 2305 | 3 | 5 | $-$ | $601,548$ |

For example, at $(7,61)$ the individual upper bounds for
runs $7,2$ are less than $-0.349,0.999$. The two second
coordinates are less than $0.775,0.664$. The sum of upper
marks is at most the largest of $-0.640+0.999$,
$-0.440+0.775$ and $-0.349+0.664$. The lower marks are
at least $-1,0.413$ respectively. These rounded numbers
alone give $0.946<47/48$.

## Producing the points by rational arithmetic

Put $T=\alpha^2$. Use the [three lists](def-three-fibers.md)
with one variable $t_j$ per group, endpoints fixed.
Repeating a group of size $l$ exactly $l$ times in a product,
form the polynomial

$$
\mathcal F(t)=
\prod_L(t-t_j)-p\prod_K(t-t_j)-(t^2+T)\prod_H(t-t_j).
$$

Use all coefficients below the canceling leading term as
a vector $f$, in descending order. For every initial list
set $p=\sum_H t_j-\sum_L t_j$, with repetitions. Take the
interior positions in order and $p$ as variables, with
the modifications below. The systems are square.

At each update form the Jacobian $J$ by ordinary
differentiation of the products. For $N=10^{70}$, solve
exactly and update all variables simultaneously by

$$
S=\lfloor NJ\rfloor,\qquad Sh=\lfloor Nf\rfloor,\qquad
z\leftarrow\lfloor N(z-h)\rfloor/N .
$$

Use floors toward negative infinity. All references to
tree **starting** positions mean $1,(A_j-1)/(A_j+1),-1$
in order with the $10^{-24}$ centers of T-EVEN-TWENTY.

1. For the winner with $M-1$ leaves start at its tree
   positions and append $T$ as a variable, starting at
   $4/D-1$ for its center. Use **two** updates. Use the
   resulting $T$ as a fixed rational for all calculations
   below at this $M$.
2. If the row is obtained from that winner by inserting
   an ear between runs $a,a+1$ of the winner, test for
   the two slots $(a,j_a-1)$ and $(a+2,1)$ of the new
   row. For either of these required axes use
   [L-EAR-INSERTION](lem-ear-insertion.md). Insert two
   entries between the old positions from step 1, both
   equal to the right neighbor for the first slot or
   the left neighbor for the second, in list order.
   This gives the limiting list with the cancellation
   recorded. Equality of ordered corrected counts and
   colors after insertion tests the refinement.
3. For every other required axis duplicate position $k$
   in the new tree's starting list. If $l=1,k\ne0$, move
   the first copy a fraction $\lambda$ of the way toward
   the original position $k-1$. Otherwise move the second
   copy that fraction toward position $k+1$. Start from
   this list and use **sixteen** updates.
4. For each edge sample extend both computed axis lists
   by duplicating the group at the other slot. In these
   two lists interpolate linearly between corresponding
   positions, choosing the interpolation fraction to set
   the target in $q$ to $v/1000$. Keep that target fixed,
   omitting it from the variables, and use **sixteen**
   updates starting at the interpolated list.

In step 3 take $\lambda=1/2$ except for the following
triples $(M,i,k)$.

| $\lambda$ | Exceptions |
|---:|---|
| $3/4$ | $(7,47,4),(10,2033,5)$ |
| $1/4$ | $(7,56,1),(8,222,3),(8,190,4),(9,701,3),(9,706,2),(10,2291,3),(10,2305,3),(10,2296,5)$ |
| $1/8$ | $(7,62,4),(7,72,3),(8,217,3),(9,687,3),(10,2487,4)$ |

## Exact checks and error bounds

For every system in steps 1, 3 and 4 all solves succeed.
The interpolation fractions in step 4 are strictly between
zero and one. At each **final** center, recomputing $S$,
the checks are

$$
\begin{gathered}
\|f\|_\infty<10^{-60},\qquad N\|S^{-1}\|_\infty<10^5,\\
1/2<p<20,\qquad 16<T<30,\qquad
\min_j(t_j-t_{j+1})>10^{-12}.
\end{gathered}
$$

Here the gap test uses distinct groups, including the
fixed endpoints. The norm on matrices is maximum absolute
row sum. For step 1 the gap exceeds $10^{-5}$. Each
check involves only rational operations, including the
inverse test by cofactors. Step 2 uses only the old solution
and does not require strict separation at its cancellation.

These checks certify actual ordered solutions. Indeed the
Jacobian inverse at the center has norm below $2\cdot10^5$
by the geometric series and $\|S/N-J\|_\infty\le11/N$.
On a unit box around any center, with $T$ also allowed to
vary by one, the Jacobian is Lipschitz with constant
$10^{12}$. For instance the three products have coefficient
one-norms bounded in sum by $(1+21+32)3^{11}$. Differentiating
twice costs at most $12^2$ choices of factors, since repeated
roots are written out separately, each differentiated factor
having norm one. This also bounds the sum of the absolute
second partials of any coefficient.

In step 1 apply the fixed inverse iteration
$z\mapsto z-J_{\rm center}^{-1} f(z)$ on radius $10^{-50}$.
Its initial displacement is less than half the radius and
its derivative norm less than $1/2$. This certifies the
winner by [ordered uniqueness](thm-tree-factors.md#why-there-is-exactly-one-solution-above-the-cutoff).
For steps 3 and 4 replace the fixed $T$ by this true value.
The extra residual is at most $3^9\,10^{-50}$ by the $H$
product. On radius $10^{-35}$ the same two contraction
bounds hold with the original center inverse, including
the change in $T$ in the derivative estimate. Thus strict
order and the positive scale persist. These are full-degree
maps with the required slots, so the
[limiting sample argument](lem-mark-frontier.md#limiting-samples)
applies. Uniqueness of the solution of an arbitrary pinned
polynomial system is unnecessary.

## Results

Here are the numbers of ordinary axes, axes supplied by ears
and edge samples, followed by the ceilings of $10^4$ times
the final sums at the rational centers in the tree order
of the first table. Add the two signs after all indicated
pair replacements, using maxima of adjacent sums in the
edge rule.

| $M$ | Ordinary | Ear | Edge | Ceilings |
|---:|---:|---:|---:|---|
| 5 | 5 | 4 | 14 | 9732, 7044, 3257, 2977 |
| 6 | 10 | 7 | 0 | 9409, 8424, 5625, 3503, 838 |
| 7 | 25 | 6 | 2 | 9444, 5306, 7164, 5784, 6967, 5956, 3306, 820, 1053, 772 |
| 8 | 17 | 9 | 0 | 8878, 8798, 9607, 6517, 2095, 815, 636 |
| 9 | 35 | 13 | 1 | 9681, 6747, 9330, 6968, 5895, 4467, 3158, 2937, 1222, 762, 842, 348 |
| 10 | 51 | 12 | 8 | 9038, 8922, 9267, 7391, 5995, 6035, 3474, 4599, 2830, 3295, 1561, 1302, 455, 355 |

Each bound changes by less than $10^{-32}$ when using
the certified solutions, since maxima preserve uniform
errors and there are at most $22$ signed summands.
The largest is therefore at most $0.9732+10^{-32}<47/48$.
This contradicts [L-ODD-DISPLACEMENT](lem-odd-displacement.md)
in every row. Only the nonprimitive maxima remain, proving
both the ties and the asserted classification by
[T-ODD-STRUCTURE](thm-odd-structure.md#the-corrected-specification).

For independent determinant calculations at the first two
orders see [nine](thm-nine.md) and [eleven](thm-eleven.md).
This finite comparison imposes no cutoff on the general
displacement test.

## Independent integer replay

The [replay](../scripts/check_early.py) uses `python3 run.py early`.
It regenerates all trees through ten leaves using the second
[center test](lem-tree-box.md#a-second-test-through-82-leaves).
It applies the same separation test as at
[eleven leaves](thm-twenty-one.md), with $D$ rounded at
$10^{14}$ and margin 201. It rebuilds each indicated slot and
sample above, using the [coefficient system](../scripts/check_twenty_one.py)
with $E=10^{80}$, $16+10^{-20}<T<27-10^{-20}$,
inverse ceiling $10^6$ and center residual at most $10^{-67}$.
The [contraction estimates](thm-twenty-one.md#a-common-test-for-the-trees-and-their-vertices)
apply unchanged. Pinning a position deletes one variable
from a two-gap system and leaves the same coefficient bounds.
The output reproduces every row of the results table.
The last line gives the number of trees above the preceding
level, the three sample counts and the maximum ceiling.
