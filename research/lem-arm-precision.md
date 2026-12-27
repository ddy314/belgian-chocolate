---
id: L-ARM-PRECISION
status: proved
statement: "Under the scaled mesh bounds and J_G excess ε≤1, at a vertex v of small scaled denominator z=q/R every incident length R²|I| equals (24/(π²w(v)))^(1/3) z^(−2/3)+O(z^(1/3) log(2/z)+√ε). In particular at excess O(R⁻²) two such rows differ by O(z^(−1/3) log(2/z)) steps on each terminal progression."
requires: [L-PRICE-TRANSFER, L-PINNED-ARMS, L-DISK-CHANGE, L-CONTACT-COST, L-END-CURVATURE, L-SHIELD, L-RESPONSE]
---

# A derivative estimate at both walls of a fan

[Order and accuracy](main-asymptotic.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-PINNED-ARMS](lem-pinned-arms.md) · [L-DISK-CHANGE](lem-disk-change.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-END-CURVATURE](lem-end-curvature.md) · [L-SHIELD](lem-shielding.md) · [L-RESPONSE](lem-boundary-response.md)

Use $J_G,J_F,R$ of [L-PRICE-TRANSFER](lem-price-transfer.md).
All rows under consideration have the two scaled mesh bounds.
Take a vertex $v=a/q$ with $z=q/R$ small and put

$$
L=z^{-2/3},\qquad N=L^2=z^{-4/3}.
$$

If its other incident denominator on a given side is $r$
in scaled units, the final wall coordinate on that side is
$k=r/z$. It advances by one at each step. Its scaled length is
$A=1/(z^2 k)=L/u$ with $u=k/N$ in a compact subset of
$(0,\infty)$. There are two such coordinates at an interior
vertex and one at a global end. We use vectors $\boldsymbol u$
for either case.

## Interpolating at one or two walls

Choose a compact box with all the possible $\boldsymbol u$
and the point with each entry
$u_*=(\pi^2 w(v)/24)^{1/3}$ in its interior, with a fixed
positive margin. The mesh bounds and positivity of the fixed
density allow one box for all small $z$. On every side stop
the branch at the first $k\ge\eta N$ with a small fixed
$\eta$ well below that box. The [stopped intervals](lem-pinned-arms.md#one-local-comparison)
are disjoint, and all side intervals past the stop are leaves.
Retain the exterior and allow terminal coordinates throughout
the box, rounded to their respective unit progressions.

At fixed circular tip and fixed payoff write $F$ for the
scaled loss as usual. As a function on this grid it has
a holomorphic interpolation such that
$(F-F_0)/N$ is uniformly bounded on a fixed complex neighborhood
of the box, for a constant $F_0$ independent of the moving
coordinates. We give details including the small payoff
needed in the interior.

In physical logarithmic coordinates use
$1/(q^2(\bar\zeta-v))$, reflecting the horizontal coordinate
on the left branch. The stopped arc becomes a vertical
section at $k_0=\eta N+O(1)$ and the final disk has a
vertical wall at $k$. Between them are unit semicircles
with endpoints on one translate of the integer lattice.
Use the [periodic strip construction](lem-end-curvature.md#a-strip-with-a-movable-wall)
on each side separately after subtracting $k_0$.
Both sections are straight in the normalized strip at every
permitted integer difference $k-k_0$. On each side introduce
a second fixed section at $k_0+j$, where $j\asymp N$ is an
integer and the remaining distance to every permissible wall
is comparable to $N$.

On the union of the first sections, the weighted exit
probability in the partition domain solves the same equation
$g=f+S T g$ as in that construction. Here $S$ hits the union
of the second sections before exit and has norm at most one.
The return operator $T$ is block diagonal with one half-strip
kernel per side. Its norm is at most $1-c$ for a fixed
$c>0$ on the complex neighborhood, by the same kernel bounds
with $N$ as scale. Thus $g=(1-ST)^{-1}f$ is holomorphic
there, including when both coordinates vary independently.

Put $b=L/R^2$ and $e=\min(v,1-v)$. On the first sections
the smooth payoff is $O(b/(e+b))$ by
[L-SHIELD](lem-shielding.md#uniform-estimates-on-the-closed-arc).
This bounds $f$ by stopping, so the same bound up to a constant
holds for $g$ on the complex neighborhood. The operator from
the second sections to the original pole has norm
$O(b(e+b))$ by the [single-disk hit estimate](lem-shielding.md#the-smaller-child-enters-linearly)
on the smooth domain, since each section is a semicircle
of diameter comparable to $b$. The part depending on the
walls is therefore $O(R^4 b^2)=O(N)$ after scaling, proving
the interpolation assertion. All first-hit operators outside
the return kernels are independent of the walls. A path
from the exterior to any moving part must first cross one
of the fixed second sections.

## The small analytic remainder

Let
$$
\mathcal H_v(\boldsymbol u)=\sum_i u_i+
\begin{cases}
 w(v) C(1/u_1,1/u_2) &\text{at an interior vertex},\\
 \pi^2 w(v)/(48u_1^2)&\text{at a global end}.
\end{cases}
$$
Here $C$ is the [touching-pair capacity](lem-pinned-arms.md#lower-and-upper-quadratic-bounds).
With a constant $c_{\rm ext}$ independent of the walls,

$$
N^{-1} J_F=c_{\rm ext}+\mathcal H_v+E,\qquad
|E|\ll z \quad\text{on the real box}. \tag{1}
$$

First take grid points. The count terms are exact up to
a constant. The cost change from moving between any two
grid points differs from that of the isolated model by
$O(1+z^{1/3}L)=O(z^{-1/3})$ by (1) of
[L-PINNED-ARMS](lem-pinned-arms.md), giving the estimate
after division by $N$. Set the constant by matching at a
single grid point. By the interpolation just proved and the
explicit analytic capacity formula, $E$ is holomorphic and
bounded by an absolute constant on a fixed complex neighborhood,
shrinking it if necessary. The count terms have been extended
affinely. Thus first derivatives are bounded on the real box.
The grid spacing $1/N=z^{4/3}$ proves (1) everywhere on
a slightly smaller box.

On any still smaller real box, retaining the initial positive
margin around the required points, one has

$$
\|\nabla E\|\ll z\log(2/z). \tag{2}
$$

Indeed vary one coordinate on a fixed small complex disk.
In each half-disk the subharmonic function $\log |E|$ has
upper bounds $\log(Cz)$ on the diameter and $\log C'$ on
the rest. The harmonic measure of the circular part in the
central half is $O(|\operatorname{Im}u|)$ by odd reflection.
Hence $|E|\ll z$ on the circle of radius $c/\log(2/z)$
about the center, and Cauchy's formula gives (2).
All second derivatives remain bounded by a fixed constant.

## Applying the price tests

Suppose $J_G(P)\le\min J_G+\epsilon$ with $0\le\epsilon\le1$.
By [the bounded displacement](lem-pinned-arms.md#summation-without-a-cost-for-every-tested-vertex)
and [the transfer of prices](lem-price-transfer.md),
$|u_i-u_*|=O(1/L)$. The Hessian of $\mathcal H_v$
is bounded below by a fixed positive multiple of the
identity throughout this shrinking neighborhood and along
the segment to the equal point $\boldsymbol u_*$.
Indeed at that point the reflected pair lower bound gives
a quadratic minimum with positive curvature, also after
the change from lengths to $u_i$. Continuity and compactness
in $w(v)$ suffice for the neighborhood.

Move one coordinate by $\pm h/N$ where
$h=\max(1,\lceil\sqrt{N\epsilon}\rceil)$. Both trials are
allowed for large $N$ and preserve the mesh bounds uniformly.
By [(2) of L-PRICE-TRANSFER](lem-price-transfer.md#a-difference-estimate)
each change of $J_F$ is at least $-\epsilon-O(h/R^2)$.
Taylor expansion of the interpolation in (1) therefore gives

$$
|\partial_i(\mathcal H_v+E)|
 \ll \epsilon/h+R^{-2}+h/N\ll N^{-1}+\sqrt{\epsilon/N}.
$$

Together with (2) and the lower Hessian bound this proves
$$
|\boldsymbol u-\boldsymbol u_*|
 \ll z\log(2/z)+\sqrt{\epsilon/N}.
$$
Converting back to lengths gives
$$
\boxed{\displaystyle
\left|R^2 |I|-\left(\frac{24}{\pi^2w(v)}\right)^{1/3}
                z^{-2/3}\right|
 \ll z^{1/3}\log(2/z)+\sqrt\epsilon .} \tag{3}
$$

For $\epsilon\ll R^{-2}$ the step error is
$O(N z\log(2/z)+\sqrt N/R)=O(z^{-1/3}\log(2/z))$.
The arithmetic progressions are fixed by the two parents
of $v$ or by the outer endpoint rule. This bounds the
difference in step counts of two such rows on the same side.
All bounds extend to a sufficiently small fixed upper
cutoff on $z$ by enlarging their constants. Formula (3) also
holds with the excess measured in $J_s=R^4(s_\infty-s)+|P|$.
Indeed both transfer estimates hold for this objective too,
and these were the only comparisons involving $J_G$.
