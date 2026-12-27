---
id: L-SUPERLEVEL
status: proved
statement: "Fix m≥4, d=m+2 and a level strictly above δ₂ₘ*. Each connected component of positive segment maps of degree at most d at or above that level is compact and contains a unique ordered tree map. All members have degree d and the same runs of real fiber labels, with totals. The tree and run assertions also hold for components restricted to full degree at or above δ₂ₘ*."
requires: [D-FIBERS, L-VARIATION, L-FACE, T-EIGHT, T-TREE, T-TREE-FACTORS]
---

# A whole component belongs to one tree

[Structure](main-structure.md) · [D-FIBERS](def-three-fibers.md) · [L-VARIATION](lem-variation.md) · [L-FACE](lem-face.md) · [T-EIGHT](thm-eight.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md)

For a positive segment map $f=P/R$ with $R$ monic write
$\delta(f)=\alpha/\sqrt{1+\alpha^2}$. Take the closed condition
$\delta(f)\ge\delta_0>\delta_{2m}^*$ in degree at most $d=m+2$.
A **run** is a maximal consecutive string of equal labels when
the real finite marks of [D-FIBERS](def-three-fibers.md) are read
in increasing order. Use labels $0,1,\infty$ and count the full
multiplicities, including those at the endpoints. The prescribed
simple zero at infinity in the source is omitted.

## Compactness and the run list

All degrees must be $d$, since any smaller degree would contradict
the bound at cap $2m$. The parameters $\alpha$ are bounded by the
next even cap and are greater than four by [T-EIGHT](thm-eight.md).
The monic polynomials $R$ and $(R-P)/(t^2+\alpha^2)$ have bounded
coefficients by their root locations. Hence so does $P$.
The leading coefficient of $P$ cannot tend to zero since all
its roots lie in the segment and $P(i\alpha)=R(i\alpha)$.
A limiting cancellation could occur only in the segment and
would give a forbidden smaller degree. Thus this set of monic
coefficient pairs is compact.

The ordered list of labels with repetitions is locally constant.
Roots of the same polynomial can coalesce, but a collision across
labels forces cancellation. Hence the list is constant on each
connected component. This applies even when passing through
multiple-root strata.

## At the component maximum

Choose a maximum of $\alpha$ on the component. It exists since
components are closed. The [local variation](lem-variation.md#moving-the-nonreal-pair)
gives $r\le e-1\le1$ there, with $r$ the remaining critical
multiplicity and $e$ the number of marked endpoints. Indeed a
local path of increasing $\alpha$ would stay above the cutoff and
hence in the same component.

Let $b$ be the last mark. On $(b,\infty)$ the values lie in
$(0,1)$ and decrease near infinity. Without a critical point
on this ray the whole ray would border the outer face, ending
at the real one-point $b$. This contradicts
[L-FACE](lem-face.md) since $\alpha>4$. Thus $r=1,e=2$ and
the critical point is on $(1,\infty)$, simple. Reading the
monotone pieces from the two infinities gives a pole at $-1$
and a zero at $1$. These are precisely the properties used in
[reconstruction](thm-tree.md#from-a-maximum-to-a-tree), including
the outer-face condition. The maximum is a tree with $d-1$
leaves.

Its $d$ finite marks have pairwise different **neighboring**
labels by the [polygon rule](thm-tree-factors.md#the-rule).
Consequently every map of the component has $d$ runs with these
same labels and totals. The ordered data recover the tree, and
the [uniqueness result](thm-tree-factors.md#why-there-is-exactly-one-solution-above-the-cutoff)
makes its balanced map unique.

## Including the preceding level at full degree

One may also use the set of **full-degree** maps satisfying
$\delta(f)\ge\delta_{2m}^*$. It need not be closed in the
coefficient space. On each component the run list is still
constant. If any member has strictly larger parameter, its
compact component with that higher cutoff is contained in
the given one, so the required tree is present. Otherwise
the entire component is at the preceding level. A local path
of increasing parameter would stay at full degree and in the
component, a contradiction. Thus the same variation and
reconstruction apply at any member. The ordered data again
give uniqueness of the tree. This version will allow limits
where cancellation occurs at an end of a pencil.

## Every remaining critical point is real

For an arbitrary member of the component let $N$ count the
distinct marks. Their multiplicities total $3d-3$. Hence the
remaining critical multiplicity is $2d-2-(3d-3-N)=N-d+1$.
There are $N-d$ gaps between successive distinct marks in the
same run. Each contains a critical point by Rolle's theorem,
using the reciprocal at poles. Between adjacent poles with no
other marks there are no zeros. The last mark has label zero,
so one more critical point occurs between it and infinity.
This exhausts the count. Each of these critical points is simple.

In particular each gap between **different** runs maps
monotonically onto the whole interval between its two values
that avoids the third special value. The open left ray from
the first mark does likewise. The right ray from the last
mark goes from zero up to a value in $(0,1)$ and back to zero.
