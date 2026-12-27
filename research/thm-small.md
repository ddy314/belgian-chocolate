---
id: T-SMALL
status: proved
statement: "At caps n=1,2,3,4 the full threshold δ_n* is cos(π/(2n+2)). At caps two and four the positive projected triples at equality are unique up to scale."
requires: [D-STABILIZATION, L-CLOSURE, L-ODD-PART]
---

# The first four caps

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md)

Use $T=4\delta^2-2$, $D=2-T$, $v=T-1$. The low-order witnesses
are classical, see [Charles and Boston](../docs/REFERENCES.md#cb)
and [Ji, Wang and Yu](../docs/REFERENCES.md#jwy). Here are direct
upper bounds allowing every proper numerator. Work with relaxed
triples oriented to have nonnegative coefficients by reversal.

## Even caps

At cap two normalize $H=1$ in [the projection](lem-odd-part.md).
Equation (2) there at $j=1$ gives $v\le0$. At $T=1$ this forces
$L=u^2$, $K=1$.

At cap four it suffices to treat $T>1$, so $H$ cannot be constant
by the same inequality. Write $H=u+b$. At $j=1,2$ obtain

$$
1\ge vb,\qquad Db\ge v.
$$

Thus $v^2\le D$, or $T\le(1+\sqrt5)/2$. At equality
$b=T$ and $L$ is a multiple of $u^3$. Its leading coefficient is
$D(1+T)=1$, so $K=T$. In both cases the indicated triples satisfy
(1), giving the lower bounds by [L-CLOSURE](lem-closure.md).

## Odd caps

Write $x=\sum x_j s^j$ with coefficients extended by zero. Summing
the plant identity through index $j$ over indices of the same parity
as $j$ gives

$$
x_j+2\sum_{k\ge1}x_{j-2k}\ \ge\
2\delta\sum_{k\ge0}x_{j-1-2k}.
$$

The slack is $y_j+\sum_{k\ge0}z_{j-2k}$. At cap one this gives
$x_1\ge2\delta x_0$ and $x_0\ge\delta x_1$, hence
$\delta\le1/\sqrt2$. The example in [L-CLOSURE](lem-closure.md)
attains this bound in the closure.

At cap three assume $T>1$. Put $S=x_0+x_2$. Indices one and two give
$x_1\ge2\delta x_0$ and $2\delta x_1\le S+x_0$, so $x_2\ge T x_0$.
Indices three and four give

$$
2\delta S\le x_3+2x_1\le S/\delta+x_1.
$$

Consequently $TS\le2\delta x_1\le S+x_0$. Here $S>0$ since
$S\ge\delta(x_1+x_3)$ and $x\ne0$. Thus
$(T-1)(1+T)\le1$ and $T\le\sqrt2$.
At $T=\sqrt2$ take

$$
x=s^3+2\delta s^2+(T+1)s+\delta T,\qquad y=\delta T,\qquad z=s^5.
$$

Substitution uses $T^2=2$. The cubic is Hurwitz by the cubic criterion
$2\delta(T+1)>\delta T$. The stated cosines now follow from
$T=2\cos(2\arccos\delta)$.
