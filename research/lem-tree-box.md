---
id: L-TREE-BOX
status: proved
statement: "For a tree with 2≤m≤10 leaves, the relative-gap test below certifies its unique ordered solution with α≥3 from rational data. The exact value of D=4(1−δ²) differs from the center value by at most nine times the relative radius."
requires: [T-TREE-FACTORS]
---

# A rational test for one ordered tree

[Structure](main-structure.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [Small tables](thm-ten-twelve.md) · [Full comparison](thm-even-twenty.md)

The positions of two adjacent roots can be very close. Use the
relative changes of successive gaps as variables. Then the derivative
bounds depend on the degree alone.

## The equations at the vertices

Let $2\le m\le10$, let $A_1>\cdots>A_{m-1}>0$ be the interior
root parameters, and use a word giving their letters $K,H,L$ and
multiplicities by the polygon rule. Include the factor $u^q$
at zero in $L$, and write $K=kK_0$ with $H,K_0,L$ monic. Put

$$
D=\frac{L(1)}{H(1)},\quad k=\frac{H(0)}{K_0(0)},\quad
Q=(u-1)^2+Du,\qquad
(P_0,P_1,P_2)=((u-1)K,QH,-L).
$$

For the $i$th letter let $a=0,1,2$ respectively for $K,H,L$.
With subscripts taken modulo three define

$$
R_i=-\frac{P_{a+1}(-A_i)}{P_{a-1}(-A_i)},\qquad
F_i=\log R_i .
$$

We work where $0<D<0.4$ and the ratios are positive. If all $F_i$
vanish, the polynomial $\sum P_j$ vanishes at the $m-1$ interior
arguments and also at $0,1$ by construction. It has degree at most
$m$ by the monic cancellation, so vanishes identically. This gives
the required factor identity at $\delta=\sqrt{1-D/4}$ with
$\alpha>3$.

## Relative changes in the gaps

For a strictly decreasing positive center vector $A_i^0$, put
$A_m^0=0$ and set

$$
g_j=A_j^0-A_{j+1}^0,\qquad
A_i(x)=\sum_{j=i}^{m-1}g_j(1+x_j).
$$

Use the maximum norm on $x$ and the induced maximum row sum norm
for matrices. Here $J=DF(0)$ for these coordinates. Put

$$
E=\max_i|R_i(0)-1|,\qquad B=\|J^{-1}\|_\infty .
$$

The test at radius $r$ requires the following inequalities.

$$
0<r\le10^{-8},\quad 0<D(0)<0.39,\quad E<1,\quad B\le51,\qquad
\frac{BE}{1-E}\le0.9r .
$$

The Jacobian and all checks are rational for rational centers and
radius since $d\log R_i=dR_i/R_i$. Below, logarithms are only
used to prove uniform error estimates.

## A uniform second derivative bound

On $\|x\|_\infty\le r$, each $A_i$, $1+A_i$ and $A_i-A_j$ for $i<j$
is a positive affine function with nonnegative linear coefficients
whose sum is at most its value at zero. For the log of each, both
the sum of absolute first partials and the sum of absolute second
partials are below $1.01$ by differentiation. This applies to every
linear factor magnitude at the vertices.

In $\log D$ there are at most $2m$ such terms with multiplicity.
Both sums are below $21$, so $D<0.4$ on this box. In particular

$$
|D(x)-D(0)|\le 9r. \tag{1}
$$

For $m\le6$ and $D(0)<0.34$ one can replace $9r$ by $5r$,
using $2m\cdot1.01<13$ and $D<0.35$.

At a vertex put $U=DA_i/(1+A_i)^2<0.1$. Both derivative sums for
$\log U$ are below $24$. Thus the second derivative sum for
$\log(1-U)$ is at most

$$
\frac{U}{(1-U)^2}24^2+\frac{U}{1-U}24<74.
$$

It follows that $\log Q(-A_i)=2\log(1+A_i)+\log(1-U)$ contributes
less than $80$ to the second derivative sum. All ratios keep their
signs by strict order and positivity of this quadratic. The other
logarithms in each row contribute at most $50$ linear factors with
multiplicity. Indeed $\log k$ contributes at most $2m$, and the
three terms apart from $k,Q$ together have degrees at most
$m,m-1,m+1$. Hence for every row

$$
\sum_{h,j}|\partial_h\partial_j F_i|<150 .
$$

## The contraction

The map $x\mapsto x-J^{-1}F(x)$ has derivative norm below
$51\cdot150\cdot10^{-8}<0.001$. Its displacement at zero is at
most $BE/(1-E)$ by $|\log(1+y)|\le |y|/(1-|y|)$.
It contracts the closed box into itself. Its fixed point gives
the desired polynomial identity and (1) controls the parameter.
By [T-TREE-FACTORS](thm-tree-factors.md) any solution found this
way must be the solution for the specified tree, since
$D<0.4$ gives $\alpha>3$.
