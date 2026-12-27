---
id: T-FIXED
status: proved
statement: "For every n≥1 one can give the exact threshold and produce a relaxed extremizer without an exponential enumeration of trees or root patterns. Polynomial bit-time preprocessing encloses arcsin(δₙ*)/π within o(1/n) and detects every sufficiently large odd tie. Exact selection needs exp(o(n)) ordered tree comparisons and an additional real-algebraic step only at finitely many exceptional caps."
requires: [D-STABILIZATION, L-CLOSURE, T-COMMON, T-TREE-FACTORS, T-SEARCH, T-PLATEAU, T-CONSTANT, T-LIFT-EQUALITY, T-ODD-STRUCTURE, T-ODD-EQUALITY, T-ODD-TREE]
---

# A fixed-order procedure for all caps

[Structure](main-structure.md) · [Order and accuracy](main-asymptotic.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [T-COMMON](thm-common-selector.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-SEARCH](thm-tree-search.md) · [T-PLATEAU](thm-odd-plateau.md) · [T-CONSTANT](thm-leading-constant.md) · [T-LIFT-EQUALITY](thm-lift-equality.md) · [T-ODD-STRUCTURE](thm-odd-structure.md) · [T-ODD-EQUALITY](thm-odd-equality.md) · [T-ODD-TREE](thm-odd-tree.md)

The output for cap $n$ is a real algebraic selector for
$\delta_n^*$, an extremizing triple in the closure, and the
strict interval $F_n=(0,\delta_n^*)$. This is a uniform
procedure. Its finite tests require no unspecified large-order
cutoff.

The separate [parity theorem](thm-parity.md) simplifies the
procedure to a single even order $2\lfloor n/2\rfloor$ whenever
$n\ge8$, with [explicit formulas](thm-exceptional-odd.md) at the
four smaller odd caps. The proof below is independent of that
computer-assisted classification.

## A fast enclosure for the even orders

Use $s_m=\arcsin(\delta_{2m}^*)/\pi$. In the polynomial
preprocessing of [T-SEARCH](thm-tree-search.md#the-finite-algorithm)
write $S_m$ for the computed lower bound. Take the rational
upper bound

$$
U_m=\max_{h\ {\rm retained}}
\min_{\theta,t}\{t^2m-L_t+1001m^{-3}+m^{-4}\}. \tag{1}
$$

Here $L_t$ belongs to the indicated $h,\theta$ and the retained
tips are those after the circular filter. If desired intersect
with $s_m\le1/2$. At $m=1$ take $S_1=U_1=1/3$.
To prove (1), use the grid point nearest the balancing tip of
an actual optimum. In the [clipping comparison](thm-tree-search.md#a-certified-radius-at-a-retained-tip)
one can use its actual value $s_m$ in place of $S$, so every
entry of that inner minimum is an upper bound.

The argument of [T-SEARCH](thm-tree-search.md#why-the-radii-are-small)
gives more. At every retained tip, taking grid points nearest
$\lambda$ and $B/(2m)$ gives
$L_t=-s_\infty+Bt+o(1/m)$ uniformly, with the same notation as
there. Thus (1) and the lower estimate there give

$$
S_m\le s_m\le U_m,\qquad U_m-S_m=o(1/m).
$$

For odd orders between $2m$ and $2m+2$ use $[S_m,U_{m+1}]$.
Its width is also $o(1/m)$ by [T-CONSTANT](thm-leading-constant.md).
These are computable rational widths and cost polynomial bit time
in the order, even when the eventual equality below is not yet used.

## The exact selection

1. For $n=2m$ use the balls of [T-SEARCH](thm-tree-search.md)
   and the [ordered tree equations](thm-tree-factors.md).
   Take the largest parameter among the returned size-$m$
   trees. At $m=1$ use the single explicit tree.
2. For $n=2m+1$ with $m\ge4$, first check

   $$
   U_{m+1}<1/2,\qquad
   (m+2)(U_{m+1}-S_m)\le10^{-12}(1/2-U_{m+1})^4 . \tag{2}
   $$

   If both hold, return the answer at $2m$. Indeed
   $\alpha_{2m+2}=\cot(\pi(1/2-s_{m+1}))\le1/(1/2-U_{m+1})$.
   Now [T-PLATEAU](thm-odd-plateau.md) excludes any improvement.
   Test (2) succeeds for all sufficiently large $m$ because
   $s_\infty<1/2$ and the left side of the second inequality
   tends to zero.
3. In the remaining odd cases, including $n=1$, take the largest
   parameter of the **single** [common selector](thm-common-selector.md).
   It is a real polynomial feasibility test with a linear second
   stage. It includes ties and does not enumerate placements,
   label orders or partitions of multiplicities. One may use
   real quantifier elimination to isolate the largest value and
   take a real algebraic witness there. Unlike an asymptotic
   replacement of one order by its neighbor, this step is exact
   at every order at which the test declines to decide.

For the even answer use the corresponding tree triple. At an
odd tie the even triple still fits. In step 3 use
[reconstruction](thm-common-selector.md#reconstruction).
If a proper endpoint representative is needed, orient positively
and cancel common powers of $s$ until $x(0)>0$, then reverse at
the original cap if necessary to obtain $\deg x=n$.
The zero equation $x(0)=y(0)+z(0)$ justifies the cancellation.
For any prescribed smaller positive parameter the substitution
of [L-CLOSURE](lem-closure.md#from-a-relaxed-triple-to-strict-feasibility)
gives a full-degree strictly feasible triple. That result also
excludes the endpoint from strict feasibility.

To describe the full extremizer set one can keep all solutions
of the common selector at the chosen value, with rescaling and
reversal. At even caps [T-LIFT-EQUALITY](thm-lift-equality.md)
reduces this to the maximizing trees. At odd caps the additional
[primitive root count](thm-odd-structure.md) is available.
From order nine the [odd polygon rule](thm-odd-tree.md)
also gives the precise multiplicities for each such maximum.
Whenever (2) succeeds, [T-ODD-EQUALITY](thm-odd-equality.md)
gives the full list up to scale and reversal. Multiply any even
maximizer by a common nonzero quasi-stable factor of degree at
most one.

## Cost conventions

The order $n$ measures input size here, as for writing the
coefficients of a degree-$n$ answer. Generating the ordered
systems and an expression for their maximum costs
$\exp(o(n))$ bit operations, including the certified polynomial
preprocessing. Comparing their uniquely selected algebraic
values, or keeping one maximizer in a running comparison, takes
$\exp(o(n))$ such comparisons. The separate elimination in step 3
is reached at a bounded set of orders and has no asymptotic cost
in $n$. No bound on the last such order is needed to run the test.

This distinguishes three tasks. The enclosure costs polynomial
bit time, exact candidate generation has subexponential bit cost,
and deciding between arbitrarily close algebraic numbers uses an
exact comparison model. No polynomial bit bound for the last
task, nor for writing a minimal polynomial of the answer, is
asserted. With specified absolute precision $\epsilon$, the
candidate list gives an $\exp(o(n))\operatorname{poly}(1/\epsilon)$
bit-time algorithm, including the finitely many direct cases.

For the stronger precision bounds see [T-EXACT-BITS](thm-exact-bits.md).
There the dependence on $1/\epsilon$ is reduced to a polynomial
in its bit length, with the same candidate generation. A separate
algebraic separation estimate gives total bit time $2^{O(n)}$
for exact selection, including all equality decisions.
The [integer circuit version](thm-circuit-search.md) counts
the elementary operations inside these comparisons as well.
It also gives a polynomial-space implementation under the
same singly exponential bit bound.
