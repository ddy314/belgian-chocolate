---
id: L-FLAT-BOUNDS
status: proved
statement: "The minimum sum of squared lengths over m-leaf Farey partitions is asymptotic to 18/(π²m), obtained exactly by sorting individual split gains. For the interacting capacity problem 3/π≤κ≤3√2/π, giving explicit elementary bounds on the stabilization constant."
requires: [D-FLAT, L-FAREY-SAMPLING, T-PRICE, T-CONSTANT]
---

# An exactly sortable comparison problem

[Order and accuracy](main-asymptotic.md) · [D-FLAT](def-flat-capacity.md) · [L-FAREY-SAMPLING](lem-farey-sampling.md) · [T-PRICE](thm-price-limit.md) · [T-CONSTANT](thm-leading-constant.md)

The additive cost $S(P)=\sum_{I\in P}|I|^2$ provides a check
on the size of the constant and on the scale of the useful splits.

## Sorting the gains

At a split with denominators $q,r$ the drop of $S$ equals twice
the product of the two child lengths,

$$
b(q,r)=\frac{2}{qr(q+r)^2}.
$$

The gains strictly decrease along ancestry. Taking the $m-1$
largest gains with arbitrary tie breaking gives a split ideal
and hence minimizes $S$ at $m$ leaves. The sum of all gains
is one by telescoping on common levels, since the maximum
length tends to zero.

The [coprime lattice count](lem-farey-sampling.md#counting-without-the-base-point)
gives

$$
\#\{b(q,r)>h\}\sim\frac{3\sqrt2}{\pi\sqrt h}.
$$

Indeed rescale the pair by $(h/2)^{1/4}$. In the positive
quadrant the area of $uv(u+v)^2<1$ is
$\tfrac12\int_0^\infty dt/(\sqrt t(1+t))=\pi/2$
by $u=tv$. The density is $6/\pi^2$. To justify the unbounded
ends, with $R=(2/h)^{1/4}$ the number of pairs with
$r>MR$ is at most $\sum_{r>MR}R^4/r^3=O(R^2/M^2)$ for $M\ge1$,
and likewise for $q$. Thus the decreasingly ordered gains are
asymptotic to $18/(\pi^2 j^2)$ at rank $j$. Summing the tail gives

$$
\lim_{m\to\infty}m\min_{|P|=m} S(P)=18/\pi^2 . \tag{1}
$$

## The capacity comparison

For any disjoint row,

$$
\frac18 S(P)\le C(K_P)\le\frac14 S(P). \tag{2}
$$

The upper bound is [subadditivity](def-flat-capacity.md#inequalities-for-unions).
For the lower bound first separate any touching endpoints by
shrinking the intervals. In the exterior of the half-disks
inside the upper half-plane write $V=V_{K_P}$ and $y=\operatorname{Im}z$.
Green's identity on a large upper half-disk minus the obstacles
gives in the limit

$$
\pi C(K_P)=\operatorname{area}(K_P)
+\int_{\mathbb H\setminus K_P}|\nabla V|^2\,dx\,dy .
$$

In detail, the outer flux of $y\partial_\nu V-V\partial_\nu y$
tends to $-\pi C(K_P)$ by the inverted harmonic expansion in
[D-FLAT](def-flat-capacity.md). On the obstacle arcs $V=y$.
The flux of $V\partial_\nu V$ there gives the exterior energy
since its outer contribution tends to zero. The integral of
$-y\partial_\nu y$ gives the enclosed area because the exterior
normal points into the obstacles. All diameter terms vanish.
At the finitely many right-angle corners $y-V$ has zero data
on both sides and is smooth after straightening and reflection,
justifying the integrations. Pass to tangent rows by continuity.
Their area is $\pi S(P)/8$, proving (2).

For any $a>0$, (1) gives
$\min_P(a S(P)+t^2|P|)\sim 2t\sqrt{18a}/\pi$ by minimizing
over the leaf count. Apply (2) and
[the flat price limit](thm-price-limit.md) to conclude

$$
\frac{3}{\pi}\le\kappa\le\frac{3\sqrt2}{\pi}.
$$

## Bounds in terms of the unrestricted threshold

In the [formula for the leading constant](thm-leading-constant.md)
pair the integrands at $u=\pm\sin\varphi$ for
$0\le\varphi\le\pi/2$. Since $0<1/c<1$, the two numerator
square roots have sum between $2\cos(\varphi/2)$ and $2$.
Thus $2\sqrt2/\sqrt{1+\alpha^2}\le J\le\pi/\alpha$. In particular

$$
\frac{36}{\pi^2}\delta^*(1-(\delta^*)^2)
\le\mathcal C\le
9\frac{1-(\delta^*)^2}{\delta^*}.
$$

The factor-of-two range in (2) explains why an additive
length model alone cannot give the exact constant.
