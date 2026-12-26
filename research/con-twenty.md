---
id: C-TWENTY
status: proved
statement: "The worked §5 configuration of Charles and Boston with z-list [2,1,1] has an exact quasi-stable witness with 0.9808348212017845<δ<0.9808348212017849. In particular 0.9808348 belongs to F₂₀."
requires: [D-STABILIZATION, L-CLOSURE, L-ODD-PART]
---

# A rational enclosure for the worked degree-twenty example

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md)

This certifies the numerical lower bound of
[Charles and Boston](../docs/REFERENCES.md#cb), §5, Theorem 5.1.
Use the worked polynomials on p. 8 of the preprint. The
[table discrepancy](fail-twenty-row.md) concerns a different list.
The following small contraction certificate is independent of
the general structural proof. It gives no upper bound on $\delta_{20}^*$.

## Rational data

In the variable $u$ put

$$
\begin{aligned}
H&=(u+A_1)^4(u+A_2)^2(u+A_3)^2(u+A_4),\\
K&=k(u+B_1)^3(u+B_2)^2,\\
L&=u^7(u+C_1)^2(u+C_2)(u+C_3).
\end{aligned}
$$

Let $F$ be the coefficients from $u^{10}$ down to $u^0$ of
$(u^2+(2-4\delta^2)u+1)H+(u-1)K-L$.
The coefficient of $u^{11}$ vanishes identically.
In the order $\delta,A_1,\ldots,A_4,B_1,B_2,C_1,C_2,C_3,k$,
take the rational center $a$ given by the following exact decimals.

~~~text
  0.98083482120178469303765853
  1.18569167844961891975964295
  6.62288070414154428167865336
  0.30905546218583198291551721
  0.22925026221646055466856238
  0.54303911273002175011669041
  0.24581181198307667785789281
  4.40383846398497485734731536
  0.71634897454276933496035690
  7.46371562022922192286856545
196.18455372873152324742605272
~~~

## Finite arithmetic

Set $J=DF(a)$ and $M=J^t J-10^{-7}I$. The following are rational
bounds, with $\Delta_j$ the leading principal minors of $M$.

$$
5\cdot10^{-24}<\|F(a)\|_\infty<6\cdot10^{-24}.
$$

| $j$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $e_j$ | 8 | 13 | 17 | 21 | 23 | 28 | 31 | 34 | 36 | 34 | 29 |
| $\lfloor 10^{-e_j}\Delta_j\rfloor$ | 1 | 9 | 2 | 9 | 5 | 4 | 5 | 1 | 1 | 2 | 1 |

Here are explicit recurrences to check the arithmetic. Multiplication
by a factor $u+t$ replaces the coefficient in position $i$ by
$b_{i-1}+t b_i$ from the previous row $b$, with missing entries zero.
For the first Jacobian column take the coefficients of $-8\delta uH$.
For any root parameter remove one copy of its linear factor in the
corresponding signed term and multiply that term by the parameter's
multiplicity. For the last column use $(u-1)K/k$.
For the table start with $M^{(1)}=M$, $\Delta_0=1$ and use

$$
\Delta_j=M^{(j)}_{jj},\qquad
M^{(j+1)}_{rs}=
\frac{\Delta_j M^{(j)}_{rs}-M^{(j)}_{rj}M^{(j)}_{js}}{\Delta_{j-1}},
\qquad r,s>j .
$$

This is fraction-free elimination, equivalently successive Schur
complements scaled by the preceding minor. The table uses exact
fractions throughout. It implies positive definiteness by Sylvester's
criterion. Thus $\|J^{-1}\|_\infty\le\sqrt{11\cdot10^7}<11000$
for the induced maximum norm.

## Contraction

On $\|x-a\|_\infty\le10^{-16}$ a bound on the sum of the absolute
second partials of each output coordinate is

$$
11^2\left(8\cdot3^4\cdot8^2\cdot2^3+
2\cdot197\cdot2^5+6^2\cdot2\cdot9\right)<10^8.
$$

Indeed use the coefficient sum norm on each factor, with the
quadratic bounded by eight also after either derivative. The
linear factors and scalar are bounded by the displayed majorants
also after differentiation. There are at most $11^2$ ordered
choices of two differentiated factors in each product.

The map $x\mapsto x-J^{-1}F(x)$ has derivative norm at most
$11000\cdot10^8\cdot10^{-16}<1/1000$ on the box. Its displacement
at the center is below $11000\cdot6\cdot10^{-24}<10^{-19}$.
It therefore maps the closed box into itself and has a unique fixed
point there. All factors have the required signs. The first
coordinate gives the asserted enclosure and [L-CLOSURE](lem-closure.md)
gives strict feasibility at $0.9808348$.
