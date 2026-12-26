---
id: L-CELL-DISTORTION
status: proved
statement: "The flat cell minimum has relative error O(ε) when its two denominators and weight have relative errors at most ε≤1/4. For 0<u≤v≤1 and bounded weight it is O(1/(uv)+u^(−4/3))."
requires: [D-CELL, L-FLAT-BOUNDS, L-MESH-TAIL]
---

# Uniform estimates for rescaled rows

[Order and accuracy](main-asymptotic.md) · [D-CELL](def-cell-energy.md) · [L-FLAT-BOUNDS](lem-flat-bounds.md) · [L-MESH-TAIL](lem-mesh-tail.md)

## Changing all the lengths at once

For a contiguous row with corresponding lengths $\ell_j,\ell'_j$,
write $s_j=\ell'_j/\ell_j$ and $s=\max s_j$. Map the horizontal
axis by a continuous increasing piecewise affine function $b$
taking the first set of intervals to the second and continue
outside with one of the same slopes. The plane map

$$
(x,y)\mapsto (b(x),s y)
$$

takes the original obstacles to a set containing the new ones.
In fact the horizontal scale over each base is $s_j\le s$.

By the [energy identity](lem-flat-bounds.md#the-capacity-comparison),
$\pi C(K)$ is the full upper-half-plane Dirichlet energy of
$V_K$ extended by $y$ in the obstacles. Among continuous
piecewise smooth functions of finite energy vanishing on the
real axis, equal to $y$ on the obstacles and decaying as
$O(1/|z|)$ at infinity, this extension minimizes the energy.
For separated disks subtract it from a trial function and
integrate the cross term by parts in the exterior. The boundary
term vanishes by the data and the decay of the exterior potential
and its derivative. For the comparisons below one may first shrink
every interval around its center by the same small relative amount
in both rows, so the disks are separated while the same map still
takes each old half-disk over the new one. Then pass to the
limit by continuity.

Use $s V_K(x+iy)$ at the image point as trial function for
the second row. On a strip of slope $s_j$ the two parts of
the integral scale by $s^3/s_j$ and $s s_j$. Consequently

$$
C(K')\le \max_j\{s^3/s_j,s s_j\}\,C(K).
$$

Apply the same argument in reverse. If the two initial positive
denominators have relative changes at most $\epsilon\le1/4$,
every descendant denominator has that property by addition.
Thus $(1+\epsilon)^{-2}\le s_j\le(1-\epsilon)^{-2}$. For
each tree the capacity changes by a relative $O(\epsilon)$
uniformly in the tree. Including a relative change in the
weight of the same size, adding the leaf costs and taking
minima gives the asserted estimate for $E$.

## The thin ends

For two entries at least $v$ with $v\le1$, transplant the
auxiliary mesh from $(1,1)$ with $\rho=L=1$ and $t=v^2/2$
in [L-MESH-TAIL](lem-mesh-tail.md). Every base length is at most
$v^{-2}$ times the corresponding length there. Thus both the
number of leaves and their total squared length are $O(v^{-2})$.
For $v\ge1$ a single leaf costs $O(1)$ at bounded weight.

Now let $0<u\le v\le1$. Follow $(u,v+ju)$ up to the first
second entry at least $u^{-1/3}$ as in
[D-CELL](def-cell-energy.md#integrating-the-cost). There are
$O(u^{-4/3})$ steps. The last leaf costs $O(1+u^{-4/3})$.
Using the preceding bound for each side branch, their total
cost is bounded by a constant times

$$
u^{-4/3}+\sum_{j\ge0}(v+ju)^{-2}
\le u^{-4/3}+v^{-2}+(uv)^{-1}.
$$

Subadditivity proves the second assertion. In particular at
the ends $\min(u,v)<\sigma\eta$ of $\mathcal T_\eta$ the
integral of $E$ is $O(\sigma+(\sigma\eta)^{2/3})$ for
$0<\eta\le1$, $0<\sigma\le1/2$. This uses the width $u$ of
the slice at $u<\sigma\eta$ and the symmetric slice at small $v$.
