---
id: T-FAREY-SHARP
status: proved
statement: "For smooth positive w the averaged weighted Farey sum of T-FAREY-SECOND, now with log widths R^(−1/2) and 2R^(−1/2), has the same two terms with remainder Oε(R^(1+ε)). For real p,r with r/2≤p≤r→0 the flat cell E(1;p,r) equals κ/(pr)+O(r^(−4/3)) uniformly."
requires: [T-FAREY-SECOND, L-SOBOLEV-INVERSE, L-FLAT-REMAINDER, L-FAN-BLOCK, L-CONTACT-COST, L-CELL-DISTORTION, L-LOCAL-COUNT, D-CELL]
---

# Summing the regular part in whole runs

[Order and accuracy](main-asymptotic.md) · [T-FAREY-SECOND](thm-farey-second.md) · [L-SOBOLEV-INVERSE](lem-sobolev-inverse.md) · [L-FLAT-REMAINDER](lem-flat-remainder.md) · [L-FAN-BLOCK](lem-fan-block.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-CELL-DISTORTION](lem-cell-distortion.md) · [L-LOCAL-COUNT](lem-local-count.md) · [D-CELL](def-cell-energy.md)

Use $\mathcal S$, $p=(\log w)/4$, $\psi=w^{1/3}$,
$A_1$ and $\mathcal L$ of T-FAREY-SECOND. For the same
fixed even smooth averaging density, now take
$h=R^{-1/2}$ or twice this width. We prove
$$
 \langle\mathcal S\rangle_h(R)
 =I(w)R^2+\big(2g_2\mathcal L(\psi)+2(g_1-g_2)A_1\big)
                R^{4/3}+O_\epsilon(R^{1+\epsilon}).           \tag{1}
$$
We first obtain the same formula with error
$O_\epsilon(R^{7/6+\epsilon})$ and use it to prove
the extra hypothesis of L-FAN-BLOCK. All constants are
uniform on compact smooth families of positive weights.
We always keep the cutoffs fixed during averaging and
write $R'=R e^{hv}$ within the average.

## The two elementary singularities

Use $J=K+P$ and
$K=K_0-2(g_1-g_2)\omega(z)z^{-4/3}$ of
[L-FLAT-REMAINDER](lem-flat-remainder.md).
A pure term $\omega(z)z^{-4/3}$ with
$z=(c/R')e^{-p(a/c)}$ summed over $c\ge2$ and the reduced
residues differs from its continuous integral with density
$6c\,dc\,dx/\pi^2$ by
$$
 (R')^{4/3}(\mathcal L(\psi)-A_1)+O(R\log R).                \tag{2}
$$
To see this choose a small fixed $b>0$ such that all
cutoffs are one below $c=bR$. On this initial range use
[(1) and the tail estimate of T-FAREY-SECOND](thm-farey-second.md).
Above it the remaining test is bounded, has uniformly
bounded $x$ derivative and derivative $O(1/R)$ in $c$,
and vanishes beyond $O(R)$. Replace each residue sum by
its mean times $\varphi(c)$ with error $O(d(c))$ by
Möbius inversion of a Riemann sum, with $d(c)$ the divisor
count. Use partial summation with the totient estimate.

For the elementary fan $P$ order by the smaller denominator
$q$, as in [the two orderings](thm-farey-second.md#two-ways-to-order-the-nodes).
Changing the weight to the endpoint of denominator $q$
costs $O(\log^2 R)$. The exceptional $q=1$ contribution
is $2g_1 (R')^{4/3} A_1+O(1)$. For $q\ge2$ the resulting
function of $z=(q/R')e^{-p(a/q)}$ and $t=\bar a/q$ is
$$
 V(z,t)+V(z,1-t),\qquad
 V(z,t)=\sum_{j\ge1}\min\{1,z^{-4}/(2(j+t)^3)\}.
$$
Subtract $2g_1\omega(z)z^{-4/3}$.
On a fixed log band $z\asymp Z$ the remainder and its two
first derivatives in log scale and offset are
$O(\min(1,Z^{-4}))$. For small $Z$ this follows by
comparison with the integral, also for the radial derivative:
the unsaturated terms alone sum to the integral on their
range up to $O(1)$ by monotonicity, with the cutoff endpoint
uncertain by at most one term. This integral times $-4$
is the derivative of $g_1z^{-4/3}$. The offset derivative
is bounded by summing $O(z^{-4}(j+t)^{-4})$ over the same
range. These are almost everywhere bounds for Lipschitz
functions.

On each smooth dyadic band $q\asymp X$ use
[L-SOBOLEV-INVERSE](lem-sobolev-inverse.md) on this regular
part, cutting off its translated log argument on a fixed
larger interval. The test can be reflected in $t$ as above.
The sum of the errors is
$$
 \ll_\epsilon R^\epsilon\sum_X X\min(1,(X/R)^{-4})
 \ll_\epsilon R^{1+\epsilon}.
$$
For precision about endpoints of the dyadic resolution, one
can start at $X=2$ with the partition of T-FAREY-SECOND
and a remaining cutoff below two. Its discrete or continuous
regular contribution is $O(1)$ here. We omit denominators
above $R^4$ at negligible cost, by absolute summation of
$O((R/q)^4)$ with multiplicity $O(q)$. Restore the singular
term by (2), multiplied by $2g_1$.

## The remainder at a rational vertex

In $K_0$ also order by the smaller denominator $q$, writing
$r>q$ for the other denominator. The equal pair costs
$O(R^{1/3})$. The terms with $q=1$ cost $O(R)$ since
$$
 \sum_{r\ge1} A(r/R)\ll R,\qquad A(t)=\min(t^{-1/3},t^{-4}).
$$
For all other terms change the weight in **both**
denominators from the mediant to the endpoint of denominator
$q$. The change in $p$ is $O(1/(q(q+r)))$. After convolution
in log scale the derivative is at most
$C h^{-1} A((q+r)/R)$ by differentiating the smooth kernel.
Consequently the entire change costs at most
$$
 C h^{-1}\sum_{c\ge2}\frac{\log(2c)}c A(c/R)
          \ll R^{5/6}.                                      \tag{3}
$$
This step is why we keep a short average, even with the
stronger sampling lemma.

For each $q\ge2$, $a$ reduced modulo $q$, and the two
orientations, $r/q$ runs over $j+t$ and $j+1-t$ with
$j\ge1$, $t=\bar a/q$. On a smooth dyadic $q$ band of
scale $X$ group $j$ in $L\le j<2L$ with $L$ dyadic.
The test in the translated inverse sum is exactly the
reflected sum of [L-FAN-BLOCK](lem-fan-block.md) with
$Z=XL/R'$ and $s=\log(q/X)-p(a/q)$.
Extend with a fixed smooth radial cutoff as above.
On the first pass set $b=7/6$, and on the second set $b=1$.
The error of making the continuous replacement is at most
$$
 C_\epsilon R^\epsilon X L
         \min\big((XL/R)^{-b},(XL/R)^{-2}\big)+O(R^{-10}).
$$
The summands are $O_\epsilon(R^{b+\epsilon})$.
Only $O(\log^2 R)$ terms are needed: the tail $XL>R^4$
is bounded by summing $O((R/c)^4)$ with multiplicity $O(c)$
in the discrete sum or its integral counterpart, since
$c=q+r\asymp XL$. The continuous contribution at the
omitted small denominators $q<2$ is also $O(R)$ by
$\sum_{j\ge1} A(j q/R)\ll R/q$. Absorb logarithms by
decreasing $\epsilon$ initially.


The continuous replacement gives the same leading integral
as in T-FAREY-SECOND. Indeed for each $x$ its two-dimensional
measure $c\,dc\,d\theta$ with $c=q+r$, $\theta=q/c$
is $dq\,dr$ before ordering, and on $r>q$ this is
$q\,dq\,dt$ in each strip $r/q=j+t$. Reflection accounts
for $r<q$. Thus no change of a sampled endpoint affects
the continuous term. The integrals scale as $(R')^2$.
Both pure powers can be replaced by their values at $R$
after averaging at a total cost $O(R^2h^2)=O(R)$.
Combining the two terms of (2) with the $q=1$ term gives
(1) at the indicated accuracy on either pass.

## Recovering the hypothesis for the second pass

For $a,b$ in a fixed compact positive interval put
$D(x)=a(1-x)+b x$ and $w=D^{-4}$. In a cell with initial
denominators $a/R',b/R'$ each rational vertex $u/q$
of the integer model has denominator $qD(u/q)/R'$ by
column addition. Telescope $H=E-1$ on the integer tree to
get
$$
 E(a/R',b/R')=1+\sum_{\text{nodes}} J(\text{actual pair}).
$$
The boundary sum at depth tending to infinity goes to zero:
$H$ is at most a constant times squared length, the total
length is fixed and the maximum length tends to zero.
The comparison below also shows absolute convergence.

At a node with endpoint denominations $q\le r$ in the integer
model and mediant $x$ of denominator $c=q+r$, replace both
$D$ factors by $D(x)$. The sum of actual denominators already
equals $cD(x)/R'$, so the singular contact term of (1) of
L-FLAT-REMAINDER is **unchanged**. The result is precisely
the summand of $\mathcal S(R')$. We need only a rough upper
bound for the difference of the sums.

On dyadic $q\asymp X$, $c\asymp Y$ there are $O(XY)$
pairs. Each relative change is $O(1/(XY))$, with ratios
in a fixed compact positive interval. For $P$ this costs
$O(1)$ in total per band by its clipped formula. For
$K_0$ the size bound costs at most $O(XY A(Y/R))$ per
band, since $z$ is unchanged. Alternatively apply
[the relative length comparison](lem-cell-distortion.md#changing-all-the-lengths-at-once)
to the three energies in $J$, giving per band
$$
 O\big(1+R^2/(XY)+(R/X)^{4/3}\big).                          \tag{4}
$$
Here the thin-end bound applies if the larger entry is
bounded. For larger entries follow the smaller denominator
$p$ if $p<1$ up to opposite denominator $p^{-1/3}$, using
the bounded side costs as in L-CELL-DISTORTION. Otherwise
use the unsplit bound. This proves (4) also for the two
children. Large fixed relative changes can be broken into
boundedly many smaller ones.

Take the smaller of the two estimates for $K_0$.
For the middle term in (4) the geometric mean gives
$O(R\sqrt{A(Y/R)})=O(R^{7/6})$. For the last use
$Y A(Y/R)\ll R$ and
$\min(X R,(R/X)^{4/3})\ll R^{8/7}$. This gives
$O(R^{7/6}\log^2 R)$ to $Y\le R^4$. Beyond this the
$K_0$ tail just estimated is negligible and $P$ is at
most $C R^4/(qr^3)$ for either choice of denominators.
Thus the first pass proves
$$
 \big\langle E(a/R,b/R)\big\rangle_h
           =I(D^{-4})R^2+O(R^{4/3}).                         \tag{5}
$$
The functional on the singular term is uniformly bounded
here by its elementary tail estimate. This uses $7/6+\epsilon
<4/3$.

The mean can be removed directly at this accuracy.
As a function of $u=R^4$ this cell minimum is concave,
a minimum of affine functions with nonnegative slope,
and is $O(R^2)$ by L-CELL-DISTORTION. Its local Lipschitz
constant on $[u/2,2u]$ is $O(R^{-2})$ since each active
slope is at most the value divided by the argument.
Replace $u e^{4hv}$ by $u(1+4hv)$ in both averages
at cost $O(R^2 h^2)$. For the resulting averages $B_h$
Jensen and the midpoint inequality on each ray give
$B_h\le E\le2 B_h-B_{2h}$. Thus (5) holds without
smoothing. Finally [L-LOCAL-COUNT](lem-local-count.md)
at comparable denominators identifies $I(D^{-4})=\kappa/(ab)$.
Equivalently, by scaling the integral $I(w)$ its dependence
on $w$ is proportional to $\int\sqrt w$ and
$\int_0^1 D^{-2}=1/(ab)$.

Taking $b=1$, $a\in[1/2,1]$ in (5) proves the uniform
comparable-cell estimate (1) of L-FAN-BLOCK. We can now
use its second bound and repeat the summation with exponent
one, completing (1) of this theorem.
