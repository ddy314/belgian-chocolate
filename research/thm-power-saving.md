---
id: T-POWER
status: proved
statement: "The normalized price error is O(t^(1/192)), and n(δ*−δₙ*) equals its leading constant plus O(n^(−1/384)). The certified tree balls have radii O(m^(767/768)), so the bit cost of generating exact ordered candidates is exp(O(m^(767/768) log m))."
requires: [T-PRICE, T-CONSTANT, T-SEARCH, T-FIXED, L-FAREY-ERROR, L-CELL-DISTORTION, L-EFFECTIVE-RESPONSE]
---

# A power remainder and an explicit search exponent

[Structure](main-structure.md) · [Order and accuracy](main-asymptotic.md) · [T-PRICE](thm-price-limit.md) · [T-CONSTANT](thm-leading-constant.md) · [T-SEARCH](thm-tree-search.md) · [T-FIXED](thm-fixed-order.md) · [L-FAREY-ERROR](lem-farey-error.md) · [L-CELL-DISTORTION](lem-cell-distortion.md) · [L-EFFECTIVE-RESPONSE](lem-effective-response.md)

We give concrete powers to separate the complexity reduction
from a purely qualitative limit. No optimality of the exponents
is claimed. Use unit split price density throughout.

## One scale choice in the price proof

For small $t$ set $v=t^{1/192}$. Use the notation of
[T-PRICE](thm-price-limit.md) with

$$
\eta=v^{16},\qquad \sigma=\beta=v^4,\qquad
\rho=v,\qquad L=v^{-3},\qquad R=v^{-24},\qquad
Q=\lfloor \eta/\sqrt t\rfloor\asymp v^{-80}.
$$

Here $R$ is the separation in units of $t$. We work with the
finite sum of block minima divided by $t$, before taking any
limit in that proof. All discarded-block and separation errors
in its upper and lower comparisons, divided by $t$, are $O(v)$.
For clarity the factors are

| Source | Bound |
|---|---|
| Cut and auxiliary mesh | $O(\eta^2+\rho)$ |
| Short leaves on discarded blocks | $O(L(\sigma+\beta+1/Q))$ |
| Long leaves | $O(1/(\rho^2 L))$ |
| Block ends | $O(\eta^2 L(R+L))$ |
| Interactions | $O(\beta^{-5}L/R)$ |

The term $1/Q$ bounds the maximum cut length. The retained blocks
have length $O(t/(\sigma\eta^2))=O(v^{156})$ since one denominator
exceeds $Q/2$. Thus the
[compact estimates](lem-effective-response.md#shrinking-the-compact-interval)
apply, including to separated rows of short leaves. In particular
the relative local approximation error is $O(v^{78})$.
For the lower comparison it multiplies a normalized squared-length
sum of order $O(v^{-3})$ by the auxiliary mesh. For the upper
comparison it multiplies the normalized sum of block minima,
which is bounded as shown next.

## Error in sampling the block minima

Put $\eta'=Q\sqrt t$. In the unit Farey triangle, writing
$u=q/Q,z=r/Q$, the normalized block sum is the sample of

$$
\Psi(x,u,z)=(\eta')^2 E(w(x);\eta' u,\eta' z)
$$

with mass $Q^{-2}$ per point and with the indicated cutoffs.
Use $w=1$ for the flat problem. For the $x$ cutoff one may
use just the left endpoint in $[\beta,1-\beta]$. At most
two crossing blocks differ, at cost $O(Q^{-2}\sup\Psi)$.
On $\min(u,z)>\sigma$ the [thin-end bound](lem-cell-distortion.md#the-thin-ends)
gives

$$
\sup\Psi=O(\sigma^{-1}+(\eta')^{2/3}\sigma^{-4/3})=O(v^{-4}).
$$

Partition the $x$ interval by mesh $v$ and the denominator
coordinates geometrically with consecutive ratio at most
$1+v$ starting at $\sigma$. This uses
$O(v^{-3}\log^2(1/v))$ boxes. Intersect them with the fixed
unit Farey triangle. By the [relative comparison](lem-cell-distortion.md#changing-all-the-lengths-at-once)
and Lipschitz positivity of $w$, the maximum and minimum
of $\Psi$ on each nonempty piece differ by a relative $O(v)$.
For the resulting upper and lower step functions, the
[uniform count](lem-farey-error.md) gives absolute error

$$
O(v^{-4}v^{-3}\log^2(1/v) Q^{-1/8})=O(v^3\log^2(1/v)).
$$

The full integral with density $6/\pi^2$ is bounded by
[T-PRICE](thm-price-limit.md#passing-to-the-limit) and cell
scaling. Thus the relative oscillation cost sums to $O(v)$.
Reinstating the omitted denominator ends costs
$O(\sigma+(\sigma\eta')^{2/3})$ by L-CELL-DISTORTION, and
reinstating the two $x$ ends costs $O(\beta)$.
The full integral differs from $\kappa\int\sqrt w$ by
$O((\eta')^{1/4})$, again by the flat truncation and scaling.

This proves, with $B=\kappa\int_0^1\sqrt w$,

$$
p_F(t)=Bt+O(t^{1+1/192}) \tag{1}
$$

for $F=D$ and for flat capacity with the respective weights.
For $F=g$ compare on either minimizing sequence as at the end
of T-PRICE. The difference is $O(t^{3/2})$ by
[L-EFFECTIVE-RESPONSE](lem-effective-response.md#rebalancing).

## Fixed budgets

For the stabilization weight use the [two secants](thm-leading-constant.md#from-prices-to-a-fixed-budget)
at $1\pm t^{1/384}$ in (1). A tree with priced objective
within $O(t^{1+1/192})$ of minimum therefore satisfies

$$
t|P|=B/2+O(t^{1/384}),\qquad
F(P)=Bt/2+O(t^{1+1/384}). \tag{2}
$$

For the fixed count $m$ the price $B/(2m)$ gives the lower
bound on $g_m$ to error $O(m^{-1-1/192})$. For the upper one
use $t=(1+K m^{-1/384})B/(2m)$ with $K$ a sufficiently large
fixed constant. By (2) a minimizer has at most $m$ leaves, so
we can refine. It follows that

$$
m g_m=B^2/4+O(m^{-1/384}),\qquad
n(\delta^*-\delta_n^*)=\mathcal C+O(n^{-1/384}).
$$

For the second assertion apply the sine formula with Taylor
error $O(m^{-2})$ and sandwich the odd orders. By the strict
inverse inequalities the same power gives
$\epsilon N(\epsilon)=\mathcal C+O(\epsilon^{1/384})$.

## Error in the finite search

We track the errors in the [radius proof](thm-tree-search.md#why-the-radii-are-small).
At every tip satisfying its condition (3), take the grid weight
nearest $\lambda$, and prices comparable to $1/m$. The
replacement of $G+s_\infty$ by $D$ on the two test trees there
now costs $O(m^{-3/2})$ by L-EFFECTIVE-RESPONSE.
The clipping and optimization errors are $O(m^{-3})$ and
$O(m^{-4})$. Thus its two priced bounds are

$$
-s_\infty+Bt+O(m^{-1-1/192})
$$

and (2) applies to the returned tree with $F=D$.
Take the grid point nearest the slightly increased price from
the preceding paragraph, and the tip nearest $H$. Rounding $t$
by $O(m^{-2})$ does not affect the leaf-count conclusion if
$K$ is chosen with slack. Consequently

$$
S_m=s_\infty-B^2/(4m)+O(m^{-1-1/384}).
$$

The [upper certificate](thm-fixed-order.md#a-fast-enclosure-for-the-even-orders)
has the same bound. As in T-SEARCH all retained tips satisfy
the required condition uniformly.

Finally take the parameter nearest $B/(2m)$ and its two neighbors
in the secant estimate at relative offsets $\pm m^{-1/768}$,
rounded to the parameter grid. The bound $V$ of T-SEARCH differs
from $-s_\infty+Bt$ by $O(m^{-1-1/384})$. Dividing this error
by a squared-price difference of order $m^{-2-1/768}$ costs
$O(m^{1-1/768})$ leaves. The displacement of the exact secants
from $m$ has the same bound. Thus every surviving minimum radius
is $O(m^{767/768})$. The [forest count](thm-tree-search.md#counting-the-remaining-ordered-systems)
bounds the work of generating all exact candidates by

$$
\exp\!\left(O\!\left(m^{767/768}\log m\right)\right).
$$

As in [T-FIXED](thm-fixed-order.md) this bounds bit cost through
generation and the number of exact comparisons thereafter.
It does not estimate the bit complexity of each such comparison.
