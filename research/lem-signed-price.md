---
id: L-SIGNED-PRICE
status: proved
statement: "Let h=R^(−20/39) and integrate over R′=R exp(hv) against a fixed smooth compactly supported density of integral zero. The signed average of Π(R′)−B(R′)² is Oε(R^(38/39+ε)). The analogous estimate holds for a flat cell E(1;a/R′,b/R′) with leading term κ(R′)²/(ab), uniformly for comparable fixed a,b."
requires: [T-PRICE-SECOND, T-FLAT-SECOND, L-RUN-DIFFERENCE, T-FAREY-SHARP, L-SOBOLEV-INVERSE, L-FLAT-REMAINDER, T-FAREY-SECOND, L-PHYSICAL-SHARP, L-PRICE-TRANSFER, L-CELL-TOLL]
---

# A narrower change of the leaf price

[Order and accuracy](main-asymptotic.md) · [T-PRICE-SECOND](thm-price-second.md) · [T-FLAT-SECOND](thm-flat-second.md) · [L-RUN-DIFFERENCE](lem-run-difference.md) · [T-FAREY-SHARP](thm-farey-sharp.md) · [L-SOBOLEV-INVERSE](lem-sobolev-inverse.md) · [L-FLAT-REMAINDER](lem-flat-remainder.md) · [T-FAREY-SECOND](thm-farey-second.md) · [L-PHYSICAL-SHARP](lem-physical-sharp.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-CELL-TOLL](lem-cell-toll.md)

Write $h=R^{-20/39}$, $R'=R e^{hv}$ and
$$
 \Delta f=\int f(R')\rho(v)\,dv,\qquad \int\rho(v)\,dv=0
$$
for fixed smooth compactly supported $\rho$.
We will tolerate a total error
$O_\epsilon(R^{38/39+\epsilon})=O_\epsilon(R^{2+\epsilon}h^2)$,
with $\epsilon>0$ arbitrarily small. Thus logarithmic factors
and small powers $R^{O(\epsilon)}$ can always be accommodated
by decreasing the initial $\epsilon$.
The gain over the ordinary error $R^{1+\epsilon}$ will be used
only **after** applying this difference. We prove
$$
\begin{aligned}
 \Delta(\Pi(R')-B(R')^2)&\ll_\epsilon R^{38/39+\epsilon},\\
 \Delta(E(1;a/R',b/R')-\kappa (R')^2/(ab))
                  &\ll_\epsilon R^{38/39+\epsilon},         \tag{1}
\end{aligned}
$$
where $a,b$ range in a fixed compact positive interval.
In these formulas $\Delta$ integrates the displayed expression
as a function of $R'$. A smooth pure power $(R')^{4/3}$
contributes only $O(h R^{4/3})$, within the allowed error.

## The flat sum with a smooth weight

We first show
$$
 \Delta(\mathcal S(R')-I(w)(R')^2)\ll_\epsilon R^{38/39+\epsilon}
                                                               \tag{2}
$$
for the sum of [T-FAREY-SECOND](thm-farey-second.md#the-vertex-sum),
uniformly on compact smooth families of positive weights.
Follow the decomposition in [T-FAREY-SHARP](thm-farey-sharp.md).
The continuous replacements, with the same translated weights,
still sum exactly to the integral with coefficient $I(w)$.
It suffices to estimate their discrepancies after $\Delta$.

### The two elementary singularities

For a cutoff power $\omega(z)z^{-4/3}$ with
$z=(c/R')w(x)^{-1/4}$ the signed average and its first
derivatives in $x$ and $\log c$ are bounded by
$C h(R/c)^{4/3}$, and vanish above $C R$.
Replacing the reduced residues by their mean times
$\varphi(c)$ therefore costs in total
$O(hR^{4/3}\sum_{c\ge1}d(c)c^{-4/3})=O(hR^{4/3})$
by the usual divisor bound. The same bound follows for
the continuous replacement of the totients by partial
summation using $O(Y\log(2Y))$ on their summatory error.
Below $c=2$ the continuous integral of this majorant
against $c\,dc$ is finite with the same bound.
This takes care of both occurrences of the cutoff power.

In the clipped elementary sum $P$ freeze the weight at
the endpoint of smaller denominator $q$ at the original
$O(\log^2 R)$ cost. For $q=1$ the entire signed contribution
is $O(hR^{4/3})$ by the clipped formula, summing the
absolute logarithmic derivatives on the band of averaging.
For the other $q$ take the regular part
$$
 V(z,t)+V(z,1-t)-2g_1\omega(z)z^{-4/3},\quad
 V(z,t)=\sum_{j\ge1}\min\{1,z^{-4}/(2(j+t)^3)\},
$$
where $z=(q/R')w(x)^{-1/4}$. On $z\asymp Z\le1$ its two
first derivatives in $\log z,t$ are bounded, and their
total variation in $\log z$ is $O(Z^{-4/3})$.
Indeed each term before summation is constant then a
negative exponential in log scale. Both derivatives have
variation $O(\min(1,Z^{-4}j^{-3}))$ including the jump,
and we may sum these bounds. The smooth cutoff term obeys
the same total bound. The uniform derivative bound before
differencing is the integral comparison in
[T-FAREY-SHARP](thm-farey-sharp.md#the-two-elementary-singularities).
At $Z\ge1$ all the derivative and variation bounds are
$O(Z^{-4})$. As in [L-RUN-DIFFERENCE](lem-run-difference.md#total-variation-of-the-derivatives-in-log-scale),
translation therefore gives a signed test of norm
$$
           O(\sqrt h\min(Z^{-2/3},Z^{-4}))\quad\text{in }H^1.
$$
With the usual smooth cutoff in log argument, apply
[L-SOBOLEV-INVERSE](lem-sobolev-inverse.md) on $q\asymp X$,
$Z=X/R$. This costs $O_\epsilon(R^{1+\epsilon}\sqrt h)$
after summation. The omitted bounded small denominators of
the regular part cost $O(1)$.

### The regular remainder on whole runs

Order $K_0$ of [L-FLAT-REMAINDER](lem-flat-remainder.md)
also by the smaller denominator. Its translation from a
weight at the mediant to one at the smaller endpoint
costs $O(h^{-1}R^{1/3})$ after the signed average, by
[the derivative of the averaging kernel](thm-farey-sharp.md#the-remainder-at-a-rational-vertex).
This estimate works at $q=1$ too. Keep the cutoff $q+r\ll R^4$
with whole dyadic blocks as there, by absolute summability.
For $q\asymp X\ge2$ and $j\asymp L$ with $r/q=j+t$ use
$$
                         Z=XL/R .
$$
Apply L-SOBOLEV-INVERSE to the sum of the two reflected
signed tests in L-RUN-DIFFERENCE. The sign of the shift
in $s$ is immaterial. All extensions, cutoffs and
polynomial Lipschitz bounds are as in T-FAREY-SHARP.
We check the cost $X\|\Delta_h F\|_{H^1}$ on each
block, dropping arbitrarily small powers of $R$.

* For $Z\le R^{-4/13}$, (1) of L-RUN-DIFFERENCE gives
  $X L Z^{-11/12}=R Z^{1/12}\le R^{38/39}$.
* For $R^{-4/13}\le Z\le1$, (2) there gives at most
  a constant times
  $$
   R\sqrt h\, Z^{-3/4}
     + R\sqrt h\, L^{1/6} Z^{-5/12}.
  $$
  The first term is at most $R^{38/39}$.
  If $X\le R^{-1/39}Z^{-2/3}$ simply use the unsmoothed
  size bound for both the sum and its integral:
  $X^2LZ^{-1/3}=RX Z^{2/3}\le R^{38/39}$.
  Otherwise $L\le R^{40/39}Z^{5/3}$ and the second term
  is at most $R^{1-10/39+20/117} Z^{-5/36}\le R^{112/117}$.
* For $1\le Z\le R^{1/39}$, (2) of that lemma gives
  $O(R\sqrt h(Z+R^{1/6}Z^{1/2}))$ using $L\le RZ$.
  This fits the same bound $R^{38/39}$. At larger $Z$
  use the ordinary bound $O(R/Z)$.

For the omitted small $q$ in the continuous integral, and
for the two discrete $q=1$ runs, one also needs a saving
over $O(R)$. Per band, without any inverse estimate, use
the size bound and (5) of L-RUN-DIFFERENCE. The signed cost
for $X\le2$ is
$$
 \ll_\epsilon RX
 \begin{cases}
 \min(Z^{2/3},h Z^{-1/2-\epsilon}),&Z\le1,\\
 \min(Z^{-3},h Z),&Z\ge1 .
 \end{cases}                                                \tag{3}
$$
This covers $t=0$ or $1$ as well by continuity of the
uniform size and log Lipschitz estimates. For small $Z$
they follow also by taking limits from almost every $t$.
Use $X=1$ for the discrete runs, counting the equal pair
just once, and sum geometrically to $X=0$ in the continuous
integral. The minima sum over dyadic $Z$ to $O(\sqrt h)$
for $\epsilon$ sufficiently small by splitting where the
two powers agree. Any bounded initial or final cutoff in
the $X$ variable can be included in this absolute bound.
This proves (2).

## Transferring the signed estimate

For flat cells apply the angular replacement of
[T-FLAT-SECOND](thm-flat-second.md#changing-the-two-endpoint-factors).
It only uses the bound $O(1/h)$ on the averaging kernel
and a fixed total absolute mass. Its error per dyadic block
is $O(1+h^{-1}R^{1/3})$, within the desired bound.
Now (2) with weight $(a(1-x)+bx)^{-4}$ gives the second
line of (1).

For the physical domain compare first to $J_\Omega$ as in
[L-PHYSICAL-SHARP](lem-physical-sharp.md), using the $O(1)$
price transfer of [L-PRICE-TRANSFER](lem-price-transfer.md).
The constant one in telescoping disappears. Put
$Q=\lfloor R^{1/3}\rfloor$. Through $c=q+r\le Q$ the
two contact estimates give total error
$O(R^{1/3}Q^{5/3})=O(R^{8/9})$.
For $c>Q$ off the two outside runs use the
[forced and unforced comparisons](lem-physical-sharp.md#two-comparison-inequalities-for-an-interior-cell).
Split the signed density into a difference of two smooth
nonnegative densities of bounded mass on a fixed compact
interval. This permits use of the one-sided bounds before
subtraction. Their proof gives total error
$$
 \ll \log^3(2R)
       \big( (R/Q)^{4/3}+h^{-1}(R/Q)^{1/3}+h^{-1}\big)
 \ll R^{8/9}\log^3(2R).
$$
This includes all interior bands up to $R^4$, and the
remaining tail costs $O(1)$.

On either outside run use a dyadic integer
$J_0\asymp R^{19/20}$. For $c\le J_0$ the contact comparison
costs $O(R^{1/3}J_0^{2/3})=O(R^{29/30})$ in total along
the run, because there is just one such cell at each $c$.
For the remaining pairs $(1,j)$, $j\ge J_0$, the flat
signed sum is already bounded by (3) and the elementary
estimate above. The dyadic choice starts at a whole run.

The physical sum on this tail telescopes exactly to
$E_\Omega(1,J_0)-1$ less the sum of the separate side
minima minus one on each side interval, using integer
denominators. Each $E_\Omega-1$ is a minimum of affine
functions of $(R')^4$ with nonnegative intercept and slope.
Hence its change relative to its value at $R$ is $O(h)$
on the band. At $R$ the side minima minus one sum to
$O(R^4 J_0^{-3})$ by unsplit trials, and
$$
 E_\Omega(1,J_0)\ll R^{4/3}+R^4 J_0^{-3}.
$$
For the latter bound extend the branch to denominator
$\lceil R^{4/3}\rceil$ and use single disks there and on
all its sides. Thus the entire signed contribution of this
tail is $O(h R^{4/3})$. Since $29/30<38/39$, all the
errors fit (1). The continuous coefficient is $I(w)=B$
by T-PRICE-SECOND.
