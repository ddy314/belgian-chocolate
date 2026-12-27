---
id: L-RATIO-PRODUCT
status: proved
statement: "Let at most C Q² logarithms of slopes in a bounded real interval have spacing ≥Q⁻². For each ratio of their exponentials, count all positive fractions A/B with B≤Q² whose logarithms approximate its logarithm within C Q⁻⁶ log⁴(2Q), with weight 1/B. The total over ordered pairs including the diagonal is Oη(Q^(2+η)) for every η>0."
requires: []
---

# Multiplying two approximations to a ratio

[Structure](main-structure.md) · [Application to wall slopes](thm-unique-orders.md)

Let $\mathcal X$ be a finite set of real numbers in a
fixed bounded interval, with mutual distances at least
$Q^{-2}$. Thus $|\mathcal X|\ll Q^2$. Set
$\Delta=CQ^{-6}\log^4(2Q)$ with fixed $C>0$.
We prove for every $\eta>0$ that
$$
 \sum_{x,y\in\mathcal X}\,
 \sum_{\substack{a,b\in\mathbb N,\ b\le Q^2\\
          |x-y-\log(a/b)|\le\Delta}}\frac1b
                   \ll_\eta Q^{2+\eta}.                    \tag{1}
$$
There is no coprimality requirement. We use $Q$ sufficiently
large in terms of the fixed constants.

## An energy that is stable under doubling the tolerance

Choose a sufficiently large fixed $C_0$ that for any
ratio in (1), even at tolerance $2\Delta$, and
$L\le b<2L$, both $a,b$ belong to
$\mathcal B_L=[L/C_0,C_0 L]\cap\mathbb N$.
For dyadic $1\le L\le Q^2$ let
$$
 Z_L(\rho)=\frac1L
 \#\{x,y\in\mathcal X,\ a,b\in\mathcal B_L:
                      |x-y-\log(a/b)|\le\rho\}.
$$
Then $Z_L(2\Delta)\le 5Z_L(\Delta)$.
Indeed partition all $x+\log b$ with multiplicities into
half-open bins of width $\Delta$. The sum of the squared
bin populations is at most $L Z_L(\Delta)$. Pairs within
$2\Delta$ have bin indices differing by at most two.
For each displacement use Cauchy–Schwarz.

## Counting paths of length two

Put $H=\max(\{Q^2\}\cup\{Z_L(\Delta): L\le Q^2\})$,
using dyadic $L$. Join $x$ to $y$ once for each pair
$(a,b)$ counted in $L Z_L(\Delta)$, viewing it as a
directed edge labeled by these two integers. Reversing
an edge just interchanges its labels, including for loops.
Cauchy–Schwarz on the degrees gives
$$
 Z_L(\Delta)^2\le
     \frac{|\mathcal X|}{L^2}\#\{\text{directed paths of two edges}\}.
                                                               \tag{2}
$$

For a path $x,y,z$ labeled $(a,b),(c,d)$ write
$ac/(bd)=A/B$ in lowest terms. Thus
$$
 B\le C_0^2 L^2,\qquad |x-z-\log(A/B)|\le 2\Delta.
$$
For fixed $x,z,A,B$, the number of paths is
$O_\epsilon(Q^\epsilon L^2/B)$ for each $\epsilon>0$.
In fact $ac=jA,bd=jB$ with a positive integer
$j\le C_0^2 L^2/B$. For each $j$ the divisor bound gives
$O_\epsilon(Q^\epsilon)$ choices of the four labels since
the two products are $O(Q^4)$. To recall the elementary
bound, each prime exponent $h$ contributes $h+1$, bounded
by any prescribed positive power of that prime power with
an extra fixed factor for just finitely many small primes.
Given the labels and $x$, there is at most one intermediate
$y$, since $2\Delta<Q^{-2}$. This is where spacing enters.

Insert this bound into (2) and sum over the reduced
products in dyadic ranges $D\le B<2D$.
For $D\le Q^2$ the sum of $1/B$ over possible
$x,z,A,B$ is at most $Z_D(2\Delta)\le 5H$.
For $D>Q^2$ we keep coprimality. For each $x,z$ the
possible fractions lie in an interval of length
$O(\Delta)$ and two distinct such fractions differ by at
least $1/(4D^2)$. Thus the sum in this range is at most
$$
    O\big(Q^4(D^{-1}+D\Delta)\big)
                     \ll Q^2\log^4(2Q)\le H\log^4(2Q)
$$
since $D\le C_0^2 Q^4$. The number of ranges is
$O(\log(2Q))$. We get
$$
 Z_L(\Delta)^2\ll_\epsilon Q^{2+\epsilon} H\log^5(2Q).
$$
Taking the maximum gives $H\ll_\epsilon
Q^{2+\epsilon}\log^5(2Q)$. Summing over $L$ and
decreasing $\epsilon$ proves (1).
