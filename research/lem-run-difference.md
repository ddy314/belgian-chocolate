---
id: L-RUN-DIFFERENCE
status: proved
statement: "In the notation of L-FAN-BLOCK, a run F has H¹ norm Oε(L Z^(−11/12−ε)) for Z≤1. The same norm after a smooth mean-zero average over log shifts of width h is bounded by (2) below. The gain comes from comparing derivatives before and after changing scale."
requires: [L-FAN-BLOCK, L-FLAT-REMAINDER, L-FLAT-WALLS, L-CELL-TOLL, L-CELL-DISTORTION, L-CONTACT-COST, T-FLAT-SECOND]
---

# A difference estimate on a run of the fan

[Order and accuracy](main-asymptotic.md) · [L-FAN-BLOCK](lem-fan-block.md) · [L-FLAT-REMAINDER](lem-flat-remainder.md) · [L-FLAT-WALLS](lem-flat-walls.md) · [L-CELL-TOLL](lem-cell-toll.md) · [L-CELL-DISTORTION](lem-cell-distortion.md) · [L-CONTACT-COST](lem-contact-cost.md) · [T-FLAT-SECOND](thm-flat-second.md)

Keep the notation of [L-FAN-BLOCK](lem-fan-block.md):
$p=(Z/L)e^s$, $r_j=p(j+t)$, $0\le t\le1$, and
$$
 F(s,t)=\sum_{L\le j<2L}K_0(p,r_j).
$$
Here $s$ stays in a fixed bounded interval and $L\ge1$
is an integer. Write
$$
 \Delta_h F=\int F(s+hv,t)\rho(v)\,dv,
 \qquad \int\rho=0,\qquad 0<h<1
$$
for a fixed smooth compactly supported signed density.
All bounds allow multiplying the final test by a smooth
cutoff in $s$, or adding its reflection in $t$.

For $0<Z\le1$,
$$
 \|F\|_{H^1}\ll_\epsilon L Z^{-11/12-\epsilon}.               \tag{1}
$$
The translated test satisfies
$$
 \|\Delta_h F\|_{H^1}\ll_\epsilon L\sqrt h
 \begin{cases}
 Z^{-\epsilon}\big(Z^{-7/4}+L^{1/6}Z^{-17/12}\big),&Z\le1,\\
 1+L^{1/6}Z^{-2/3},&Z\ge1 .
 \end{cases}                                                \tag{2}
$$
As before, the large-$Z$ bound $O(LZ^{-2})$ is also
available without using cancellation of the shifts.

## A uniform count, including uneven cells

Let $n(p,r)$ be any minimizing count in the flat cell.
For $p\le r$ with $r$ small,
$$
 n(p,r)=2^{-1/3}p^{-4/3}+\frac{\kappa}{2pr}
                       +O_\epsilon(p^{-1}r^{-1/2-\epsilon}).
                                                               \tag{3}
$$
To see this first take a cell with denominators $u,u+p$,
$p\le u$ small, occurring on the side of the branch
retaining $p$ in a larger flat minimum. Its actual count
satisfies
$$
             \frac{\kappa}{2u(u+p)}+O_\epsilon(u^{-3/2-\epsilon}).
                                                               \tag{4}
$$
For a minimum of that cell on its own this follows by
[T-FLAT-SECOND](thm-flat-second.md) at leaf prices
$1,1\pm u^{1/2}$. The error of the secants is
$O_\epsilon(u^{-3/2-\epsilon})$ since the second derivative
of the two explicit powers is $O(u^{-2})$. The contribution
of the second power to the count is only $O(u^{-4/3})$.

For a cell in a larger row let $A$ be its actual subtree
and $B$ its separate minimizer. Use the common early stops
of [L-CONTACT-COST](lem-contact-cost.md#optimizing-the-two-incident-lengths)
at both ends, internal to the cell. Form $A',B'$ by exchanging
the two terminal parts between $A,B$. All rows satisfy both
mesh bounds with fixed constants. The change in count from
$A$ to $A'$ is $O(u^{-4/3})$ by the lengths or step formula
there, even if a two-sided incident pair is replaced by a
one-sided trial.

Write $J$ temporarily for count plus capacity of the cell
alone. The exterior interaction of $A$ differs from that
of $B'$ by $O(u^{-1/3})$. Indeed the two boundary incident
pairs are unchanged. At each boundary the nonincident
events have that bound by
[(4) of L-CONTACT-COST](lem-contact-cost.md#contacts-and-all-the-other-disks),
since one side has length $O(u^{-2})$. For overlap of
the two boundary events either one such event occurs or the
two inside incident disks at distance comparable to $u^{-2}$
are both hit, costing $O(u^{4/3})$. At an outside end
there is simply no event. Testing $B'$ in place of $A$ gives
$J(A)\le J(B')+O(u^{-1/3})$. Within the cell,
$$
 J(A')-J(A)=J(B)-J(B')+O(u^{-1/3}),
$$
since after omitting contacts with nonincident disks and
the bounded cost of the short side leaves, only the same
individual disk costs and the same count changes remain.
Thus $J(A')\le J(B)+O(u^{-1/3})$. The two price secants
apply to $A'$ as well. Restoring the count gives (4).

To obtain (3), follow the branch retaining $p$ as in
[the whole-fan calculation](lem-fan-block.md#the-count-inside-a-whole-fan).
The number of steps is
$2^{-1/3}p^{-4/3}-r/p+O(p^{-1/3})$ by L-FLAT-WALLS.
Replace the baseline of one leaf on each early interval
of denominators $u=r+jp,u+p$ with (4), up to a fixed
small cutoff. The main terms telescope to
$\kappa/(2pr)+O(1/p)$, and the errors sum to
$O_\epsilon(p^{-1}r^{-1/2-\epsilon})$. The subtracted
baseline and the extra splits above the cutoff contribute
$O(1/p)$. This proves (3).

## The supremum of each derivative

Use [(7) of L-FAN-BLOCK](lem-fan-block.md#the-sum-of-scale-derivatives)
to telescope all but the two end cells and the $L$ side
cells. The scale derivative of a flat minimum is four
times count minus cost, with the factor four applied to
the whole difference. The first two terms of (3) cancel
between the end cells and (4) for the side cells, exactly
as in that calculation. More explicitly, the two
$2^{-1/3}p^{-4/3}$ terms agree and
$$
 \frac1{p r_L}-\frac1{p r_{2L}}
         =\sum_{L\le j<2L}\frac1{r_j r_{j+1}} .
$$
The two end errors and the sum of the side errors are
$O_\epsilon(L Z^{-3/2-\epsilon})$ for small $Z$.
The cost terms and elementary subtractions contribute
$O(L Z^{-4/3})$ as there. The angular derivative obeys
the same bound by [(3) of L-FLAT-REMAINDER](lem-flat-remainder.md#counts-on-and-off-the-incident-branches):
sum the nonnegative off-branch counts using the radial
derivative, then note that the coefficients of the radial
and weighted angular derivatives in $\partial_t$ are
$O(1/L)$ here. For $Z$ bounded below just use the uniform
bound of L-FAN-BLOCK. Thus up to null sets,
$$
 |F_s|+|F_t|\ll_\epsilon L(1+Z^{-3/2-\epsilon}).              \tag{5}
$$
The integrated bound (6) there is $O(LZ^{-1/3})$ when
$Z\le1$. Multiplication proves (1).

## Total variation of the derivatives in log scale

On the fixed band, enlarged for the translations, we claim
for almost every $t$ that
$$
 \operatorname{Var}_s F_s+\operatorname{Var}_s F_t
  \ll L(1+Z^{-2})+(L/Z)^{4/3}.                              \tag{6}
$$
Use one-sided versions at jumps. We give details for the
angular derivative because the cost of one end cell can be
much larger than that of all its side intervals combined.

First consider any one cell in the telescoping formula
before the elementary subtractions. With $s$ increasing,
the optimal split sets decrease by inclusion. To check this
multiply by $e^{4s}$ and use the leaf price $e^{4s}$ with
capacities frozen. For prices $\lambda<\lambda'$ and
minimizers $P,Q$, test the union at the lower price and
intersection at the higher. Submodularity of capacity and
the strict saving $(\lambda'-\lambda)\#(Q\setminus P)$
would be contradictory if this difference were nonempty.
Only finitely many trees are needed on the enlarged band
for fixed $L,Z$, so the scale range can be split into
finitely many intervals with fixed active tree.

Write $C_T(t)$ for the capacity of tree $T$ at $s=0$.
At a change of $t$ by $\delta$, either initial denominator
changes by a relative $O(|\delta|/L)$. In particular
$$
 |\partial_t C_T|\ll C_T/L,\qquad
 |\partial_t(C_T-C_{T'})|\ll(C_T-C_{T'})/L
                                  \quad (T\subset T').        \tag{7}
$$
For the second assertion use [the Möbius estimate](lem-cell-toll.md#relative-changes-of-two-positive-differences).
For clarity, if the initial denominator ratios are
$a'/a=A,b'/b=B$ and the original length is $l$, in
coordinates with the left endpoint zero the change is
$$
             x\longmapsto\frac{x}{A^2(1+(B/A-1)x/l)} .
$$
The two homogeneous columns map to the new pair, by scaling
numerator by $1/A$ and denominator by $A$ plus a linear
combination of the numerator. This acts on all descendants
by the same map. The dilation contributes the same relative
bound as the fractional part of the transformation.
All capacities are locally Lipschitz and derivatives of the
finitely many functions used here exist at almost every $t$.

For a fixed active tree the two derivatives of the minimum
are $-4e^{-4s} C_T$ and $e^{-4s}\partial_t C_T$.
Inside the intervals their total variation is at most a
constant times the maximum active capacity at $s=0$,
since the intervals have bounded total length. At jumps
use (7) and monotonicity. The capacity differences at $s=0$
telescope over all jumps. This proves the same variation
bound including the jumps. At almost every $(s,t)$ these
formulas do give both derivatives of the minimum, by
touching with an active tree.

The sum of the maximum active capacities for the $L$
side cells is $O(L(1+Z^{-2}))$, and for the two end cells
it is $O(L(1+Z^{-2})+(L/Z)^{4/3})$. Use
[L-CELL-DISTORTION](lem-cell-distortion.md#the-thin-ends)
when $Z$ is small and
[the tests for larger denominators](lem-fan-block.md#larger-denominators)
otherwise. The elementary terms subtracted or added at each
node are a clipped exponential and a smooth cutoff power.
Their two derivatives have total variation in $s$ at most
$O(1+Z^{-4/3})$ per node, including the one possible
clipping point. This proves (6).

Translation by $hv$ changes a function of bounded variation
in $L^1(ds)$ by at most $h|v|$ times its variation, by
integrating the absolute variation measure over the shift.
Since $\int\rho=0$, (6) therefore gives an $L^1(ds\,dt)$
bound for both derivatives of $\Delta_h F$ of $O(h)$ times
the right side of (6). Multiplying by (5) and taking the
square root gives (2) for the derivatives. The function
itself satisfies the same bound by the mean-zero condition
and (5). This completes the proof.
