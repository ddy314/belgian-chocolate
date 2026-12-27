---
id: T-TREE-CIRCUITS
status: proved
statement: "In polynomial bit time in m one can reduce exact comparison of two m-leaf tree values, including ties, to two signs of polynomial-size division-free integer circuits. Their intermediate bit lengths are 2^O(m). The same holds against a rational input of l bits with polynomial construction time in m,l and bit lengths 2^O(m) poly(l+1)."
requires: [L-TREE-CONDITION, T-TREE-BITS, L-TREE-SEPARATION, T-TREE-FACTORS]
---

# Short integer circuits for exact tree comparison

[Fixed orders](main-fixed-order.md) · [L-TREE-CONDITION](lem-tree-conditioning.md) · [T-TREE-BITS](thm-tree-bits.md) · [L-TREE-SEPARATION](lem-tree-separation.md) · [T-TREE-FACTORS](thm-tree-factors.md)

We construct ordinary integer computations starting at $0,1$
with addition, subtraction and multiplication, allowing a
previous result to be used more than once. Testing positivity
of the output of such a circuit is called
[PosSLP](../docs/REFERENCES.md#integer-circuits). Circuit size
counts operations. Evaluating them in bit operations can cost
much more.

## Initialization

For $m=1$ use $\delta^2=3/4$ directly. Otherwise put $d=m+1$.
Use the [quadratic system](lem-tree-conditioning.md#keeping-the-equations-quadratic)
$G(z)=0$, with $T=\alpha^2$ one of its coordinates. Denote
its chosen solution by $z_*$, its Jacobian by $J(z)$, and
$J(z_*)$ by $A$. Take

$$
M=2^{20000d^2},\qquad D=32 M^5.
$$

By L-TREE-CONDITION, $M$ bounds $\|A^{-1}\|$, $\|z_*\|$,
the Jacobian norm and its Lipschitz constant in a unit
neighborhood, in maximum norms.

Obtain a dyadic $z$ within $1/(16D M^3)$ of $z_*$. Use
[T-TREE-BITS](thm-tree-bits.md) for the vertex positions
and $\delta$. Compute $T=\delta^2/(1-\delta^2)$,
$p=\sum_L(-a)+\sum_H a$ with repetitions, and all partial
products. This needs polynomial bit time. Indeed $T\le2^{28}$,
and a change of size $\epsilon\le1$ in the positions
changes any partial product by at most $d3^d\epsilon$
in coefficient sum by telescoping. The required precision
including rounding is $O(d^2)$ bits.

Invert the rational matrix $J(z)$ and round its inverse
to a dyadic matrix $B$ with norm error at most $1/(8D)$.
The exact inversion at this stage costs polynomial bit
time by clearing denominators and bounding minors. Since
$\|A^{-1}(J(z)-A)\|\le M^2\|z-z_*\|<1/2$, the inverse
exists with norm at most $2M$ and

$$
\|J(z)^{-1}-A^{-1}\|\le2M^3\|z-z_*\|.
$$

Consequently $e=\max(\|z-z_*\|,\|B-A^{-1}\|)\le1/(2D)$.

## Iterating the point and the inverse

Carry out the following updates **without rounding**.

$$
z'=z-BG(z),\qquad B'=2B-BJ(z')B. \tag{1}
$$

With $u=z-z_*$ and $V=B-A^{-1}$, the Taylor remainder
$\|G(z)-Au\|$ is at most $M\|u\|^2$. Thus
$\|z'-z_*\|\le4M^2 e^2$. In the matrix step,

$$
B'-A^{-1}=-VAV+B(A-J(z'))B.
$$

This gives $e'\le D e^2$, keeping both error bounds in
force for all iterations. After $j$ steps,

$$
e_j\le D^{-1}2^{-2^j}. \tag{2}
$$

There are polynomially many scalar operations per step.
Crucially, their **degree per step** is bounded independently
of $m$. If all entries start a step on the grid $2^{-k}$,
then $G(z)$ is on the grid $2^{-2k}$, $z'$ and $J(z')$
on $2^{-3k}$, and $B'$ on $2^{-5k}$. Use a common grid
$2^{-5k}$ for the result. At each gate keep the scaled
integer and align additions by powers of two produced by
repeated squaring. Ordinary binary expansion produces
the initial integers from $0,1$. The magnitudes of unscaled
intermediate entries are bounded by a fixed polynomial in
$M,d$ by (1) and the quadratic equations, also for partial
sums in each product. The scaled integer bit lengths through
step $j$ are bounded by $5^j\operatorname{poly}(d)$.

## Separating the signs

Choose an integer $b$ with $2^b\ge R$ from the
[uniform comparison precision](lem-tree-separation.md#a-uniform-comparison-precision).
Use the given factorial bounds and integer bit lengths to
obtain $b=2^{O(m)}$ in binary in polynomial bit time. For
example if $D_0,V_0$ are the determinant dimension bound and
row bound there, put

$$
h=D_0(\operatorname{bits}(D_0)+\operatorname{bits}(1+V_0)),
\quad b=2D_0(\operatorname{bits}(2D_0)+D_0+h).
$$

Then $H_*\le2^h$ and $R\le2^b$ in that proof. Two unequal
values of $\delta^2$ differ by at least $2^{-b}$.
The same bound holds for the two $T$ values since
$x\mapsto x/(1-x)$ has derivative at least one on $[0,1)$.

For comparison against a rational $a/q\in(0,1)$ of bit
length $l$, square it first. If $P_*$ is the polynomial
of [L-TREE-SEPARATION](lem-tree-separation.md), then

$$
q^{2D_0}P_*(x+a^2/q^2)
$$

is a nonzero integer polynomial with coefficient sum
at most $2^{2lD_0+D_0+h}$. As in that lemma remove
any power of $x$ and compare the nonzero constant term
to the other terms. Increasing $b$ by $2lD_0+D_0+h$
therefore suffices. Use $a^2/(q^2-a^2)$ as the exact
second $T$ and clear its positive denominator at the end.

Take $j$ least with $2^j\ge b+4$. Form the difference
$X$ of the two approximate $T$ values, using (2) for
each approximated one. Test the signs of

$$
X-2^{-b-1},\qquad -X-2^{-b-1}
$$

after scaling to integers. Both signs are negative in a
tie. Otherwise exactly one is positive and gives the
order, since the total approximation error is at most
$2^{-b-3}$. This works even for two descriptions of the
same algebraic number.

The iteration count is $O(m+\log(l+1))$, taking $l=1$
for the tree comparison. All exponent bookkeeping and
circuit construction take polynomial bit time in $m,l$.
The final scaling and the intermediate grids cost at most
$2^{O(m)}\operatorname{poly}(l+1)$ bits per integer.
In particular the [exact search](thm-circuit-search.md)
can count just elementary integer operations and signs
without assuming any primitive operation on real algebraic
numbers.
