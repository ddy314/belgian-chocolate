---
id: T-PRICE-SECOND
status: proved
statement: "The balanced price Π(R), the fixed-tip minimum and the scaled squared-height minimum are all B R²+2g₂ ℒ(w^(1/3)) R^(4/3)+Oη(R^(1+η)) for every η>0. Counts within O(1) scaled excess are B R²/2+Oη(R^(3/2+η))."
requires: [T-PRICE, T-CONSTANT, T-FAREY-SHARP, L-PHYSICAL-SHARP, L-PRICE-TRANSFER, L-CONTACT-COST, T-FAREY-SECOND]
---

# The price without averaging

[Order and accuracy](main-asymptotic.md) · [T-PRICE](thm-price-limit.md) · [T-CONSTANT](thm-leading-constant.md) · [T-FAREY-SHARP](thm-farey-sharp.md) · [L-PHYSICAL-SHARP](lem-physical-sharp.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-CONTACT-COST](lem-contact-cost.md) · [T-FAREY-SECOND](thm-farey-second.md)

Write $g(P)=s_\infty-s(P)$ and
$\Pi(R)=\min_P(R^4g(P)+|P|)$.
Use $w$ of T-PRICE, $B=\kappa\int\sqrt w$ and
$D=2g_2\mathcal L(w^{1/3})$ with $g_2$ of
[L-CONTACT-COST](lem-contact-cost.md) and the finite
part of [T-FAREY-SECOND](thm-farey-second.md).
By [L-PHYSICAL-SHARP](lem-physical-sharp.md) and the averaged
sum of [T-FAREY-SHARP](thm-farey-sharp.md)
the endpoint terms cancel, giving

$$
\langle\Pi\rangle_h(R)=I(w)R^2+D R^{4/3}+O_\eta(R^{1+\eta})
$$

for $h=R^{-1/2}$ and $2R^{-1/2}$ with the same fixed
even smooth compactly supported probability density.
The [leading estimate](thm-price-limit.md) $\Pi(R)\sim B R^2$
gives $I(w)=B$.

The function $f(x)=\Pi(x^{1/4})$ is a minimum of affine
functions of $x$ and hence concave. In $[x/2,2x]$ its
Lipschitz constant is $O(x^{-1/2})$ since all active
slopes $g(P)$ there are nonnegative and at most
$f(y)/y=O(x^{-1/2})$ at their active points $y$.
For $x=R^4$ we can therefore replace $x\exp(4hv)$ by
$x(1+4hv)$ at cost $O(R^2h^2)$ uniformly on the support,
and likewise with $2h$. Let $A_h$ denote the average with
the linearized argument. Jensen's inequality and the
midpoint inequality on each ray give

$$
A_h\le f(x)\le 2A_h-A_{2h}.
$$

Since $R^2h^2=R$, both bounds have the same two
terms. This proves
$\Pi(R)=BR^2+D R^{4/3}+O_\eta(R^{1+\eta})$ without averaging.
The minima of $J_F$ and $J_G$ in
[L-PRICE-TRANSFER](lem-price-transfer.md) have the same
expansion since each is within $O(1)$ of $\Pi(R)$.

All three objectives for a fixed row have the form
$H+xL$, where $H$ is its count and $L$ is independent of
$x=R^4$. Suppose the row has cost at most $O(1)$ above
minimum. At $x(1\pm R^{-1/2})$ test this same row and
subtract the cost at $x$. Dividing by $R^{-1/2}$ in
the two inequalities gives
$$
 xL=B R^2/2+O_\eta(R^{3/2+\eta}).
$$
Indeed the difference quotients of $D x^{1/3}$ are
$O(R^{4/3})$ and the square-root term has Taylor error
$O(R^{3/2})$ after division. Subtracting gives
$H=B R^2/2+O_\eta(R^{3/2+\eta})$. This estimate allows
a price change at which the exact minimizing count jumps.
