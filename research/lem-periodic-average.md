---
id: L-PERIODIC-AVERAGE
status: proved
statement: "On an inverted wing at an interior vertex of a mesh-bounded row of J_G excess O(R⁻²), sum the normalized local flux against a smooth weight supported on positions j≍K with t=pK bounded. Replacing the flux by the periodic optimum at argument βj/(1−Bj²)^(1/2) and the sum by an integral costs O(t² log⁶(2K)), where β,B are as in L-CELL-FIELD. The corresponding count error is O(t⁻² log⁶(2K))."
requires: [L-CELL-FIELD, L-PERIODIC-ROW, T-INCIDENT-ORDER, L-ARM-PRECISION, T-FAN-INTERLACE, L-PRICE-TRANSFER]
---

# The weak derivative obtained by shifting an ordered wing

[Structure](main-structure.md) · [L-CELL-FIELD](lem-cell-field.md) · [L-PERIODIC-ROW](lem-periodic-row.md) · [T-INCIDENT-ORDER](thm-incident-order.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [T-FAN-INTERLACE](thm-fan-interlace.md) · [L-PRICE-TRANSFER](lem-price-transfer.md)

Take an interior vertex $v$ with $p=q/R$ sufficiently small.
The original row has the mesh bounds and $J_G$ excess
$O(R^{-2})$ at this scale. By [the arm estimate](lem-arm-precision.md#applying-the-price-tests)
and [the allocation bound](thm-incident-order.md), its
terminal coordinates satisfy the hypotheses of
[L-CELL-FIELD](lem-cell-field.md). Use $N,\beta,B$ of that
lemma. Work on one wing in increasing inverted distance.
For $K$ sufficiently large, $t=pK\le C_0$, set
$$
  u(x)=\frac{\beta x}{\sqrt{1-Bx^2}},\qquad
  \lambda(x)=u(x)^{-4},\qquad \lambda_j=\lambda(j).
$$
We use these functions for $x$ comparable to $K$, allowing
any prescribed fixed enlargement of the band. They are
well defined since $BK^2\ll p^{2/3}$. There
$$
 u\asymp t,\qquad -\lambda'\asymp t^{-4}/K,\qquad
               |\lambda^{(r)}|\ll_r t^{-4}/K^r.
$$
Use a finite flat run $\mathcal R$ of the actual cells
of positions $[K/4,4K]$ and denote its fluxes (1) of
[L-PERIODIC-ROW](lem-periodic-row.md) by $e_j$. Let $A_j$
be the tree of cell $j$, with $n_j=n(A_j)$ and $c_j=c(A_j)$.
The orientations of the trees are consistently taken in
the direction of increasing positions. All these cells
occur on the wing since $N\gg p^{-4/3}$, and
$$
                      A_{j-1}\supseteq A_j                  \tag{1}
$$
by [interlacing](thm-fan-interlace.md) since $K/R^2\ll1/R$.
Constants are uniform when repeating the construction
with fixed enlargements.

For every smooth function $g$ supported on $[K,2K]$ with
$|g^{(r)}|\le C_r K^{-r}$ for $0\le r\le2$, we claim
$$
 \begin{aligned}
   \sum_j g(j)e_j&=\int g(x)c(u(x))\,dx+
                             O(t^2\log^6(2K)),\\
   \sum_j g(j)n_j&=\int g(x)n(u(x))\,dx+
                             O(t^{-2}\log^6(2K)).             \tag{2}
 \end{aligned}
$$
Here $c(u),n(u)$ are the capacity per period and the count
of a minimizing periodic cell from (4) of L-PERIODIC-ROW.
One can replace $e_j$ by $c_j$ in (2). The first error
saves a factor of $K$ up to logarithms compared with
the size bound; an estimate on the value of a minimum
alone would not give this accuracy for its slope.

## The local cost

Write $L_K=\log^6(2K)$. In $\mathcal R$ any one split
or its removal, preserving both mesh bounds with fixed
constants and made in the middle band $[K/2,3K]$, has
$$
           \Delta J_G=\Delta n+\lambda_j\Delta C+
                                            O(L_K/K).        \tag{3}
$$
Here $C$ is the capacity of the finite run. The actual
walls stay in place since the replacements are internal
to unit cells. This is (6) of L-CELL-FIELD and the
[one-step transfer](lem-price-transfer.md#a-difference-estimate)
with $R^{-2}\ll1/K$. For any weights $a_j=O(1)$
with $|a_i-a_j|\ll |i-j|/K$, we therefore have
$$
      a_j\Delta J_G
       =\Delta\sum_i a_i(n_i+\lambda_i e_i)+O(L_K/K),         \tag{4}
$$
using (11) of L-PERIODIC-ROW with Lipschitz scale $O(t^{-4})$.
The counts in (4) are of whole cells, including the
initial one leaf, and only one such count changes.

Put $\ell_j=n_j+\lambda_j c_j$ and
$F(x)=f(u(x))$ with the periodic $f$. Then
$$
          \sum_{K/2\le j\le3K}(\ell_j-F(j))
                                      \ll t^{-2}L_K.         \tag{5}
$$
Each term is nonnegative. Indeed replace the trees in
this band by their periodic optimizers, leaving all other
cells alone. Both old and new trees have the mesh bounds
by L-PERIODIC-ROW with endpoints $t,t$, hence with their
actual scaled denominators. One can pass via unions
inside each cell, with both bounds throughout. The
number of single steps is $O(Kt^{-2})$ by (6) there.
Both runs consist of a bounded number of nested blocks
by (1) and monotonicity of periodic optimizers.
Apply (4) with all weights one, and replace $e_i$ in
the two full sums by the respective periodic capacity
of the cell, costing $O(t^{-2}\log(2K))$ by (10) there.
The original row cannot improve in $J_G$ by more than
$O(R^{-2})$. This proves (5).

## Shifting a whole run by one

Let $a$ be smooth, nonnegative, supported in $[K,2K]$
with $|a^{(r)}|\ll K^{-r}$ for $r=0,1,2$. Replace
$A_j$ by $A_{j-1}$ for $j$ in $[K/2,3K]$. This is a
refinement of at most $O(t^{-2})$ steps by (1) and
telescoping. Do it in decreasing order of $a(j)$,
one cell at a time. For almost every level $h>0$ the
replacements with $a(j)>h$ form an initial segment,
whose total cost change is at least $-O(R^{-2})$.
Integrate over the levels: the sum of the individual
cost changes with weights $a(j)$ is also at least
$-O(R^{-2})$. Now (4) telescopes with the **same**
weights on the right, so if $\tilde e_j$ are the
resulting fluxes we have
$$
 \sum_j a(j)\big[n_{j-1}-n_j+\lambda_j(\tilde e_j-e_j)\big]
                         \ge -O(t^{-2} L_K/K).
$$
For $j$ in the support, $\tilde e_j=e_{j-1}+O(t^4/K)$
by (9) of L-PERIODIC-ROW: translate the old run by one
and compare exterior cells at distances $\gg K$.
The resulting $O(1)$ error in the sum would be too large.
Here the **ordered** run gives the sharper estimate
$$
                 \tilde e_j=e_{j-1}+O(t^2/K^2).
$$
Indeed the unchanged exterior copies differ from the
translated ones in $O(t^{-2})$ splits in total by (1)
and telescoping on both exterior runs. Use (7) there
for each, and (9) only for the two cells at the extreme
ends where the runs do not overlap. The sharper error
costs $O(t^{-2}/K)$ as required.

Summing by parts gives
$$
  \sum_j \big[(a(j+1)-a(j)) n_j+
        ((a\lambda)(j+1)-(a\lambda)(j))e_j\big]
                         \ge -O(t^{-2}L_K/K).
$$
For the translation in the opposite direction, replacing
$A_j$ by $A_{j+1}$, the changes are deletions. The same
argument gives the analogous inequality with $j-1$
in place of $j+1$ in the two first differences.
Both first differences may be evaluated by first
derivatives with signs, at total cost $O(t^{-2}/K)$
by (6) of L-PERIODIC-ROW and (1) there.
This gives an absolute value estimate. It holds for
signed $a$ too by using a smooth nonnegative majorant
on a slightly enlarged band and subtracting.
By (10) there we can now replace $e_j$ by $c_j$,
since its multiplier has size $O(t^{-4}/K)$.
We have proved
$$
         \sum_j \left[a'(j)\ell_j+
                       a(j)\lambda'(j)c_j\right]
                                    \ll t^{-2} L_K/K         \tag{6}
$$
in absolute value. In this argument the flux
discrepancy is used only **after** taking one difference.

## Evaluating the derivative

In (6) replace $\ell_j$ by $F(j)$ by (5). On this band
$F$ is absolutely continuous with
$$
 F'(x)=\lambda'(x)c(u(x))\quad\text{almost everywhere}.
$$
In fact only finitely many affine functions of
$\lambda$ are needed here. Both the supremum and total
variation of $F$ are $O(t^{-2})$ by monotonicity and
(6) of L-PERIODIC-ROW, those of $c(u(x))$ are $O(t^2)$.
Integration by parts gives
$$
           \int\big[a'(x)F(x)+a(x)\lambda'(x)c(u(x))\big]\,dx=0.
$$
The sum instead of the integral here costs $O(t^{-2}/K)$
by the total variation of the integrand. Subtract
from (6) and take $a(x)=g(x)t^{-4}/(K\lambda'(x))$,
which has the required bounds. We obtain
$$
            \sum_j g(j)(c_j-c(u(j)))\ll t^2 L_K .
$$
Pass from the periodic optimizer sum to its integral
by total variation. The estimate for $e_j$ follows
from (10) there again. For the counts use (5) weighted
by $g$, subtract the estimate just obtained for
$c_j$ with weight $g(x)t^4\lambda(x)$, and use the
total variation of $g(x)n(u(x))$, of order $O(t^{-2})$.
This proves (2). The proof and bounds also apply on
any fixed comparable enlargement of the band with a
fixed larger surrounding run.
