---
id: T-NINE
status: computer-assisted
statement: "The first odd tie is δ₉*=δ₈*. Every relaxed ninth-order maximum is an eighth-order maximizer times a common nonzero quasi-stable polynomial of degree at most one, up to scaling and reversal."
requires: [T-EIGHT, T-TEN-TWELVE, T-ODD-TREE, T-ODD-STRUCTURE, L-SUPERLEVEL, L-BOUNDARY-RANK, T-ODD-EQUALITY, T-FIVE, T-SEVEN, T-SMALL]
---

# The first plateau occurs at nine

[Structure](main-structure.md) · [T-EIGHT](thm-eight.md) · [T-TEN-TWELVE](thm-ten-twelve.md) · [T-ODD-TREE](thm-odd-tree.md) · [T-ODD-STRUCTURE](thm-odd-structure.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [L-BOUNDARY-RANK](lem-boundary-rank.md) · [T-ODD-EQUALITY](thm-odd-equality.md) · [T-FIVE](thm-five.md) · [T-SEVEN](thm-seven.md) · [T-SMALL](thm-small.md)

The [eventual plateau test](thm-odd-equality.md) is deliberately
conservative. Here an exact finite calculation using the
[odd polygon rule](thm-odd-tree.md) locates the first equality.
We give the integer polynomial operations, signs and endpoint
checks for reproduction.

## Four possibilities

Suppose there is a primitive ninth-order maximum, oriented
positively. Write $T=4\delta^2$, $T_8=4(\delta_8^*)^2$ and

$$
H(T)=18T^3-82T^2+53T+2,\qquad
a=37658/10000,\qquad b=37986/10000 .
$$

By [T-EIGHT](thm-eight.md) and [T-TEN-TWELVE](thm-ten-twelve.md),

$$
a<T_8\le T<b.
$$

Here $T_8$ is the only root of $H$ in $[a,b]$. Substitute
$T_8=2+p+1/(3p)$ and use the cubic for $p$ in T-EIGHT.
Equivalently eliminate $p$ by the resultant to get $27H(T)$.
The derivative of $H$ is positive on $[a,b]$, and direct
substitution gives $3.76583<T_8<3.76584$.
In particular $4-T_8$ is between $0.23416$ and $0.23417$.

The associated tree has parameter at least that of the primitive
triple by [L-SUPERLEVEL](lem-superlevel-tree.md). Comparing the
[ten-cap table](index-tree-boxes.md#centers-and-checks), with
the error below $10^{-7}$ in $4-T$ from T-TEN-TWELVE, leaves
just rows $5,6,7,8$. The other ten rows all have $4-T>0.242$.
The following table gives the full boundary factors $B_x,B_y,B_z$
and strict degrees from T-ODD-TREE. Put $u=s^2$ and use positive
variables $X,Y$ for the two interior frequencies squared.

| Row | $B_x$ | $B_y$ | $B_z$ | $(k_x,k_y,k_z)$ |
|---:|---|---|---|---|
| 5 | $(u+X)^2$ | $u+Y$ | $s^9$ | $(5,2,2)$ |
| 6 | $(u+X)^3$ | $u+Y$ | $s^7$ | $(3,2,4)$ |
| 7 | $(u+X)^3$ | $1$ | $s^7(u+Y)$ | $(3,4,2)$ |
| 8 | $(u+X)^2$ | $1$ | $s^7(u+Y)$ | $(5,2,2)$ |

In particular no placement of two distinct frequencies for a
single vertex has to be assumed away.

## Two discriminants

For each row take the $12$-by-$12$ coefficient matrix $M$ with
columns in the basis $1,s,\ldots,s^{11}$ given by

$$
s^j(s^2-Bs+1)B_x,\quad s^j(s^2-1)B_y,\quad -s^j B_z,
$$

taking each group in order with $0\le j\le k_i$ for that group.
Use $B=2\delta$. Divide $\det M$ by $X^e$ as tabulated below
and replace $B^2$ by $T$ to obtain $F$ (all powers of $B$ are
even). Set

$$
G=\operatorname{disc}_Y F / L,\qquad
R=\operatorname{disc}_X G .
$$

Each division in this calculation is exact. By
[L-BOUNDARY-RANK](lem-boundary-rank.md#at-a-maximum) a primitive
maximum satisfies $F=F_X=F_Y=0$. This implies $G=G_X=0$.
Indeed $F$ is cubic in $Y$. Translate its putative repeated root
to zero by a **constant** translation. Its constant and linear
coefficients vanish there and the $X$ derivative of its constant
coefficient vanishes too. The cubic discriminant formula gives
the assertion even when the cubic leading coefficient vanishes.
The divisor $L$ is positive. Thus $R(T)=0$.

| Row | $e$ | $\deg_{X,Y,T}F$ separately | $L$ | $(\deg_X G,\deg_T G)$ | $\deg R$ |
|---:|---:|---|---|---|---:|
| 5 | 3 | $(8,3,3)$ | $X^9$ | $(23,11)$ | 366 |
| 6 | 6 | $(6,3,2)$ | $X^6$ | $(18,7)$ | 181 |
| 7 | 1 | $(8,3,2)$ | $(X+1)^6$ | $(20,7)$ | 212 |
| 8 | 2 | $(8,3,3)$ | $(X+1)^4$ | $(20,11)$ | 291 |

Here are the sign checks. Divide $R$ by the indicated factor
and make the quotient $J$ monic. For $l=\deg J$ the last column
counts the negative, zero and positive coefficients of

$$
(1+v)^l J\left(\frac{a+bv}{1+v}\right).
$$

| Row | Divisor | $l$ | Counts $(-,0,+)$ |
|---:|---|---:|---|
| 5 | $T^{10}(T-4)^{36}$ | 320 | $(0,0,321)$ |
| 6 | $T^6(T-4)^{18}H^2$ | 151 | $(152,0,0)$ |
| 7 | $(T-1)^6 T^8(T-4)^{32}H^2$ | 160 | $(0,0,161)$ |
| 8 | $T^{10}(T-4)^{21}$ | 260 | $(261,0,0)$ |

For exact replication one may compute $R$ by interpolation to
avoid a large polynomial resultant. For $d=\deg_X G$, use
$N=(2d-2)\deg_T G$. Evaluate the discriminant of $G(X,7+j)$
for $j=0,\ldots,N$, checking that the degree in $X$ remains
$d$. For a polynomial $P$ of degree $d$ the discriminant is
$(-1)^{d(d-1)/2}\operatorname{Res}(P,P')/\operatorname{lc}(P)$.
Its homogeneity in the coefficients gives the degree bound $N$.
With samples $r_j$, recover $R(T)$ by summing
$\Delta^j r_0\binom{T-7}{j}$, using forward differences.
For the sign column, start with the leading coefficient of
$J$ and at step $k=1,\ldots,l$ multiply the accumulated
polynomial by $a+bv$ and add the next coefficient of $J$ times
$(1+v)^k$. All operations are rational.

These signs exclude every $T$ in the interval except $T_8$ in
rows 6 and 7. In particular a strict improvement is impossible.

## The root at the previous threshold

The cubic $H$ is irreducible by reduction modulo five. Work in
$\mathbb Q[T]/(H)$ at the embedding $T=T_8$. The remaining
checks are small polynomial gcds. In both rows the monic gcd
in $X$ of $G$ and $G_X$ is $X-P$, where

$$
P=(-18T^2+172T-211)/117 .
$$

After substituting $X=P$, take the monic gcd in $Y$ of
$F,F_Y,F_X$ (differentiate before substituting). It is $Y-Q_i$
with

$$
Q_6=(198T^2-722T+267)/416,\qquad
Q_7=(-18T^2+133T-133)/39.
$$

These checks use ordinary Euclidean division, reducing
$18T^3$ to $82T^2-53T-2$ in the coefficients. Reduction also
gives $P=p$ of T-EIGHT, $Q_6=p^2/(2p^2-2)$ and $Q_7=3p-T+2$.
For the first equality substitute $T=2+p+1/(3p)$ and reduce
by $3p^3+3p^2-8p-6=0$.

In row 6 the boundary factors therefore divide the three
[eighth-order polynomials](thm-eight.md#the-witness), as they
do in row 7. After division, both that triple and its multiple
by $s$ fit the residual degree bounds in the first table.
They give two independent kernel vectors of $M$, contradicting
the one-dimensional kernel at a primitive maximum.

Hence all ninth-order maxima are the nonprimitive ones described
in [T-ODD-STRUCTURE](thm-odd-structure.md), and
$\delta_9^*=\delta_8^*$. The earlier odd orders improve strictly
by [T-SMALL](thm-small.md), [T-FIVE](thm-five.md) and
[T-SEVEN](thm-seven.md).
