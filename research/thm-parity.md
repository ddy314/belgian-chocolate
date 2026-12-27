---
id: T-PARITY
status: computer-assisted
statement: "Under D-STABILIZATION the thresholds increase strictly through 8. For every m≥4, δ₂ₘ₋₁*<δ₂ₘ*=δ₂ₘ₊₁*. The maximizing trees at 2m give all relaxed maximizers at both caps, allowing a common quasi-stable factor of degree at most one at 2m+1. The four earlier odd caps each have one relaxed maximizer up to scale and reversal. Every relaxed maximizer is proper."
requires: [D-STABILIZATION, L-CLOSURE, L-BOUNDARY-RANK, T-TREE, T-TREE-FACTORS, T-LIFT-EQUALITY, T-EXCEPTIONAL-ODD, T-ODD-STRUCTURE, T-SMALL, T-FIVE, T-SEVEN, T-ODD-NINETEEN, T-CHAIN-TIES, T-HIGH-TIES, Q-CONFIGURATION, F-ODD-DISPLAY]
---

# One threshold for each consecutive pair from eight

[Structure](main-structure.md) · [Threshold table](index-thresholds.md) · [Checks](../docs/RUNNING.md)

The last odd cap to improve the threshold is **seven**.
For the [full proper class](def-stabilization.md) the threshold
$\delta_n^*$ is the supremum for nonzero real Hurwitz polynomials
$x,y,z$ satisfying

$$
z=(s^2-2\delta s+1)x+(s^2-1)y,\qquad
\deg y\le\deg x\le n .
$$

Write $\mathcal P_m$ for the ordered Farey partitions with
$m$ leaves and $s(P)$ for the balanced value in
[T-TREE](thm-tree.md). Put $D_m=\max_{P\in\mathcal P_m}\sin(\pi s(P))$.
Then

$$
\begin{aligned}
&\delta_1^*<\delta_2^*<\cdots<\delta_7^*<\delta_8^*,\\
&\boxed{\delta_{2m-1}^*<\delta_{2m}^*=\delta_{2m+1}^*=D_m
        \qquad(m\ge4).}
\end{aligned}
$$

Thus for **every** $n\ge8$ the answer is $D_{\lfloor n/2\rfloor}$.
The formula $\delta_{2m}^*=D_m$ also holds for $m=1,2,3$.
For the earlier odd caps the four values in order are

$$
\cos(\pi/4),\quad \cos(\pi/8),\quad
\frac{\sqrt{2P+1}}2,\quad \frac{\sqrt{3+h}}2,
$$

where $P$ is the [root of $2P^3+P^2-4P-1=0$](thm-five.md)
in $(13/10,4/3)$ and $h$ is the [tangency parameter](thm-seven.md).

For all $n\ge1$, $F_n=(0,\delta_n^*)$ by
[L-CLOSURE](lem-closure.md). In particular for any feasible
$\delta\ge\delta_7^*$ the least sufficient order is
$2\min\{m\ge4:D_m>\delta\}$. The strict inequality matters.
At $\delta=D_m$ for $m\ge4$, the least sufficient order
is $2m+2$.

## All equality cases

At the upper endpoint use the relaxed problem, allowing roots
in the closed left half-plane and separate degree budgets
$n,n,n+2$ on $x,y,z$. Work up to a common nonzero scalar and the
[reversal](lem-closure.md#reversal) at the indicated cap.

* **Even $2m$.** Take any maximizing partition in the formula.
  Use its [ordered polynomial system](thm-tree-factors.md) and set
  $$
  (x,y,z)=\big(a_\delta(-s)H(s^2),\,K(s^2),\,L(s^2)\big).
  $$
  Here $H,L$ are monic, $\deg H=m-1$, $\deg K\le m-1$,
  $\deg L=m+1$, $H(0)K(0)>0$ and $L(0)=0$.
* **Odd $2m+1\ge9$.** Take the same triple for $2m$ and
  multiply all three entries by $1$ or by $s+a$ for any
  real $a\ge0$. This includes the preceding optimum unchanged,
  a common zero at zero, and all negative real common roots.
* **Odd $1,3,5,7$.** Use the respective triples of
  [T-EXCEPTIONAL-ODD](thm-exceptional-odd.md). No other
  normalized positive triples occur.

In particular properness holds even though the compactification
allowed separate budgets. At an even cap the denominator has
full degree and nonzero constant term in either orientation.
At an odd plateau, reversal replaces the common factor $q$
by $s q(1/s)$ and reverses the even triple at its own cap.
This preserves the description, including a possible loss of
one degree. At the four exceptional caps the denominator has
full degree and nonzero constant term. The strict perturbation
in L-CLOSURE approaches each of these triples.

## Consequences for the controller

At a plateau the two caps have **exactly the same set of
optimal rational controllers** $y/x$ in the relaxed problem.
Indeed any common divisor of $x,y$ divides $z$. A common
factor at the even optimum would contradict strict improvement
over the preceding odd cap. Cancelling the possible common
factor at the odd cap therefore gives a reduced controller of
denominator degree exactly $2m$.

The [displayed Charles–Boston family](conj-configuration.md)
contains a quasi-stable optimum at every cap except
$1,3,5,7$. At the odd ties one uses the even optimum
unchanged. At the other four caps
[F-ODD-DISPLAY](fail-odd-display.md) gives the obstruction.

More precisely, count strictly left-half-plane roots in all
three entries with multiplicity. There are exactly two at an
even maximum, from $a_\delta(-s)$. At an odd cap from nine
the possible totals are two and five. A negative real common
root adds three, whereas a zero at the origin and an unused
degree add none. At each exceptional cap strict improvement
precludes a common factor or simultaneous degree loss. For
cap one use the impossibility at cap zero in T-EXCEPTIONAL-ODD.
The four totals are $1,3,5,7$, respectively, by the
[primitive root count](thm-odd-structure.md). Inversion preserves
the open left half-plane, so the counts hold for both gain signs.

The cap convention is essential when stating the full list.
If the denominator is required to have **exactly** degree
$n$, the strict interval is unchanged by the full-degree
perturbation in L-CLOSURE. At an odd tie one can use a
linear common factor to attain the relaxed threshold at
full degree. No coprimality requirement is imposed here.

## Proof and coverage

[T-LIFT-EQUALITY](thm-lift-equality.md) gives the strict step
to every even cap and recovers all equality cases there.
[T-TREE](thm-tree.md) and [T-TREE-FACTORS](thm-tree-factors.md)
give the maximum and its algebraic interpretation.
[T-SMALL](thm-small.md), [T-FIVE](thm-five.md) and
[T-SEVEN](thm-seven.md) give the three intervening strict
steps. The proof of T-EXCEPTIONAL-ODD takes equality in their
bounds, controlling roots that could otherwise escape at
degree loss.

For the remaining odd caps a [primitive triple](lem-boundary-rank.md)
has no nonconstant common divisor and meets at least one of
the three degree budgets. If a maximizer is nonprimitive,
cancel a common factor or use the simultaneous degree loss.
The resulting triple fits the preceding even cap, forcing a
tie. A second degree cannot be removed since that even cap
strictly improves on its predecessor. Conversely every
permitted common factor preserves a relaxed maximum in a tie.

It therefore suffices to exclude a primitive maximum at or
above the preceding even threshold. The argument covers
three disjoint ranges.

| Range in $m$ | Odd caps | Exclusion |
|---|---|---|
| $4\le m\le9$ | 9 to 19 | [T-ODD-NINETEEN](thm-odd-nineteen.md) bounds joint displacements on axes and two-slot edges. |
| $10\le m\le42$ | 21 to 85 | [T-CHAIN-TIES](thm-chain-ties.md) screens trees by split charges and bounds the angular range by pruning. |
| $m\ge43$ | 87 onwards | [T-HIGH-TIES](thm-high-ties.md) forces a height gap, bounds the set of possible terminal splits and controls the angles for entire families of trees. |

The last argument covers an infinite range with explicit
bounds and a finite interval calculation. No extrapolation
of the finite winners is used. This classification leaves
open whether the maximizing ordered tree is unique at
every even cap.
