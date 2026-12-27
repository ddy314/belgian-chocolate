---
id: L-ODD-PART
status: proved
statement: "At cap 2m, m≥1, a relaxed triple exists exactly when L=QH+(u−1)K with Q=u²−(4δ²−2)u+1 and nonzero H,K,L of degrees at most m−1,m,m+1 having nonnegative coefficients and only nonpositive real roots. For positive gain these are odd parts of x, aδ(−s)y, aδ(−s)z divided by s."
requires: [D-STABILIZATION, L-CLOSURE]
---

# Projecting to three real-rooted polynomials

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md)

Write $u=s^2$, $a^+=a_\delta(-s)$ and
$P(s)=E_P(u)+sO_P(u)$. The key point is to multiply the identity
by $a^+$ **before** taking its odd part.

## A parity fact

If $P$ is real quasi-stable with nonnegative coefficients and $O_P\ne0$,
then $O_P$ has only nonpositive real zeros. The ratio $E_P/O_P$ is
regular at zero, has at most simple finite poles, and grows at most
linearly at infinity.

Indeed, factor $P=s^j B(s^2)R(s)$ with $B$ a product of factors
$u+\beta$, $\beta>0$, and $R$ strictly Hurwitz with positive constant
term. If $R$ has degree $k>0$, the continuous argument of $R(iw)$
increases strictly from $0$ at $w=0$ to the limit $k\pi/2$ as
$w\to\infty$. Each root $-a+ib$ contributes derivative
$a/(a^2+(w-b)^2)>0$. The limiting argument follows by pairing conjugates.
The crossings of integer and half-integer multiples of $\pi$ give
$\lfloor(k-1)/2\rfloor$ simple negative roots of $O_R$ and
$\lfloor k/2\rfloor$ of $E_R$, respectively. These are their degrees.
Both parts have positive constant terms.

After cancelling $u^{\lfloor j/2\rfloor}B$, the ratio is $E_R/O_R$
for even $j$ and $uO_R/E_R$ for odd $j$. This proves the assertions,
including the case of constant $R$ where only odd $j$ is possible.

## Projection and converse

Normalize $x(1)=1$ and use [reversal](lem-closure.md#reversal) if
necessary to make $y(1)>0$. The polynomials $x,y,z$ then have
nonnegative coefficients. Put

$$
T=4\delta^2-2,\qquad Q(u)=a_\delta(s)a^+(s)=u^2-Tu+1,\qquad
(H,K,L)=(O_x,O_{a^+ y},O_{a^+ z}).
$$

Taking the odd part of $a^+ z=Qx+(u-1)a^+ y$ gives

$$
L=QH+(u-1)K. \tag{1}
$$

The factors $a^+ y,a^+ z$ are quasi-stable. As $a^+$ has all three
coefficients positive, $K,L$ are nonzero. Also
$L(1)=(2-T)H(1)>0$. The parity fact applies to all three polynomials.
The degree bounds follow by counting odd powers through
$2m,2m+2,2m+4$.

Conversely, any such triple gives the relaxed witness

$$
x=a^+H(s^2),\qquad y=K(s^2),\qquad z=L(s^2).
$$

The [budget perturbation](lem-closure.md) works even if one of these
degrees drops. In particular, a sharp upper bound on (1) covers all
proper numerators of both signs.

## Coefficient inequalities

Let $h_i,k_i,l_i$ denote coefficients in ascending order, extended
by zero outside the respective ranges. Write $D=2-T$, $v=T-1$.
Summing coefficients of (1) through index $j$ gives

$$
h_j-vh_{j-1}+D\sum_{i=0}^{j-2}h_i
=k_j+\sum_{i=0}^j l_i\ \ge 0,\qquad
L(1)=D H(1). \tag{2}
$$

Equality forces $k_j$ and every $l_i$ through $j$ to vanish.
These conditions already give sharp answers at caps
[two and four](thm-small.md), [six](conj-six.md) and [eight](thm-eight.md).

The projection and (2) are local deductions. The parity fact is the
elementary argument form of Hermite–Biehler.
