---
id: L-INVERSE-AVERAGE
status: proved
statement: "For a symmetric function of log scale and inverse residue satisfying (1), the smoothed inverse-pair sum (2) on X≥R^(11/20), X≤R², has error O(B X^(4/3) R^(−1/200)) after replacement by its continuous integral. The smoothing has log width R^(−17/50) and can include a fixed smooth translation depending on the other residue."
requires: []
---

# An average over a fraction and its modular inverse

[Order and accuracy](main-asymptotic.md) · [Spectral input](../docs/REFERENCES.md#modular-inverses)

For $c\ge2$ let $a$ range over $1\le a<c$, $(a,c)=1$, and let
$\bar a$ denote its inverse in the same range. Use a fixed
real smooth function $p$ on $[0,1]$ and a fixed smooth cutoff
$\chi$ supported in $[1/2,2]$. We use $R\to\infty$ and

$$
R^{11/20}\le X\le R^2,\qquad h=R^{-17/50}.
$$

Let $F(s,\theta)$ be supported in a fixed bounded $s$-interval,
locally Lipschitz for $0<\theta<1$, even under
$\theta\mapsto1-\theta$, and satisfy

$$
\|F\|_\infty\le B,\qquad
\int_{\mathbb R} |F_s(s,\theta)|\,ds\le B,\qquad
\int_{\mathbb R}|F_\theta(s,\theta)|\,ds
    \le\frac{B}{\theta(1-\theta)} . \tag{1}
$$

The last condition is needed only almost everywhere. Write
$F_h$ for convolution in $s$ with $h^{-1}\rho(s/h)$ for a
fixed smooth compactly supported function $\rho$ of integral
one. Then

$$
\begin{aligned}
&\sum_{c\ge2}\chi(c/X)\sum_{a\bmod c}^{*}
 F_h\big(\log(c/X)-p(a/c),\bar a/c\big)\\
&\quad=\frac6{\pi^2}\int_0^\infty y\chi(y/X)
 \int_0^1\int_0^1 F_h\big(\log(y/X)-p(x),\theta\big)
 \,d\theta\,dx\,dy
 +O(BX^{4/3}R^{-1/200}). \tag{2}
\end{aligned}
$$

All constants are uniform under the displayed bounds, with
fixed $p,\chi,\rho$ and support length and location. A fixed
translation of the support can always be incorporated in the
definition of $F$ before using the lemma.

## A bilinear estimate

Use $e(x)=\exp(2\pi i x)$ and
$S(m,n;c)=\sum_a^* e((ma+n\bar a)/c)$. For sequences supported
on $M\le |m|<2M$, $N\le|n|<2N$, with $MN\ll X^2$, and
$T=1+|\tau|$ of at most polynomial size in $R$, we use

$$
\left|\sum_{c}\chi(c/X)(c/X)^{i\tau}
 \sum_{m,n}u_m v_n S(m,n;c)\right|
\ll_\epsilon X R^\epsilon
 \sqrt{\frac{(T+M)(T+N)}{T}}\,\|u\|_2\|v\|_2. \tag{3}
$$

Here and below $\epsilon>0$ can be arbitrarily small.
We give the deduction to specify the frequency dependence.
Split signs and use [Blomer, Risager and Shparlinski](../docs/REFERENCES.md#modular-inverses),
Lemma 4.3. In their formula put
$Z=4\pi\sqrt{|mn|}/X$, $V(y)=\chi(Z/y)(Z/y)^{1+i\tau}$,
and multiply by $X$. The geometric side is the sum in (3)
for a single pair. In the spectral transform the kernel is
integrated at $Z/u$ against $\chi(u)u^{1+i\tau}\,du/u$.

For the spectral parameter $it$, $|t|\ge1$, expand each
$J_{\pm 2it}$ or $I_{\pm 2it}$ in its power series.
The $j$th terms separate the two indices into the multipliers
$(|m|/M)^{j\pm it}, (|n|/N)^{j\pm it}$. With the powers
$2^{2j}$ bounding their two norms included, the remaining
coefficients are bounded for every fixed integer $A>0$ by

$$
\frac{C_A^{j+1}(1+j)^A}{(j!)^2}\,
 (1+|t|)^{-1/2}(1+|\tau\mp2t|)^{-A}.
$$

Indeed $Z$ is bounded, the gamma recurrence gives
$|\Gamma(j+1\pm2it)|\ge j!|\Gamma(1\pm2it)|$, and Stirling's
formula cancels the hyperbolic sine in the kernel. Integrate
by parts $A$ times in $\log u$ for the last factor.
The factors $(|m|/M)^{\pm it}$ still depend on the spectral
parameter. On each unit $t$-interval centered at $t_0$ expand
$\exp(\pm i(t-t_0)\log(|m|/M))$ in its Taylor series, and do
the same for $n$. The sums of the additional norm factors
are bounded by absolute constants since both logarithms are
at most $\log 2$. Now the two sequences are fixed on the
spectral interval.

For $|t|\le1$ the two opposite orders in the kernel cancel at
$t=0$. Divide their difference by $t$ by integrating the
first derivative along the segment from $-t$ to $t$, with
the bounded remaining factor $t/\sinh(\pi t)$. Differentiation
adds at most a constant times
$1+\log R+\log(j+2)$, by the gamma recurrence and
$|\log Z|=O(\log R)$. Logarithms of the two normalized indices
separate, and the same Taylor argument works uniformly for the
intermediate orders. This gives rapid decrease in $|\tau|$
on this interval. For the holomorphic terms the kernel is
a constant of modulus two times $J_{2k-1}$. Its series gives
the same separation with real powers $j+k-1/2$ and rapid
decrease in both $k$ and $|\tau|$, by
$j!\Gamma(j+2k)$ in the denominator and integration by parts.

On a unit spectral interval at distance $L$ from zero,
Cauchy–Schwarz and the spectral large sieve in that lemma
bound the two fixed sums together by
$((1+L+M)(1+L+N))^{(1+\epsilon)/2}$ times their norms.
Summing with the displayed weights gives (3), since only
intervals close to $\pm\tau/2$ can lack rapid decay.
The power series and Taylor series used here are absolutely
summable after these bounds. A factor $\log R$ is absorbed
by decreasing the initial $\epsilon$.

If one frequency is zero and the other nonzero, the same
bound holds with length one for the zero block. Indeed
$\sum_{c\asymp X}|S(m,0;c)|\ll X\,d(|m|)$ by the divisor
formula for Ramanujan sums, where $d$ counts positive divisors.
Apply Cauchy–Schwarz to the nonzero block and
$d(k)\ll_\epsilon k^\epsilon$. The latter bound follows
by comparing prime powers separately.


## Truncating the two angular variables

We use the frequency bounds

$$
U=R^{0.345},\qquad M_0=R^{0.18}X^{1/3},\qquad
N_0=X^2/M_0 .
$$

Integer roundings are harmless. We spell out the truncation
since an unsmoothed three-dimensional box count would lose
the required power.

First cut $F$ off symmetrically within $1/(4X)$ of the ends
in $\theta$, leaving it unchanged at distance $\ge1/(3X)$.
Use a smooth cutoff with derivative $O(X)$. No sampled point
changes, and the integral costs $O(BX)$. Periodize in $\theta$.
The cut function, still denoted $F$, satisfies (1) up to an
absolute factor. Its total integrated angular variation is
$O(B\log R)$. Convolve in $\theta$ with a nonnegative even
trigonometric polynomial of integral one, of degree at most
$N_0$ and first absolute moment $O(1/N_0)$. One choice is
the normalized fourth power of
$\sin(\pi k\theta)/\sin(\pi\theta)$ with $k=\lfloor N_0/2\rfloor$.
The moment bound follows by splitting at $1/k$, using the
minimum of $k$ and $1/(2\|\theta\|)$ for the quotient in
absolute value, and integrating also on $[0,1/(2k)]$ for
the normalizer. Here $\|\theta\|$ is distance to an integer.

After radial smoothing the pointwise angular error is
$O(B/(hN_0\|\theta\|))$, using (1) on shifts of at most
$\|\theta\|/2$ and boundedness on the rest. The aggregate
error on samples and integral is

$$
O(BX^2\log R/(hN_0)), \tag{4}
$$

by the harmonic sum over the residues and by cutting the
integral bound at the trivial $O(B)$.

Use the Fourier transform in $s$, with inversion by
$\exp(i\tau s)\,d\tau/(2\pi)$. Before multiplying by
$\widehat\rho(h\tau)$ the transform has size $\ll B/T$
uniformly in $\theta$ by (1), also after the angular convolution.
Frequencies beyond $U$ cost $O(BR^{-10})$ in total by rapid
decay, since $hU=R^{0.005}$. In the $x$ variable we may use

$$
A_\tau(x)=\tfrac12\left(e^{-i\tau p(x)}+e^{-i\tau p(1-x)}\right)
$$

by symmetry in $\theta$ and pairing $a$ with $c-a$.
This removes the jump when periodizing in $x$.
For $|m|>C T$ its Fourier coefficients have size $O(T/m^2)$,
and their consecutive differences on either tail are
$O(T/|m|^3)$. To see this, integrate by parts with the full
phase $-2\pi m x-\tau p(x)$ and its reflected version.
The first boundary terms have denominators
$-2\pi m-\tau p'(x)$ or their reflected counterparts.
The terms with denominators replaced by $-2\pi m$ cancel
because of the equal endpoint values. The remaining boundary
terms have the stated size and difference by subtraction.
In the integral left after one integration the amplitude
and its first derivative are $O(T/m^2)$, so a second
integration makes this remainder $O(T/|m|^3)$.

Since $M_0/U\to\infty$, summation by parts bounds the tail
beyond $M_0$ by $O(T/(M_0^2\|x\|))$ and absolute summation
also gives $O(T/M_0)$. Use the bound $B/T$ above on the
angularly smoothed transform before summing its Fourier
series in $\theta$. Integration in $\tau$ and summation over
residues cost, including the corresponding integral,

$$
O(BX^2 U\log R/M_0^2). \tag{5}
$$

## Summing the frequencies

Let $u_m(\tau)$ be the retained Fourier coefficients of
$A_\tau$ and let $v_n(\tau)$ be those in $\theta$ of the
radial transform of the angularly convolved $F$. Keep the
bounded multiplier $\widehat\rho(h\tau)$ outside. On a dyadic
block of $m$ the quantity
$\sqrt{(T+M)/T}\,\|u(\tau)\|_2$ is $O(1)$, by Parseval below
$CT$ and by the coefficient bound above it. For $n$ we have

$$
\|v(\tau)\|_2\ll B/T,\qquad
\int_{\mathbb R}\sum_{N\le|n|<2N}|v_n(\tau)|^2\,d\tau
 \ll B^2(\log R)/N . \tag{6}
$$

For the second estimate translate by $1/(4N)$ in $\theta$
before either Fourier transform. The squared $L^2$ norm of
the change is bounded by twice the uniform bound times the
$L^1$ change, which is $O(B(\log R)/N)$ by angular variation.
The Fourier multiplier of the difference has modulus bounded
away from zero on the indicated block. This proves (6).

For $\tau$ on a dyadic range of $T=1+|\tau|$ the integral
of $\sqrt{T+N}\,\|v(\tau)\|_2$ is $O(B\sqrt{T\log R})$.
For $N\le T$ use the first estimate of (6) and for $N>T$
use the second and Cauchy–Schwarz. This also covers the
single zero mode using the first estimate. Since
$M_0 N_0=X^2$, (3) now bounds the total of the modes other
than the double zero by $O_\epsilon(BX\sqrt U R^\epsilon)$,
absorbing the logarithmic number of blocks.

The double zero gives the angular integral with multiplicity
$\varphi(c)$. Replace this sum by integration against
$6y\,dy/\pi^2$ at cost $O(BX\log R)$. Indeed the integrated
test as a function of $\log(c/X)$ has total variation $O(B)$
by (1), including the smooth cutoff. Use partial summation
and $\sum_{c\le Y}\varphi(c)=3Y^2/\pi^2+O(Y\log(2Y))$
by Möbius inversion. The double zero is unchanged by the
angular convolution and the $x$ truncation. The neglected
radial tail has the same rapid bound.

Finally the three error factors after division by $BX^{4/3}$
and omission of logarithms and $R^\epsilon$ are bounded by

$$
\frac{R^{0.1725}}{X^{1/3}},\qquad
\frac{R^{0.52}}{X},\qquad R^{-0.015},
$$

respectively from (3), (4), (5). Since $X\ge R^{0.55}$,
all are $O(R^{-0.01})$. This proves (2).
