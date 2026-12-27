---
id: L-TREE-GERMS
status: proved
statement: "Move the conjugate one-points in a tree of degree d≥3 to x±iy with |x|≤1 and retain the three boundary markings. Its height y=Y_P(x) is analytic. The monodromy of the rational map is S_d. Two different trees of degree d have height functions with order of contact at most (d−1)²+1 at any such x."
requires: [L-TURN-DISTORTION, D-BALANCE, T-TREE, T-TREE-FACTORS, L-VARIATION, T-SIMPLEX, L-EVALUATE, L-SPLIT-UPPER, L-TREE-CONDITION]
---

# What the height as a function of the center determines

[Structure](main-structure.md) · [L-TURN-DISTORTION](lem-turn-distortion.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-VARIATION](lem-variation.md) · [T-SIMPLEX](thm-component-simplex.md) · [L-EVALUATE](lem-harmonic-evaluation.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [L-TREE-CONDITION](lem-tree-conditioning.md)

Consider the tree domain with its usual three boundary markings
$\infty,-1,1$, allowing the slit tip to move. Use the
[construction by reflection](thm-tree.md#from-a-tree-to-a-rational-map)
without imposing balance. At the point over the center of the disk
in the lower half-plane write $x-iy$, with $y>0$. The original
problem uses **only $x=0$**. In this node the order of contact
means the vanishing order of the difference of the two analytic
height functions.

## The marked family

For fixed $x\in(-1,1)$ solve

$$
(1-x)\cot(\pi A_P(h))=(1+x)\cot(\pi B_P(h)).
$$

The left side decreases and the right side increases strictly
in $h$ by [D-BALANCE](def-balance.md). As the slit shrinks
$B\to0$, whereas as it reaches the center $B\to1$ and
$A\to0$. The limiting $A$ at the short end is positive and
less than one since both outer arcs have positive measure.
Thus the solution exists uniquely. Since $A+B<1$, both
cotangents there are positive. Set

$$
y=Y_P(x)=(1+x)\tan(\pi A)=(1-x)\tan(\pi B).
$$

These equations are the two Poisson ray probabilities.
At least one of $A,B$ is at least the balanced $s(P)$
and one at most $s(P)$, so

$$
(1-|x|)\alpha(P)\le y\le(1+|x|)\alpha(P).
$$

By [T-TREE-FACTORS](thm-tree-factors.md) and the
[uniform height bound](lem-split-upper.md#an-effective-range)
we have $y<2^{15}$. For the lower bound use the two-leaf
domain at the same tip. Formula (2) and the inclusion of
[L-TURN-DISTORTION](lem-turn-distortion.md#the-two-leaf-coordinate)
give $y\ge y_0\ge2$. The two probabilities are greater
than $1/4$, hence $2^{-12}\le h\le1-2^{-12}$ by the
[endpoint tests](lem-harmonic-evaluation.md#a-uniform-range-and-modulus-for-the-tip).

Write $f_x$ for the resulting rational function and $c$ for
its extra critical point. The upper bank has at most half
the bank measure by [Green function comparison](thm-component-simplex.md#the-outside-critical-point).
From the point $x-iy$ this gives
$c\ge1+\sqrt{(1-x)^2+y^2}>3$. There is also an absolute
upper bound on $c$: the upper bank has measure bounded below
by its measure in the one-leaf domain at the same tip, uniformly
positive on the compact tip range. Its measure is
$\arctan(y/(c-x))/\pi$. The critical value $v=f_x(c)$ lies
in a fixed compact subinterval of $(0,1)$, since the tip moves
on a compact part of the open radius in the fixed central
triangle chart. These bounds are independent of the tree.

Include $x=\pm1$ by continuity. For example as $x\to1$
the compact bounds force $B\to1/2$, specifying a unique
tip by strict monotonicity, and $y\to 2\tan(\pi A)$ there.
At $x=-1$ interchange the two rays. At these endpoints
the height is still at least two, and $c\ge5$ throughout
by the same two-leaf comparison. The argument for analytic
local coordinates below works there too. In formulas for
the height at endpoints use only the nonsingular ray
formula, or the sum of the two cotangents.

## A transposition generating the whole monodromy

Take the base value in the open upper half-plane and choose
the sheet of the upper central triangle in T-TREE. Use loops
round $0,v,1$ along disjoint tails in that half-plane, so the
three loops generate the fundamental group off $0,v,1,\infty$.
The loops about zero and one both fix the chosen sheet. Its
corresponding vertices are the simple points $\infty,x-iy$.
The loop about $v$ is a transposition moving this sheet,
since its boundary contains the simple turn at $c$.
There is no other ramification over $v$.

Make a graph on the sheets from this transposition and
**all** its conjugates in the monodromy group. The group
permutes the components. The component of our sheet is
preserved by each of the three generators, so it contains
every sheet by transitivity. The transpositions on the edges
of a connected graph generate the entire symmetric group.
This proves the assertion even for highly repetitive trees.

It follows that the closure $C_f$ of the ordered pairs of
different points in the same fiber of $f=f_x$ is irreducible.
Indeed over the punctured sphere it is a connected unramified
cover by transitivity on ordered distinct pairs. In homogeneous
coordinates on $\mathbb P^1\times\mathbb P^1$ its equation
is the determinant of two evaluations of the numerator and
denominator, divided by the diagonal determinant. Its bidegree
is $(d-1,d-1)$ and over a regular value the pairs are simple.
There are no vertical or horizontal components.

For a second tree at the same $x$ with the same $y$, if
$C_f=C_g$ then $g$ is constant on regular fibers of $f$.
It factors through $f$ by a meromorphic map of the sphere:
use local inverses and extend at branch values by continuity
to the sphere, or by the local power coordinates. The equal
degrees force a fractional linear map. The three values at
$\infty,-1,x-iy$ force the identity. The tree is recovered
by the [ordered marking rule](thm-tree-factors.md).
Consequently for different trees the divided determinant for
$g$, restricted to the normalization of $C_f$, has at most
$2(d-1)^2$ zeros with multiplicities. To see the count directly,
each projection has degree $d-1$. Divide the section by
$(d-1)$st powers of a linear form in each coordinate and
count the poles of the resulting meromorphic function, taking
the two forms to avoid its zeros.


## The velocity and the critical involution

The family is analytic. Before specifying the nonreal pair
the [marked jets](lem-variation.md#local-constraints) give
one free dimension. In it the inverse velocity is

$$
-\frac{\partial_x f_x(t)}{f_x'(t)}
     =b(x)\frac{t^2-1}{t-c(x)} .
$$

Indeed it has the two endpoint zeros, growth at most linear
and only the simple turn as a possible pole. With $z=x+iy$
we have

$$
1+iY_P'(x)=b(x)\frac{z^2-1}{z-c(x)}. \tag{1}
$$

The real part of $(z^2-1)/(z-c)$ is positive, with numerator
$(x-c)(x^2-1)+(x+c)y^2$ over $|z-c|^2$. Thus the real part
of the upper one-point is a local coordinate by the implicit
function theorem. The maps depend continuously on the tip
by exit probabilities of the marked arcs as in T-TREE,
so these local coordinates describe the specified family.
Conversely $Y_P,Y_P'$ determine $b,c$ analytically. For
$D=(1+iY_P')/(z^2-1)$ use
$1/D=(z-c)/b$, whose imaginary part is $y/b$.

Fix $x_0$, set $c_0=c(x_0)$, and consider the characteristics

$$
\frac{dX}{dt}=\frac{t-c(X)}{b(X)(t^2-1)},\qquad X(t_0)=x_0.
\tag{2}
$$

The function $f_X(t)$ is constant along them by the velocity
formula, including at $c_0$ by analyticity. Near $t_0=c_0$
let $\sigma(t_0)$ be the value of $X$ where the characteristic
meets $t=c(X)$. The intersection is transverse since at the
central point $dX/dt=0$. We have

$$
\begin{aligned}
\sigma(t_0)&=x_0-
 \frac{(t_0-c_0)^2}{2b(x_0)(c_0^2-1)}+O((t_0-c_0)^3),\\
f_{x_0}(t_0)&=v(\sigma(t_0)),\qquad v(x)=f_x(c(x)).
\end{aligned}
$$

The expansion follows by integrating (2). Moreover
$v'=-b(c^2-1)f_x''(c)\ne0$. Thus the nontrivial local
involution $\iota_f$ exchanging the two preimages near $c_0$
is exactly the involution exchanging the two arguments of
$\sigma$ with the same value. This recovers it from the
height function alone.

## A finite contact bound

Suppose $Y_P-Y_Q$ vanishes to order at least $r+1$ at $x_0$,
$r\ge1$. In (1) the functions $b,c$ agree through order $r-1$.
In (2) put $h=t_0-c_0$. Between $t_0$ and the intersection,
$X-x_0=O(h^2)$ on a $t$-range of length $O(|h|)$.
The two right sides therefore differ at the same argument by
$O(h^{2r})$. Integration and the local Lipschitz bound give
$X_P-X_Q=O(h^{2r+1})$. The two terminal $t$ parameters differ
by $O(h^{2r})$ by transversality, and $X'=O(h)$, proving
$\sigma_P-\sigma_Q=O(h^{2r+1})$. These estimates hold for
complex $h$ as well, by integration along straight segments
in the same small disk.

On the branch $(t,\iota_f(t))$ the function
$g(t)-g(\iota_f(t))$ therefore vanishes to order
at least $2r+1$ by the formula with $v_Q$. Division by the
diagonal removes one order since $\iota_f'(c_0)=-1$.
Thus $2r\le2(d-1)^2$ for distinct trees, as claimed.
In particular only finitely many centers in this compact
interval give any tie at a fixed degree. This does not
preclude an isolated tie at the prescribed center zero.
