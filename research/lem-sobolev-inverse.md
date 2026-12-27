---
id: L-SOBOLEV-INVERSE
status: proved
statement: "With the sampling and translation of L-INVERSE-AVERAGE, a test even in the inverse variable and Lipschitz with polynomially bounded norm has error Oε(X R^ε ‖F‖_{H¹}+R⁻¹⁰) on a dyadic denominator range X between 2 and R⁵. No lower power cutoff on X or radial smoothing is necessary."
requires: [L-INVERSE-AVERAGE]
---

# A first derivative bound for translated inverse pairs

[Order and accuracy](main-asymptotic.md) · [L-INVERSE-AVERAGE](lem-inverse-average.md)

This strengthens the sampling estimate for tests for which
we have two square-integrable first derivatives. We use
[(3) of L-INVERSE-AVERAGE](lem-inverse-average.md#a-bilinear-estimate),
including its stated spectral input. The product restriction
on the two frequency lengths in that estimate will hold
only for the low frequencies. Positivity of the sampling
measure handles the rest.

Fix a real smooth $p$ on $[0,1]$ and a smooth $\chi$ supported
in $[1/2,2]$. It suffices to take $\chi\ge0$, by subtracting
two nonnegative smooth cutoffs with fixed slightly larger
support if necessary. For $2\le X\le R^5$ let the sampled
coordinates be
$$
 s=\log(c/X)-p(a/c),\qquad \theta=\bar a/c
$$
for reduced residues $a$ modulo $c$, $c\ge2$.
Use a circle in $s$ of fixed period sufficiently large to
contain all arguments of interest in its interior, and
period one in $\theta$. For a Lipschitz test $F$ on the
two circles with $F(s,1-\theta)=F(s,\theta)$ put
$$
 \|F\|_{H^1}^2=\int\big(|F|^2+|F_s|^2+|F_\theta|^2\big).
$$
With the supremum and Lipschitz constant bounded by a
fixed power of $R$, we have
$$
\begin{aligned}
 &\sum_{c\ge2}\chi(c/X)\sum_a^* F(\log(c/X)-p(a/c),\bar a/c)\\
 &=\frac6{\pi^2}\int_0^\infty y\chi(y/X)
   \int_0^1\int_0^1 F(\log(y/X)-p(x),\theta)
              \,d\theta\,dx\,dy\\
 &\hspace{25mm}+O_\epsilon(XR^\epsilon\|F\|_{H^1}+R^{-10}).
                                                               \tag{1}
\end{aligned}
$$
Constants may depend on the fixed power, the support and
boundedly many derivatives of the smooth data. In particular
the result is uniform for smooth data in compact families.

For the proof take the positive sampling measure $\mu$
symmetrized by averaging $p(a/c)$ and $p(1-a/c)$ in the
argument, with the **same** inverse coordinate. Its integral
on these tests agrees with the original sum by pairing
$a$ with $c-a$. Write $\lambda$ for the continuous measure
on the right, also positive, with density $O(X^2)$.
Their individual masses are $O(X^2)$. We can now test
$\mu-\lambda$ on arbitrary trigonometric polynomials,
without symmetry.

## The square of low frequencies

Consider a block $F_0$ of modes $e^{i\tau s}e(n\theta)$,
where the $\tau$'s are integer multiples of a fixed positive
constant. Use dyadic lengths $T,N\le C X$ with
$1+|\tau|\asymp T$, $1+|n|\asymp N$, separating zero
frequencies. We claim
$$
 |(\mu-\lambda)(F_0)|
 \ll_\epsilon X R^\epsilon (T+N)\|F_0\|_2 .                  \tag{2}
$$
Let $v_n(\tau)$ be the coefficients. For fixed $\tau$,
expand
$$
 A_\tau(x)=\tfrac12(e^{-i\tau p(x)}+e^{-i\tau p(1-x)})
$$
in frequencies $m$, stopping at $C'X$ with sufficiently
large fixed $C'$. Its endpoints agree. The
[tail calculation](lem-inverse-average.md#truncating-the-two-angular-variables)
bounds the pointwise tail by $O(T/(X^2\|x\|))$ for nonintegral
$x$, where $\|x\|$ denotes distance to the nearest integer.
The absolute sum of errors at reduced residues over
$c\asymp X$ is $O(T\log(2X))$ before multiplication by the
$n$ modes. Their combined cost over this block is therefore
$$
 O\big(T\log(2X)\sqrt{TN}\,\|F_0\|_2\big),
$$
which fits (2). The mean coefficient is unchanged.

For each dyadic $m$ block the coefficient norm times
$\sqrt{(T+M)/T}$ is bounded as in
[L-INVERSE-AVERAGE](lem-inverse-average.md#summing-the-frequencies).
On nonconstant frequency pairs apply the bilinear bound
there with $MN\ll X^2$. This gives, summed in $m$ at fixed
$\tau$, $O_\epsilon(X R^\epsilon\sqrt{T+N}\,\|v(\tau)\|_2)$.
For $m=n=0$ replace the multiplicity $\varphi(c)$ by the
continuous integral with density $6y/\pi^2$, treating the
whole $\tau$ block at once.

Let $f(s)=\int_0^1\int_0^1 F_0(s-p(x),\theta)\,d\theta\,dx$.
Then $\|f\|_2+\|f'\|_2\ll T\|F_0\|_2$ by translation
and Parseval, and $\|f\|_\infty\ll T\|F_0\|_2$ by the
one-dimensional fundamental theorem of calculus. Thus
$\chi(y/X) f(\log(y/X))$ has total variation at most
$C T\|F_0\|_2$. Partial summation with the ordinary totient
estimate gives $O(X\log(2X) T\|F_0\|_2)$, sufficient for (2).
For all other pairs sum the previous fixed-$\tau$ bound by
Cauchy–Schwarz in $\tau$, using
$\sqrt{T(T+N)}\le T+N$. This proves (2).


## Controlling the number of points in a small square

For any polynomial with both frequency indices of size
$O(X)$, (2) summed over blocks, and the density bound on
$\lambda$, give
$$
 |\mu(F_0)|\ll_\epsilon X^2 R^\epsilon \|F_0\|_2.
$$
By duality the sum of $|\widehat\mu|^2$ over such a square
is $O_\epsilon(X^4 R^\epsilon)$, reducing $\epsilon$ in
the preceding estimate. Use the product of two Fejér kernels
of order $\lfloor X\rfloor$ on the coordinate circles.
Each kernel is nonnegative, has Fourier coefficients in
$[0,1]$, and is $\gg X$ on distances $\le c/X$ in period
units, by the squared sine quotient. Integrating their
product at differences of two sample points therefore gives
the following for any partition into rectangles of side
lengths at most $c/X$:
$$
 \sum_{\text{rectangles }Q}\mu(Q)^2\ll_\epsilon X^2 R^\epsilon.
                                                               \tag{3}
$$
Indeed pairs in a common rectangle contribute at least a
constant times $X^2$ times the squared mass. All other pairs
have nonnegative contribution. The upper estimate follows
from the bound for the squared Fourier coefficients.
The same result holds for $\lambda$ by its density bound.

## Beyond the square

For a trigonometric polynomial with both frequency indices
of size $\le C H$, $H\ge X$, partition the torus into squares
of side comparable to $c/H$ in period units. We have
$$
 \sum_Q \sup_Q |F_0|^2\ll H^2\|F_0\|_2^2 .
$$
In one dimension on an interval of length $l$ use
$\sup |f|^2\le 2l^{-1}\int|f|^2+2l\int|f'|^2$.
Iterating in the two variables and summing gives the claim
by Parseval, including the mixed derivative which costs
at most $O(H^2)$ in norm. Now (3) and Cauchy–Schwarz give
$$
 |(\mu-\lambda)(F_0)|\ll_\epsilon X R^\epsilon H\|F_0\|_2 .
$$
This gives (2) for every remaining block with
$H=\max(T,N)$ up to fixed factors. In particular no Bessel
estimate beyond the range $MN\ll X^2$ has been used.

Finally convolve $F$ in both variables with the positive
[kernels of first moment $O(1/D)$](lem-inverse-average.md#truncating-the-two-angular-variables)
of degree $D$, taking $D$ a sufficiently large fixed power
of $R$. The Lipschitz bound makes the error after integration
against both measures $O(R^{-10})$. The $H^1$ norm does not
increase. Each block satisfies
$(T+N)\|F_0\|_2\ll\|F\|_{H^1}$ by Parseval. Sum (2) over
$O(\log^2 R)$ blocks and absorb logarithms into $\epsilon$.
This proves (1).
