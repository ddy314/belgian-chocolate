---
id: L-CELL-FIELD
status: proved
statement: "In an inverted wing at an interior vertex with p=q/R small and near-equal walls of half-width H near N, on a cell j≍K≲1/p the two normalized fields equal the flat height field of a surrounding run times j⁻²−π²/(24N²), up to relative error O(log⁶(2K)/K). This holds down to common arcs and for their normal derivatives, including mesh-bounded changes in the run."
requires: [L-FAN-MOMENTS, L-WALL-CENTER, L-FAN-SHIFT, L-CONTACT-COST, L-SHIELD, L-PERIODIC-ROW, L-RESPONSE, D-FLAT]
---

# The smooth factor seen by an entire unit cell

[Structure](main-structure.md) · [L-FAN-MOMENTS](lem-fan-moments.md) · [L-WALL-CENTER](lem-wall-center.md) · [L-FAN-SHIFT](lem-fan-shift.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-SHIELD](lem-shielding.md) · [L-PERIODIC-ROW](lem-periodic-row.md) · [L-RESPONSE](lem-boundary-response.md) · [D-FLAT](def-flat-capacity.md)

Use the signed inverted coordinate and either normalized field
in [L-FAN-MOMENTS](lem-fan-moments.md). The physical row has
the mesh bounds at scale $R$. For an interior vertex $v=a/q$,
put
$$
 p=q/R,\quad \beta=p/w(v)^{1/4},\quad
 N=(\pi^2/24)^{1/3}\beta^{-4/3},\qquad
 B=\pi^2/(24N^2).
$$
The absolute terminal coordinates $k_-,k_+$ have
$H=(k_-+k_+)/2=N+O(Np\log(2/p))$ and $d=(k_+-k_-)/2=O(1)$.
Take $p$ sufficiently small. We need no price optimality
in this lemma.

On either wing direct the horizontal coordinate outwards,
so a unit cell has positive starting position $j$.
This uses the reflection of the signed chart on the left.
The denominators in mesh units are $pj,p(j+1)$. Inside
this cell the Farey construction, in the inverted
coordinate, uses the ordinary unit grid tree. For
$j\asymp K$ with $K$ sufficiently large and $pK=t\le C_0$
put
$$
                  a_j=j^{-2}-B>0.
$$
Let $Y_{\mathcal R}$ be the flat height of a finite
run of these cells containing a fixed positive fraction
of $K$ positions on **each** side of $j$. The geometry
on that run must be exactly the same. Then in cell $j$,
above the graph up to height one, for the normalized
field $U$ with the walls in place, we have
$$
       U(z)=a_j Y_{\mathcal R}(z)
                     (1+O(\log^6(2K)/K)).                    \tag{1}
$$
The same comparisons hold for inward derivatives on the
open arcs. We prove the estimate uniformly under changes
of the trees in the run under the mesh bounds. In applying
them one can use initial mesh denominators $t,t$ instead
of $pj,p(j+1)$ on a comparable band, since every descendant
denominator is a positive linear combination of the two.

## A bound at large heights

In this paragraph use the signed chart $z=x+iy$. Write
$U_0$ for the normalized smooth field,
$U_e$ for the field after extending the terminal walls to
infinity with unsplit side cells. For an absolute large
$r_0$ and $r_0\le |z|\asymp K\le C_1/p$,
$$
   0\le U_0-U_e\ll K^{-2},\qquad
      U_0=\operatorname{Im}(-1/z)+O(y/K^3).                  \tag{2}
$$
For the second use the [smooth expansion](lem-fan-moments.md#the-coordinate-at-infinity).
In the original lengths multiplied by $R^2$, the test
distance to $v$ is $D=1/(p^2|z|)$. Disks centered at
distances not comparable to $D$ contribute a fraction
$$
     \ll \sum_{\ell}\ell^2/(D+d_\ell)^2\ll p
$$
by [the disk bound](lem-shielding.md#one-obstacle)
and [(3) of L-CONTACT-COST](lem-contact-cost.md#contacts-and-all-the-other-disks).
Here $d_\ell$ is the scaled distance to the midpoint.
The extended row has no incident leaves, and the
same estimates apply by summation. The ratio to the
test distance can for example be taken outside
$[1/8,8]$: a base with midpoint this much farther away
has length $o(d_\ell)$ by the determinant and the mesh
bound for $d_\ell\gg1/p$. Indeed its smaller denominator
is at least $1/(4p d_\ell)$, giving length
$O((p d_\ell)^{2/3})$. Much closer disks have length
at most $2d_\ell$. The remaining disks are under the
inverted graph of height at most one at comparable
positions, with smooth values $O(K^{-2})$. Stop there
first to get (2).

We also record, for fixed sufficiently large $r_0$, the
integral bound with $U$ extended by zero below the graph,
$$
   \int_{r_0<|z|<2r_0,\ y>0} |U_0-U|\, dx\,dy\ll p^2 .       \tag{3}
$$
Indeed $D\asymp p^{-2}$. Now the noncomparable distances
in the preceding sum cost $O(p^2)$ by the same dyadic
bound, also for the two actual terminal disks of squared
lengths $O(p^{-4/3})$. The squared lengths at comparable
distances sum to $O(p^{-2})$. On this patch the inverse
coordinate conversion from scaled lengths multiplies
distances by factors comparable to $p^2$. For each such
disk of scaled length $\ell$ and inverted reference
point $x_\ell$ the [single hit estimate](lem-shielding.md#one-obstacle)
therefore costs
$$
           O\left(y\,\frac{p^4\ell^2}{|z-x_\ell|^2}\right).
$$
The fraction without its numerator times $y$ has bounded
integral. The same bound covers points of the disk
using the smooth field there. This proves (3).

## Putting the walls into the smooth factor

In the half-strip $|\operatorname{Re}z-d|<H$ use the
regular correction
$$
 W(z)=\operatorname{Im}\left(-\frac1z+
     \frac{\omega\cos(\omega d)}
        {\sin(\omega(z-d))+\sin(\omega d)}\right),
                 \qquad \omega=\pi/(2H).
$$
The singularities at zero cancel. This function agrees
with $\operatorname{Im}(-1/z)$ on both walls and is zero
on the real bottom. Its size for $y\le1$ is $O(H^{-2})$
on the whole strip by scaling and reflection. Near the
origin, for $|z|\le C_1/p$,
$$
              W(z)=\omega^2 y/6+
                          O((1+|z|)^2 y/H^4).
$$
Expand the sine quotient after dividing its denominator by
$z$; the order-$\omega^2$ regular part before taking
imaginary parts is $(z-3d)/6$.
The field correction satisfies
$$
      |U_e-U-W|\ll H^{-2}+p/H\qquad(|z|\ge r_0)              \tag{4}
$$
in the common part of the chart inside the walls.
On the inner circle the bound for $U_e-U$ is $O(H^{-2})$
by the [two inner cuts argument](lem-wall-center.md#negative-powers-after-cutting-off-the-strip)
using just (2) for the smooth upper bound at large
distance. On the bottom use the estimate on $W$.
On the walls $U_e=\operatorname{Im}(-1/z)+O(H^{-2}+p/H)$.
Indeed use the exterior periodic coordinate and the
[negative coefficients](lem-fan-moments.md#two-radii-in-the-inverted-chart)
from the circle at $C_2/p$. The bounds $A_1=1+O(p)$,
$|A_j|\le C^j p^{2-j}$ for $j\ge2$ follow from (2)
alone and the bounded displacement, without the
sharper second coefficient in that lemma. At infinity
all fields decay. Comparison proves (4).

By (2),(4) we have throughout $|z|\asymp K$ above the
graph, including the whole upper semicircle where it
lies in the domain,
$$
 U(z)=y/(x^2+y^2)-By+O(K^{-2}).                              \tag{5}
$$
In fact $H^{-2}+p/H\ll p^2$, the displayed Taylor
error is $O(K^3/H^4)\ll K^{-2}$, and
$K|\omega^2/6-B|\ll Kp\log(2/p)/H^2\ll K^{-2}$.
The formula is unchanged after reflection.

## Down to one cell

On the directed wing let
$$
   L(z)=\frac{y}{x^2+y^2}-By-a_j y,\qquad
   D(z)=U(z)-a_j Y_{\mathcal R}(z)-L(z).
$$
Use a rectangle centered above the unit cell of half-width
and height $c_3 K$ for a small fixed $c_3$, above the
common graph. We have throughout
$$
 |D|\ll a_j,\qquad
 |L|\ll a_j y(|x-j|+y)/K.
$$
For the first use (5) and $0\le y-Y_{\mathcal R}\le1$.
On the bottom $D=-L$. Put $h_0=\log^2 K$, $l_0=\log^4 K$.
Starting on $y=h_0$, $|x-j|\le 2l_0$, the probability
of reaching the sides or top is $O(h_0/K)$ by the
half-disk estimate. The expected horizontal displacement
until exit is $O(h_0\log K)$: for displacement $r\ge h_0$
the probability is $O(h_0/r)$ by the same estimate.
The bottom height is at most one, so stopping $D$
gives $|D|\ll a_j(h_0\log K+l_0)/K$ at the starting point.
There $Y_{\mathcal R}\asymp h_0$. Adding back $L$ proves
(1) on this subrectangle top with $\log^4 K$ in the error.

To extend both inequalities to the bottom, apply the
[rectangle comparison](lem-fan-shift.md#propagating-the-inequality-through-a-region-of-inclusion)
in the same graph domain for both fields. More explicitly,
each one-sided difference with the established top error
is nonpositive at top and bottom, bounded above by
$C a_j y$ on both vertical sides since $U\le U_0$.
The sine barriers there cost at most $K^{-10} a_j y$
on $|x-j|\le l_0$. Choose two lines in this range
bracketing the required cell, through centers of disks
incident to unit grid endpoints. Their radii are
$\asymp t^{4/3}$ by (6) of [L-PERIODIC-ROW](lem-periodic-row.md),
and all neighboring heights are $O(t^{4/3})$.
For either field divided by its scale, $a_j$ or $1$,
the lower bound along such a line above a disk of
radius $r$ is $c_4(y-r)$. Indeed the top value is
$\gg h_0$; above a constant multiple of $r$ use the
rectangle with bottom at the maximal local height,
width comparable to $h_0$, and the horizontal cosine
times a hyperbolic sine. Then use a bounded Harnack
chain on scale $r$ and the disk tangent above that
bottom disk. For the two differences the annulus
of radii $r,2r$ improves the upper bound there to
$O(K^{-10}a_j(y-r))$ by the radial logarithm.
Absorb this by a further relative $O(K^{-10})$ in
the comparison and apply the maximum principle between
the lines. This gives (1), including the normal
derivatives by passage to the boundary.

## A cell replacement

Let $F=R^4 D$ denote the physical scaled fixed-tip loss,
with $D$ here the loss of [L-RESPONSE](lem-boundary-response.md).
For a single additional split in cell $j$ giving
$\Delta F,\Delta C$ in the physical and finite flat
run respectively, (1) yields
$$
 \Delta F=\lambda_j\Delta C\,(1+O(\log^6(2K)/K)),
          \qquad \lambda_j=\beta^{-4}a_j^2 .                \tag{6}
$$
For the finite flat run, the capacity drop is $1/\pi$
times the integral over the changed old arc of the
normal derivative of the old height times the new
height. This follows by Green's formula for the old
height and the change of height, using the first sine
coefficient at infinity as in (2) of L-PERIODIC-ROW.
The physical formula uses the old Green derivative
divided by $2\pi$ and the new payoff, by stopping at
the old arc. Undoing the two normalizations gives a
factor $R^4(2w(v))/q^4$, because the product of the
smooth slopes is $2w(v)$. This proves (6). When both
rows have the mesh bounds $|\Delta C|\ll t^4$ by the
single-disk estimate, and $\lambda_j\asymp t^{-4}$
on this band.
