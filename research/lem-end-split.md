---
id: L-END-SPLIT
status: proved
statement: "If Farey partitions have vanishing mesh and leftmost leaf [0,1/k], the gain in s(P) from splitting that leaf is (d₀+o(1))/k³, with d₀=(1−λ)πγ/12>0. Here γ is the coefficient of Im ζ² in the circular Green function at the lower slit attachment."
requires: [D-BALANCE, L-TIP, L-RESPONSE, L-SPLIT-UPPER]
---

# The gain at the slit attachment

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md) · [L-TIP](lem-tip-weights.md) · [L-RESPONSE](lem-boundary-response.md) · [L-SPLIT-UPPER](lem-split-upper.md)

The leftmost branch admits small changes of budget with an
asymptotically constant cost per step. We find the coefficient
even when the rest of the mesh shrinks at an arbitrary rate.

Use the lower logarithmic coordinate $\zeta=x+iy$,
$z=-\exp(\pi i\zeta)$ near the lower side of the attachment
$z=-1$. Write $G_h$ for the positive Green function of
$\Omega(\infty,h)$ with pole at $z=0$ and singularity
$-\log|z|$. By reflection in the two sides of the quadrant,

$$
G_h(\zeta)=\gamma_h\operatorname{Im}\zeta^2+O(|\zeta|^4),\qquad
\gamma_h\longrightarrow\gamma>0\quad (h\to H).
$$

Here $H$ is the [circular balanced tip](lem-tip-weights.md).
Indeed square the coordinate and reflect across the real
diameter. The first normal derivative there is positive by the
half-disk Poisson formula. The expansions are uniform for nearby
tips by the bound from the unit disk. Convergence follows by
stopping the Green functions on the changed portion of the slit.
From fixed interior points the probability of reaching that
shrinking portion tends to zero and the Green functions there
are bounded. Interior convergence and reflection give convergence
of the coefficients. Equivalently, for the
[boundary chart](lem-boundary-response.md#the-density)
$f(\zeta)=1-b\zeta^2+O(\zeta^4)$ one has
$\gamma=2\alpha b/(1+\alpha^2)$ by the half-plane Green formula.

## A useful balance identity

For any two partitions $P,P'$ of vanishing mesh write $h=h_P$.
Then

$$
s(P')-s(P)=\lambda'\big(A_{P'}(h)-A_P(h)\big)
     +(1-\lambda')\big(B_{P'}(h)-B_P(h)\big),\qquad
\lambda'\to\lambda. \tag{1}
$$

Indeed take for $P'$ the two tips $h,h_{P'}$ in the
[tip expansion](lem-tip-weights.md#the-weights-at-the-tip).
Both tend to $H$. The weights equalize the combination at
the two tips, with the limiting weights admissible in case of
equality. In particular if each change is $O(v)$ we may use
the fixed weights at cost $o(v)$ even if the changes have
different signs.

## A scaled corner

Put $a=1/k$, so the last interval on this branch is $[0,a]$.
The new endpoint interval has length $a'=a/(1+a)$. First
shrink the old half-disk to that on $[0,a']$ and temporarily
leave the rest of $[0,a]$ on the real line. Restoring the new
side disk changes each probability by $O(a^4)$. Indeed the
length is $a-a'=O(a^2)$ and the [single-interval bound](lem-boundary-response.md#the-density)
applies by subadditivity. That bound is uniform separately for
either payoff and for $h\to H$ by the [corner hit estimate](lem-split-upper.md#a-quantitative-corner-bound)
and reflection on the bottom away from the ends. In detail,
at distance $e$ from the nearer end the probability of hitting
a disk of length $\ell$ is $O(\ell(\ell+e))$. On it each payoff
is $O(\ell/(\ell+e))$ by the diameter gradient estimate when
$e>4\ell$, and by boundedness otherwise.

Scale $\zeta=a v$. The limiting local domain is

$$
\mathcal D=\{\operatorname{Re}v>0,\ \operatorname{Im}v>0,\
                    |v-1/2|>1/2\}.
$$

Every other leaf near the corner lies in some interval
$[1/(j+1),1/j]$ with $j<k$ since the path to $1/k$ includes
all those splits. Thus at horizontal position $x\ge a$ the
other obstacles have height $O(x^2)$ near zero. In scaled
coordinates they disappear on compact subsets of $\mathcal D$.
The vertical slit extends to infinity in this limit.

Use the conformal map to the upper half-plane

$$
F(v)=\frac{\pi^2}{2(1-\cos(\pi/v))}
     =v^2+\frac{\pi^2}{12}+O(|v|^{-2})\quad(v\to\infty).
$$

Indeed $1/v$ fills $0<\operatorname{Re}(1/v)<1$ in the lower
half-plane and cosine maps this half-strip bijectively onto
the upper half-plane. The vertical side maps under $F$ to the
negative real axis, the circular and horizontal sides to the
positive axis.

Let $G_{\rm old}$ be the Green function before shrinking, with
tip $h\to H$. Let $U_{\rm new}$ denote an exit probability after
shrinking and before adding the side disk. In the following
limits the arguments on the left are logarithmic coordinates.

$$
\begin{aligned}
a^{-2}G_{\rm old}(av)&\longrightarrow \gamma\operatorname{Im}F(v),\\
U_{\rm new}(a'v)&\longrightarrow
 \begin{cases}\arg F(v)/\pi&\text{for slit exit},\\
 0&\text{for upper exit}.\end{cases}
\end{aligned} \tag{2}
$$

The convergence holds locally with derivatives in $\mathcal D$
and across compact open portions of the circular side by zero
reflection. For the probabilities, bounded harmonic compactness
gives subsequential limits with the indicated data. On the
horizontal side the other obstacles converge to the line and
carry zero data. In a small upper half-disk centered on that
side the probability is bounded above by the probability of
escaping through the semicircle. This gives zero limiting data.
On the straight vertical and circular sides use local reflection.
Bounded uniqueness after mapping by $F$ proves the limits.

For the Green functions, first account for all obstacles except
the disk on $[0,a]$. The resulting decrease in $G_h(av)$ is
$o(a^2)$ on compact subsets of $\mathcal D$. To see this, stop
on those obstacles with payoff $G_h$. For $x\le C a$ this
payoff is $O_C(a^3)$ by the corner expansion and the height
bound. On a dyadic range $r\le x\le2r$ between $Ca$ and
a small fixed $b_0$ it is $O(r^3)$, with hit probability
$O(a^2/r^2)$ by squaring the quadrant and using half-disk
escape. Here choose $C$ larger than twice the maximum $|v|$
on the compact set. The sum is $O(a^2 b_0)$. To reach the
remaining obstacles costs probability $O(a^2/b_0^2)$ and
their payoffs tend uniformly to zero by the unit disk bound
$-\log |z|$ and vanishing mesh. Send $b_0$ to zero.

The additional decrease from the disk on $[0,a]$ is bounded
by $C_0a^2$ everywhere, by its maximum Green payoff. Thus
any subsequential limit of the scaled Green functions differs
from $\gamma\operatorname{Im}v^2$ by a bounded function on
$\mathcal D$. Compactness and the zero boundary data follow
as above, using $0\le G_{\rm old}\le G_h$. The proposed limit
has the same bounded difference by the expansion of $F$ and
its boundedness near the finite corners. Their difference is
bounded harmonic with zero boundary data except possibly at
finitely many points. This gives uniqueness and proves (2).

## Integrating across the moving arc

Let $\Gamma$ be the upper semicircle on $[0,1]$ and put
$\epsilon=1-a'/a$. The increase of each exit probability is
the integral of $U_{\rm new}(av)$ against the old first-exit
measure on $a\Gamma$. With $ds$ on $\Gamma$ this measure is

$$
\frac{1}{2\pi}\partial_{\rm in}\big[G_{\rm old}(av)\big]\,ds ,
$$

where the inward derivative in brackets uses the variable $v$.
This is the Green flux formula on an open smooth arc, also
obtained by mapping to the disk and differentiating the log
of its radius. The endpoints have zero mass. By (2) the
density divided by $a^2$ tends to $\gamma|F'(v)|/(2\pi)$.

For $v=(1+\exp(i\theta))/2$ the component of $v$ in the
inward normal direction is $x=\operatorname{Re}v=|v|^2$.
Evaluating (2) at $v/(1-\epsilon)$ by its derivative at $v$
therefore gives

$$
\frac{U_{\rm new}(av)}{\epsilon}
\longrightarrow
\begin{cases}
x |F'(v)|/(\pi F(v))&\text{for slit exit},\\
0&\text{for upper exit}.
\end{cases}
$$

Here the functions before taking the limit vanish at $a'v$.

Both normalized factors are uniformly bounded on the whole open
arc. For the Green density compare in $1/2<|v-1/2|<1$ with
$C a^2\log(2|v-1/2|)$, using the quadrant bound on the outer
circle and zero data on any other boundary encountered.
For the probability, work in the scale $a$. The distance of
$v$ from the smaller full disk is at most $3\epsilon x$,
by subtracting squared radii using $|v|^2=x$. To reach either
payoff a path must move distance $x/2$ without hitting that disk
or the real line. A disk of radius $x/16$ tangent internally
to the smaller disk at the nearest point is forbidden. The
annulus up to twice this radius gives escape probability
$O(\epsilon)$ uniformly, since its initial distance above
the inner circle is at most $3\epsilon x$. This argument is
for sufficiently small $\epsilon$, and stays away from the
vertical slit until the required displacement.

Dominated convergence now gives zero leading change for upper
exit and, for slit exit, an increase asymptotic to

$$
a^2\epsilon\,\frac{\gamma}{2\pi^2}
\int_\Gamma x\,\frac{|F'(v)|^2}{F(v)}\,ds
=a^2\epsilon\,\frac{\pi\gamma}{12}.
$$

Indeed set $v=1/(1-it)$ for $0<t<\infty$. Then
$ds=x\,dt$, $F=\pi^2/(4\cosh^2(\pi t/2))$ and the integral
is $\int_0^\infty (dF/dt)^2/F\,dt=\pi^3/6$.
Since $\epsilon\sim a$, the side disk error is negligible.
Applying (1) proves

$$
s(P_{\rm split})-s(P)=\frac{d_0+o(1)}{k^3},\qquad
d_0=(1-\lambda)\pi\gamma/12>0 .
$$
