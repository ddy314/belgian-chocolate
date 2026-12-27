---
id: T-PRICE-COUNT
status: proved
statement: "Any row of normalized excess E≥0 at scale R in the smooth fixed-tip, balanced or squared-height price has count B R²/2+Oε(R^(58/39+ε)+R^(20/39) E). A flat cell of initial denominators a/R,b/R with a,b in a compact positive interval obeys the same bound with main term κR²/(2ab)."
requires: [L-SIGNED-PRICE, T-PRICE-SECOND, T-FLAT-SECOND, L-PRICE-TRANSFER]
---

# Counting the leaves at a price switch

[Order and accuracy](main-asymptotic.md) · [Fixed orders](main-fixed-order.md) · [L-SIGNED-PRICE](lem-signed-price.md) · [T-PRICE-SECOND](thm-price-second.md) · [T-FLAT-SECOND](thm-flat-second.md) · [L-PRICE-TRANSFER](lem-price-transfer.md)

Let $f(x)$ denote a priced minimum at $x=R^4$.
We can take any of the three objectives $J_F,J_G,J_s$ of
[L-PRICE-TRANSFER](lem-price-transfer.md), or the flat
minimum $E(1;a/R,b/R)$ with $a,b$ in a fixed compact
positive interval. Each has the form
$$
 f(x)=\min_P(n_P+x L_P)
$$
where $n_P$ is the leaf count and $L_P$ independent of $R$.
Set $A=B$ for the first three and $A=\kappa/(ab)$
for the flat minimum. The [priced expansion](thm-price-second.md)
and [flat expansion](thm-flat-second.md) give
$f(x)=A\sqrt x+O(R^{4/3})$.
Assume $n_P+xL_P=f(x)+E_0$. Then for every $\epsilon>0$,
$$
 |n_P-A R^2/2|\ll_\epsilon R^{58/39+\epsilon}
                                    +R^{20/39} E_0.           \tag{1}
$$
In particular this includes all tied rows and all rows
within $O(R^{38/39})$ of minimum. The two scales in (1)
are related by $58/39=2-20/39$.

To prove it put $h=R^{-20/39}$ and fix a nonnegative smooth
probability density $\rho$ supported in $[1,2]$. Write
$y_v=x e^{4hv}$. For each $v$ in the support the slope $L_P$
is bracketed by the two exterior secants up to a term for
$E_0$:
$$
 \frac{f(y_{2v})-f(y_v)}{y_{2v}-y_v}-\frac{E_0}{y_v-x}
 \le L_P\le
 \frac{f(y_{-v})-f(y_{-2v})}{y_{-v}-y_{-2v}}
                                  +\frac{E_0}{x-y_{-v}} .
$$
Indeed compare the row at $x$ with the minimum at $y_v$
or $y_{-v}$ and then apply concavity to two adjacent
intervals. This step avoids evaluating the remainder at $x$
to a higher accuracy than the ordinary expansion supplies.

Multiply the left inequality by $y_{2v}-y_v$ and the right
one by $y_{-v}-y_{-2v}$ and integrate both against $\rho(v)$.
Each numerator involving $f$ is a smooth signed average with
total weight zero. By [L-SIGNED-PRICE](lem-signed-price.md)
we can replace $f(y)$ inside the averaged numerator by
$A\sqrt y$ at cost $O_\epsilon(R^{38/39+\epsilon})$.
The $O(1)$ differences between the physical minima are
harmless. Each denominator averages to a positive quantity
comparable to $xh$, and for the square root the secants are
$A/(2\sqrt x)+O(h/\sqrt x)$. Therefore
$$
 |xL_P-A R^2/2|
  \ll_\epsilon R^2h+(R^{38/39+\epsilon}+E_0)/h .
$$
Subtract from $f(x)+E_0$ to get (1).

For a fixed capacity multiplier $w>0$ and flat denominators
$p,r$ with $r/2\le p\le r$, use $R=w^{1/4}/r$, $a=p/r$,
$b=1$. Uniformly for $w$ in a compact positive interval
(1) yields
$$
 n_P=\frac{\kappa\sqrt w}{2pr}
       +O_\epsilon(r^{-58/39-\epsilon}+r^{-20/39} E_0).
$$
These counts allow fixed nonzero jumps, and do not determine
whether a specified count occurs at any price.
