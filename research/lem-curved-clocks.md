---
id: L-CURVED-CLOCKS
status: proved
statement: "Let Θ(x)=x−a x^(1/4)+b x^(−1/4), a>0. On [cT,CT] take slopes in a compact positive interval spaced by ≫1/n, n≤√T. For each ordered pair λ,μ allow arbitrary shifts. Counting integers j for which Θ((μ/λ)Θ⁻¹(j+u)) is within C/n of an integer plus v, with j+u≍T, gives O(nT) in total."
requires: []
---

# How often two curved sequences return together

[Structure](main-structure.md) · [Application](thm-periodic-orders.md)

Fix $a>0$ and $b$ real, and use
$$
                    \Theta(x)=x-a x^{1/4}+b x^{-1/4}.
$$
Take $1\le n\le\sqrt T$, $T$ large, and a subset
$\Lambda$ of a fixed compact positive interval with
spacing at least $c/n$. For each ordered pair
$\lambda,\mu\in\Lambda$ choose two shifts $u,v$.
Let $J(\lambda,\mu)$ count integers $j$ with
$$
 c_0 T\le j+u\le C_0 T,\qquad
 \big\|\Theta((\mu/\lambda)\Theta^{-1}(j+u))-v\big\|
                                \le C_1/n,                   \tag{1}
$$
where the norm is distance to an integer. Take the inverse
on a fixed increasing tail. We claim
$$
                 \sum_{\lambda,\mu} J(\lambda,\mu)\ll nT.     \tag{2}
$$
The constants can depend on the fixed bounds, $a,b$ and
the compact interval. The assertion still holds if each
pair has a bounded number of choices of the shifts, by
summing the result for each choice.

## The small second derivative

Ignore the diagonal, contributing $O(nT)$, and assume
$n$ sufficiently large or use the trivial bound.
Put $\xi=\mu/\lambda$, $\delta=|\xi-1|\gg1/n$ and
$$
                     F(x)=\Theta(\xi\Theta^{-1}(x)).
$$
On the range in (1) we have
$$
 |F'-\xi|\le C_2\delta T^{-3/4},\qquad
                       |F''|\asymp\delta T^{-7/4}.            \tag{3}
$$
Indeed writing $z=\Theta^{-1}(x)\asymp T$ gives
$F'=\xi\Theta'(\xi z)/\Theta'(z)$. Its difference from
$\xi$ has leading term
$a(\xi-\xi^{1/4})z^{-3/4}/4$ and remainder
$O(\delta z^{-5/4})$ with $z$ derivative
$O(\delta z^{-9/4})$. Subtract the two derivatives of
$\Theta$ before dividing to see the factor $\delta$.
The leading coefficient has absolute value comparable
to $\delta$, proving (3), with $F'$ strictly monotone.

For integers $1\le h\le n$ let
$S_h=\sum_j\exp(2\pi i h F(j+u))$ on the interval in (1).
The following bounds are uniform:
$$
 |S_h|\ll
 \begin{cases}
   1/\|h\xi\|,& \|h\xi\|> 2C_2 h\delta T^{-3/4},\\
   T^{7/8}/\sqrt{h\delta},&\text{otherwise}.
 \end{cases}                                                 \tag{4}
$$
For the first, $h F'$ lies between consecutive integers
at distance $\gg\|h\xi\|$ from both. For any monotone
derivative in $[k+\epsilon,k+1-\epsilon]$ the exponential
sum costs $O(1/\epsilon)$. Indeed the successive phase
differences $\Delta$ are monotone in this interval and
$(1-e^{2\pi i\Delta})^{-1}$ has supremum and variation
$O(1/\epsilon)$ by its cotangent formula. Multiply the
differences of consecutive exponentials by this factor
and sum by parts. In the second case the derivative
range has length $o(1)$ by $n\le\sqrt T$. Remove the
part within $\epsilon=(h\delta T^{-7/4})^{1/2}$ of an
integer, of length $O(1/\epsilon)$ by (3). On the at
most two pieces remaining use the same first derivative
bound. This proves (4).

## The sum over ratios

It suffices to bound the sum of the right sides of (4)
over all pairs off the diagonal and $h\le n$ by $O(n^2 T)$.
In fact with $H=\lfloor c_3 n\rfloor$ and $c_3>0$ sufficiently
small the square
$$
 H^{-2}\left|\sum_{r=1}^H e^{2\pi i r x}\right|^2
$$
is bounded below by a positive constant on $\|x\|\le C_1/n$.
Its Fourier coefficients have magnitude at most $1/H$.
The constant term gives $O(nT)$ after summation over pairs,
and dividing the required bound by $H$ gives the same.

Use dyadic ranges $d\le\delta<2d$. For each pair and $h$
write the closest integer divided by $h$ to $\xi$ in
lowest terms as $l/k$, so
$|\xi-l/k|=\|h\xi\|/h$. Here $k\mid h$.
In a dyadic range $D\le k<2D$, $D\le n$, the number of
ordered pairs and reduced fractions, with
$|\xi-l/k|\le V\le d/2$, is at most
$$
     C\min\{ n^2d(1+D^2 V),\ n d D^2(1+nV)\}.                \tag{5}
$$
Indeed there are $O(n^2 d)$ pairs by spacing. For each,
distinct reduced fractions have distance at least
$1/(4D^2)$. In reverse order, only $O(d D^2)$ fractions
can occur, since they are within $3d$ of one but not
one, so $dD\gg1$ whenever one occurs. For each fraction
and each $\lambda$, use spacing of $\mu$ to finish.

For the first line of (4), the terms with
$|\xi-l/k|\ge d/4$ cost $O(n^2\log(2n))$ for this $d$,
by summing $1/(hd)$ over the pairs. Otherwise use
dyadic classes of this distance, with upper endpoint
$V\le d/2$ and $V\gg d T^{-3/4}$. The sum of the weights
over multiples of $k$ is $O(\log(2n)/(DV))$.
By (5) the cost per class after removing this logarithm is
$$
 \ll \frac{d}{V}\min(n^2/D,nD)+n^2 dD
           \ll n^{3/2}T^{3/4}+n^3 .
$$
For the second line of (4) use (5) just once per $d,D$,
with $V=4C_2 d T^{-3/4}$. Summing $h^{-1/2}$ over the
multiples costs $O(\sqrt n/D)$, giving the bound
$$
 \begin{aligned}
 &\ll T^{7/8}\sqrt{n/d}\big[d\min(n^2/D,nD)+n^2 d D V\big]\\
 &\ll n^2 T^{7/8}+n^{7/2}T^{1/8}.
 \end{aligned}
$$
Since $n\le\sqrt T$, all the bounds save a fixed power
of $T$ compared with $n^2 T$. There are only
$O(\log^3(2T))$ dyadic choices. This proves (2).
The strict curvature in (3) is what permits completely
arbitrary shifts at the resonant ratios.
