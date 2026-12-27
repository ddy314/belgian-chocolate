---
id: T-FAN-ORDER
status: proved
statement: "For an optimal m-leaf tree take p=q/√m at any vertex of denominator q. Along either incident progression, the side trees cut off with other denominator r≥Cq are decreasing in split-set inclusion after reflection of the later tree, for an absolute C. In particular equal-count runs of length ≥3 there consist of a single symmetric tree."
requires: [D-BALANCE, L-FAN-POLARIZATION, T-OPTIMAL-MESH, L-CONTACT-COST, L-SHIELD]
---

# Exact order along the branches retaining a small denominator

[Structure](main-structure.md) · [D-BALANCE](def-balance.md) · [L-FAN-POLARIZATION](lem-fan-polarization.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-SHIELD](lem-shielding.md)

Put $R=\sqrt m$. At a reduced vertex $v=a/q$ of an optimal
$m$-leaf tree write $p=q/R$. Follow either incident branch
from the creation of $v$, using only the one side at a
global end. If the other denominator is $r$ and the branch
splits, it retains $v$, advances to $r+q$ and cuts off a side
tree $T_r$ with endpoint denominators $r,r+q$. Order all
these side trees using one consistent orientation. For a tree
$T$ write $T^*$ for its reflection, interchanging left and
right at every split.

There is an absolute $C$ such that whenever both side trees
occur,
$$
 Cq\le r<r'\quad\Longrightarrow\quad T_r\supseteq T_{r'}^*
                                                               \tag{1}
$$
in split sets. In particular their leaf counts are weakly
decreasing there. Two equal counts imply exact reflected
equality. Three equal counts force the common shape to be
symmetric by the three pair comparisons. All side trees in
any such run are therefore identical.

## The coordinate and the reflected change

We use $W(z,w)=1/(zw(z+w)^2)$ in denominators divided by
$R$, bounded above on leaves and below by a positive constant
on splits by [T-OPTIMAL-MESH](thm-optimal-mesh.md). It
suffices to prove (1) for
$$
 K=r/(pR)=r/q\longrightarrow\infty,\qquad
 t=r/R=pK\le C_0,\qquad r'\le 2r .
$$
Indeed if $r'/R$
exceeds a sufficiently large fixed $C_0$ the later tree is
a leaf by the split bound. For $r'>2r$ with $r/q$ large,
choose an odd number of advances to intermediate grid
locations, then to $r'$, each time multiplying the other
denominator by at most two. For instance advance from $r$
by steps of at most $\lfloor K\rfloor q$ and subdivide a
step into two if needed. Composing an odd number of reflected
inclusions gives (1). In the limiting case above $p\to0$.

In the logarithmic chart $\zeta$ of D-BALANCE put
$\xi=\zeta-v$ for the right branch, $\xi=v-\bar\zeta$ for
the left, and
$$
 z=x+iy=1/(q^2\bar\xi).
$$
The side intervals become unit intervals with successive
left endpoints $r/q$. Mediants inside one are the usual
subdivisions of a translated unit interval with initial
denominators $1,1$. In fact the two bounding columns have
absolute determinant one with the column of $v$, and the
position of a descendant with coefficients $i,j$ is the
average of the two initial positions with weights $i,j$.
The bounding arcs remain semicircles. For every fixed
$0<s<1/10$, the grid extends from before $sK/2$ to past
$6K$ for $K$ large. It starts at a ratio at most one and
ends at a ratio comparable to $p^{-4/3}$ by
[the mesh bounds](lem-contact-cost.md#optimizing-the-two-incident-lengths),
where $K=O(1/p)$. In this region the domain above the row
up to height $\kappa K$ for any sufficiently small fixed $\kappa>0$ is exactly the part in our chart,
with no other boundary. Indeed $|\xi|\ll_s1/(q^2K)$,
smaller than the distance $1/q$ to either global end
for interior $v$. At a global end we stay inside its
straightened quadrant above the positive ray.

Reflect about $x=M=(r/q+r'/q+1)/2$, preserving the unit grid.
Take the left cut $L=sK+O(1)$ and the paired right cut
$D=2M-L$, with the precise choice below. Put the union of
paired split sets on the left and the intersection on the
right, using reflection in these comparisons. For a cell
centered at $M$, keep its root status and apply the same rule
to the two children if split. These are legal trees. On every
pair the leaf count sum is preserved, and the open domains
are sorted exactly by union on the left and intersection
on the right. This follows recursively since a parent
semicircle dominates both child arcs everywhere. In the
bands $|x-L|,|x-D|\le sK/4$ around the respective cuts
the sorting makes no change if $s$ is small: corresponding
denominators on the left are at most $C_1 s$ times those
on the right, by positivity of column addition. Thus each
right split has a reflected weight above the left leaf
bound. This also forces every one of its ancestors, by
monotonicity of $W$. Inside the two cuts every paired
denominator ratio is bounded in terms of $s$, so the new
row satisfies both mesh bounds with constants depending
only on $s$. In particular we may cut in the **interior**
of cells in these bands. If (1) fails, the left domain
gains an open piece.

## Three fields above the row

Keep the old balancing tip. Use either one of the two
individual harmonic probabilities in the old domain, or
the positive Green function of the new domain with pole
at zero. Denote the field by $U$ and its value in the smooth
domain by $U_0$. At the points below, where $y\le x/4$,
the corresponding smooth functions have the following uniform
forms for $x$ comparable to $K$:
$$
 U_0=(1+o(1))\times
 \begin{cases}
 a_v\,y/[q^2(x^2+y^2)], & v\text{ interior},\\
 (2/\pi)\arctan(y/x), & v\text{ an end adjacent to this label},\\
 a\,xy/(x^2+y^2)^2, & v\text{ an end in all other cases}.
 \end{cases}                                                  \tag{2}
$$
Here $a_v$ is the positive smooth inward derivative in
$\xi$ at zero, while $a$ at an end is bounded above and
below by fixed positive constants. The relative errors
also tend to zero after differentiation in $x$ and
multiplication by $K$. To see this for interior $v$, reflect
at the bottom and use the positive harmonic expansion on a
half-disk of radius comparable to $1/q$. After factoring
out height, the relative error is $O(q|\xi|)$, with
derivative $O(q)$, by the positive half-disk Poisson kernel.
At the ends $q=1$, use the
[squared corner charts](lem-shielding.md#uniform-estimates-on-the-closed-arc)
at the smooth bottom, namely $\xi^2$ or
$(\xi/(1+\xi))^2$ up to reflection. The adjacent probability
is its angular part plus a regular vanishing term. The
remaining fields vanish on both sides and have positive
inward derivative in the squared chart. The power series
there yield (2) with the derivative bound. In particular
when $0<y\le x/4$ the leading terms are comparable to
$A(x)y$ with
$$
 A(x)=a_v/(q^2 x^2),\qquad x^{-1},\qquad a x^{-3}
$$
respectively, with absolute comparisons. At height
$Y=\kappa K$ throughout $sK/2\le x\le5K$,
$\partial_x U_0\le -c U_0/K$ when $\kappa<s/16$.

On this horizontal segment,
$$
 U/U_0=1+o(1),\qquad \partial_x(U-U_0)=o(U_0/K).              \tag{3}
$$
We give the details of the relative estimate so that it
also covers the *smaller* probability at a corner.
In the [single disk estimate](lem-shielding.md#one-obstacle)
one may take either individual probability at the points
in question. In its notation let $Z=f_h(\zeta)$, let $b$
be the global endpoint of the label and $u$ the disk
midpoint, $w=\min(u,1-u)$. For a disk of physical length
$\ell$, the individual smooth probability on it is
$O(\ell w/|u-b|^2)$ by the squared charts and the
half-plane Poisson formula. When $|u-b|\le2\ell$ use
boundedness and $\ell\le2w$, with $\ell$ small. At the
evaluation point the same probability is at least
$c|\operatorname{Im} Z|/|\zeta-b|^2$ by integrating on
the adjacent ray. In the proof of that single disk
estimate we may use
$$
 |Z-f_h(u)|\gg|\zeta-u|(w+|\zeta-u|),\qquad
 \frac{w|\zeta-b|}{|u-b|}\le w+|\zeta-u|.
$$
The first inequality follows from the same factorization
of the difference of squares for points near a common
end, and separation or regularity elsewhere. The second
uses $w\le |u-b|$. It follows that a disk costs at most a fraction
$C\ell^2/|\zeta-u|^2$ of the corresponding field. The
Green estimate already holds in L-SHIELD.

In scaled distances $R^2|\xi|\asymp_{s,\kappa} B=1/(pt)$
on this segment and its neighborhood of radius $cY$ in
$z$ coordinates, and the scaled height in the original
chart is $\gg_{s,\kappa} B$. Distances to disk midpoints
are bounded below by a constant times $B$ plus their
horizontal distance to $v$. The
[nonincident mass bound (3)](lem-contact-cost.md#contacts-and-all-the-other-disks)
gives total fractional cost $O_{s,\kappa}(p)$ by summing
over all scales. The incident disks cost
$O_{s,\kappa}(p^{-4/3}/B^2)=O_{s,\kappa}(p^{2/3}t^2)$.
This tends to zero, proving (3) also for the new row.
The derivative follows by the interior gradient estimate
on the indicated neighborhoods. Thus each actual field
is strictly decreasing along the top.

## Boundary order down to the two cuts

Choose the right cut within a unit interval at
$2M-sK+O(1)$, through the middle third of a leaf of
horizontal width $\gg \min(1,t^{4/3})$ there. Such a
leaf is obtained next to a unit endpoint, of scaled
denominator comparable to $t$. For small $t$ its scaled
width in the original coordinate is comparable to
$t^{-2/3}$ by both mesh bounds at that vertex. The
change to the $z$ coordinate multiplies this width by
a factor comparable to $t^2$. For $t$ bounded below,
use bounded depth by the split bound. Avoid the finitely
many positions making either cut an arc endpoint. The
height of the bottom at $D$ is therefore
$\gg_{C_0} t^{4/3}$. In $|x-L|\le Y$ all bottom heights
are at most $H_1=C_2(st)^{4/3}$, since all descendant
denominators there are $\gg st$ in scaled units, giving
length $O((st)^{-2/3})$ before the change of coordinates.
These two estimates use the **original** constants since
the sorting is trivial in both bands. In particular choose
$s$ small enough that the right height is at least $2H_1$.

On the left at height $Y$ throughout $|x-L|\le Y$,
(2) and (3) give $U\ge c A(L) Y$. For $H_1\le y\le Y$
compare in this rectangle with the harmonic function
$$
 c A(L)Y\cos\frac{\pi(x-L)}{2Y}\,
 \frac{\sinh(\pi(y-H_1)/(2Y))}{\sinh(\pi(Y-H_1)/(2Y))}.
$$
At $x=L$ this gives $U\gg A(L)y$ for $y\ge2H_1$.
On the right $U\le U_0\ll A(D)y$ by (2). The constants
in these comparisons are independent of small $s,\kappa$
once $K$ is large for these fixed choices. In all three
cases $A(L)/A(D)\gg1/s$. Choose $s$ sufficiently small,
then $\kappa<s/16$, then $K$ large. This proves the
vertical ordering, using zero extension below the right
bottom.

The hypotheses of [L-FAN-POLARIZATION](lem-fan-polarization.md)
now hold for each label. A violation of (1) would strictly
increase both probabilities at the old tip at the same
leaf count. [Balancing](def-balance.md#balance-and-comparison)
preserves the strict improvement. This contradiction
establishes (1).
