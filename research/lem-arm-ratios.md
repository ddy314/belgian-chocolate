---
id: L-ARM-RATIOS
status: proved
statement: "For scaled slopes λᵥ=(π²w(v)/24)^(1/3)(Q/q)^(4/3) on a fixed interior interval with v=a/q reduced and Q≤q≤2Q, the total weight 1/B of all rational approximations |Bλᵥ/λᵤ−A|≤C Q^(−86/5), 1≤B≤Q^(5/3), summed over all ordered pairs u,v, is Oε(Q^(7/3+ε))."
requires: [L-RESPONSE, L-TIP]
---

# Rare low-denominator ratios among the incident lengths

[Structure](main-structure.md) · [L-RESPONSE](lem-boundary-response.md) · [L-TIP](lem-tip-weights.md)

Let $w$ be the smooth circular response density.
There is a closed interval $I\subset(0,1)$ of positive
length with the following property. For a large integer
$Q$ take the reduced fractions $v=a/q\in I$ with
$Q\le q\le2Q$, and put
$$
 \lambda_v=\left(\frac{\pi^2 w(v)}{24}\right)^{1/3}
             \left(\frac{Q}{q}\right)^{4/3}.
$$
Use $\mathcal V$ for this set and $\delta=Q^{-86/5}$.
For any fixed $C>0$ and $\epsilon>0$ we have
$$
 \sum_{u,v\in\mathcal V}
 \ \sum_{\substack{A,B\in\mathbb N,\ 1\le B\le Q^{5/3}\\
            |B\lambda_v/\lambda_u-A|\le C\delta}}
       \frac1B\ll_\epsilon Q^{7/3+\epsilon}.                 \tag{1}
$$
We include unreduced pairs of integers and $u=v$.
The point of the weight is that a large denominator only
permits infrequent simultaneous steps. We prove the bound
by counting lattice points close to a single curve, then
taking moments of an elementary exponential sum.

## The density is not an algebraic function

Use $f(\zeta)=\phi(-\exp(\pi i\zeta))$ in the logarithmic
collar and write $\alpha,c_0$ for the [circular markings](lem-tip-weights.md).
The [density formula](lem-boundary-response.md#the-density)
on the bottom has the meromorphic extension
$$
w(\zeta)=\frac{\alpha f'(\zeta)^2(1-f(\zeta)/c_0)}
 {\pi(1-f(\zeta)^2)(\alpha^2+f(\zeta)^2)}.
$$
Indeed $f'$ is real on that interval. In the whole half-strip
$0<\operatorname{Re}\zeta<1$, $\operatorname{Im}\zeta>0$
the argument of $\phi$ is in the lower half-disk. Since
$\phi(0)=-i\alpha$ and $\phi'(0)\ne0$, on any vertical ray
$w(\zeta)$ is asymptotic to a nonzero constant times
$\exp(\pi i\zeta)$ at infinity. If a polynomial relation
held on an open real subinterval it would continue along
this ray. Remove every common power of $w$. The nonzero
constant coefficient, a polynomial in $\zeta$, would tend
to zero exponentially there. This is impossible.

## Counting near a level curve

Put $F=(\pi^2 w/24)^{1/4}$, so that
$\lambda_v^{3/4}=F(v)Q/q$. For $d=1,\ldots,13$ use
$$
 n_d=(d+1)(d+2)/2,\quad \rho_d=\frac8{3(d+3)},\quad
 \rho_0=1,\quad \sigma_d=(n_d-1)\rho_{d-1}.
$$
For any $b$ in a compact positive range, any subinterval
$J$ of a sufficiently short fixed interval $I$ and any
fixed $\sigma>\sigma_d$, we claim
$$
 \#\{v\in J\cap\mathcal V:|\lambda_v-b|\le C Q^{-\sigma}\}
       \ll 1+|J|Q^{\rho_d}.                                  \tag{2}
$$
The constants are uniform in $b,J$.
The $\sigma_d$ increase, with $\sigma_1=2$ and
$\sigma_d=4d(d+3)/(3(d+2))$ for $d\ge2$.

For a point counted in (2) the lattice point $(a/Q,q/Q)$
is within $O(Q^{-\sigma})$ of
$$
 \big(vF(v),F(v)\big)b^{-3/4}.
$$
Evaluate all $n_d$ monomials in two variables of total
degree at most $d$. On the exact curve these give the
functions $v^i F(v)^j$ for $0\le i\le j\le d$, apart from
column scalings bounded above and below.
These functions are linearly independent by transcendence.
Their Wronskian is nonzero somewhere. Indeed elimination
on the Taylor series at any interior point gives a basis
with distinct vanishing orders, whose Wronskian has a
nonzero leading coefficient by the Vandermonde formula.
Choose a point where all thirteen Wronskians are nonzero.

On a short closed interval $I$ of positive length about
that point, the determinant on any $n_d$ distinct parameters
has absolute value comparable to their Vandermonde product
$\prod_{i<j}|v_i-v_j|$. In fact on division by this
product one obtains the determinant of Newton divided
differences on the successive initial subsets, continuous
even at coincidences. At full coincidence this is the
Wronskian divided by $\prod_{j=0}^{n_d-1}j!$.
The same estimates hold on the actual lattice points if
the parameters have separation at least $Q^{-\rho_{d-1}}$.
The divided differences of order $j$ then change by
$O(Q^{-\sigma+j\rho_{d-1}})=o(1)$ by their explicit
interpolation formula.

If the parameters lie in an interval of length
$c Q^{-\rho_d}$, with small fixed $c$, the upper
bound for the determinant is
$O((c Q^{-\rho_d})^{n_d(n_d-1)/2})$. But the lattice
determinant is nonzero, and its modulus is at least
$Q^{-\sum_{j=0}^d j(j+1)}$ by clearing each column.
The exponents agree since
$$
 \rho_d n_d(n_d-1)/2=d(d+1)(d+2)/3.
$$
Taking $c$ small contradicts the lower bound.
Thus in each such short interval a maximal separated
subset has size $<n_d$. Cover all its points using
fewer than $n_d$ intervals of radius $Q^{-\rho_{d-1}}$.
At $d=1$ each covering interval contains only boundedly
many lattice points since on length $O(1/Q)$ the curve
has diameter $O(1/Q)$. At later steps use (2) inductively
at $d-1$. This proves a constant bound per short interval,
and hence (2) on any $J$ by subdivision.

## A weighted pair count

Take a dyadic class $L\le B<2L$, $L\le Q^{5/3}$.
The corresponding $A$ lie in a fixed enlarged range
$\mathcal A$ of positive integers comparable to $L$,
which we take to include also the $B$'s. A pair counted
in (1) satisfies
$$
 |\log\lambda_v-\log\lambda_u+\log B-\log A|
       \le C'\delta/L .
$$
Put $H=c_0 L/\delta$ with small fixed $c_0>0$.
Integrate against the probability measure
$$
 d\mu(t)=\frac1{\pi H}
     \left(\frac{\sin(t/H)}{t/H}\right)^2 dt .
$$
By Fourier inversion of a convolution of two intervals,
its transform is $(1-H|\xi|/2)_+$ in the convention
$e^{it\xi}$. It is nonnegative and at least $1/2$ on
the differences in question. With
$$
 S(t)=\sum_{v\in\mathcal V}\lambda_v^{it},\qquad
 T(t)=\sum_{j\in\mathcal A}j^{it},
$$
the contribution to (1) is at most
$2 L^{-1}\int |S|^2 |T|^2\,d\mu$.

Use $(d,r)=(12,12)$ for $L\le Q^{7/5}$ and
$(d,r)=(13,11)$ otherwise. In the first range
$\sigma_{12}=120/7<86/5$, and in the second
$\sigma_{13}=832/45<93/5$. Thus by the compact
frequency support and (2),
$$
 \int |S|^2\,d\mu\ll Q^{2+\rho_d}.
$$
In each range $H\gg L^r$ since $L^{r-1}\le Q^{86/5}$.
On expanding $\int |T|^{2r}d\mu$, the contributing
products of $r$ integers have size $O(L^r)$ and their
logarithms differ by $O(1/H)$. Given one product, only
boundedly many different integer products are possible
on the other side. Each has $O_\epsilon(Q^\epsilon)$
factorizations for fixed $r$: at a prime exponent $j$
use $\binom{j+r-1}{r-1}$, absorbed by any positive
power of the prime power with a constant only at finitely
many primes. Consequently
$$
 \int |T|^{2r}\,d\mu\ll_\epsilon L^r Q^\epsilon.
$$

Use Hölder, bounding the remaining $2/r$ powers of $S$
by its supremum $\ll Q^2$. This gives
$$
 L^{-1}\int |S|^2|T|^2\,d\mu
 \ll_\epsilon Q^{(2+\rho_d)(1-1/r)+4/r+\epsilon}
 =Q^{2+\rho_d+(2-\rho_d)/r+\epsilon}.
$$
The exponent before $\epsilon$ is at most $7/3$ in
both ranges, with equality for $(13,11)$. Sum the dyadic
bounds and absorb the logarithm into $\epsilon$. This
proves (1).
