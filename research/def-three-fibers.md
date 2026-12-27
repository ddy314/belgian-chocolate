---
id: D-FIBERS
status: proved
statement: "For m≥1, δ₂ₘ* maximizes δ for real rational maps of degree at most m+1 with a simple zero at infinity, simple one-points ±iα where α=δ/√(1−δ²), and all remaining points over 0,1,∞ in [−1,1]. One may require positive leading term at positive infinity."
requires: [D-STABILIZATION, L-CLOSURE, L-ODD-PART]
---

# Three fibers on a segment

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md)

A fiber over a value is the set of its preimages, counted with local
multiplicities. For $0<\delta<1$ put

$$
\alpha=\frac{\delta}{\sqrt{1-\delta^2}},\qquad
t=\frac{u+1}{u-1},\qquad u=\frac{t+1}{t-1}.
$$

The nonpositive $u$-axis, including infinity, goes to $[-1,1]$.
The point $u=1$ goes to infinity, and

$$
Q(u)=u^2-(4\delta^2-2)u+1
=(1-\delta^2)(u-1)^2(t^2+\alpha^2).
$$

Call a real rational map $f$ of degree $d$ **admissible on the segment**
if it has the following fibers and normalization.

| Value | Prescribed simple points | All other points |
|---|---|---|
| $0$ | $\infty$ | $d-1$ in $[-1,1]$ |
| $1$ | $i\alpha,-i\alpha$ | $d-2$ in $[-1,1]$ |
| $\infty$ | none | $d$ in $[-1,1]$ |

Require $f(t)=c/t+O(1/t^2)$ with $c>0$. Reflection $t\mapsto-t$
can always arrange this sign. Then $0<f<1$ on $(1,\infty)$ and
$f<0$ on $(-\infty,-1)$.

## Equivalence

From [L-ODD-PART](lem-odd-part.md) form

$$
f(t)=\frac{(u-1)K(u)}{L(u)},\qquad
1-f(t)=\frac{Q(u)H(u)}{L(u)}. \tag{1}
$$

These have the stated fibers after cancellation. To see every degree
loss explicitly, multiply each of
$(u-1)K,L,QH$ by $(t-1)^{m+1}$. A polynomial of degree $j$ in
$u$ acquires $m+1-j$ zeros at $t=1$. The denominator has degree
$m+1$ in $t$ since $L(1)>0$ in $u$. The numerator has degree $m$
since $K(1)>0$. Common factors can only remove points on the segment,
and the resulting $d$ is between two and $m+1$.

Conversely, write $f=P/R$ with coprime real polynomials and $R$
monic of degree $d$. Then $\deg P=d-1$ and
$R-P=(t^2+\alpha^2)S$ with $S$ monic of degree $d-2$. Take

$$
L=(u-1)^d R(t),\quad
K=(u-1)^{d-1}P(t),\quad
H=\frac{(u-1)^{d-2}}{1-\delta^2}S(t).
$$

Every real root $r$ on the segment contributes the factor
$(1-r)u+(1+r)$, a positive constant when $r=1$. All three polynomials
therefore have nonnegative coefficients and only nonpositive roots.
They satisfy (1) and give a relaxed triple at cap $2d-2$.
The maximum assertion follows from [L-CLOSURE](lem-closure.md).
Maximizing $\alpha$ is equivalent to maximizing $\delta$.

## Why the endpoint matters

If $f(1)=0$ then $S(1)R(1)\ne0$ and $P(1)=0$.
Thus $\deg H=d-2$, $\deg L=d$, $\deg K\le d-2$.
The leading coefficients of $L$ and $H$ agree by $L=QH+(u-1)K$.
One common scaling gives both monic, exactly as required by the
[displayed factor family](conj-configuration.md). If $f(-1)=\infty$
as well, $L(0)=0$ and $H(0)K(0)>0$.

This segment formulation is a consequence of the local projection.
The related disk variable $w=(s-1)/(s+1)$ gives $t=(w+w^{-1})/2$.
