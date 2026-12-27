---
id: T-CHAIN-TIES
status: computer-assisted
statement: "For every 10≤m≤42, δ₂ₘ₊₁*=δ₂ₘ* and every relaxed maximum at cap 2m+1 is a preceding even maximum times a nonzero common quasi-stable polynomial of degree at most one, up to scale and reversal. At cap 2m+2 the first m splits in split_chain.txt give the unique maximizing ordered tree."
requires: [L-CHAIN-SCREEN, T-EVEN-TWENTY, T-TREE, T-TREE-FACTORS, T-SIMPLEX, T-CANCELLATION-EDGES, T-PRUNED-ANGLES, L-PHASE-HULL, L-ODD-DISPLACEMENT, T-ODD-STRUCTURE, T-LIFT-EQUALITY]
---

# Consecutive odd plateaus from 21 through 85

[Structure](main-structure.md) · [L-CHAIN-SCREEN](lem-chain-screen.md) · [T-EVEN-TWENTY](thm-even-twenty.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-SIMPLEX](thm-component-simplex.md) · [T-CANCELLATION-EDGES](thm-cancellation-edges.md) · [T-PRUNED-ANGLES](thm-pruned-angles.md) · [L-PHASE-HULL](lem-phase-hull.md) · [L-ODD-DISPLACEMENT](lem-odd-displacement.md) · [T-ODD-STRUCTURE](thm-odd-structure.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Use `python run.py parity` with the [dependencies](../docs/RUNNING.md).
The [chain](../scripts/split_chain.txt) gives the successive
mediants to insert in $[0,1]$. Only the first 42 splits
are used for the asserted winners. The rest improve upper
bounds on competitors. At an even cap the prefix and the
unique ordered solution of [T-TREE-FACTORS](thm-tree-factors.md)
specify the exact number and all oriented factors.

## Coverage

The [program](../scripts/check_parity.py) checks every insertion
and encloses every prefix height independently. In
[L-CHAIN-SCREEN](lem-chain-screen.md) take $\beta$ to be
the height of the prefix of length $m-1$. For the listed
charges take the upper endpoint of $g(P_i)$ minus the lower
endpoint of $g(P_{i-1})$, after rounding outwards in units
of $10^{-18}$. For other splits round $\pi(\beta+1/\beta)$
up to the same grid, multiply by the local rational price
and round up again. Use the smallest listed charge in the
first $m-1$ as $p$.

The root test excludes all unlisted splits at each size.
Every remaining $m$-element set passing the sum and parent
tests is solved. Except for the prefix of length $m$ itself,
every one has strictly smaller height than that prefix.
All are strictly separated from $\beta$. Since the prefix
gains strictly over its predecessor, this proves the even
assertion by [T-TREE](thm-tree.md). It suffices for the odd
screen that the preceding prefix is feasible. For the
phase comparison the cutoff must be identified exactly.
At $m=10$ the first nine splits give corrected word
$K^5 L H^2 L^2 H^3 K^2 H^2 K^2 H^2 K L^8$ by direct
insertion, the [cap-twenty winner](thm-even-twenty.md#winning-systems).
For $m>10$ the preceding comparison gives the required equality.

## The ordered boxes

Here are details of the [enclosures](../scripts/marked_boxes.py).
In increasing Farey order the segment positions $x_i$ decrease
from $1$ to $-1$. The three nonzero column parities
$(0,1),(1,0),(1,1)$ modulo two give $K,H,L$ respectively
since adjacent columns have determinant one. For an interior
vertex the incidence count is the sum of the neighboring
denominators divided by its own. Indeed the neighboring
columns sum to a multiple of the middle one by the determinant
condition. Each new incident triangle increases this multiple
by one, starting at one. At either end the neighboring
denominator starts at one and increases by one per triangle.
After corrections the endpoint counts are that denominator
and that denominator plus one, respectively.

Let $K,H,L$ now denote monic products of the three colors,
of degrees $d-1,d-2,d$, retaining all repetitions. Write

$$
A_0=e^b K,\qquad A_1=(t^2+T)H,\qquad A_2=-L .
$$

At a mark $x_i$ of color $j$ use the equation
$F_i=\log |A_{j+1}(x_i)/A_{j-1}(x_i)|=0$ with cyclic
indices. Check the opposite signs of the two entries by
the ordered multiplicities. There are $d$ distinct marks
on a tree. For one ordinary axis there are $d+1$ marks,
and any one equation is omitted. In either case the sum of
the three polynomials has degree at most $d-1$ and vanishes
at $d$ distinct points. The variables are the interior marks
and $b$, with $T$ also free for a tree. On an axis the exact
$T=\beta^2$ is enclosed by the preceding prefix calculation.

For a point center let $g$ be the smallest gap, $J$ the
Jacobian, and take radius $r=2^{-120}$ for a tree or
$2^{-72}$ for an axis. Verify $g>4r$ and $T>9+r$.
On the maximum-norm ball, the sum of absolute second
partials of any $\log|x_i-x_j|$ is at most $16/g^2$.
There are at most $3d$ such terms counted with repetitions.
The contribution from $\log(T+x_i^2)$ is less than one
by direct differentiation. Thus $64d/g^2$ bounds the
Lipschitz constant of the Jacobian. Verify

$$
\|J^{-1}F\|_\infty<r/4,\qquad
64d\,r\|J^{-1}\|_\infty<g^2/2 .
$$

The map subtracting $J^{-1}F$ with the inverse frozen at the
center contracts the ball into itself. The inverse and the
inequalities are enclosed with 192-bit Arb arithmetic,
uniformly for the fixed parameter interval where applicable.
Floating point iterates only supply centers. At a tree the
unique ordered solution is certified by T-TREE-FACTORS.
A full-degree one-gap solution at the preceding level continues
upward on the specified axis, hence is its unique limiting
point by [T-SIMPLEX](thm-component-simplex.md) and
[T-CANCELLATION-EDGES](thm-cancellation-edges.md#limiting-vertices).

## The phase comparison

For each tree above $\beta$ evaluate both directions in
[T-PRUNED-ANGLES](thm-pruned-angles.md). If the sum of the
two upper extremes is too large, replace one of the bounds
by a certified ordinary axis value and repeat. A failure
to enclose a full-degree axis leaves its pruning bound in
force. In particular an axis ending in cancellation needs
no full-degree solution. The final strict inequality uses
$\arctan(1/A)$ at the height $A$ of the individual tree.
The [phase test](lem-phase-hull.md) excludes a primitive
maximum on it, including a tie. By
[L-ODD-DISPLACEMENT](lem-odd-displacement.md) these trees
cover all possible primitive maxima. The common-factor
assertion now follows from [T-ODD-STRUCTURE](thm-odd-structure.md)
and [T-LIFT-EQUALITY](thm-lift-equality.md).

## Replay counts

The output columns give $m$, the number of sets after the
two screens, the number above the preceding prefix, distinct
prunings at this size, additional ordinary axes, the ceiling
of $10^4$ times the largest certified width ratio, the floor
of $10^{18}\delta_{2m+2}^*$ and the root exclusion margin
in grid units. The last two integers specify a strict
threshold bracket of one unit and a strictly positive margin,
respectively. For example the final size gives

~~~text
level 42 2795 1125 7372 0 7303 985787153982702759 1625872671424
~~~

The totals over the 33 sizes are 15,816 sets, 7,077 above
the cutoff, 40,035 prunings and 146 additional axes. The
largest ceiling is 9993. The initial comparison recovers
all 20 trees above the preceding winner in the independent
[21/22 calculation](thm-twenty-one.md).
