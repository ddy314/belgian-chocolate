---
id: D-FLAT
status: proved
statement: "For finite unions of upper half-disks over disjoint real intervals, half-plane capacity is continuous in the endpoints, quadratic under dilation and submodular under union and intersection. The capacity of a single half-disk is one quarter the square of its diameter."
requires: []
---

# The capacity of a row of semicircles

[Order and accuracy](main-asymptotic.md) · [Lalley, Lawler and Narayanan](../docs/REFERENCES.md#half-plane-capacity)

For a closed interval $I\subset\mathbb R$ write $K_I$ for the
closed disk with diameter $I$, intersected with the open upper
half-plane $\mathbb H$. We use finite unions $K$ of these sets,
usually with disjoint base interiors. Empty sets are allowed.
Stop Brownian motion on first leaving $\mathbb H\setminus K$.
Write $V_K(z)$ for its expected imaginary part at that time,
setting $V_K(z)=\operatorname{Im}z$ on $K$. Our normalization is

$$
C(K)=\operatorname{hcap}(K)=\lim_{Y\to\infty} Y V_K(iY).
$$

The potential is bounded, harmonic off $K$, and bounded above
by $\operatorname{Im}z$ by stopping the nonnegative vertical
coordinate. On the real line it tends to zero. All uses of
boundary comparison below can ignore finitely many individual
points, which have zero hitting probability.

## Far field and continuity

Suppose $K$ lies in $|z-x|\le r$ with $x\in\mathbb R$. Then

$$
V_K(z)=C(K)\frac{\operatorname{Im}z}{|z-x|^2}
\left(1+O\left(\frac{r}{|z-x|}\right)\right)
\quad (|z-x|\ge 2r), \tag{1}
$$

with an absolute constant. Indeed invert by $\xi=-r/(z-x)$ and
extend the resulting half-disk solution oddly over its diameter.
In the disk Poisson formula the difference of the two kernels at
$e^{i\theta}, e^{-i\theta}$, for $0<\theta<\pi$, is

$$
\frac{4(1-|\xi|^2)\operatorname{Im}\xi\sin\theta}
{|\xi-e^{i\theta}|^2|\xi-e^{-i\theta}|^2}.
$$

The boundary data on the upper arc are nonnegative. The product of
the two squared distances is $1+O(|\xi|)$ and bounded away from
zero when $|\xi|\le1/2$. This proves the uniform relative estimate,
including existence of the limit. In particular translation of the
base leaves capacity unchanged. Brownian scaling gives
$C(sK)=s^2 C(K)$ for $s>0$.

For a single semicircle of radius $r$ about $x$, the potential
outside it is exactly $r^2\operatorname{Im}z/|z-x|^2$ by boundary
values and bounded harmonic uniqueness. Hence $C(K_I)=|I|^2/4$.

For a fixed finite number of intervals, varying the endpoints
continuously gives convergence of $V_K$ at any sufficiently high
point. Couple by one Brownian motion. Before any time strictly
earlier than the limiting exit, the path segment has positive
distance from the boundary. At a regular arc hit the path enters
the opposite open side immediately, by the strong Markov property
and local conformal straightening. Endpoints have probability zero.
The exit times therefore converge almost surely and the heights
are uniformly bounded. Formula (1) now gives continuity of capacity.

## Inequalities for unions

If $K\subset K'$ then $V_K\le V_{K'}$ by stopping at $K'$ first.
Furthermore

$$
V_{K\cup K'}+V_{K\cap K'}\le V_K+V_{K'} .
$$

On $K$ the first potential is $V_K$ and the second is at most
$V_{K'}$. The same reasoning applies on $K'$, so stopping proves
the inequality elsewhere. It applies also to intersections of the
disk unions, with the same definition of the potential. Taking
far-field coefficients gives submodularity of $C$. In particular

$$
C\left(\bigcup_I K_I\right)\le\frac14\sum_I |I|^2. \tag{2}
$$

## Separating groups

Group disjoint intervals of lengths at most $a$ into families
with hulls $K_j$. Suppose intervals in different families are
at distance at least $b\ge a$. Then

$$
\sum_j C(K_j)\le (1+4a/b)\,C\left(\bigcup_j K_j\right). \tag{3}
$$

In fact, on $K_i$ the other potentials are bounded in sum by the
sum for their individual half-disks. At $z=x+iy\in K_i$ with
$y>0$ this sum divided by $y$ is at most

$$
\sum_{I\text{ outside }i}\frac{|I|^2}{4|x-\operatorname{mid}(I)|^2}
\le a\int_{|t-x|\ge b}\frac{dt}{|t-x|^2}=\frac{2a}{b}.
$$

Here $|t-x|\le 2|x-\operatorname{mid}(I)|$ throughout such an
interval. Stop first at the union and use the limit at infinity.
The slack in (3) is immaterial. The estimate does not assume
additivity for tangent half-disks.
