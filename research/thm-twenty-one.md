---
id: T-TWENTY-ONE
status: computer-assisted
statement: "At cap 21 the threshold is δ₂₀* and every relaxed maximum is a preceding even maximum times a common nonzero quasi-stable polynomial of degree at most one, up to scaling and reversal. At cap 22 the unique maximizing ordered tree has corrected word K5 L1 H2 L2 H4 L1 K3 H2 K2 H2 K1 L8 and 0.98148774141431063097<δ₂₂*<0.98148774141431063098."
requires: [T-TREE, T-TREE-FACTORS, L-TREE-BOX, T-EVEN-TWENTY, L-ODD-DISPLACEMENT, T-CANCELLATION-EDGES, L-PHASE-HULL, T-ODD-STRUCTURE, T-LIFT-EQUALITY]
---

# The seventh odd plateau and the next even winner

[Structure](main-structure.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-TREE-BOX](lem-tree-box.md) · [T-EVEN-TWENTY](thm-even-twenty.md) · [L-ODD-DISPLACEMENT](lem-odd-displacement.md) · [T-CANCELLATION-EDGES](thm-cancellation-edges.md) · [L-PHASE-HULL](lem-phase-hull.md) · [T-ODD-STRUCTURE](thm-odd-structure.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Run the [extended check](../docs/RUNNING.md) with
~~~
python3 run.py twenty-one
~~~
All tests use integers or rational numbers. The
[tree calculation](../scripts/tree_centers.py) selects 20 trees.
The [second calculation](../scripts/check_twenty_one.py) checks
a phase inequality on all 23 vertices for each of these trees.
No information about unobserved branches of a numerical solver
is needed. Uniqueness on the ordered tree and on each of its
axes comes from the geometric results cited above.

## The two even levels

Use the zero-based Catalan order of
[T-EVEN-TWENTY](thm-even-twenty.md#generating-the-centers),
with the root edge from $K$ to $L$. At each recursion the
triangle adds one incidence at each of its three vertices.
The program checks the number of distinct words against
$\binom{2M-2}{M-1}/M$ at every size $2\le M\le11$.
The corrections to the outer counts are $+1,+2$ respectively.

Use the [second gap test](lem-tree-box.md#a-second-test-through-82-leaves).
The center coordinates are multiples of $10^{-40}$. The search
starts at $8/5$ and inserts ears into the preceding centers.
The test at a center uses the exact signed ratios $R_i$,
$0<D<0.39$ and $\max_i|R_i-1|\le 10^{-22}$. The relative
gap Jacobian is obtained by logarithmic differentiation,
summing position derivatives through each gap and multiplying
by its length. For $S=10^{29}$ the program checks the inverse
of $\lfloor SJ\rfloor/S$ by multiplication and requires its
maximum row sum norm below 1900. The omitted row sums are at
most $10/S$, giving $\|J^{-1}\|_\infty<2000$.

Write $F=\lfloor10^{14} D\rfloor$ at a center. The exact
$10^{14}D$ lies between $F-100$ and $F+101$. Here smaller
$D=4(1-\delta^2)$ gives the larger threshold.

| Size $M$ | Number | First $(F,i)$ | Largest inverse ceiling | Total updates |
|---:|---:|---|---:|---:|
| 10 | 4862 | $(15155479237576,2291)$ | 45 | 41819 |
| 11 | 16796 | $(14672725381374,7720)$ | 55 | 150135 |

At size 11 the second $F$ is 14742916523514. The last
entry below the preceding winner is $(15154993669443,7679)$
and the first above it is $(15158009309055,7734)$. All
these separations exceed 201. By [T-TREE](thm-tree.md) and
[T-LIFT-EQUALITY](thm-lift-equality.md) row 7720 is the
unique oriented winner at 22. Its corrected word is
$K^5 L H^2 L^2 H^4 L K^3 H^2 K^2 H^2 K L^8$.
The ordered solution of [T-TREE-FACTORS](thm-tree-factors.md)
specifies the exact threshold. The next test also gives
the stated narrow enclosure.

## A common test for the trees and their vertices

In decreasing $t$ order use one position per group and
let $K_0,S_0,R$ be the respective monic products for the
letters $K,H,L$ with the indicated multiplicities. Set
$T=\alpha^2$. Equate the nonleading coefficients to zero in

$$
R-pK_0-(t^2+T)S_0. \tag{1}
$$

On the two winning trees vary the interior positions, $p$
and $T$, fixing the ends $1,-1$. For the vertices at the
preceding level use the exact $T=T_{20}$ from the first tree
and vary one additional position. Either split a group of
size $j$ into $\ell,j-\ell$ for $1\le\ell<j$ or free one
of the two end positions. Include both end losses.
The degree of $R$ is 11 or 12 and equals the system size.

For each ordinary system the program stores centers with
denominator $E=10^{80}$. It multiplies the linear factors
in $Et$ and uses exact division by a factor to differentiate
its product, including the group multiplicity. It checks the
following bounds in the original unscaled variables.

* At the center, gaps and distances of free ends from the
  corresponding endpoint exceed $10^{-20}$. Also
  $1/2<p<20$ and $25+10^{-20}<T<27-10^{-20}$.
* The residual in (1) is at most $10^{-67}$ in maximum norm.
  The maximum row sum norm of the inverse of the Jacobian
  rounded down entrywise to multiples of $1/E$ is below
  $10^6$, by exact multiplication. Thus the actual inverse
  norm is below $2\cdot10^6$ since the perturbation is at
  most $12/E$.

On the unit box the sum of absolute second partials in any
row is below $10^{12}$. Indeed each monic real factor has
coefficient sum norm at most 3, the extra factors $p,t^2+T$
have norms at most 21 and 29, and two derivatives can be
assigned to at most $13^2$ ordered pairs of factors. This
gives the upper bound $13^2(1+21+29)3^{12}<10^{12}$,
also for derivatives involving $T$.

For the two trees use the inverse at the center in a fixed
Newton iteration on the closed box of radius $10^{-55}$.
The central displacement is at most $2\cdot10^{-61}$ and
the derivative norm at most $2\cdot10^{18}10^{-55}$. This
proves existence with strict order. For the second tree
compare $T/(1+T)$ at the two ends of the resulting $T$
interval with the squares of the claimed decimal endpoints.
For an axis keep $T$ fixed at the unknown exact $T_{20}$,
within $10^{-55}$ of its center. The extra residual is at
most $3^{10}10^{-55}$ since $\deg S_0=10$. Use radius
$10^{-40}$ and the inverse computed at the central height.
The central displacement is below $10^{-43}$ and the
derivative norm below $10^{-20}$. Each contraction thus
maps its closed box into itself. All roots retain the
required order and all coefficients retain the required signs.

By [T-CANCELLATION-EDGES](thm-cancellation-edges.md#limiting-vertices)
these ordered solutions give the full-degree limiting
vertices. There is one exception to solving (1) directly.
When the word is a refinement of the preceding winner,
the two slots facing the inserted ear have limiting pairs
obtained by multiplying the old pair by $t-b$, for $b$
equal to the **opposite** endpoint of the old leaf. The
program checks the list identity for all three colors,
adding one mark at $b$ to each old list. It keeps the new
factor throughout. There are 440 ordinary vertices and
20 such limits.

## The phase comparison

By [L-ODD-DISPLACEMENT](lem-odd-displacement.md) it suffices
to consider the 20 rows above the preceding threshold.
Evaluate at the centers, writing $T_0$ for the rational
center of $T_{20}$. For each pair of vertices in a row put

$$
z=R(i\sqrt{T_0}),\quad w=\widetilde R(i\sqrt{T_0}),\quad
U=\operatorname{Re}(z\overline w),\qquad
V=|\operatorname{Im}(z\overline w)|/\sqrt{T_0}.
$$

Writing $z=(a+i\sqrt{T_0}b)/E^{12}$, each factor of the
product updates the numerator by
$(a,b)\mapsto(-xa-ET_0 b,Ea-xb)$ for the stored position
$x$ in units of $1/E$. The program checks
$U-27V>10^{16}$ for every pair, including equal indices.
The following lists give the row indices and the respective
maxima of $\lceil270000V/U\rceil$.

~~~
7720 8160 8146 7678 8356 8370 7456 8776 6853 7692
6087 4931 5085 3772 3707 2979 2841 2003 1800 1872

7725 7739 7414 8272 7683 8972 7680 8314 8286 7679
 957  986  427 1099  868  126  405  266   10  120
~~~

Each factor has modulus below 7 and changes by at most
$2\cdot10^{-40}$ in passing to the true positions and
height. Hence the product changes by less than $10^{-28}$
and $U-27V$ by less than 1, including the change of the
divisor $\sqrt{T_0}>5$. Every tree height $A$ here satisfies
$A\sqrt{T_{20}}<27$ by the two winning boxes. This proves
the strict inequality of [L-PHASE-HULL](lem-phase-hull.md)
on the exact lists. It excludes a primitive maximum even
in a tie. The preceding cap is feasible in the relaxed
problem, so [T-ODD-STRUCTURE](thm-odd-structure.md) gives
both the equality and the complete classification.
