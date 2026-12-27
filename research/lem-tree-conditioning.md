---
id: L-TREE-CONDITION
status: proved
statement: "For every ordered m-leaf tree with m≥2 and d=m+1 the consecutive segment positions are separated by at least 2^(−100d). The square coefficient system in the interior positions, numerator scale and α² has inverse Jacobian norm at most 2^(10000d²). The bound 2^(20000d²) suffices after adjoining the running polynomial products to make all equations quadratic."
requires: [T-TREE, T-TREE-FACTORS, D-FIBERS, L-EVALUATE, L-SPLIT-UPPER, L-VARIATION]
---

# Conditioning of the ordered system

[Fixed orders](main-fixed-order.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [D-FIBERS](def-three-fibers.md) · [L-EVALUATE](lem-harmonic-evaluation.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [L-VARIATION](lem-variation.md)

The ordered real solution is already known to be simple.
We need a neighborhood of controlled size around it to start
a fast iteration. Use maximum norms, with maximum row sum
on matrices. All bounds below apply even to unbalanced
binary trees of maximum depth.

## A gap from every triangle

In the logarithmic variable of [T-TREE](thm-tree.md#reflecting-the-lower-sides)
the lower part is assembled from ideal triangles. Start in
the central triangle with vertices $0,1,\infty$ and take
$z_0=1/2+i\sqrt3/2$. This is the center fixed by the
order-three fractional linear map permuting the vertices.
In each further triangle use its corresponding center.

Consider the probability of exiting on one specified
exterior lower arc. At the center of the triangle incident
to that side it is at least $1/3$. Indeed in the triangle
alone the three sides have equal measure by this symmetry,
and exiting there across the specified side is already an
exit from the domain. Two triangles adjacent along the
path back to the central triangle can be put by a real
fractional linear change into the model triangle and its
reflection across the imaginary axis. They have vertices
$0,\infty,1$ and $0,\infty,-1$. The joining segment at
height $\sqrt3/2$ has clearance greater than $1/4$ from
the outside of their union with the common open side.
Use eight Harnack steps of length $1/8$ in disks of
radius $1/4$. Each costs a factor at most three by the
disk Poisson kernel. Thus the probability at $z_0$ is
at least $3^{-1-8(m-1)}$.

The slit height is less than four by [L-EVALUATE](lem-harmonic-evaluation.md#a-uniform-range-and-modulus-for-the-tip).
Go vertically from $z_0$ to height six and then horizontally
a distance at most $1/8$ either way. The disks of the same
radius still fit in the domain, and 44 more steps suffice.
Above height six the horizontal average over a period equals
the value at infinite height since it is bounded and affine
in the height. Taking the contribution of this interval of
length $1/4$ in a period of two gives a lower bound

$$
\frac18\,3^{-45-8(m-1)}>2^{-100d}.
$$

By the [boundary correspondence](thm-tree.md#from-a-tree-to-a-rational-map)
this is a lower bound for the Poisson mass between the two
consecutive real marks. The density at $-i\alpha$ is less
than one since $\alpha>3$. The claimed separation follows.
Write $\gamma=2^{-100d}$.

## Linearized residual

Take the real segment coordinate $t$. With the
[polygon multiplicities](thm-tree-factors.md#the-rule) and
$T=\alpha^2$ put

$$
P=p\prod_K(t-a),\qquad R=\prod_L(t-a),\qquad S=\prod_H(t-a),
\qquad F=R-P-(t^2+T)S .
$$

Repeat each factor with its prescribed multiplicity.
Use the $d$ coefficients below degree $d$ and the
$d-2$ interior positions, $p,T$ as unknowns. The endpoints
are fixed at $-1,1$. We have $T\le2^{28}$ by
[L-SPLIT-UPPER](lem-split-upper.md#an-effective-range) and

$$
2^{-d}\le\frac{\alpha^d}{(1+\alpha^2)^{(d-1)/2}}\le p\le 2d .
$$

Indeed $R(i\alpha)=P(i\alpha)$ gives the lower bound and
the degree $d-1$ coefficient gives the upper bound.

Write $j_a$ for the multiplicity at a mark. Set
$B=(t^2-1)\prod_a(t-a)^{j_a-1}$. Its degree is $2d-1$.
For the true map

$$
P'R-PR'=-p(t-c)B/(t^2-1),\qquad 1<c\le4d .
$$

The extra critical point is on the right ray by
[T-TREE-FACTORS](thm-tree-factors.md#why-there-is-exactly-one-solution-above-the-cutoff).
The next-to-leading coefficient gives
$c+\sum_a(j_a-1)a=2\sum_K a$ with repetitions.

For a real variation let $e=\dot F$ have coefficient
maximum norm at most one. Write $W=\dot P R-P\dot R$,
of degree at most $2d-1$. At every root $a$ of $B$ with
multiplicity $r_a$, the [jet test](lem-variation.md#local-constraints)
gives

$$
W\equiv
\begin{cases}
0& (K,L),\\
-Re& (H)
\end{cases}
\pmod{(t-a)^{r_a}} .
$$

The second case follows by writing
$W=(R-P)\dot R-R(\dot R-\dot P)$.

## Interpolating the variation

There is a unique remainder $W_0$ of degree below $2d-1$
with these jets. We give a size bound in coefficient sum
norm. For each nonempty $H$ jet set $B_a=B/(t-a)^{r_a}$.
Sum the products of $B_a$ with the Taylor polynomial of
$-Re/B_a$ at $a$ through order $r_a-1$. These terms realize
the jets independently. On $|t-a|=\gamma/2$ we have

$$
|B_a|\ge(\gamma/2)^{2d-r_a},\qquad
|Re|\le 3^d d\,2^d .
$$

Cauchy's estimate multiplies the quotient bound by at most
$(2/\gamma)^{r_a}$ for any required coefficient. Expanding
$(t-a)^j$ costs at most $2^j$ in coefficient sum and
$\|B_a\|_1\le2^{2d}$. Summing over all terms gives
$\|W_0\|_1\le2^{300d^2}$.

Now $W=W_0+\lambda B$ for a real scalar. The nonreal
one-point gives

$$
\dot T+\lambda\frac{B(i\alpha)}{R(i\alpha)S(i\alpha)}
=-\frac{e(i\alpha)}{S(i\alpha)}
 -\frac{W_0(i\alpha)}{R(i\alpha)S(i\alpha)} .
$$

The two denominators on the right have modulus at least
one. Using $P'R-PR'=-2i\alpha RS$ at this point, the
coefficient of $\lambda$ is
$-2i\alpha(1+T)/(p(i\alpha-c))$. Its imaginary part is
$2\alpha c(1+T)/(p(T+c^2))\ge2^{-40d}$.
Evaluating polynomials of degree at most $2d$ costs at most
$2^{28d}$ in the same coefficient norm bound. Thus the
imaginary and then real parts give
$|\lambda|,|\dot T|,\|W\|_1\le2^{600d^2}$.

The leading coefficient of $W$ gives $\dot p$. At an
interior mark take the coefficient of $(t-a)^{j_a-1}$
in $W$ for $K,L$, or $W+Re$ for $H$. Up to sign it is
$\dot a$ times $j_a$, the complementary factors at $a$
of the marked polynomial, and the value of the other
polynomial ($R$ for $K,H$, $P$ for $L$). For $H$ include
$a^2+T$ as well. Thus the multiplier has magnitude at least
$2^{-d}\gamma^{2d}$. Shifting the numerator polynomial
to $a$ costs at most $2^{2d}$ in coefficient sum.
This proves the asserted $2^{10000d^2}$ bound, with slack.
For $e=0$ the same calculations give only the zero variation,
so this is a bound for a genuine inverse.

## Keeping the equations quadratic

In each monic product adjoin the coefficients below the
leading term of every successive partial product. For a
step with root $a$ impose $Q_{\rm new}=(t-a)Q_{\rm old}$,
starting at one. The final coefficient identity uses
these products, $p$ and $T$. All equations have degree at
most two in $O(d^2)$ variables. Denote the new square
system by $G$ and the selected point by $z_*$.

For residuals of maximum norm at most one in the added
equations first hold the original variables fixed.
Propagation through one step multiplies the coefficient
sum by at most two and adds at most $d$. Its contribution
to the final linearized equation is therefore at most
$3(2^{28}+2d+1)d\,2^d$ in coefficient sum. Apply the
previous bound to the original variables after subtracting
this contribution. Their variations then propagate through
the running products, with each elementary differentiated
product bounded by $d\,2^d$ times the maximum input change.
This gives $\|DG(z_*)^{-1}\|_\infty\le 2^{20000d^2}$.
The auxiliary blocks have identity diagonal so introduce
no kernel. On the unit box about $z_*$ the same upper bound
also covers the size of the point, the Jacobian norm and
its Lipschitz constant, directly from the quadratic
equations and $\|Q\|_1\le2^d$ at the solution.
