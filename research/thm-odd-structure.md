---
id: T-ODD-STRUCTURE
status: proved
statement: "At odd cap n every primitive relaxed triple has at least n strictly left-half-plane roots in total, counted with multiplicity. At a primitive maximum there are exactly n, exactly one polynomial vanishes at zero and exactly one loses degree, both with odd multiplicity. A nonprimitive maximum can only come from the preceding even cap in a tie."
requires: [D-STABILIZATION, L-CLOSURE, L-BOUNDARY-RANK, T-LIFT-EQUALITY]
---

# A sharp root count at odd caps

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-BOUNDARY-RANK](lem-boundary-rank.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Let $n$ be odd. The root count below is a **lower** bound at
every [primitive triple](lem-boundary-rank.md). Together with the
rank bound it forces equality at an optimum. The argument makes
no assumption about how the two consecutive thresholds compare.

## Three divisibilities

Orient a primitive triple to positive gain by [reversal](lem-closure.md#reversal).
Normalize $x(1)=1$. Since $z(0)+y(0)=x(0)$ and all coefficients
are nonnegative, $x(0)=0$ would give a common factor $s$.
Write $u=s^2$ and

$$
x=D_x(u)X(s),\quad
y=D_y(u)s^{e_y}Y(s),\quad
z=D_z(u)s^{e_z}Z(s).
$$

Here $X,Y,Z$ are strictly Hurwitz of degrees $k_x,k_y,k_z$,
the $D_i$ have only nonpositive real roots, and $e_y,e_z\in\{0,1\}$
record the parity of the zero multiplicities. All even powers of
$s$ at zero are included in the $D_i$. At most one of $y,z$
vanishes at zero, so $e=e_y+e_z\le1$. The $D_i$ are pairwise
coprime, since any shared imaginary-axis zero would also be a
zero of the third polynomial by the plant identity.

Put $A=a_\delta X$, $B=s^{e_y}Y$, $C=s^{e_z}Z$. For polynomials
in $s$ use the alternating form in $u$

$$
[p,q]=\frac{p(s)q(-s)-p(-s)q(s)}{2s}.
$$

We have $[B,C]\ne0$. Otherwise $y/z$ would be even. At least two
degree budgets are met by the leading coefficient equation, so at
least one of $y,z$ has odd degree. Evenness of the ratio would then
make **both** degrees odd. Neither polynomial could have a strictly
negative real root. Indeed at its positive reflection both are
nonzero, so the root would be shared by evenness, and also by $x$
since $a_\delta$ has no such root. Each odd-degree quasi-stable
polynomial would therefore vanish at zero, a contradiction.

The identity $D_z C=D_x A+(u-1)D_y B$ now gives three nonzero
minors and the divisibilities

$$
D_x\mid[B,C],\qquad (u-1)D_y\mid[C,A],\qquad D_z\mid[A,B].
$$

For example $D_z[B,C]=-D_x[A,B]$ and
$D_z[C,A]=-(u-1)D_y[A,B]$. Use pairwise coprimality and
$D_z(1)\ne0$.

## Counting the degrees

Put $k=k_x+k_y+k_z$ and $d_i=\deg i$ for $i=x,y,z$.
Twice the degree in $u$ of $[p,q]$ is at most
$\deg p+\deg q-1$. The three divisibilities give respectively

$$
\begin{aligned}
d_x-k_x &\le k_y+k_z+e-1,\\
d_y-k_y-e_y+2 &\le k_z+e_z+k_x+1,\\
d_z-k_z-e_z &\le k_x+k_y+e_y+1 .
\end{aligned}
$$

Thus $n=\max(d_x,d_y,d_z-2)\le k+e-1\le k$. The count of
strict roots is invariant under reversal.

At a maximum [L-BOUNDARY-RANK](lem-boundary-rank.md) forces $k=n$,
so $e=1$. Exactly one polynomial vanishes at zero, to odd order.
The total budget $3n+2$ exceeds $k$ by an even number. All nonzero
imaginary roots come in pairs, so the sum of degree losses must be
odd. Since at least two budgets are met, just one polynomial loses
degree and the loss is odd. Reversal interchanges the assertions
about zero and degree loss, so both hold for either sign.

## The corrected specification

At a primitive maximum there are $2n+2$ boundary roots in the
budgets, counting zero and infinity. One possible reduction lists the losses,
zero factors and imaginary conjugate pairs with multiplicities.
For each resulting pattern the [square matrix](lem-boundary-rank.md#at-a-maximum)
gives the following polynomial conditions on $\delta$ and all
distinct positive parameters $\gamma_i$ of the pairs.

$$
\det M=0,\qquad \partial_{\gamma_i}\det M=0\quad\text{for all }i.
$$

The residual factors are recovered from its one-dimensional kernel.
Retain the prescribed rank, root signs and degrees. There is one
equation per unknown, without any claim that all solutions are
isolated. Each retained triple gives a lower bound by
[L-CLOSURE](lem-closure.md). To obtain properness orient to positive
gain and reverse at $n$ if $d_x<n$, since $x(0)\ne0$ in that
orientation.

For a nonprimitive maximum, cancellation of a common factor
or simultaneous degree loss gives a relaxed triple at cap $n-1$.
Cap zero is impossible for $\delta>0$ by the negative linear
coefficient of $z$ in the normalization $x(1)=1$. Thus $n\ge3$
and the two thresholds must agree. The reduced triple is an
[even-cap maximum](thm-lift-equality.md). No second degree can
be removed since $\delta_{n-2}^*<\delta_{n-1}^*$. Accordingly
the only additional cases are the even optimum itself and its
multiples by a common real quasi-stable linear factor, up to scale.
In particular whenever the odd cap strictly improves, **all**
its relaxed maxima obey the sharp count and determinant conditions.

From cap nine the [odd polygon rule](thm-odd-tree.md)
determines the two ends and every multiplicity directly from
a tree. The [common selector](thm-common-selector.md) avoids
listing patterns at any order.
