---
id: L-SEGMENT-RIGIDITY
status: proved
statement: "Let a segment map have both endpoints marked and exactly one extra critical point, simple at c>1. If the monic-denominator coefficients change by O(ε) at fixed degree and the positive part of the drop in α is o(ε), then all these changes and the change of α are o(ε). Each real fiber cluster has sum of squared displacements o(ε), and every endpoint displacement is o(ε)."
requires: [D-FIBERS, T-SEGMENT-MAX]
---

# A residue test for splitting multiple roots

[Structure](main-structure.md) · [D-FIBERS](def-three-fibers.md) · [T-SEGMENT-MAX](thm-segment-max.md) · [Application](thm-linear-stability.md)

Let $f=P/R$ be a segment map of degree $m+1$ with marked endpoints
and a unique critical point outside the three fibers, simple at
$c>1$. This includes every [maximizing map](thm-segment-max.md).
Take a sequence $f_j=P_j/R_j$ of segment maps of this degree,
with monic denominators, and positive $\epsilon_j\to0$. Assume
$P_j-P,R_j-R=O(\epsilon_j)$ coefficientwise and
$(\alpha-\alpha_j)_+=o(\epsilon_j)$, where $x_+=\max(x,0)$.
Write $\epsilon=\epsilon_j$. Simplicity of the nonreal one-points
gives $\alpha_j-\alpha=O(\epsilon)$. Pass to a subsequence on which
the divided differences converge to $\dot P,\dot R,\dot\alpha$,
with $\dot\alpha\ge0$. We show that every such limit is zero.

## Motion of a cluster

For a finite real fiber point $a$, let $B$ be its fiber polynomial
$P,R-P$ or $R$ and let $k$ be its multiplicity. Denote the nearby
roots of $B_j$ by $a+x_i$, $1\le i\le k$, with repetitions.
All $x_i$ are real. The sums $\sum x_i$ and $\sum x_i^2$ are
$O(\epsilon)$. Indeed integrate
$(t-a)^\ell B_j'(t)/B_j(t)$ on a fixed small positively oriented
circle about $a$ and divide by $2\pi i$, for $\ell=1,2$.
The integrands differ from the limiting ones by $O(\epsilon)$
there and the limiting integrals vanish.

Thus $x_i=O(\sqrt\epsilon)$, and at an endpoint $x_i=O(\epsilon)$
because the displacements all have the same sign. Take further
subsequences so that for every cluster

$$
M_a=\lim\frac{\sum x_i}{k\epsilon},\qquad
S_a=\lim\frac{\sum x_i^2}{2k\epsilon}\ge0
$$

exist. The principal part of $\dot B/B$ at $a$ is

$$
-\frac{kM_a}{t-a}-\frac{kS_a}{(t-a)^2}.
$$

Indeed expand the product of the cluster factors. The coefficient
of order two in the displacements is
$((\sum x_i)^2-\sum x_i^2)/2$, and all terms of order three and
higher are $o(\epsilon)$. The complementary monic cluster factors
vary by $O(\epsilon)$ by the same argument at each root, with
simple nonreal roots varying by $O(\epsilon)$. The leading
coefficient also varies by $O(\epsilon)$, so the other factors give
only regular terms.

## A sum of residues of one sign

Put

$$
V=\frac{\dot P R-P\dot R}{P'R-PR'}.
$$

At a marked point this is the quotient of the variations and
the $t$-derivatives of a local value coordinate $B/C$, with $C$
nonvanishing there. Use $f$, $1-f$ or $1/f$ as appropriate.
In particular

$$
V=\frac{\dot B/B-\dot C/C}{B'/B-C'/C}.
$$

Hence $V$ has at worst a simple pole of residue $-S_a$ at each
real mark. At the endpoints $S_a=0$ and $V(a)=-M_a$.
Implicit differentiation at the two simple nonreal one-points gives
$V(\pm i\alpha)=\mp i\dot\alpha$. By hypothesis
the only other possible finite pole of $V$ is simple at $c>1$, and the
degrees give $V=O(t)$ at infinity.

Consider

$$
\Psi(t)=\frac{(t-c)V(t)}{(t^2-1)(t^2+\alpha^2)}.
$$

This is $O(t^{-2})$ at infinity. Its only possible poles are simple
and at the real marks and the nonreal pair. Grouping conjugate
terms gives nonpositive contributions.

- For $-1<a<1$ the multiplier of $-S_a$ is strictly positive.
- At $1$ the residue is $(1-c)(-M_1)/(2(1+\alpha^2))\le0$
  since the displacements are nonpositive.
- At $-1$ it is $(1+c)(-M_{-1})/(2(1+\alpha^2))\le0$
  since the displacements are nonnegative.
- At $i\alpha$ the residue is
  $(i\alpha-c)\dot\alpha/(2\alpha(1+\alpha^2))$.
  With its conjugate the sum is $-c\dot\alpha/(\alpha(1+\alpha^2))\le0$.

Their sum is zero. Thus $\dot\alpha=0$ and all residues vanish,
so $\Psi=0$ and $V=0$.
Coprimality and monic normalization force $\dot P=\dot R=0$.
All $S_a$ vanish, and both endpoint means vanish. The common sign
there gives $x_i=o(\epsilon)$ individually. Since every subsequence
admits this argument, the asserted estimates hold along the full
sequence.
