---
id: L-CUSP
status: proved
statement: "For a real-symmetric holomorphic disk interpolant with simple zero 0, positive derivative there, and just the simple one-points ±iρ, 0<ρ≤√17−4, the upper one-point has cusp 0 in the ideal-triangle normalization below. Up to ρ≤√10−3 the only possible cusps are 0 and 2."
requires: []
---

# Determining the cusp with one annulus

[Structure](main-structure.md) · [Application](lem-face.md) · [Ji, Wang and Yu](../docs/REFERENCES.md#jwy)

We adapt the monodromy argument of Ji, Wang and Yu, Proposition 4.2.
Here we need the marking up to $\rho=\sqrt{17}-4>1/10$.
For the ordered tree comparison we allow two possible cusps up to
$\rho=\sqrt{10}-3$. Keeping both entries of the cusp vector in the
**outer** trace suffices.
We include the details, using reflections to specify all conventions.

Let $F$ be holomorphic in the unit disk, with
$F(\bar w)=\overline{F(w)}$, a single simple zero at $0$, $F'(0)>0$,
and exactly two one-points $\pm i\rho$, both simple.
Write $X=\mathbb C\setminus\{0,1\}$.

## Reflection convention

Map the upper half of the value plane conformally to the ideal triangle
with vertices $\infty,0,1$ in the upper half-plane of $\tau$, sending
the values $0,1,\infty$ to those respective vertices. The triangle
lies between the vertical lines at zero and one, above the semicircle
on $[0,1]$. This map exists by the Riemann mapping theorem and boundary
correspondence for Jordan domains. Denote it by $G$. The three sides
and the actions of their reflections on the real boundary are

| Label | Interval of values | Reflection on the boundary |
|---|---|---|
| $U$ | $(0,1)$ | $R_U(x)=-x$ |
| $V$ | $(-\infty,0)$ | $R_V(x)=2-x$ |
| $W$ | $(1,\infty)$ | $R_W(x)=x/(2x-1)$ |

In the half-plane each reflection uses $\bar\tau$ in place of $x$.
Schwarz reflection continues $G$ across all three intervals. Along a
path in $X$ starting in the upper half-plane, each crossing appends
the corresponding reflection on the right. In a lower half-plane
piece use $G$ on the conjugated value. This rule follows by reflection
in the current image of the next side. It gives analytic continuation
along every path in $X$ by covering the path by disks missing the
punctures and meeting at most one interval. In particular the continued
map takes values in the upper half-plane. The cusp at the end of a
path to the value one is the product of the crossed reflections applied
to $0$.

## The three loops

Base the loops at a negative real point close to zero. The initial
branch of $G\circ F$ is the one from just above this segment,
where $\operatorname{Im} F>0$ locally. Draw disjoint tails except at
the base, along the real axis to zero and in the upper and lower
half-disks to $i\rho$ and $-i\rho$, taking reflected tails for the
last two. Use positive small circles. The upper tail may follow any
simple path in the upper half-disk to its puncture. Its peripheral
loop is independent of this choice since that half-disk with its one
puncture has cyclic fundamental group.

A positive loop about the central zero acts by $R_V R_U$, and a
positive loop about the value one from the standard upper triangle by
$R_U R_W$. Their matrices are

$$
A=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
B=\begin{pmatrix}1&0\\-2&1\end{pmatrix}.
$$

Indeed the two crossings around zero are $V,U$ and those around one
are $U,W$. Matrices act by fractional linear transformations.
Continuation along loops in traversal order multiplies their matrices
from left to right.

Let $p/q$ be the cusp at the upper one-point along its tail. Its
primitive column $(p,q)^t$ is the image of $(0,1)^t$ by a product
of the reflection matrices. They all have determinant $-1$ and are
the identity modulo two, so $p$ is even and $q$ odd. Choose $q>0$.
The upper loop acts by

$$
C(p,q)=
\begin{pmatrix}1-2pq&2p^2\\-2q^2&1+2pq\end{pmatrix}.
$$

For an even number of crossings this is conjugation of $B$ by
the product. For an odd number, conjugating the value reverses the
small circle, so one conjugates $B^{-1}$ by a determinant $-1$ matrix,
giving the same formula. The base segment maps into $V$, so reflection
of the source lifts to $R_V$ by Schwarz reflection. The positive lower
loop therefore acts by $R_V C(p,q)^{-1}R_V=C(2q-p,q)$.

## The trace test

The positive outer loop goes around the lower, central and upper
punctures in that order, up to cyclic shift. This follows by tracing
the boundary of a thin neighborhood of the tails, starting just left
of the base and heading down. The trace of the product is

$$
\operatorname{tr}\big(C(2q-p,q) A C(p,q)\big)
=2-8q^2-16q^2p(p-q).
$$

If $q\ge3$, then $p(p-q)$ is even, so the absolute trace is at
least $8q^2-2$. If $q=1$ and $p\ne0$, then $p(p-1)\ge2$, giving
absolute trace at least $38$.

For $\rho\le\sqrt{17}-4$, the map

$$
w=\frac{i\rho}{2}(\xi+\xi^{-1}),\qquad 1<|\xi|<16,
$$

lies in the disk since $(\sqrt{17}-4)(16+1/16)<2$. Its ellipses
surround the three punctures, missing the segment between the two
outer ones. Thus $G$ continued along $F(w)$ gives a holomorphic map
from the universal covering strip $0<\operatorname{Re}\log\xi<\log16$
to the upper half-plane, equivariant for vertical translation by
$2\pi i$ and the outer monodromy $M$ (up to conjugation).

For absolute trace at least $38$, the hyperbolic displacement of
$M$ is at least $2\operatorname{arcosh}19$. Indeed a real hyperbolic
matrix of determinant one is conjugate projectively to a dilation
by the square of its larger absolute eigenvalue. The distance along
the vertical axis is its minimum displacement in the metric
$|d\tau|/\operatorname{Im}\tau$. The center line of the strip has
density $\pi/\log16$ by the exponential map to the half-plane.
Schwarz–Pick therefore gives

$$
2\operatorname{arcosh}19\le\frac{2\pi^2}{\log16},
$$

which is false. For instance $\log16>2.76$,
$\operatorname{arcosh}19>\log37>3.6$ and $\pi<22/7$.
The logarithm bounds follow from the first three terms of
$\log x=2\sum_{j\ge0} ((x-1)/(x+1))^{2j+1}/(2j+1)$ for
$x=2,37/32$, using $\log37=5\log2+\log(37/32)$.

Hence $q=1,p=0$ in this range. The continued triangle at the
upper one-point has its vertex over one at $0$.

## The two-cusp bound

For $\rho\le\sqrt{10}-3$ use $1<|\xi|<12$ in the same proof,
since $(\sqrt{10}-3)(12+1/12)<2$. If $q\ge3$ or if $q=1$ and
$p\notin\{0,2\}$, the absolute trace is at least $70$. This would
give $2\operatorname{arcosh}35\le 2\pi^2/\log12$. But
$\operatorname{arcosh}35>\log64>4.14$ and
$\log12=2\log2+\log3>2.46$ by the same series.
Thus only the cusps $0,2$ remain. The
[outer-face argument](lem-face.md) distinguishes them when the
negative exterior ray maps onto the entire negative axis.
