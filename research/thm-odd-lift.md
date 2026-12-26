---
id: T-ODD-LIFT
status: proved
statement: "At odd cap n=2m+1, every improvement over cap 2m is equivalent to a degree m+2 segment map passing a linear feasibility test with r real unknowns, where r counts critical points outside the three fibers with multiplicity. For m=0 use zero as the preceding threshold. The test is necessary and sufficient for lifting any such full-degree map."
requires: [D-STABILIZATION, L-CLOSURE, L-ODD-PART, D-FIBERS, L-VARIATION]
---

# An exact lifting test at odd caps

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md) · [D-FIBERS](def-three-fibers.md) · [L-VARIATION](lem-variation.md)

For $m\ge0$ set $n=2m+1$ and $d=m+2$. At the next even cap
$n+1$ a segment map of degree $d$ suffices by itself. At cap $n$
one must recover the even parts of three polynomials. We give a
test in terms of the map alone. It allows arbitrary multiplicities.

## The test

Let $f=P/R$ be a positive [segment map](def-three-fibers.md)
of degree $d$. Write $Z,O,D$ for its sets of distinct finite
**real** zeros, one-points and poles. Put $A=Z\cup O\cup D$,
and let $j_a$ denote the local degree at $a\in A$.
Form the monic polynomial $C$ proportional to

$$
\frac{P'R-PR'}{\prod_{a\in A}(t-a)^{j_a-1}}.
$$

Its degree $r$ counts the [remaining critical points](lem-variation.md#local-constraints).
In particular $C(a)\ne0$ throughout $A$. Seek a real polynomial
$W$ of degree at most $r-1$, using only the zero polynomial for
$r=0$. The following conditions are linear in its $r$ coefficients.

$$
\begin{aligned}
w_a&=\frac{j_a W(a)}{C(a)}\ge0 &&(a\in A),\\
w_{-1}&=0 &&\text{if }-1\in A,\\
\sum_{a\in Z}w_a&=1,\\
\sum_{a\in Z,\ a>-1}\frac{a w_a}{1+a}&\ge0,\qquad
\sum_{a\in D,\ a>-1}\frac{a w_a}{1+a}\ge0 .
\end{aligned} \tag{1}
$$

The map lifts to a **positive relaxed** triple at cap $n$ if and
only if (1) is feasible. The test immediately rules out $r=0$,
and also $r=1$ with $-1$ marked. It requires a zero and a pole
in $[0,1]$, since the pole weights will also sum to one.

For the threshold assertion use the odd projection at cap $n+1$,
orienting the original triple by reversal at $n$. If the resulting
map has degree less than $d$, it already gives a relaxed triple at
cap $2m$ by [D-FIBERS](def-three-fibers.md). For $m=0$ this case
is impossible since the two nonreal one-points require degree two.
Hence above the preceding threshold there is no cancellation.
At any such parameter, relaxed feasibility is equivalent to the
existence of a full-degree map passing (1). By [L-CLOSURE](lem-closure.md)
this includes the new endpoint if there is a strict improvement.
The test does not assume that every odd cap improves.

## A sign criterion for parity ratios

For $u=s^2$ write $p(s)=E(u)+sB(u)$, with $B$ nonzero,
having nonnegative coefficients and only nonpositive real roots.
If $p$ is quasi-stable, its ratio $E/B$ has the form

$$
a_0+b_0u+\sum_i \lambda_i\frac{u}{u+\gamma_i},
\qquad a_0,b_0,\lambda_i\ge0,\quad \gamma_i>0. \tag{2}
$$

Indeed the [parity fact](lem-odd-part.md#a-parity-fact) gives
simple negative poles after cancellation. Their residues are negative.
In the notation there, at the $j$th integer crossing ordered by
frequency the signs of $E_R$ and $O_R'$ are $(-1)^j$ and
$(-1)^{j-1}$. At the half-integer crossings the extra factor $u<0$
in $u O_R/E_R$ gives the same residue sign. Now take partial
fractions, using the nonnegative value at zero and slope at infinity.

Conversely (2) implies quasi-stability. On $\operatorname{Re}s>0$
the quotient $p(s)/(s B(s^2))$ has strictly positive real part,
since $s,1/s$ and $s/(s^2+\gamma_i)$ have positive real part there.
In $t=(u+1)/(u-1)$, (2) is equivalent to regularity at infinity,
only simple poles in $(-1,1]$ with positive residues, and a
nonnegative value at $-1$. In fact $t=1$ represents the linear term,
and $du/dt=-2/(t-1)^2$ reverses the sign of finite residues.

## Necessity

Put $a^+=a_\delta(-s)$. Use the two rows

$$
(x,a^+y,a^+z)=(H_e,K_e,L_e)+s(H,K,L).
$$

For a full-degree map the lower row is the [inverse triple](def-three-fibers.md#equivalence)
up to a common positive factor. Put $h=H_e/H$, $k=K_e/K$,
$l=L_e/L$ in $t$. By (2) their poles can occur only in $O,Z,D$
respectively. This includes $t=1$ since the separate budgets for
$x,a^+y,a^+z$ are odd, namely $2d-3,2d-1,2d+1$. An affine slope
requires a loss of degree in the corresponding odd part, recorded
exactly at $t=1$. All three ratios are regular at $-1$.

The two identities between the rows give $l=(1-f)h+fk$.
Consider

$$
V=\frac{f(k-l)}{f'}=\frac{(1-f)(l-h)}{f'}.
$$

At each $a\in A$ the relevant ratio has residue $j_a V(a)$,
with zero for a removable pole. Indeed $f'/f$ has residues
$j_a,-j_a$ at zeros and poles, and $f'/(1-f)$ has residue
$-j_a$ at one-points. These formulas also give regularity of $V$
at every mark, with $V(-1)=0$ if marked. At $\pm i\alpha$ it
vanishes. Its other possible finite poles are bounded by the
multiplicities in $C$. Since $V=O(t)$ at infinity, write

$$
V=\beta(t^2+\alpha^2)W/C,\qquad \beta=\delta/\alpha^2 .
$$

Thus $\deg W\le r-1$ and the sign and vanishing conditions in
(1) hold. The nonreal point $t=i\alpha$ corresponds to $u=\xi^2$
for the root $\xi=-\delta+i\sqrt{1-\delta^2}$ of $a^+$.
Divisibility gives $k(i\alpha)=l(i\alpha)=-\xi$.
The partial fractions for $k$ read

$$
k(t)=k(\infty)+\beta\sum_{a\in Z}
\frac{(a^2+\alpha^2)w_a}{t-a}. \tag{3}
$$

Comparison at $i\alpha$ gives
$\sum_{a\in Z}w_a=1$ and $k(\infty)=\delta+\beta\sum_{a\in Z}a w_a$.
Evaluation at $-1$ now gives

$$
k(-1)=\beta(1+\alpha^2)\sum_{a\in Z,\ a>-1}\frac{a w_a}{1+a}.
$$

The same calculation for $l,D$ proves the other inequality and
the pole weight sum.

## Sufficiency

Given (1), define $V$ by the displayed formula and take $k$ from
(3) with the indicated constant. Then $k(i\alpha)=-\xi$ and
$k(-1)\ge0$. Set

$$
l=k-V f'/f,\qquad h=l-V f'/(1-f).
$$

The zeros of $f'$ off the fibers cancel all possible poles coming
from $C$. The zero of $V$ cancels the singularities at the nonreal
one-points. At real zeros the principal parts of $k$ and $V f'/f$
cancel. Thus $l$ has only the indicated pole terms on $D$, with
residues $j_a V(a)$. At a pole of $f$, $f'/(1-f)$ has residue
$j_a$, so these terms in turn cancel for $h$. Its poles are on
$O$ with the same residue rule. Both functions are bounded at
infinity. We have $l(i\alpha)=k(i\alpha)$, giving the pole weight
sum and $l(-1)\ge0$ as above. The identity $l=(1-f)h+fk$
gives $h(-1)\ge0$ since $f(-1)\le0$ when finite, and
$h(-1)=k(-1)$ when $f$ has a pole there.

Use the inverse triple $H,K,L$ and multiply by $h,k,l$ respectively
to form the even parts. Every finite pole in $u$ is canceled by
the corresponding odd part. A pole at $t=1$ can increase its degree
in $u$ by one only when it has lost at least one degree. Thus both
rows have degree bounds $d-2,d-1,d$ in $u$. By (2) each resulting
polynomial in $s$ is quasi-stable. The values at $\pm i\alpha$
give divisibility of the last two by $a^+$, and dividing preserves
quasi-stability. The identity between the ratios gives the plant
identity after division, with precisely the required budgets.
This proves the test.
