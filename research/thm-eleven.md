---
id: T-ELEVEN
status: computer-assisted
statement: "At cap eleven δ₁₁*=δ₁₀*. Every relaxed maximizer is a tenth-order maximizer times a common nonzero quasi-stable polynomial of degree at most one, up to scaling and reversal."
requires: [L-ELEVEN-RANGES, L-ELEVEN-SIGNS, T-ODD-TREE, T-ODD-STRUCTURE, T-TEN-TWELVE, L-CLOSURE]
---

# The eleventh order also ties

[Structure](main-structure.md) · [L-ELEVEN-RANGES](lem-eleven-ranges.md) · [L-ELEVEN-SIGNS](lem-eleven-signs.md) · [T-ODD-TREE](thm-odd-tree.md) · [T-ODD-STRUCTURE](thm-odd-structure.md) · [T-TEN-TWELVE](thm-ten-twelve.md) · [L-CLOSURE](lem-closure.md)

Suppose a primitive maximum exists at cap eleven, oriented
positively. The [one-gap ranges](lem-eleven-ranges.md) and
[stationary determinant tests](lem-eleven-signs.md) restrict
it to three small boxes. They are near cases where the old
even solution and its multiple by $s$ both fit the boundary
pattern. A determinant and all its first derivatives can
vanish at such a rank loss. We instead test the necessary
phase equations on **all** possible kernel vectors there.

## Two phase equations per row

Use the matrix and boundary factors of
[L-ELEVEN-SIGNS](lem-eleven-signs.md#the-polynomials).
Write $X,Y,Z$ for the strict residual factors in that column
order and $W=E_W(u)+sO_W(u)$ for any polynomial, $u=s^2$.
The signed [stationarity equations](thm-odd-tree.md#a-signed-stationarity-condition)
imply the following tests.

* At a fixed frequency of $x$ or $y$, $E_{XY}(-a_i)=0$.
* At a fixed frequency of $x$ or $z$, $O_{XZ}(-a_i)=0$.

Indeed the functional at an $x$ root is $-XY/C$, and at a
$y$ root it is $XY/C$, with $C=-B_z$ purely imaginary and
nonzero there. Thus $XY$ is purely imaginary. At a $z$ root
the functional is $-ZX/((s^2-1)B_y)$, forcing $XZ$ real.
At an $x$ root use $(s^2-1)B_yY=B_zZ$ to get the same
conclusion. All these evaluations are at $s=i\sqrt{a_i}$.

## Bounding the kernel without division

Write $r=X_{k_x}/X_0>0$ for the ratio of leading and constant
coefficients. Keep twelve rows of $M$ as indicated below,
with indices starting at zero. In these rows delete the two
columns for $X_0,X_{k_x}$ to obtain $N$, keeping the other
columns in order. For any linear form $g$ on the coefficient
vector write $g'$ for its row after the same two deletions.
For $j=0,k_x$ write $m_j$ for the retained part of the
corresponding original column and $g_j$ for its entry in $g$.
Use

$$
d_j(g)=\det\begin{pmatrix}N&m_j\\ g'&g_j\end{pmatrix},
\qquad \widehat g=d_0(g)+r d_{k_x}(g).
$$

At every kernel vector $\widehat g=(\det N)g/X_0$, by
multilinearity of the determinant and the retained equations.
This identity needs no inverse. In the following tests use
$g=E_W(-a_i)$ or $O_W(-a_i)$, writing $\widehat E_W$ and
$\widehat O_W$ for the corresponding linear polynomials in $r$.

| Row | Omitted rows | Expression required to vanish | Indices $i$ |
|---:|---|---|---|
| 16 | $2,3$ | $\widehat E_X\widehat E_Y-a_i\widehat O_X\widehat O_Y$ | $0,1$ |
| 19 | $12,13$ | $\widehat E_X\widehat O_Z+\widehat O_X\widehat E_Z$ | $0,1$ |
| 15 | $0,1$ | $\widehat E_X\widehat E_Y-a_i\widehat O_X\widehat O_Y$ | $1,2$ |

Use the full [small boxes](lem-eleven-signs.md#three-small-boxes)
with the $T$ interval replaced by $1.94895\le B\le1.94905$
for the determinant evaluation. Squaring verifies coverage.
For each $d_j(g)$ expand its polynomial in the original $a_i$
and $B$, take the tensor Bernstein array at its actual
separate degrees by the [same rational formula](lem-eleven-signs.md#subdivision-rules),
and bound by the minimum and maximum entries. For each quadratic
in the table multiply the two linear forms using these intervals,
adding the two cross products for the middle coefficient.
Multiply by the interval for $a_i$ where indicated.
The resulting enclosures, enlarged outward, are as follows.
There is **no** monomial division or other normalization in
these determinant calculations.

| Row | $i$ | Constant | Linear | Quadratic |
|---:|---:|---|---|---|
| 16 | 0 | $[2958,3067]$ | $[22612,22792]$ | $[-795,-775]$ |
| 16 | 1 | $[-480,-469]$ | $[944,957]$ | $[50,52]$ |
| 19 | 0 | $[122911,133548]$ | $[354863,380452]$ | $[-67954,-63070]$ |
| 19 | 1 | $[9430,10765]$ | $[73360,78672]$ | $[-2772,-2481]$ |
| 15 | 1 | $[7,7.73]$ | $[-44.34,-41.46]$ | $[-6.96,-6.38]$ |
| 15 | 2 | $[9.29,10.18]$ | $[-41.35,-38.64]$ | $[-7.68,-7.08]$ |

For row 16 the first quadratic is positive on $[0,1]$
by concavity and the second is positive for $r\ge1$.
For row 19 the second is positive on $[0,10]$ by concavity
and the first is negative and decreasing from 10.
For row 15 the second is positive through $1/5$ and the
first is negative from $1/5$. Thus no positive $r$ passes
both tests in any row.

## Conclusion

There is no primitive eleventh-order maximum. By
[T-ODD-STRUCTURE](thm-odd-structure.md) the only possibilities
are the preceding even maximizers with a common quasi-stable
factor of degree zero or one, up to scaling and reversal.
All such multiples are feasible in the relaxed budgets.
[T-TEN-TWELVE](thm-ten-twelve.md) specifies the unique
positively oriented even solution up to scale. Hence

$$
\delta_{11}^*=\delta_{10}^*,\qquad
0.9744992985<\delta_{11}^*<0.9744992988 .
$$

The strict feasible sets coincide by [L-CLOSURE](lem-closure.md).
This finite comparison is independent of the separate
[eventual plateau bound](thm-odd-plateau.md).
