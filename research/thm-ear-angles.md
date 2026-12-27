---
id: T-EAR-ANGLES
status: proved
statement: "For m≥10 and a tree strictly above the preceding even cap 2m, the minimum and maximum of the unwrapped denominator angle sum over the 2m+3 limiting vertices occur among the two end losses and the two slots facing each interior ear. Between consecutive slots not facing an ear this sum is nondecreasing in increasing segment order. The same holds at every intermediate level."
requires: [C-TWENTY, T-TREE-FACTORS, T-SIMPLEX, L-VARIATION, L-BANK-BOUND, L-ANGLE-WEIGHT, T-CANCELLATION-EDGES, L-PHASE-HULL]
---

# Only the ends and ears are needed for the angle sum

[Structure](main-structure.md) · [C-TWENTY](con-twenty.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-SIMPLEX](thm-component-simplex.md) · [L-VARIATION](lem-variation.md) · [L-BANK-BOUND](lem-bank-bound.md) · [L-ANGLE-WEIGHT](lem-angle-weight.md) · [T-CANCELLATION-EDGES](thm-cancellation-edges.md) · [L-PHASE-HULL](lem-phase-hull.md)

Take a component of [T-SIMPLEX](thm-component-simplex.md).
At a fixed intermediate height $\alpha$ and for each
of the three colors put

$$
I_X=\sum_{x\in X}\arctan(x/\alpha),\qquad X=K,H,L,
$$

using **real** marks with repetitions and principal arctangents.
In particular $d\pi/2+I_L$ is a continuous real argument of
$R(i\alpha)$, where $d=m+2$ is the degree of the monic
denominator. Order the slots from the left end loss at $-1$
to the right end loss at $1$.

An interior ear is a run of multiplicity one. It has two
neighbors of different colors from each other and from its
own, both of multiplicity at least two by the
[polygon rule](thm-tree-factors.md#the-rule). Use the last
slot of the run on its left and the first of the run on its
right. If there are $e$ ears the reduced list has at most
$2e+2$ entries, with shared slots counted just once.

## Motion on an edge

Pass from a vertex to the next on their two-slot edge.
On the open edge write $k<z$ for the two critical points
of the active gaps. For a left or right end loss use
$k=-1$ or $z=1$, respectively, as a formal position.
Let $c$ be the outside critical point, $T=\alpha^2$ and
$p>0$ the leading numerator coefficient.

Along the indicated direction $\log p$ increases strictly,
and with $\log p$ as parameter the velocity of each mark $x$
is

$$
(x^2+T)G(x),\qquad
G(t)=\frac{1-t^2}{(c-t)(t-k)(t-z)} . \tag{1}
$$

Cancel any formal end factor before evaluating.
Indeed the rational field $-\dot f/f'$ gives the mark
velocities by the [jet calculation](lem-variation.md#local-constraints).
It vanishes at the marked endpoints and the nonreal pair,
has at most simple poles at the actual gap critical points
and $c$, and is $(d\log p/d\tau)t+O(1)$ at infinity in any
local parameter $\tau$. These properties force (1) up to
the stated scalar, which cannot vanish on a nonzero tangent.
To check its sign, the left slot decreases. For an actual
gap the residue of the velocity field has the sign of the
slot derivative by [local monotonicity](thm-component-simplex.md#local-coordinates-and-strict-monotonicity).
The residue in (1) at $k$ is negative. For a left end loss
the leftmost mark moves left and (1) is negative there.
This proves the normalization and the orientation.

## The correction at the nonreal pair

Write $f=P/R$ and $R-P=(t^2+T)S$. The logarithmic
derivatives of $P,R,R-P$ are equal at every actual pole
of $G$. Indeed each is a critical point outside the fibers.
Expand $G$ into simple fractions. For a polynomial $A$
and any such pole $u$,
$\sum_{A(x)=0}(x-u)^{-1}=-A'(u)/A(u)$. Thus summing
$G$ over each complete root list gives the same answer.
In particular

$$
\frac1\alpha\frac{d I_L}{d\log p}
 =\sum_{x\in L}G(x)=\sum_{x\in K}G(x)
 =\sum_{x\in H}G(x)+2\operatorname{Re}G(i\alpha). \tag{2}
$$

This retains the nonreal one-points even though the velocity
of those points is zero.

If $K$ or $L$ is absent between the slots, use the
corresponding sum to see that (2) is nonnegative. Suppose
instead that both occur but $H$ is absent. There must then
be two adjacent runs, one of each color, and the slots
are the two within-run slots nearest their common boundary.
Indeed consecutive slots in a single run enclose only one
color, as does an end loss paired with the neighboring slot.
An intervening singleton would give all three colors.

Both endpoints are therefore marked. At $-1$ the pole
still has order at least two, since the corrected first
multiplicity is at least three and only its last slot
could have opened. By [C-TWENTY](con-twenty.md) and nesting
we have $D=4/(1+T)<0.152$ and $\alpha>5$.
Apply [L-BANK-BOUND](lem-bank-bound.md) and then
[L-ANGLE-WEIGHT](lem-angle-weight.md) to the last expression
in (2). It is strictly positive in this remaining case.

## The limiting test

The only transfers left out are between the two slots
facing an ear. All other transfers are nondecreasing
for $I_L$. Hence the first and last slots and the ends
of the omitted transfers include a minimum and maximum.
The argument passes to the preceding level $\beta=\alpha_{2m}$
by [T-CANCELLATION-EDGES](thm-cancellation-edges.md#limiting-vertices).
Use the full lists, retaining the common real factor in
every lost-degree limit. The real sums converge termwise,
so no choice of argument modulo $2\pi$ enters the comparison.

For example, let $A$ be the height of the tree. If the
largest minus the smallest sum on the reduced list at
$\beta$ is less than $\arctan(1/A)$, the complete list
lies in the required sector. By [L-PHASE-HULL](lem-phase-hull.md)
this excludes a primitive odd maximum at cap $2m+1$,
including in a tie. Checking only the arguments modulo
$2\pi$ on the reduced list would need a separate check
for winding. The monotonicity here concerns their real lifts.
