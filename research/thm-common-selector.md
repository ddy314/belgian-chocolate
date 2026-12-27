---
id: T-COMMON
status: proved
statement: "For every cap n≥1 the same three real-root lists of degree parameter d=⌈n/2⌉+1 and a linear residue feasibility test select exactly the relaxed parameters. Passing from 2d−3 to 2d−2 adds one allowed residue at 1 in each row. The largest parameter is δₙ*, including all cancellations and ties."
requires: [D-STABILIZATION, L-CLOSURE, L-ODD-PART, D-FIBERS, T-ODD-LIFT]
---

# One exact selector for both parities

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md) · [D-FIBERS](def-three-fibers.md) · [T-ODD-LIFT](thm-odd-lift.md)

Fix $n\ge1$, $d=\lceil n/2\rceil+1$, and
$0<\delta<1$, $\alpha=\delta/\sqrt{1-\delta^2}$. The only
dependence on parity at a given $d$ is one optional support
point in each of three rows.

## The selector

Take three weakly increasing lists in $[-1,1]$ and form

$$
P=p\prod_{a\in Z}(t-a),\qquad
R=\prod_{a\in D}(t-a),\qquad
S=\prod_{a\in O}(t-a),
$$

where $p>0$, and $Z,D,O$ have lengths $d-1,d,d-2$, respectively.
Impose the coefficient identity

$$
R-P=(t^2+\alpha^2)S . \tag{1}
$$

Repeated entries and common factors are allowed. For a list $T$
let $T^+$ denote the same list with one additional entry $1$
if $n=2d-2$, and the unchanged list if $n=2d-3$.
For each of $(h,O),(k,Z),(l,D)$ take a function of the form

$$
q(t)=q_0+\sum_{a\in T^+}\frac{(1+a)v_a}{t-a},
\qquad v_a\ge0,\qquad \sum v_a\le q_0. \tag{2}
$$

The variables are per occurrence. A term at $-1$ is identically
zero. Require

$$
lR=h(R-P)+kP,\qquad k(i\alpha)=\delta-i\sqrt{1-\delta^2}. \tag{3}
$$

These are linear conditions for the second stage, after clearing
denominators and taking real and imaginary parts. For fixed $n$
the largest $\delta$ satisfying (1)–(3) is exactly $\delta_n^*$.
The strict feasibility test is comparison **below** that number.

## From a relaxed triple

Orient to positive gain and take the [two parity rows](thm-odd-lift.md#necessity)
of $(x,a_\delta(-s)y,a_\delta(-s)z)$. With $u=s^2$ the odd row
$(H,K,L)$ has degree bounds $d-2,d-1,d$ in either parity by
[L-ODD-PART](lem-odd-part.md). Apply the [segment change](def-three-fibers.md)
**before any cancellation**. Explicitly normalize
$(t-1)^d L(u)$ to a monic $R$ and use the same scaling on
$(t-1)^d(u-1)K(u)$ for $P$. The transformed $QH$ gives the
right side of (1), with $S$ monic. Missing degrees appear
as entries $1$ in the respective lists.

The quotients of even by odd row entries have the
[positive-residue representation](thm-odd-lift.md#a-sign-criterion-for-parity-ratios).
They are regular at $-1$, with nonnegative value there, and
regular at infinity in $t$. Thus each finite residue in $(-1,1]$
can be written as $(1+a)v_a$ with $\sum v_a\le q_0$.
A pole at $1$ corresponds to growth linear in $u$. At the lower
of the two caps this is possible only if the corresponding odd
row entry has already lost degree. At the higher cap the even
row is allowed one further degree in $u$, giving exactly the
additional support point in (2). This proves (2) with no
coprimality condition.

The two coefficient identities give the first equation of (3).
The root $\xi=-\delta+i\sqrt{1-\delta^2}$ of $a_\delta(-s)$
gives $t=i\alpha$ at $u=\xi^2$. Divisibility of the second entry
gives $k(i\alpha)=-\xi$ since $K$ has only real roots.

## Reconstruction

Take the inverse polynomials from (1),

$$
H=(u-1)^{d-2}S(t)/(1-\delta^2),\quad
K=(u-1)^{d-1}P(t),\quad L=(u-1)^dR(t).
$$

All are nonzero with nonnegative coefficients and only
nonpositive real roots. Form

$$
x=(s+h)H,\qquad a_\delta(-s)y=(s+k)K,\qquad
a_\delta(-s)z=(s+l)L.
$$

The apparent poles in $u$ are canceled by the corresponding
factors. Growth at infinity respects the budgets by the support
rule at $1$. The [converse sign criterion](thm-odd-lift.md#a-sign-criterion-for-parity-ratios)
gives quasi-stability of all three right sides. At $i\alpha$,
$P=R\ne0$, so $l(i\alpha)=k(i\alpha)$. Thus the last two right
sides are divisible by $a_\delta(-s)$ and division preserves
quasi-stability. The identities (1),(3) give the plant equation
after division. This is a relaxed triple at the required cap.
Now [L-CLOSURE](lem-closure.md) proves the assertion, including
proper strict approximants.

At the even cap the residue stage is automatic. Take

$$
h=k=l=\frac{t}{\delta(t-1)}=\frac{1+u}{2\delta}
$$

using just the added support points. This recovers the even
construction up to scale. At the odd cap with no cancellation
[T-ODD-LIFT](thm-odd-lift.md) can shorten the linear test.

## Size and interpretation

There are $O(n)$ list and residue variables. Polynomial products
and identities can be implemented with $O(n^2)$ arithmetic gates
using running products and running numerators for (2). Introduce
a positive square root for $1-\delta^2$ and use real equations
throughout. The same test covers arbitrary multiplicities,
relative orders of different fibers, zero roots, missing degrees
and lower effective orders. It involves no list of factor
patterns. Real algebraic elimination gives an exact comparison
and witness if needed. The size of this description alone gives
no execution time bound for elimination.
