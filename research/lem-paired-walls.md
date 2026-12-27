---
id: L-PAIRED-WALLS
status: proved
statement: "At an interior vertex v separated from the ends, with R^(−5/7)≲p=q/R→0 on a mesh-bounded row within O(R⁻²) of minimum in J_G, the two terminal neighboring denominators divided by q differ by at most 1/2+4/π²+o(1). If ‖2ā/q‖≤1/20, with ā the inverse of the numerator, the signed difference is forced. The same holds for size-m winners with m^(13/85+η)≤q and q/√m small."
requires: [L-WALL-MATCH, L-ARM-PRECISION, T-ONE-STEP, T-LOCAL-PRICE, L-PRICE-TRANSFER, T-PRICE-DEFECT]
---

# Linear and quadratic tests on two integer progressions

[Structure](main-structure.md) · [L-WALL-MATCH](lem-wall-match.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [T-ONE-STEP](thm-one-step.md) · [T-LOCAL-PRICE](thm-local-price.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [T-PRICE-DEFECT](thm-price-defect.md)

Fix a closed subinterval of $(0,1)$ for $v=a_0/q$ in
lowest terms. Let $\bar a_0\in[1,q)$ be the inverse of
$a_0$ modulo $q$. The two parent denominators are
$\bar a_0$ on the left, $q-\bar a_0$ on the right, by
the determinant identity. The terminal coordinates
$k_1,k_2$ in this order are on the grids
$$
 k_1\in t+\mathbb Z,\qquad k_2\in -t+\mathbb Z,\qquad
                            t=\bar a_0/q.
$$
Use the notation of [L-WALL-MATCH](lem-wall-match.md),
including $p=q/R\gg R^{-5/7}$, $N=p^{-4/3}$ and
$k_*=(\pi^2/24)^{1/3}\beta^{-4/3}$, $\beta=p/w(v)^{1/4}$.
Suppose that $p$ is sufficiently small. The row satisfies
the mesh bounds and has $J_G$ excess $O(R^{-2})$.

## One common correction

Write $B_i=B_i(P,v)$ as in that lemma and put
$$
 \Theta=k_*+\frac{k_*}{6}(B_1+B_2),\qquad
 A=\begin{pmatrix}a&-b\\-b&a\end{pmatrix},\quad
 a-b=3,\quad a+b=3\pi^2/8.
$$
Then $|\Theta-k_*|\ll p^{-1/3}\log(2/p)$ and, for any
bounded integer vector $h$,
$$
 k_*\big(J_G(k+h)-J_G(k)\big)
 =h^t A(k-\Theta\mathbf1)+\tfrac12 h^t A h
                  +O\big(p^{1/15}\log^2(2/p)\big).           \tag{1}
$$
The notation means changing just the two terminal positions,
all new side intervals being leaves. They are legal
movements in the ranges under consideration.

In fact $|k-k_*\mathbf1|\ll Np\log(2/p)$ by the
[wall estimate](lem-arm-precision.md#applying-the-price-tests).
Expand the isolated cost plus count at $k_*\mathbf1$.
Its gradient there is zero and its Hessian is $A/k_*$
by [T-ONE-STEP](thm-one-step.md#a-strict-diagonal-bound).
Third derivatives are $O(N^{-2})$ by homogeneity.
For the remainder of the fixed-tip loss, the gradient at
the same point is $-B$, and the Hessian is
$O(N^{-1}p\log^2(2/p))$ by the analytic remainder estimate
there. After multiplication by $k_*$ the two Taylor errors
for a bounded change are $O(Np^2\log^3(2/p))$. Replacing
each $B_i$ by the average costs $O(Np^{7/5}\log^2(2/p))$
by [the matching of the two sides](lem-wall-match.md).
Since $A\mathbf1=3\mathbf1$, this gives exactly the shift
$\Theta-k_*$. The transfer from $J_F$ to $J_G$ costs only
$O(N/R^2)$ by [L-PRICE-TRANSFER](lem-price-transfer.md#a-difference-estimate)
applied to the two coordinates separately. These errors
give (1).

## Forced difference

Use the two unit steps in each direction on either side.
The left side in (1) is bounded below by $-O(N/R^2)$
by hypothesis. Thus
$$
 \left|(A(k-\Theta\mathbf1))_i\right|
       \le a/2+O\big(p^{1/15}\log^2(2/p)\big).
$$
Subtract the coordinates and divide by $a+b$ to obtain
$$
 |k_1-k_2|\le \frac12+\frac4{\pi^2}
                     +O\big(p^{1/15}\log^2(2/p)\big).        \tag{2}
$$
The constant is less than $0.91$. If the distance
$\|2t\|_{\mathbb R/\mathbb Z}$ to the nearest integer is
at most $1/20$, every element of $2t+\mathbb Z$ except
the one nearest zero has absolute value at least $0.95$.
For sufficiently small $p$, (2) therefore forces
$$
              k_1-k_2=2t-\operatorname{nint}(2t).            \tag{3}
$$
Here $\operatorname{nint}$ is the nearest integer on the
indicated range. In particular, comparing two such rows,
one cannot advance just one of these two branches.

## Fixed sizes

The same test applies to size-$m$ winners and the size-$m$
rows within $m^{-3}$ of $G_m$ in squared height. Use a
supporting or first computed price of
[T-PRICE-DEFECT](thm-price-defect.md) and require
$q\ge m^{13/85+\eta}$ for any fixed $\eta>0$. Now
$p\gg R^{-5/7}$ and $N m^{-118/255+\eta'}=o(1)$ for a
sufficiently small fixed $\eta'>0$. The last position
estimate in [T-ONE-STEP](thm-one-step.md#fixed-count-winners)
still gives $|k-k_*\mathbf1|\ll Np\log(2/p)$.
[L-WALL-MATCH](lem-wall-match.md) needs only bounded
excess. Formula (1) therefore holds unchanged. For its
unit tests use [T-LOCAL-PRICE](thm-local-price.md) to
bound the left side below by $-O_{\eta'}(N m^{-118/255+\eta'})$.
This adds a uniform $o(1)$ to (2). In particular (3) holds
for all sufficiently large $m$ when $q\le c\sqrt m$ with
$c>0$ sufficiently small. This fixes the signed difference
of the positions, not their sum.
