---
id: L-ANGLE-ENVELOPES
status: proved
statement: "Let m≥10, d=m+2 and A>β=α₂ₘ be a tree height with log(A/β)≤τ≤1/500. For ancestor-closed lower and upper sets of vertices containing the tree between them, (3) bounds β times each signed change at an ear in T-PRUNED-ANGLES. Bounds below 12/25 in both directions at every possible ear exclude a primitive odd maximum."
requires: [T-PRUNED-ANGLES, T-TREE-FACTORS, T-SPLIT-INTERACTION, C-TWENTY, L-PHASE-HULL]
---

# Bounding many angle changes with one set of trees

[Structure](main-structure.md) · [T-PRUNED-ANGLES](thm-pruned-angles.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [C-TWENTY](con-twenty.md) · [L-PHASE-HULL](lem-phase-hull.md)

Use the split fractions as vertices, always including 0 and 1.
For closed sets $L_0\subseteq S\subseteq U_0$, we bound a
directional change for $S$ without knowing all its vertices.
Closure here requires including the two parents of each
mediant, recursively. Fix $\sigma=\pm1$ and use signed
positions $x=\sigma t$. Call a fraction **ahead** of a
vertex if its signed position is larger. Thus ahead means
a smaller fraction for $\sigma=1$, a larger one for
$\sigma=-1$.

## Which trees to solve

For a vertex $v$ present in $S$, its largest signed position
at tree balance occurs on the tree

$$
L_0\ \cup\ \operatorname{anc}(v)\
 \cup\ \{u\in U_0:u\text{ is ahead of }v\}, \tag{1}
$$

where the ancestors include $v$ itself. To minimize it,
interchange ahead and behind. Indeed adding a split ahead
of $v$ increases its signed position weakly, while adding
one behind decreases it weakly. To see the signs, traverse
the [one-cut path](thm-pruned-angles.md#the-full-one-cut-path)
backwards. On deletion, every surviving occurrence on the
side of $v$ moves away from the cut. At a vertex incident
to the triangle use the occurrences that survive there.
This argument only needs the one-cut motion between two
trees. It does not require that either tree win its size,
or that the whole path lie above $\beta$. The height bound
$T>9$ used for the signs holds for trees with at least two
leaves by [T-TREE-FACTORS](thm-tree-factors.md).
The very first split leaves both base endpoints fixed.

For closure of (1), an ancestor behind $v$ of a vertex
ahead of $v$ must be an ancestor of $v$. This follows by
the nested or disjoint interiors of the binary intervals,
since the interval of that ancestor contains $v$ in its
interior. One can remove unneeded vertices behind $v$
in reverse split order, then add the missing ones ahead
in split order. This proves the claim.

Write $a_i,b_i$ for lower and upper bounds on each possible
top position from this rule. They may come from a larger
range of trees. Fix an ear $E$, and denote its parents by
$B,D$ in the order $x_B<x_E<x_D$. Occurrence as an ear
requires $E\in U_0$ and no proper descendant in $L_0$.
Let $Z$ be an upper bound on the pruned position of $D$.
Use (1) at $D$ with $E$ removed. Its descendants lie between
$B,D$ and are absent from that tree.

Lower bounds $l_i$ on the three top positions $i=B,E,D$
can be $a_i$ or can use a smaller range. When $E$ is
required and all its proper descendants forbidden,
minimizing at $B$ by (1) with the direction reversed
minimizes all three at once. There are no other vertices
between $B,D$. Put $h=Z-l_D$.

## How fast the marks can move

Consider only the part of the deletion path down to $\beta$.
By [C-TWENTY](con-twenty.md), $T=\alpha^2>25$ there.
In the signed coordinate put $k=\sigma k_{\rm cut}$ and
$C=\sigma c$ with $|C|\ge1+\sqrt{1+T}>6$ by
[the bank estimate](thm-split-interaction.md#two-cuts).
For $x>k$ the velocity with respect to $-\log\alpha$ is

$$
V(x)=\frac{1-x^2}{x-k}\,H(x),\qquad
H(x)=\frac{T+k(T+Cx)/(C-x)}{1+T}.
$$

This is the [one-cut velocity](thm-pruned-angles.md#the-full-one-cut-path)
after division by $1+T$. Here $0.7<H(x)\le6/5$, using
$(T+|C|)/(|C|-1)\le(T+6)/5$. Also

$$
|H'(x)|\le\frac{T+C^2}{(1+T)(|C|-1)^2}<0.1 .
$$

The negative logarithmic derivative of $(1-x^2)/(x-k)$
is at least $1/(1-x)\ge1/2$ for $k<x<1$.
Hence $V$ is decreasing on this interval. The mark at $D$
stays ahead of $k$ and moves at most $h$ by the full deletion.
Every mark ahead of it moves by at most as much on the path
to $\beta$. The limiting statement follows by continuity.

For every surviving occurrence at $D$ or ahead of $D$
we may therefore charge the following amount for an increase,

$$
\begin{aligned}
e_i&=\min(1,b_i+h),\qquad r_i=\max(0,a_i,-e_i),\\
p_i&=\begin{cases}
0&\text{at the two fixed endpoints},\\
\min\{h,\,6\tau(1-r_i^2)/(5(a_i-Z))\}&a_i>Z,\\
h&\text{otherwise}.
\end{cases} \tag{2}
\end{aligned}
$$

Indeed on that path the position stays in $[a_i,e_i]$
and $k\le Z$. The second bound follows by integrating $V$
over an interval of length at most $\tau$. Other surviving
occurrences are behind the cut and have zero charge.

## The sum including the deleted triangle

For $X=K,L$ write $i_X$ for the vertex of that color in
the triangle $B,E,D$. For any other split $v$ let $j_X(v)$
be the vertex of color $X$ among $v$ and its two parents.
The bound for $\beta$ times the signed angle change is

$$
d\tau+\min_{X=K,L}
\left\{ Z-l_{i_X}+\sum_{v\in S\setminus\{0,1,E\}} p_{j_X(v)}\right\}.
\tag{3}
$$

In fact the extra entry of each color goes to the pruned
$D$ in the [unreduced list](thm-pruned-angles.md#which-direction).
The other entries are exactly the remaining triangle incidences
and the fixed endpoint corrections. The function
$\beta\arctan(x/\beta)$ has derivative at most one.
Changing scale from $A$ to $\beta$ at the original position
costs at most $\tau$ per entry after multiplication by $\beta$,
by differentiation in log height. The two signed angle changes
agree, so either color gives an upper bound.

One can sum all the possible charges in (3), omitting $E$
and its descendants, or take any upper bound on the sum over
allowed sets. Since $A>\beta>5$,

$$
\beta\arctan(1/A)>(1-\tau)\left(1-\frac1{3A^2}\right)>24/25 .
$$

If every bound is below $12/25$, [T-PRUNED-ANGLES](thm-pruned-angles.md)
places the whole list in the sector of [L-PHASE-HULL](lem-phase-hull.md).
This excludes an improvement as well as a primitive tie.
