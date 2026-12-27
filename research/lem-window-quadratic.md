---
id: L-WINDOW-QUADRATIC
status: proved
statement: "Under L-FAN-TRANSPORT, for every v in the packed family of L-SLOPE-PACKING all but o(N/n²) time windows admit a quadratic approximation to the vector Dᵥ of L-ARM-VARIATION with uniform error o(1/n) and first two derivatives O(Z log³(2/Z)) and O(Z log³(2/Z)/N). The exceptional fraction is uniform and the windows need not be the same for different v."
requires: [L-FAN-TRANSPORT, L-ARM-VARIATION, L-SLOPE-PACKING, L-WALL-KERNEL, L-FAN-MATCH, T-FAN-INTERLACE, L-FAN-WINDOW, T-TWO-SPLIT-SIZE, T-SPLIT-INTERACTION, L-ARM-PRECISION]
---

# A quadratic approximation on almost all time windows

[Structure](main-structure.md) · [L-FAN-TRANSPORT](lem-fan-transport.md) · [L-ARM-VARIATION](lem-arm-variation.md) · [L-SLOPE-PACKING](lem-slope-packing.md) · [L-WALL-KERNEL](lem-wall-kernel.md) · [L-FAN-MATCH](lem-fan-match.md) · [T-FAN-INTERLACE](thm-fan-interlace.md) · [L-FAN-WINDOW](lem-fan-window.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-ARM-PRECISION](lem-arm-precision.md)

Take a good window for $v$ in [L-FAN-TRANSPORT](lem-fan-transport.md),
with the notation there. Recall $n=Q^2\asymp Z^{-\nu}$,
$L=n^2=Nh$, $h\asymp Z^a$, $3\nu-1<b<s<1/2$, $a=4/3-2\nu$
and $\rho=(p_0/p)^{1/4}$. Choose $\epsilon>0$ there
small enough that $b-\epsilon>3\nu-1$. Write $\tau_0$
for the first grid time and $\tau$ for any grid time
in this window, including the one-step overlap. We prove
$$
 D_v(\tau)=D_v(\tau_0)+d_v(\tau-\tau_0)+e_v(\tau-\tau_0)^2+o(1/n),\qquad
                    |d_v|+N|e_v|\ll Z\log^3(2/Z).                   \tag{1}
$$
The coefficients may depend on the window.
We first prove a weighted count for the exterior splits,
then use the signed interaction at a wall.

## Weighted counts

For a unit cell at $j$ on either inverted wing define
$$
             w_m(j)=(z^2 j)^m\chi(zj/Z^b),\qquad m=2,3 ,
$$
where $\chi$ is a fixed smooth function between zero and
one, zero up to one and one from two onwards. Use weight
zero outside the covered wings, and count only cells where
splits can change. The lower cutoff is deep inside both
grids and the upper end can be taken at $zj=C$ for a fixed
large $C$, with a fixed buffer on which all cells are
unsplit. Both rows have all these side intervals. On the
support, for a split $e$ in the cell one has
$$
         d_e^{-m}=(z^2 j)^m(1+O(1/j)),\qquad d_e=|D_e|,
$$
in the notation of [L-WALL-KERNEL](lem-wall-kernel.md).
Changes missed by the lower cutoff have $d_e\gg Z^{-1-b}$,
including those outside the two grids, since the initial
intervals have lengths at least $1/z^2$.

Within a wing, for each split label in a side tree use
$J$ for its last position on the initial row. Only positions
from $zJ\ge Z^b/2$ need be counted. The initial monotone
range can start, for example, at $zj=Z^b/4$ after rounding.
Labels already absent there make no contribution by (1)
of L-FAN-TRANSPORT. Write
$$
                  C_m^\pm(u)=\sum_J J w_m(uJ)
$$
for the two wings, using positive distances $J$ on both,
counting labels with multiplicity. For $u$ from $1$ to the
last $\rho$ of the window this function and its first two
derivatives are $O(Z^{m-1})$. All sums below are over
changes from the first row to the current one. We have
$$
 \sum_{e\ {\rm on}\ \pm} w_m(j_e)
       =\int_1^\rho C_m^\pm(u)\,du
                    +O(h Z^{m-1+s}\log(2/Z)).               \tag{2}
$$
On a band $j\asymp K=t/z$ there are $O(t^{-2})$ labels
with a last position there by the
[cell count](lem-fan-window.md) and monotonicity.
Each final position is $\rho J+O(h Z^s/z)$. Thus its
added cells cost $\int_J^{\rho J} w_m(y)\,dy$ up to
$O((zt)^m(1+hZ^s/z))$, by the bound on the endpoint
and the Lipschitz bound $O((zt)^m/K)$ on a fixed
enlargement. Each derivative of order $r\le2$ of $w_m$
has bound $O((zt)^m/K^r)$ there. Here $Z^s/z=o(K)$ and
$hZ^s/z\to\infty$. Sum over dyadic bands from
$t\asymp Z^b$ to $C$ to get (2), including the derivative
bounds. The same count gives $O(h Kt^{-2})$ added splits
in each such band.

We need a cancellation of the two coefficients for $m=3$:
$$
                        C_3^+(u)-C_3^-(u)=O(Z^{5/2}).              \tag{3}
$$
Indeed use summation by parts against the initial split
counts at $j$, with test $j w_3(uj)$ whose difference
over a unit step is $O((zt)^3)$ there. The endpoint terms
vanish by the two buffers. Align the two grids by a shift
of size at most one. The difference between their test
increments costs $O((zt)^3/K)$ per position by smoothness of $\chi$. The change of the split
counts on a band has absolute sum $O(t^{-2}\sqrt K)$ by
[L-FAN-MATCH](lem-fan-match.md), applied on the first row
at its own price scale, so $\Delta=0$. Thus the band costs
$O((zt)^3 t^{-2}(1+\sqrt K))$. Sum geometrically to get
(3).

## Replacing gains by the price inside the weighted sums

Insert all changes from the first to the current row in
chronological order, with parent-first ordering inside
each transition. Write $g'_e$ for their gains in the
scale of L-WALL-KERNEL. Give each changed initial leaf
the weight $w=w_m(j)$ of its cell on the chosen wing and
zero otherwise. This is constant on the changes inside
any one such leaf. Incident steps have weight zero.
We claim
$$
        \sum_e w_e g'_e
        =p_0\int_1^\rho u^{-4}C_m^\pm(u)\,du
                    +O(h Z^{m-1+s}\log^2(2/Z)).             \tag{4}
$$
First compare each gain to the price $p_e$ just before
its transition. For each superlevel set of positive
weights in **one transition** let $B$ be the corresponding
changes. Its sum of gains lies between the gains on
inserting $B$ first and last, by
[supermodularity](thm-split-interaction.md). These two
reorderings are legal since the initial leaves are disjoint.
The first gain is at most $p_e\#B+O(M^{-12})$ by the
price comparison before that transition, and the last
at least $(p_e-O(R^{-16}))\#B-O(M^{-12})$ by the next one.
Their difference is bounded by the pair sum of
[T-TWO-SPLIT-SIZE](thm-two-split-size.md).
Integrating in the level and summing the $O(M^9)$ possible
transitions bounds $|\sum w_e(g'_e-p_e)|$ by
$$
 O\left(R^{-16}\sum_e w_e + M^{-3}\max w_e
       +\sum_{e,f}\frac{|w_e-w_f|}{|x_e-x_f|^2}\right),     \tag{5}
$$
where $x_e,x_f$ are the scaled midpoints. Use only pairs
in distinct initial leaves.


For pairs on the same wing at comparable distances and
with at least one positive weight, both cells lie in a
fixed enlargement of the band of one of them. For fixed
$e$ the sum over such $f$ is bounded by
$$
                 O((zt)^m\log(2K)/K)
$$
by the Lipschitz bound and
[(2) of T-FAN-INTERLACE](thm-fan-interlace.md#first-use-a-longer-translation).
For that estimate one may use the actual changed bases
in place of initial leaves: all changes within an initial
leaf have lengths comparable to that leaf by the two mesh
bounds, so distances in different leaves are comparable
to their initial midpoint distances. Pairs in the same
cell cost zero. Multiply by $O(hKt^{-2})$ and sum.
For the other pairs use $|w_e-w_f|\le w_e+w_f$.
For fixed positive $w_e$ the sum of inverse squared
distances to these $f$ is $O(Z+NZ^2)$, using (2) of
L-FAN-TRANSPORT for exterior changes and $O(N)$ incident
ones, all well separated from $e$. Equations (2),(5)
give the error in (4) since $2/3>s$ and $1-b>s$.
Finally sum $w_e p_e$ by parts using (2) at every prefix.
The price is $p_0 u^{-4}$ at the corresponding $u=\rho$,
with bounded total variation. The grid step is $O(R^{-16})$
in $u$, so the integral replacement also fits in (4).

For the exterior gains $g_e$ at fixed walls of L-WALL-KERNEL,
insert those exterior steps in the same order. Each gain
differs from $g'_e$ by $O(N/d_e^2)$ by the pair estimate,
comparing through common wall positions. Thus (4) holds
also with $g_e$.

## Change of the marginal

Use $b_i(E,k)$ of [L-ARM-VARIATION](lem-arm-variation.md#the-correction-to-the-marginal-cost),
with $E$ the current exterior and $k$ the current wall pair.
In the comparison at the **same** $k$ only the gains of
L-WALL-KERNEL contribute. The initial wall gain $a_i$
at this $k$ equals $p+O(Z\log(2/Z))$: by (1),(2) there the
isolated marginal is $p+O(Z\log(2/Z)+1/N)$, with error
$O(Z\log(2/Z))$ from the exterior. We obtain, for both
$i$,
$$
 b_i(E,k)-b_i(E_0,k)
   = \gamma_v p p_0\int_1^\rho u^{-4}(C_2^+(u)+C_2^-(u))\,du
                +O(h Z^{1+b-\epsilon}).                     \tag{6}
$$
Indeed the omitted part of the kernel sum, charging
$1-\chi$ and changes outside the band, costs at most
$O(h Z^{1+b-\epsilon})$ by the second window bound
in L-FAN-TRANSPORT with a sufficiently small cutoff
constant. Within the support, replacing $d_e^{-m}$ by
the grid weight after multiplication by $\chi$ costs
a relative $O(Z^{1-b})$. For the even term use (2),(4).
For the odd term use these formulas on the two wings
with opposite signs and (3). The result before multiplying
by $\beta_i$ is $O(h (Z^{5/2}+Z^{2+s}\log^2(2/Z)))$.
After multiplication by $O(Z^{-2/3})$ this fits in (6).
The remainder $O(Z^{2/3})$ in the kernel and relative
$O(Z\log(2/Z))$ in $a_i$ also fit. The odd term individually on
one wing could have relative size $Z^{1/3}$.

## Change of the two wall coordinates

For the fixed exterior $E_0$, use the
[frozen linear combination](lem-arm-variation.md#freezing-the-tip-for-a-whole-box-of-positions)
there. It gives a smooth interpolant of $b(E_0,k)$ with
grid error $O(N/R^4)$ and first three derivatives, in the
unscaled $k$ variables, of sizes
$$
         O(Z\log^{r+1}(2/Z)/N^r),\qquad 1\le r\le3.
$$
Indeed apply the same half-disk estimate through the
fourth derivative of the cost remainder normalized by $N$
in $k/N$, then take unit differences. This uses the fixed
margin of the box. Since
$$
 k-k_0=\lambda_v(\tau-\tau_0)\mathbf1+O(NZ\log(2/Z)),
            \qquad |k-k_0|\ll Nh ,
$$
we can replace $k$ by $k_0+\lambda_v(\tau-\tau_0)\mathbf1$
at cost $O(N/R^4+Z^2\log^2(2/Z))$.
Together with (6) and $\rho=(\tau/\tau_0)^{3/4}$ this
gives a smooth approximation to $b(E,k)$ with the additional
error $O(hZ^{1+b-\epsilon})$ and derivative bounds
$O(Z\log^{r+1}(2/Z)/N^r)$ for $0\le r\le3$ in time.

Finally in [the expression for $D_v$](lem-arm-variation.md#quadratic-tests)
the part without $b$ is $O(N Z^2\log^2(2/Z))$ by second
order vanishing. Multiply the approximated part by the
smooth matrix $(k_*/p)A^{-1}$ with derivatives of size
$O(N^{1-r})$ for $0\le r\le3$. Taylor expansion to order
two costs $O(NZ h^3\log^4(2/Z))$ in this product.
The aggregate error is
$$
 O\big(N^2/R^4+N(Z^2+Zh^3)\log^4(2/Z)+NhZ^{1+b-\epsilon}\big)
                       =o(Z^\nu).
$$
Here $N Z^2=Z^{2/3}$, $NZh^3\asymp Z^{11/3-6\nu}$
and $NhZ^{1+b-\epsilon}\asymp Z^{1+b-\epsilon-2\nu}$.
This proves (1), adjusting the intercept at $\tau_0$.
