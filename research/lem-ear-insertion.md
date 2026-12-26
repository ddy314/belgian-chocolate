---
id: L-EAR-INSERTION
status: proved
statement: "Adjoin one leaf by splitting a leaf of an optimal m-leaf tree, m≥4. For each orientation A to B of this edge there is a one-gap branch just above δ₂ₘ*, separating one occurrence from the enlarged B run. At its lower end that occurrence and the new vertex both cancel at A. The increase of log δ is quadratic in the separation from A when A is interior and linear when A is an endpoint."
requires: [T-TREE, T-TREE-FACTORS, D-FIBERS, L-VARIATION, L-SUPERLEVEL, T-SIMPLEX, L-ONE-GAP]
---

# Adding a leaf at a cancellation

[Structure](main-structure.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [D-FIBERS](def-three-fibers.md) · [L-VARIATION](lem-variation.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [T-SIMPLEX](thm-component-simplex.md) · [L-ONE-GAP](lem-one-gap.md)

Let $a,b$ be the segment positions of adjacent polygon vertices
$A,B$ of an optimal tree at cap $2m$. Choose either order.
The [new polygon](thm-tree-factors.md#the-rule) adds one to
both multiplicities and inserts a singleton $C$ of the third
color. Write $j$ for the **old** multiplicity at $A$ and
$\sigma=\operatorname{sign}(b-a)$. The new maps will have
the following order from $A$ toward $B$.

$$
A^{j+1},\quad C,\quad B_{\rm new},\quad B^{j_B}.
$$

The two $B$ positions are in the same run. All other marks
stay grouped. At the lower limit both $C$ and $B_{\rm new}$
are at $a$. In the three fiber polynomials the common factor
is exactly $t-a$.

## A regular parameter at degree loss

Let $P/R$ be the old positive map of degree $d-1=m+1$.
Start in degree $d$ with $((t-a)P,(t-a)R)$, retaining the
monic denominator. Prescribe the old real multiplicities,
increased by one at $A$, and the two nonreal one-points
$\pm i\alpha$, with $\alpha$ free. Keep both marked endpoints
fixed. For each of the other two colors the remaining root
near $a$ is simple. Prescribe

$$
b_{\rm new}-a_{\rm new}=\sigma h
$$

for the extra $B$ root and the enlarged $A$ position.

These equations with $h$ as parameter are nonsingular at
$h=0$. Indeed the list equations in degree $d$ have $d$
coefficients to match, $d-1$ interior positions including
the two extra roots, a positive scale and $\alpha$. The
distance gives one more equation. For variations $U,V$ of
the numerator and denominator, consider $W=UR-PV$ as in
[adding a degree](lem-variation.md#adding-one-degree).
Its degree is at most $2d-2$. In the kernel of the linearized
equations at fixed $h$ it is divisible by the old jet divisor
$B_0$ times $t-a$. At every old mark except $a$ use the
usual jet test. At $a$ write $W$ up to sign as
$\dot F_A F_B-F_A\dot F_B$, where $F_A,F_B$ denote the old
entries of those colors and dots are the variations of the
**new** entries. This uses the three linear forms on the
polynomial pair. Here $F_B(a)\ne0$ and $F_A$ has order $j$.

* For an interior $a$, $\dot F_A$ has order at least $j$
  by the enlarged multiplicity, giving the required order
  $j$ of $W$. This conclusion holds even when $h$ varies.
* At an endpoint $\dot F_A$ has order at least $j+1$.
  The homogeneous distance equation makes the extra $B$
  root stationary, hence $\dot F_B(a)=0$. This gives the
  required order $j+1$ of $W$.

Since $\deg B_0=2d-3$, $W$ is a constant multiple of
$(t-a)B_0$.

Consequently the rational variation $W/((t-a)R^2)$ is just
an old square-system variation. The
[nonreal velocity test](lem-variation.md#the-square-system)
forces $W=0$ and $\dot\alpha=0$. Hence
$(U,V)=\lambda(P,R)$ for a scalar $\lambda$. The two extra
simple roots both have velocity $-\lambda$. The enlarged
$A$ position has velocity $-\lambda/(j+1)$ if interior, by
comparing the first changing jet. At an endpoint its
position is fixed. In that case the jet of order $j$ of
the enlarged entry already forces $\lambda=0$.

For an interior $A$ the prescribed distance kills $\lambda$
as well. In either case all remaining velocities vanish by
the product lists. The implicit function theorem now applies.

## The order of the three new positions

Take $h>0$ small in the analytic solutions just obtained.
The old $B$ position remains near $b$. Change target by a
real fractional linear map sending the colors of $A,B,C$
to $0,\infty,1$ respectively. In a neighborhood of the old
$a$ the new map in this chart is

$$
D(t,h)\frac{(t-a_{\rm new})^{j+1}}{t-b_{\rm new}},
$$

where $D$ is real analytic and nonvanishing. At $h=0$ the
old chart is negative between $A$ and $B$, so
$D(a,0)\sigma^j<0$. The equation for $C$ gives

$$
t_C-b_{\rm new}
=D(a,0)(\sigma h)^{j+1}(1+o(1)).
$$

Indeed the implicit simple root is within $O(h)$ of $a$,
so first the difference is $O(h^{j+1})$ and then the
asymptotic follows. Thus $C$ is strictly between the
enlarged $A$ and $B_{\rm new}$. There is no common factor.
The only gap within runs is at $B$.

## Direction and size of the change

The old outside critical point $c_0>1$ continues to $c$
by simplicity. Near $a$ the new simple critical point $k$
satisfies

$$
k-b_{\rm new}=\sigma h/j+O(h^2)
$$

by logarithmic differentiation in the local chart. In fact
the equation after multiplication by
$(t-a_{\rm new})(t-b_{\rm new})$ has linear part
$(j+1)(t-b_{\rm new})-(t-a_{\rm new})$.
It puts $k$ between the two $B$ positions. These and the
critical multiplicities in the marked fibers exhaust the
degree count.

The [velocity formula](lem-one-gap.md#excluding-other-gaps)
is an algebraic identity for any such map with $c>1$,
regardless of its level. Apply it at $t=b_{\rm new}$.
Write $\alpha_0$ for the old one-point height. If $A$ is
interior, the earlier velocity calculation gives
$b_{\rm new}'(0)=\sigma(j+1)/j$. At an endpoint it is
$\sigma$ directly from the distance equation. Substitution
gives

$$
\frac{d\log\delta}{dh}\sim
\begin{cases}
\displaystyle
\frac{(j+1)(c_0-a)}{j^2(1-a^2)c_0(\alpha_0^2+a^2)}h,
& |a|<1,\\[6pt]
\displaystyle
\frac{c_0-a}{2j c_0(\alpha_0^2+1)},& |a|=1.
\end{cases}
$$

Both are positive for small $h>0$. This proves that the
ordered maps lie strictly above the preceding level, and
gives the two orders of increase upon integration.
By [L-SUPERLEVEL](lem-superlevel-tree.md) their tree is
the stated refinement. By [T-SIMPLEX](thm-component-simplex.md)
these maps occupy the unique axis of the indicated split
over that range of levels. Thus the cancellation locates
the limiting one-gap bound without solving at a singular
point of the lower level.
