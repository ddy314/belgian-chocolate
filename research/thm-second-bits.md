---
id: T-SECOND-BITS
status: proved
statement: "The ratio 𝒟/𝒞^(2/3) of the two coefficients of T-SECOND-TERM, and the price coefficient 2g₂ℒ(w^(1/3)), admit rational enclosures of width 2^(−p) in polynomial bit time in p, independently of the flat capacity factor. The entire coefficient 𝒟 admits rational enclosures of width ε in polynomial time in 1/ε."
requires: [T-SECOND-TERM, L-SECOND-SIGN, T-CIRCULAR-BITS, L-HARMONIC-BITS, L-CUSP-COVER, L-CONSTANT-EVAL, L-RESPONSE]
---

# Computing the second coefficient without a Farey tail

[Order and accuracy](main-asymptotic.md) · [T-SECOND-TERM](thm-second-term.md) · [L-SECOND-SIGN](lem-second-sign.md) · [T-CIRCULAR-BITS](thm-circular-bits.md) · [L-HARMONIC-BITS](lem-harmonic-bits.md) · [L-CUSP-COVER](lem-cusp-cover.md) · [L-CONSTANT-EVAL](lem-constant-evaluation.md) · [L-RESPONSE](lem-boundary-response.md)

The flat constant cancels in the ratio
$$
 \frac{\mathcal D}{\mathcal C^{2/3}}
 =2^{5/3}g_2 \big(\pi\cos(\pi s_\infty)\big)^{1/3}
                          \mathcal L(w^{1/3}).               \tag{1}
$$
We compute (1) and the coefficient $2g_2\mathcal L(w^{1/3})$
of the priced expansion in time polynomial in the requested
number of bits. We include the precision argument since
summing the finite part directly has a long tail.

## No tail for a polynomial

Put $\psi=w^{1/3}$. From
[the sawtooth formula](lem-second-sign.md#a-criterion-for-the-sign)
we have
$$
 |\mathcal L(F)|\le 5(\|F\|_\infty+\|F'\|_\infty)
 \quad(F\in C^1[0,1]).
$$
In fact $|\zeta(1/3)|<2$ by the trapezoid estimate there
and the kernel norm is below one.
For any polynomial $P$ of degree at most $n$ we have
$$
\begin{aligned}
 \zeta(4/3)\mathcal L(P)
 &=\zeta(1/3)\int_0^1 P(x)\,dx\\
 &\quad+\sum_{1\le j\le\lceil n/2\rceil}
 \frac{B_{2j}}{(2j)!}\zeta(2j+1/3)
   \big(P^{(2j-1)}(1)-P^{(2j-1)}(0)\big).                    \tag{2}
\end{aligned}
$$
Here $B_k$ are the Bernoulli numbers. Apply Euler–Maclaurin to
the sum of $P$ on the grid $0,1/b,\ldots,1$ with half weights
at the ends, choosing differentiation order above the degree
so the remainder vanishes. After subtracting $b\int P$ the
factor in the $j$th term is $b^{1-2j}$. Multiplying by
$b^{-4/3}$ and summing gives (2) by the same Möbius inversion
as for the sawtooth formula.

For rational coefficients with polynomial bit lengths in
$n+p$ the right side can be enclosed to error $2^{-p}$ in
polynomial bit time. The coefficients $B_k/k!$ are found
by division of power series $z/(e^z-1)$ with rational
arithmetic. Their denominators divide $((k+1)!)^k$ for $k\ge1$
by the geometric series expansion, and their size is bounded
by a constant by Cauchy's estimate on $|z|=1$.
All endpoint derivatives and intermediate coefficient sizes
therefore require only polynomially many bits.
For the zeta values at $s=1/3,4/3,2j+1/3$, apply
Euler–Maclaurin to the tail of $u^{-s}$ starting at
$D=\lceil16(s+2r)\rceil$. Use the subtracted integral
also at $s=1/3$. The error is at most
$$
 20(s+2r)^{2r}\frac{D^{1-s-2r}}{s+2r-1}
$$
after the term involving $B_{2r}$. This follows by
integrating the absolute derivative of order $2r$, since
$|B_{2r}(x)|/(2r)!\le20$ on $[0,1]$ by the generating
function $z e^{xz}/(e^z-1)$ on $|z|=1$.
Thus $r$ linear in the working precision and $n+1$ suffices.
The powers with denominator three only require cube roots of
rationals, computed by bisection. Increasing precision by the
sum of the bit lengths of the rational multipliers plus
$O(\log(n+2))$ absorbs all cancellations in (2).

## A fixed analytic neighborhood

Write $q(x)=\arccos(f(x))/\pi$ as in
[the strip argument](lem-second-sign.md#the-strip-coordinate).
Then $1/2<q'(x)<1.9$ on the whole interval and
$$
 \psi(x)=\left(\frac\pi\alpha\right)^{1/3}
   q'(x)^{2/3}
   \left(\frac{1-\cos(\pi q(x))/c}
     {1+\cos^2(\pi q(x))/\alpha^2}\right)^{1/3}.             \tag{3}
$$
We record explicit room for analytic approximation.
In the strip variable $u=\operatorname{arctanh}(x/\sqrt2)/a$
with $a=\operatorname{arsinh}(1)$, the harmonic real part
of $q$ extends to disks of radius $1/8$ about every
$0\le u\le1$, with absolute value at most two.
Indeed on the bottom use even reflection and at the two
vertical sides use odd reflection after subtracting their
constant values. On these short portions the slit and upper
arc give exactly the required constants, by L-SECOND-SIGN.
The analytic continuation is fixed by the real values on
the middle line. Its Taylor coefficients of positive order
$k$ at these centers have magnitude at most $4\cdot 8^k$
by the harmonic Poisson expansion.

Within $2^{-30}$ of $[0,1]$, $|u'|,|u''|\le 8$ from the
explicit formula. On that neighborhood the Taylor bounds
and chain rule give $|q'|+|q''|<2^{20}$. Thus $q$ and
$q'$ vary by at most $2^{-10}$ from their values at the
nearest point of the interval. With $\alpha>4,c>5$ the
fractional powers in (3) are analytic there with the
positive real choices. In particular $|\psi|<10$.

## Obtaining values at the interpolation points

Let $A,B$ here mean the **two smooth hitting probabilities**
as functions of the starting point at the balanced tip.
At $x$ in the open bottom segment let $D_A,D_B$ be their
inward derivatives in the logarithmic coordinate. The two
ray formulas give
$$
 D_A=\frac{|f'|}{\pi(1+f)},\qquad
 D_B=\frac{|f'|}{\pi(1-f)},\qquad
 f=\frac{D_B-D_A}{D_B+D_A},\qquad
 w=\frac{\alpha\pi D_A D_B(1-f/c)}{\alpha^2+f^2}.           \tag{4}
$$
In particular the large factor near an end in one derivative
is canceled by the other one. For $x$ a distance $b>0$ from
the ends, both derivatives are between constant multiples
of $b$ and $1/b$ in the sense $c_1b\le D_A,D_B\le C_1/b$.
This follows from $f=\cos(\pi q)$, the endpoint values
and the bounds on $q'$. We will need only dyadic $x$ with
$1/b$ polynomial in $n+1$.

To approximate each derivative to $j$ bits take a dyadic
$y=2^{-k}\le b/8$ and divide the value at $x+iy$ by $y$.
The error is $O(y/b^2)$ by odd reflection and the bounded
harmonic expansion in the disk of radius $b/2$ about $x$.
For instance $k=j+2\lceil\log_2(1/b)\rceil+24$ suffices
with room for rounding. The slit height can be replaced
by a dyadic one to $2(j+k)+O(1)$ bits by
[T-CIRCULAR-BITS](thm-circular-bits.md). Indeed the probability
of encountering the extra segment of length $\Delta$ is
$O(\sqrt\Delta)$, uniformly at these starting points.
In the longer-slit domain open the tip in a half-disk of
fixed radius by a square root. On a smaller fixed circle
the harmonic measure of the exposed segment is
$O(\sqrt\Delta)$ by the half-plane kernel for the square
root of the disk coordinate translated by the tip. Indeed the entire
physical domain is in the plane cut leftward from its tip,
so this square root maps into a half-plane. Propagate the
bound to the exterior by comparison. The starting points stay
outside this circle since the slit heights are at least
$2^{-16}$ and we can take $k\ge 24$.

Here are details on using [L-HARMONIC-BITS](lem-harmonic-bits.md#a-global-check-by-the-maximum-principle)
at the new start. Use the same rational computation and its
function $V$ on the covered region. With $P$ the large
parameter of the [cover](lem-cusp-cover.md#the-circular-lower-boundary),
the harmonic measure of the artificial cuts at height
$Y/2=100P^2$ is at most $2^{-10P}$. For the new point
we can allow a factor $2^{O(k+1/b+\log P)}$. To see this,
first move vertically at horizontal coordinate $x$.
Up to height $b/2$ use disks of radius half the current
height, up to height $8$ use radius $b/4$, and above that
use radius one quarter of the height on the lifted cylinder.
Use steps of at most half the radius, then move horizontally
to the reference point at $Y/2$. These disks are in the
retained domain for $P$ large, since the artificial cuts
near the ends and tip are much smaller than $b$, and the
discarded upper channel is on the other side of the slit.
More precisely, for the disks of radius $b/4$ the horizontal
distance to both ends is at least $3b/4$ and the height is
at least $b/4$. The smaller disks are even farther from the
ends in horizontal distance. The last disks may be taken
periodically above all obstacles. Harnack gives a factor at
most three per step if the step is at most half the radius.
The counts of steps are bounded by fixed multiples of
$k+1,1/b,\log P$ respectively. The condition on $P$ can
be imposed directly, for example by increasing its requested
precision parameter to exceed $10^3(k+j+1/b+1)$.

The error proof for $V$ now applies at $x+iy$. The top
error is bounded by the already certified error at the
reference point and the uniform high-cylinder estimate.
On the discarded cuts the bound $2^{2P}+1$ is multiplied
by the new harmonic measure just bounded. The physical
boundary error and the Laplacian barrier are unchanged.
Thus $j+k+O(1)$ bits of accuracy there cost polynomial
time in $j,n$ and the bit lengths of $x$ and the dyadic
slit height. Evaluating $V$ at the dyadic point involves
only the rational patch polynomials and weights. Equations
(4) and T-CIRCULAR-BITS therefore give the required values
of $\psi$ in polynomial time.

## Rational polynomial approximation

Set $\rho=1+2^{-32}$. On the annulus
$\rho^{-1}\le|v|\le\rho$ the argument
$x=(2+v+v^{-1})/4$ is within $2^{-30}$ of the interval.
The Laurent coefficients of $\psi(x)$ are thus bounded
by $10\rho^{-|k|}$. Pairing the equal coefficients at
opposite indices gives a series in
$T_k(2x-1)=\cos(k\arccos(2x-1))$. Truncation at $n$ has
uniform function and first derivative error at most
$$
 20\sum_{k>n}(1+2k^2)\rho^{-k}
$$
by $|\sin(k\theta)|\le k\sin\theta$ on $[0,\pi]$.
Use the $n+1$ angles $(j+1/2)\pi/(n+1)$, $0\le j\le n$.
The corresponding $x$ are a distance $\gg(n+1)^{-2}$
from the ends. Discrete cosine orthogonality recovers
each coefficient of a polynomial of degree at most $n$
as the average of its sampled values times the cosine,
doubled for positive indices. This follows by summing
a geometric progression. Consequently the coefficient
error incurred on the analytic function is at most twice
the uniform tail, plus twice any error in the samples.

Use dyadic approximations to the abscissas, cosines
and coefficients. The effect of the abscissa error is
bounded by Cauchy's estimate for $\psi'$ in the fixed
neighborhood. The coefficient errors are amplified by
at most $O((n+1)^3)$ in the uniform first derivative
norm, using the same bound for $T_k'$. Taking $n=O(p+1)$
with a sufficiently large absolute constant and
$p+O(\log(n+2)+1)$ bits for the samples and cosines therefore
gives a rational polynomial to the required accuracy
in that norm. The constants can be chosen by the displayed
geometric sums. Conversion to ordinary coefficients by
$T_{k+1}(t)=2t T_k(t)-T_{k-1}(t)$ has polynomial bit cost,
since the coefficient norms grow at most exponentially
in $n$.

Apply (2) and then (1), with extra guard bits for the fixed
positive factors. This proves the two polynomial bounds
in $p$. Finally use [L-CONSTANT-EVAL](lem-constant-evaluation.md)
for $\mathcal C>0$ and (1) for $\mathcal D$.
A fixed positive lower bound for $\mathcal C$ can first
be certified by shrinking intervals. Rational enclosures
of $\mathcal D$ of width $\epsilon$ thus take polynomial
time in $1/\epsilon$, independently of all finite-order
thresholds.
