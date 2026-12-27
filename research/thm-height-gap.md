---
id: T-HEIGHT-GAP
status: proved
statement: "Let m≥38 and d=m+2. A primitive maximizer at cap 2m+1 requires an (m+1)-leaf tree of height A with log(A/α₂ₘ)>1/(260d), where αₙ=δₙ*/√(1−δₙ*²). If no such tree exists then δ₂ₘ₊₁*=δ₂ₘ* and all relaxed maximizers are the preceding even maximizers times a common nonzero quasi-stable polynomial of degree at most one, up to scale and reversal."
requires: [L-PROJECTION-MOTION, L-REAL-COLLAR, L-COMPONENT-DOMAIN, T-TREE, L-PENCIL, L-MOVING, T-ODD-TREE, L-ODD-DISPLACEMENT, T-SIMPLEX, T-ODD-STRUCTURE, C-TWENTY, T-LIFT-EQUALITY]
---

# A necessary gap in log height

[Structure](main-structure.md) · [Order and accuracy](main-asymptotic.md) · [L-PROJECTION-MOTION](lem-projection-motion.md) · [L-REAL-COLLAR](lem-real-collar.md) · [L-COMPONENT-DOMAIN](lem-component-domain.md) · [T-TREE](thm-tree.md) · [L-PENCIL](lem-parity-pencil.md) · [L-MOVING](lem-moving-root.md) · [T-ODD-TREE](thm-odd-tree.md) · [L-ODD-DISPLACEMENT](lem-odd-displacement.md) · [T-SIMPLEX](thm-component-simplex.md) · [T-ODD-STRUCTURE](thm-odd-structure.md) · [C-TWENTY](con-twenty.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Assume a primitive odd maximum, oriented positively.
Its open pencil has full degree $d$ in one tree with both
endpoints marked by [L-MOVING](lem-moving-root.md) and
[T-ODD-TREE](thm-odd-tree.md). Write $\alpha$ for the
height at the maximum and $A$ for the tree height. We have
$\alpha\ge\alpha_{2m}>5$ by [C-TWENTY](con-twenty.md).
The tree is strictly higher by the open slots and
[T-SIMPLEX](thm-component-simplex.md), also in a tie by
[the local continuation](lem-odd-displacement.md).
Suppose

$$
0<\tau=\log(A/\alpha)\le 1/(260d).
$$

Then $\tau<1/10000$. We will locate, for any two interior
members, a large real set on which both projections have
the same numerator sign.

## A common set of intervals

Set $r=22\tau$, $h=28.1\tau$. Exclude the intervals of
radius $h$ about the $d$ distinct real marks of the balanced
tree. For each color $X=K,H,L$ put

$$
J_X(u)=\sum_{a\in X}\frac1{u-a}
$$

over those real marks **with** multiplicity. Also exclude
all $t$ for which any one of the following tests fails,

$$
J_X(t-h)<\frac{1.57}{r},\qquad
J_X(t+h)>-\frac{1.57}{r}.
$$

The [one-sided length formula](lem-real-collar.md) bounds
the total excluded length by $2dh+6dr/1.57$. The two
additional exceptional sets of [L-PROJECTION-MOTION](lem-projection-motion.md)
for the two inclusions bring the total to at most

$$
\frac{56.2+132/1.57}{260}+\frac{8.24}{18.9}<0.977. \tag{1}
$$

The [rational comparisons](../scripts/check_estimates.py)
include the mass, length and angle margins. Ignore finite
sets of exceptional boundary values.

## Staying on one side of the developed map

Take a remaining $t\in[-1,1]$. For either inclusion $\Phi$
the straight segment from $t$ to $\Phi(t)$ lies in
$|z-t|<r$ in the closed upper half-plane. Its uncut target
map $F$ may differ between the two inclusions. Every real
mark $b$ of $F$ differs from its balanced position $a$ by at
most $h-r$, by [L-PROJECTION-MOTION](lem-projection-motion.md).
The short real interval about $t$ meets no real marks.

At $z=u+iv$ in the indicated half-disk, $v>0$, one has

$$
\frac1{t+h-a}
 \le \frac1v\arg\frac{z-b}{t-b}
 \le \frac1{t-h-a}. \tag{2}
$$

Use the branch starting at zero. For $D=t-b>r$ put $e=u-t$.
The middle expression is at most $1/(D+e)$ and at least
$1/(D+e+v^2/(D+e))$, by the integral for arctangent.
Since $v^2\le(r-e)(r+e)$ the latter bound is at least
$1/(D+r)$. For $D<-r$ reflect and negate. Moving from $b$
to $a$ proves (2) in both cases.

Consequently the argument change for the product of every
real color list is less than $1.57v/r$ in absolute value.
The two nonreal one-points, of imaginary heights at least
$\alpha$, together contribute less than $v/2$ by integration
on the vertical from $u$. The change on the real part of
the path from $t$ to $u$ is zero for their product.
Thus the argument change for a ratio of different complete
colors is less than $3.14+r/2<\pi$.

Here is why this controls the side, even at a multiple mark.
The open interval between the two neighboring real marks
of $F$ maps bijectively to one of the three open value
intervals, by [the tree construction](thm-tree.md).
Send that interval to the positive ray, sending the two
endpoint labels to zero and infinity, by a real fractional
linear map. Its composition with $F$ is a real constant times
one of the color ratios just bounded. Along the entire segment
it stays in the plane cut along the nonpositive ray.

The inverse branch on this slit plane taking the positive
ray to the chosen interval exists and is single-valued.
Indeed over each open value half-plane all branches are
unramified since every critical point of $F$ is real by
[L-COMPONENT-DOMAIN](lem-component-domain.md#comparing-with-a-larger-tree-domain).
Continue the chosen real inverse from the interval into each
half-plane. They agree across the whole interval by local
inversion there. A critical value on a different sheet does
not affect that continuation. Applying this branch along the
segment recovers its points by uniqueness of continuation.
At the far end $F(\Phi(t))$ is real. Its inverse is therefore
real and on the original interval. This argument needs no
injectivity of $F$ on a full disk about $t$.

## The contradiction

Both images land on the same ordered lower side because the
two uncut lists have the same neighboring marks about $t$.
By [the boundary correspondence](lem-component-domain.md#the-exterior-and-the-slit)
both source points belong to the gap between those same runs.
The numerator signs agree by the identical run counts and
positive leading coefficients. By (1) the disagreement
length for any two interior members is less than $0.977$.
Taking limits to the two ends preserves the upper bound
on length by convergence off finitely many roots, using
the unreduced rows. But [L-PENCIL](lem-parity-pencil.md#an-exact-sign-displacement)
requires length at least

$$
\alpha\arctan(1/\alpha)>1-\frac1{3\alpha^2}\ge74/75 .
$$

The sign identity uses just the nonnegative residues and
the quadratic evaluation and thus applies also at equality,
as follows directly from the same two rows.
This proves the strict necessary inequality, since
$\alpha\ge\alpha_{2m}$. In the absence of a primitive
maximum, [T-ODD-STRUCTURE](thm-odd-structure.md) gives exactly
the asserted equality and common factors, with the even
maxima given by [T-LIFT-EQUALITY](thm-lift-equality.md).
