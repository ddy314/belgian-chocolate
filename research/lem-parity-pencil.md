---
id: L-PENCIL
status: proved
statement: "Above the preceding even cap, the odd and even projections at n=2m+1 lie on one continuous pencil of full degree d=m+2. For each of the zero and pole polynomials the two endpoint projections have opposite signs on a subset of [−1,1] of Poisson mass arctan(1/α)/π from iα. For m≥4 the whole pencil belongs to one tree component."
requires: [L-CLOSURE, L-ODD-PART, D-FIBERS, T-ODD-LIFT, L-SUPERLEVEL]
---

# The two projections cannot stay together

[Structure](main-structure.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md) · [D-FIBERS](def-three-fibers.md) · [T-ODD-LIFT](thm-odd-lift.md) · [L-SUPERLEVEL](lem-superlevel-tree.md)

Take a relaxed triple at $n=2m+1$ with
$\delta>\delta_{2m}^*$, $m\ge1$. Normalize and orient to positive
gain. Put $d=m+2$ and $a^+=a_\delta(-s)$. Use the two rows

$$
(x,a^+y,a^+z)=(H_e,K_e,L_e)+s(H,K,L)
$$

in $u=s^2$. Multiply the triple by $(1-r)+rs$ for $0\le r\le1$.
This is allowed at the next even cap. Its odd projection is

$$
(H_r,K_r,L_r)=(1-r)(H,K,L)+r(H_e,K_e,L_e).
$$

By [L-ODD-PART](lem-odd-part.md) and [D-FIBERS](def-three-fibers.md)
it gives a positive segment map $f_r$ at the **same** $\alpha$.
The bound at $2m$ prohibits cancellation or degree loss for
every $r$, so the monic coefficient pairs form a continuous
path in degree $d$. For $m\ge4$ they have the same tree by
[L-SUPERLEVEL](lem-superlevel-tree.md) with cutoff $\delta$.

## An exact sign displacement

Write $f_r=P_r/R_r$ with $R_r$ monic. The two quotients
$P_1/P_0,R_1/R_0$ have the signs, respectively, of

$$
k=K_e/K,\qquad l=L_e/L
$$

in $t=(u+1)/(u-1)$. Indeed only common powers of $t-1$ and
positive normalizations occur in the projection. For either
ratio $q=k,l$ the [parity sign criterion](thm-odd-lift.md#a-sign-criterion-for-parity-ratios)
gives a positive constant at infinity plus simple terms
with positive residues supported in $(-1,1]$. It is positive
off the segment on the real axis by the positive coefficients
at $u>0$.

As in [the lifting test](thm-odd-lift.md#necessity), the root
$\xi=-\delta+i\sqrt{1-\delta^2}$ of $a^+$ has $\xi^2$ corresponding
to $t=i\alpha$. Hence

$$
q(i\alpha)=-\xi=\delta-i\sqrt{1-\delta^2}.
$$

In particular $q$ is nonconstant and maps the open upper
half-plane into the open lower half-plane. Its bounded harmonic
function $-\arg(q)/\pi$ has boundary values the indicator of
$\Gamma_q=\{t\in[-1,1]: q(t)<0\}$ up to finitely many points.
Thus

$$
\int_{\Gamma_q}\frac{\alpha\,dt}{\alpha^2+t^2}
=\arctan(1/\alpha)
=\frac12\int_{-1}^1\frac{\alpha\,dt}{\alpha^2+t^2}. \tag{1}
$$

In particular for $\alpha\ge1$ each of the two disagreement sets
has length at least $\alpha\arctan(1/\alpha)\ge\pi/4$ by concavity
of arctangent on $[0,1]$.

Formula (1) holds for every improvement, including a relaxed
endpoint. It needs no simplicity assumption on boundary roots
and no information about the count of strictly stable roots.
