---
id: T-CONSTANT
status: proved
statement: "Both n(δ*−δₙ*) and εN(ε) tend to δ* κ² J²/2, with κ the universal flat integral and J a one-dimensional integral determined by the balanced circular domain. At even caps every asymptotically optimal sequence has limiting vertex density proportional to √w."
requires: [G-RATE, T-PRICE, D-CELL, L-RESPONSE, L-TIP, T-TREE]
---

# The exact first-order constant at all orders

[Order and accuracy](main-asymptotic.md) · [G-RATE](goal-rate.md) · [T-PRICE](thm-price-limit.md) · [D-CELL](def-cell-energy.md) · [L-RESPONSE](lem-boundary-response.md) · [L-TIP](lem-tip-weights.md) · [T-TREE](thm-tree.md)

Use $\alpha=\tan(\pi s_\infty)$ and the normalized real tip
$c=\phi(-H)>1$ of [L-TIP](lem-tip-weights.md). Put

$$
J=\int_{-1}^1
\sqrt{\frac{1-u/c}{(1-u^2)(u^2+\alpha^2)}}\,du,\qquad
\mathcal C=\frac{\delta^*}{2}\kappa^2 J^2 .
$$

Here $\kappa$ is the [flat integral](def-cell-energy.md#integrating-the-cost).
The integral for $J$ has only integrable square-root endpoint
singularities, removable by $u=\sin\theta$. Neither parameter
uses the finite-order thresholds. The flat integral comes with
the two-sided enclosure $I_\eta(1)-60\eta^{1/4}\le\kappa\le I_\eta(1)$
for $0<\eta\le1$.

Then, with the [strict inverse convention](goal-rate.md#inverse-formulation),

$$
\boxed{\displaystyle
\lim_{n\to\infty} n(\delta^*-\delta_n^*)
=\lim_{\varepsilon\downarrow0}\varepsilon N(\varepsilon)
=\mathcal C .}
$$

## From prices to a fixed budget

For $F=D$ or $F=g=s_\infty-s(P)$ write
$p_F(t)=\min_P(F(P)+t^2|P|)$. By [T-PRICE](thm-price-limit.md),

$$
p_F(t)=Bt+o(t),\qquad B=\kappa\int_0^1\sqrt{w(x)}\,dx>0.
$$

If $F(P_t)+t^2|P_t|=p_F(t)+o(t)$ then
$t|P_t|\to B/2$. Indeed evaluate the same partition at $rt$
for fixed $r>0$ to obtain

$$
B(r-1)\le (r^2-1)t|P_t|+o(1).
$$

Take $r>1$ and $r<1$ and let them tend to one.

Let $g_m=\min_{|P|=m} g(P)$. Taking $t=B/(2m)$ gives
$g_m\ge p_g(t)-t^2m$, hence $\liminf m g_m\ge B^2/4$.
Conversely take $t=(1+\epsilon)B/(2m)$ at fixed $\epsilon>0$.
An optimizer for $p_g(t)$ has $(1+o(1))m/(1+\epsilon)$ leaves
and loss $(B/2+o(1))t$. Refine it to $m$ leaves, decreasing
the loss. Send $\epsilon\downarrow0$ to conclude

$$
\lim_{m\to\infty}m g_m=B^2/4. \tag{1}
$$

In particular every $m$-leaf sequence with
$g(P)=g_m+o(1/m)$ is within $o(t)$ of the priced minimum at
$t=B/(2m)$ for **both** losses, by [L-TIP](lem-tip-weights.md).

## Returning to the stabilization parameter

By the [weight formula](lem-boundary-response.md#the-density)
and $u=f(x)$,

$$
\int_0^1\sqrt{w(x)}\,dx=\sqrt{\alpha/\pi}\, J .
$$

The [even formula](thm-tree.md) gives
$\delta_{2m}^*=\sin(\pi(s_\infty-g_m))$, while
$\delta^*=\sin(\pi s_\infty)$ by [G-RATE](goal-rate.md).
Thus the even limit equals
$\pi\cos(\pi s_\infty)B^2/2=\mathcal C$.
Nesting between consecutive even caps gives the same odd limit.
At $k=N(\varepsilon)$ the gap at $k$ is less than $\varepsilon$
and the gap at $k-1$ is at least $\varepsilon$ for small
$\varepsilon$. Since $k\to\infty$, these inequalities give
the inverse limit including strict comparisons.

## Where the splits concentrate

For the same asymptotically optimal sequence $P_m$, place mass
$1/m$ at every left endpoint of a leaf. Then these measures
converge weakly to

$$
\frac{\sqrt{w(x)}\,dx}{\int_0^1\sqrt{w}}.
$$

Indeed perturb the unit price by $a(x)=1+h b(x)$ for a continuous
real test function $b$ and either sign of small $h$. Evaluate the
minimum of [T-PRICE](thm-price-limit.md) on $P_m$ at $t=B/(2m)$.
Along any weakly convergent subsequence of the measures with
limit $\nu$ this gives

$$
\kappa\int_0^1 \sqrt{w(1+h b)}\le B+h(B/2)\int b\,d\nu .
$$

Equality holds at zero. Differentiate there to determine
$\int b\,d\nu$. This identifies every subsequential limit
on the compact interval.
