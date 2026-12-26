---
id: L-INCLUSION
status: proved
statement: "Two maps at α in a tree component embed in a common tree half-plane. If Δ=s(P)−arctan(α)/π≤10⁻¹²/(α⁴d), then on [−1,1] each inclusion moves boundary points by less than 1/(10000d) except on a set of length less than 1/20."
requires: [D-BALANCE, L-COMPONENT-DOMAIN]
---

# Controlling both boundary parametrizations

[Structure](main-structure.md) · [D-BALANCE](def-balance.md) · [L-COMPONENT-DOMAIN](lem-component-domain.md)

Let $f_0,f_1$ be any two maps of the same component in
[L-COMPONENT-DOMAIN](lem-component-domain.md), at the same
$\alpha\ge4$. Let $P$ be their common tree, $d$ the degree,
$h_j$ the two tip parameters and $D_j$ the two embeddings.
Set

$$
s=\frac{\arctan\alpha}{\pi},\qquad
\Delta=s(P)-s,\qquad h=\max(h_0,h_1).
$$

Take the marked map $\psi:\Omega(P,h)\to\mathbb H_-$ of the
[common domain](lem-component-domain.md#comparing-with-a-larger-tree-domain).
Define $\Phi_j=\psi\circ D_j$. We give numerical slack in all
bounds to make the small-gap condition explicit.

## How far can the common tip be from balance?

In $\mathbb H_-$ denote the probabilities of the two real rays
$(-\infty,-1)$ and $(1,\infty)$ by $A,B$. At $z_0=-i\alpha$
both equal $s$. For each original tip

$$
A_P(h_j)\ge s,\qquad B_P(h_j)\ge s .
$$

Indeed pull the corresponding probabilities back along $D_j$.
The boundary values are one on the associated rays by the
[boundary data](lem-component-domain.md), since the extreme
marks lie in $[-1,1]$. Everywhere else they are nonnegative.

For any $h'<h''$ let
$a=A_P(h'')-A_P(h')$ and $b=B_P(h')-B_P(h'')$.
Then

$$
a\le b\le 2a . \tag{1}
$$

Stop first at the longer slit. On the newly exposed interval
the two payoffs in the larger domain are the upper exit probability
and the probability of exiting on either outer arc. From any such
real starting point the upper exit probability dominates the lower
one. In fact the one-leaf domain at the shorter slit is symmetric
in the real line and is contained in the larger domain. An upper
exit in the symmetric domain remains an upper exit, and a lower
exit in the larger domain requires a lower exit in the symmetric
one first. This proves (1).

Since $h$ is one of the original tips, (1) and comparison with
balance give, at $z_*=\psi(0)=x-iy$,

$$
s\le A(z_*)\le s+2\Delta,\qquad
s\le B(z_*)\le s+3\Delta . \tag{2}
$$

For instance on the short-slit side the drop of $B$ from
balance is at most $\Delta$ and bounds the rise of $A$.
On the long-slit side use $b\le2a$.

## A first derivative estimate

Assume $\Delta\le 10^{-12}/(\alpha^4 d)$. By the ray formulas,

$$
\frac{1+x}{y}=\cot(\pi A(z_*)),\qquad
\frac{1-x}{y}=\cot(\pi B(z_*)).
$$

On $[1/4,3/4]$ the derivative of $\cot(\pi u)$ has absolute
value at most $2\pi$. Thus
$|1/y-1/\alpha|,|x/y|\le20\Delta$, giving

$$
y\le2\alpha,\qquad |z_*-z_0|\le80\alpha^2\Delta. \tag{3}
$$

For either inclusion $\Phi=\Phi_j$, the function
$A(\Phi(z))-A(z)$ is nonnegative harmonic by its boundary
values. The common domain keeps the same upper arc, even
when it shortens one slit. The difference is at most
$2\Delta$ at $z_0$ by (2). The gradient there has norm at most
$2\Delta/\alpha$ by the positive harmonic function estimate
in a half-plane, obtained by mapping $z_0$ to the disk center
and differentiating the Poisson kernel. As
$A(z)=-\arg(1+z)/\pi$, this says

$$
\left|\frac{\Phi'(z_0)}{1+z_*}-\frac1{1+z_0}\right|
\le \frac{2\pi\Delta}{\alpha}.
$$

Using (3) gives $|\Phi'(z_0)-1|\le120\alpha\Delta$.
Put $M_b(z)=(z-b)/(z-\bar b)$ and
$S=M_{z_*}\circ\Phi\circ M_{z_0}^{-1}$. It fixes zero in the
disk and

$$
|1-S'(0)|=\left|1-\frac{\alpha}{y}\Phi'(z_0)\right|
\le200\alpha\Delta. \tag{4}
$$

## Transferring the estimate to the boundary

By Schwarz's lemma $1-S(z)/z$ has nonnegative real part.
The real part of its principal square root dominates
$|1-S(z)/z|^{1/2}/\sqrt2$. Use the mean value property and
Fatou's lemma, treating the identically zero case separately.
For normalized arc measure $\mu$,

$$
\int_{|\zeta|=1}|S(\zeta)-\zeta|^{1/2}\,d\mu
\le \sqrt{2|1-S'(0)|}\le20\sqrt{\alpha\Delta}.
$$

All boundary values used here exist except possibly at finitely
many points by the chart descriptions and the opened Jordan
domain. Equivalently one may use radial limits almost everywhere.

Set $\epsilon=10^{-5}/(\alpha d)$. The exceptional set where
$|S(\zeta)-\zeta|>\epsilon$, pulled back by $M_{z_0}$ to
$[-1,1]$, has length at most

$$
2\pi\alpha\cdot20\sqrt{\alpha\Delta/\epsilon}<1/20 .
$$

Here $d\mu=\alpha\,dt/(\pi(\alpha^2+t^2))$ and we used the
assumed bound on $\Delta$. Elsewhere, for $\zeta=M_{z_0}(t)$,
$|1-\zeta|\ge\sqrt2$ and $|1-S(\zeta)|>1$. Changing the argument
of $M_{z_*}^{-1}$ from $\zeta$ to $S(\zeta)$ costs at most
$4\alpha\epsilon$. At $\zeta$ the change of inverse charts costs
at most $2|z_*-z_0|$ by the fractional linear formula. Hence

$$
|\Phi(t)-t|\le4\alpha\epsilon+160\alpha^2\Delta
<\frac{1}{10000d}.
$$

The estimates are independent of the multiplicities and of the
number of extra real critical points.
