---
id: T-LINEAR-STABILITY
status: proved
statement: "Fix an even cap n=2m≥2 and normalize x(1)=1. Each of the Catalan(m−1) positive tree triples is a strict local maximum with coefficient distance from it bounded locally by a constant times the drop in δ. In maximum coefficient norm the distance of a relaxed triple to the finite set of normalized relaxed maxima lies between 2(δ_n*−δ)/(n+3) and C_n(δ_n*−δ) for some finite C_n independent of the triple."
requires: [D-STABILIZATION, L-CLOSURE, L-ODD-PART, D-FIBERS, T-SEGMENT-MAX, T-LIFT-EQUALITY, T-TREE, L-SEGMENT-RIGIDITY, T-ODD-LIFT]
---

# Strict local maxima and a linear distance bound

[Order six](main-six.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md) · [D-FIBERS](def-three-fibers.md) · [T-SEGMENT-MAX](thm-segment-max.md) · [T-LIFT-EQUALITY](thm-lift-equality.md) · [T-TREE](thm-tree.md) · [L-SEGMENT-RIGIDITY](lem-segment-rigidity.md) · [T-ODD-LIFT](thm-odd-lift.md)

Use the largest absolute coefficient in all three polynomials, with
zero padding at the budgets $n,n,n+2$. Write $\mathcal M$ for the
normalized relaxed maxima. The set is finite by the
[classification](thm-lift-equality.md). The lower bound follows at
once from $z(1)=2(1-\delta)$ by summing at most $n+3$ coefficients.
We prove the upper bound, including for strictly feasible triples.
The constant may depend on $n$.

## Every tree is a strict local maximum

For each ordered tree take the degree $d=m+1$ map constructed in
[T-TREE](thm-tree.md). Use the inverse in [D-FIBERS](def-three-fibers.md)
and take the [projected triple](lem-odd-part.md)
$(a_\delta(-s)H(s^2),K(s^2),L(s^2))$, rescaled to $x(1)=1$.
The different trees are recovered from the map by reading the
successive attachments across its lower central face and descendants.
Their triples are distinct since projection recovers the map.

Each map has a pole at $-1$ and a zero at $1$. Its distinct finite
real fiber points are the $m+1=d$ vertices of the partition.
The only other marks are the simple points $\infty,\pm i\alpha$.
Counting multiplicities gives $3d-(d+3)=2d-3$ critical points
in the three fibers, with multiplicity. Of the total $2d-2$,
the remaining one must lie at some $c>1$ since $f$ is positive
on $(1,\infty)$ and zero at both ends. It is simple. Thus the
critical point description in [T-SEGMENT-MAX](thm-segment-max.md)
holds for every tree, regardless of global optimality.

Fix one such normalized triple $(x,y,z)$ at $\delta$. We show that
every sufficiently close normalized relaxed triple at $\delta_j$
has distance $\epsilon_j\le C(\delta-\delta_j)$ from it, with $C>0$
depending on the tree. If this fails there is a sequence with
$\epsilon_j>0$ tending to zero and
$(\delta-\delta_j)_+=o(\epsilon_j)$. Evaluation at one gives
$\delta_j-\delta=O(\epsilon_j)$. The gain stays positive. Pass to
a subsequence on which all differences divided by
$\epsilon=\epsilon_j$ converge. The limiting vector of triple
coefficients has norm one. Denote the limits by dots.

Use the two rows $H,K,L$ and $H_e,K_e,L_e$ of
[T-LIFT-EQUALITY](thm-lift-equality.md). At the limit the segment
map has full degree and no cancellation. This persists nearby by
coprimality and nonvanishing leading coefficients in the $t$
coordinate. Its monic-denominator coefficients vary by $O(\epsilon)$,
and $(\alpha-\alpha_j)_+=o(\epsilon)$. By
[L-SEGMENT-RIGIDITY](lem-segment-rigidity.md) the derivative of the
normalized pair is zero and $\dot\alpha=\dot\delta=0$. Undoing the
fixed change of coordinates in
[D-FIBERS](def-three-fibers.md) shows that

$$
(\dot H,\dot K,\dot L)=\lambda(H,K,L)
$$

for one real scalar $\lambda$. Indeed only the common normalization
factor can vary to first order, and $\dot\delta=0$.

## Controlling the discarded parts at both ends

For any of the ratios $h=H_e/H$, $k=K_e/K$, $l=L_e/L$,
the limit is $r(u)=(1+u)/(2\delta)$, $u=s^2$. We claim that
each divided difference, for instance $(h_j-r)/\epsilon$, has a
rational limit $\dot h$ with at most simple poles in $t$ and no
pole at $t=-1$ or infinity. Coefficient convergence gives rational
limits locally uniformly off the limiting zeros of the denominators
and $u=\infty$. The pole orders require care.

Each ratio before taking a difference has the representation

$$
a+b u+\sum_i w_i\frac{u}{u+\beta_i},
\qquad a,b,w_i\ge0,\quad\beta_i>0.
$$

This is the [sign criterion for parity ratios](thm-odd-lift.md#a-sign-criterion-for-parity-ratios),
which applies at either parity of the cap. Evaluation at $u=1$ bounds
$a,b$ and $\sum w_i/(1+\beta_i)$ uniformly along the sequence.

Each pole $-\beta_i$ belongs to one of the three real fibers.

- In a cluster tending to a finite negative point, the sum of
  the residues divided by $\epsilon$ stays bounded by integration
  of the divided difference on a small circle. Since all residues
  have one sign, each is $O(\epsilon)$. The limiting principal
  part therefore has at most a simple pole.
- For $\beta_i\to0$ the endpoint estimate in
  [L-SEGMENT-RIGIDITY](lem-segment-rigidity.md) gives
  $\beta_i=o(\epsilon)$. Here $w_i$ is bounded, and replacing the
  term by $w_i$ costs $o(\epsilon)$ locally away from zero.
- For $\beta_i\to\infty$ the other endpoint gives
  $1/\beta_i=o(\epsilon)$. The quantity $w_i/\beta_i$ is bounded.
  Replacing the term by $w_i u/\beta_i$ costs $o(\epsilon)$ on
  bounded sets.

There are boundedly many terms. After these replacements and
extraction of the bounded finite principal parts, the remainder
in the divided difference is affine in $u$ up to a locally vanishing
error. Its coefficients converge along a subsequence by evaluation
at two distinct positive arguments. Thus the limits are regular
at $u=0,1$ and grow at most linearly at infinity. This proves
the claim in the $t$ coordinate.

## Rigidity at first order

The two rows give $l_j=(1-f_j)h_j+f_j k_j$. Consequently
$\dot l=(1-f)\dot h+f\dot k$. The same rational-function argument
as in [T-LIFT-EQUALITY](thm-lift-equality.md#a-rational-function-with-too-many-zeros)
applies to

$$
V=f(\dot k-\dot l)/f'=(1-f)(\dot l-\dot h)/f'.
$$

Indeed its only possible finite pole is at the extra critical
point $c>1$. It is $O(t)$ at infinity and vanishes at $-1,\pm i\alpha$. Hence
$\dot h=\dot k=\dot l$. This common function has no finite pole
in $u$ since $H,K,L$ are coprime, so it is affine.

For a root $\xi_j$ of $a_{\delta_j}(-s)$, we have
$k_j(\xi_j^2)=-\xi_j$ since
$a_{\delta_j}(-s)y_j=K_{e,j}+sK_j$ and $K_j$ has only real roots.
Both roots move by $o(\epsilon)$, so $\dot k$ vanishes at both
limiting squares. These are distinct and nonreal. Thus the affine
function vanishes. Both rows now vary only by the common factor
$\lambda$, and so do $x,y,z$. Normalization forces $\lambda=0$.
This contradicts norm one and proves the local inequality.

## The global bound

By [T-LIFT-EQUALITY](thm-lift-equality.md) and [T-TREE](thm-tree.md)
every member of $\mathcal M$ is one of these triples or its reversal.
Reversal preserves the norm of differences and the normalization.
The local bounds therefore give the asserted upper bound in a
neighborhood of $\mathcal M$, taking a maximum of finitely many
constants. Outside that neighborhood the gap is bounded below by a
positive constant. Otherwise [L-CLOSURE](lem-closure.md) would give
a subsequence converging to a member of $\mathcal M$ there. The same
lemma bounds all the coefficients, completing the proof.
