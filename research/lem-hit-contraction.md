---
id: L-HIT-CONTRACTION
status: proved
statement: "In the smooth physical domain let T(z)=v+(z−v)/(1+h(z−v)), x=v+b an interior bottom point, b>0 no more than C times its distance to the global ends. For nested finite disk rows B⊂A in |z−x|≤ξ b the fixed-tip loss drop D(A)−D(B) is multiplied by (1+hb)⁻⁴ w(Tx)/w(x) times 1+O(√ξ hb), for ξ small and 0≤hb≤c√ξ. A reflected version holds on the left."
requires: [L-RELATIVE-HITS, L-RESPONSE, L-EFFECTIVE-RESPONSE, D-FLAT]
---

# A relative first variation of positive loss drops

[Order and accuracy](main-asymptotic.md) · [L-RELATIVE-HITS](lem-relative-hits.md) · [L-RESPONSE](lem-boundary-response.md) · [L-EFFECTIVE-RESPONSE](lem-effective-response.md) · [D-FLAT](def-flat-capacity.md)

Use physical logarithmic coordinates and the circular domain
of L-RESPONSE. Let $o$ denote its original pole and $x=v+b$
an interior bottom point with $b>0$ and
$b\le C e$, $e=\min(x,1-x)$. Fix a sufficiently small
$\xi>0$, and let
$$
 T(z)=v+\frac{z-v}{1+h(z-v)},\qquad
 \delta=hb,\quad 0\le\delta\le c\sqrt{\xi},
 \quad x'=T(x),\quad l=\xi b,\quad r=\sqrt{\xi}\,b.
$$
Here and below $c>0$ can be chosen sufficiently small in
terms of $C$ and the fixed domain. For finite nested rows
$B\subset A$ of bottom disks contained in $|z-x|\le l$,
we prove
$$
 D(TA)-D(TB)=
 (1+\delta)^{-4}\frac{w(x')}{w(x)}
 (1+O(\sqrt{\xi}\,\delta))\,(D(A)-D(B)).                    \tag{1}
$$
All constants can be fixed before choosing $\xi$. The zero
case means equality to zero. The formula holds after reflection
for a fan directed to the left. If $b=o(1)$, smoothness and
positivity of $w$ show that (1) is at most
$(1-c_0\delta)(D(A)-D(B))$ for a fixed $c_0>0$,
first choosing $\xi$ small and then taking $b$ small.

## Two harmonic functions on a moving row

Write $H$ for either the fixed smooth payoff $U$ or the
Green function of the smooth domain with pole $o$, normalized
with logarithmic singularity. Both vanish on the bottom,
are positive there on the interior side and have positive
normal slope $a(x)$ in these coordinates. The two slopes are
$d(x)$ and $2\pi p(x)$ by the notation of L-RESPONSE.
The corner charts and odd reflection give, on
$|z-x|\le c_1 e$, $y=\operatorname{Im}z>0$,
$$
 H(z)=a(x)y\,u_x(z),\qquad
 u_x(x)=1,\quad 1/2\le u_x\le2,\quad
 |\nabla^j u_x|\ll e^{-j}\quad (j=1,2).                     \tag{2}
$$
For clarity, $H/y$ extends smoothly by integrating the
normal derivative along the vertical segment. On a
neighborhood of either end the potential $U$ is bounded
and $a(x)\asymp1/e$. The Green function is $O(e^2)$ with
$a(x)\asymp e$ by reflection in the squared chart.
Use harmonic derivative estimates at radii comparable to
$e$ and then decrease $c_1$. On the remaining compact
arc the same bounds follow by reflection. This is the local
regularity used in the
[uniform physical comparison](lem-relative-hits.md).

Put $\lambda_H=T'(x)a(x')/a(x)$. In $|z-x|\le 3r$ one has
$$
 \lambda_H=1+O(\delta),\qquad
 H(Tz)=\lambda_H H(z)(1+O(\sqrt{\xi}\,\delta)).              \tag{3}
$$
Indeed $\operatorname{Im}(Tz)/y=|1+h(z-v)|^{-2}$ and
the relative change of this last factor from its value at
$x$ is $O(\delta r/b)$. For the remaining factor use
$L(z)=\log(H(z)/y)$, which has derivatives of orders one
and two bounded by $O(1/e)$ and $O(1/e^2)$ by (2).
The gradient of $L(Tz)-L(z)$ is $O(\delta/e)$ since
$|Tz-z|\ll b\delta$ and $|T'-1|\ll\delta$.
Subtract its value at $x$ to obtain (3).

For any such row $K$ let $V_K$ solve the Dirichlet problem
with data $H$ on $K$ and zero on the rest of the boundary,
and put $H^K=H-V_K$ off $K$. In the Green function case this
last field is exactly the Green function with $K$ removed.
We show the **same** relative formula
$$
 H^{TK}(Tz)=\lambda_H H^K(z)(1+O(\sqrt\xi\,\delta))          \tag{4}
$$
inside radius $r$ off $K$. This needs a bound vanishing
with $\delta$, however small the displacement is.

## Comparison across two circles

In $r/2\le |z-x|\le3r$ the two potentials $V_K,V_{TK}$
are $O(a(x)l^2/r)$, and their gradients there are
$O(a(x)l^2/r^2)$. In fact the [interior comparison with
the flat potential](lem-relative-hits.md#passing-positive-data-to-the-original-pole)
with height data gives this estimate in a slightly larger
annulus by $C(K)\ll l^2$, the single-disk bound for $V_K$
in flat space and (2). For the second row use the center
$x'$, within $r/10$ of $x$, and the comparable radius of
its support. Odd reflection and the harmonic gradient
estimate give the derivative bound. Both potentials on
$|z-x|=r$ are also $O(a(x)y l^2/r^2)$ by these estimates
and reflection.

Set $W(z)=V_{TK}(Tz)-\lambda_H V_K(z)$, and let $M$ be
the supremum of $|W|$ on the half-circle of radius $2r$.
On $K$ the data of $W$ are bounded in absolute value by
$C\sqrt{\xi}\delta H$ by (3). Thus at distances at most
$r$, off $K$,
$$
 |W|\le C\sqrt{\xi}\delta V_K+M\,\omega_{2r},
$$
where $\omega_{2r}$ is the escape probability to the
outer semicircle in the full half-disk. On the semicircle
of radius $r$ this probability is bounded by $\kappa_0<1$
and also by $C y/r$.

On each of the half-circles of radius $r,2r$ we can remove
$T$ in the argument of $V_{TK}$ at absolute cost at most
$C a(x)b\delta l^2/r^2$ by the gradient bound. Outside
radius $r$ the uncomposed difference
$V_{TK}-\lambda_H V_K$ is harmonic with zero data on the
remaining exterior boundary. The supremum there is bounded
by the same supremum on the smaller circle. It follows that
$$
 M\le \kappa_0 M+
 C a(x)\delta\left(\sqrt\xi\,l^2/r+b l^2/r^2\right).
$$
Since $b l^2/r^3=\sqrt\xi$, the bound with $Cy/r$ gives
$|W|\ll a(x)y\sqrt\xi\,\delta$ on the smaller circle.
On this circle $H^K\gg a(x)y$ by (2) and the bound for
$V_K$. Subtracting (3) therefore proves (4) on the circle.
Propagate the comparison inward using zero data on $K$
and on the diameter. All comparisons take place away from
the Green pole in the Green case.

## Multiplying the two factors

By stopping on $A$, the positive difference $D(A)-D(B)$
is the harmonic-measure integral on $A$ in the domain
with $A$ removed, with data $U^B$. Formula (4) with $K=B$
gives the pullback of the data up to the stated relative
error. The measure on the smooth arcs is the inward normal
derivative of the Green function there divided by $2\pi$
times arclength. Apply (4) to the Green function with
$K=A$, take inward normal derivatives by division by
distance at its zero boundary, and use the arclength
change $|T'|$ in the transformed integral. The pullback
of this measure has factor $\lambda_H$ for the Green
function, with the same relative error. Points where
arcs meet have harmonic measure zero. Data on any common
arc are zero. This argument also follows by exhaustion of
the open arcs on which both comparisons apply.

The product of the two factors is
$T'(x)^2 p(x')d(x')/(p(x)d(x))$, proving (1) since
$w=\pi p d$. Exchanging the two endpoints of the local
coordinate before and after $T$ gives the reflected version.
