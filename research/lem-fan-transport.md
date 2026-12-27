---
id: L-FAN-TRANSPORT
status: proved
statement: "Use the price list and time in L-ARM-VARIATION, Q=⌊R^(ν/(2+ν))⌋, 4/9<ν<1/2, n=Q², h=n²/N and 3ν−1<b<s<1/2. Divide time into windows of length n². At each fixed interior vertex with q≍Q, in all but o(1) of the fraction of windows, each split boundary on an inverted wing moves from J to (p₀/p)^(1/4)J+O(h Z^s R/q) throughout the window when Z^b≪Jq/R≪1. Here p₀,p are the initial and current scaled leaf prices."
requires: [L-ARM-VARIATION, T-FAN-ORDER, T-FAN-INTERLACE, L-FAN-SHIFT, L-FAN-WINDOW, L-CONTACT-COST, L-PRICE-TRANSFER, L-PAIR-CHANGES]
---

# Motion of the side trees over a short price range

[Structure](main-structure.md) · [L-ARM-VARIATION](lem-arm-variation.md) · [T-FAN-ORDER](thm-fan-order.md) · [T-FAN-INTERLACE](thm-fan-interlace.md) · [L-FAN-SHIFT](lem-fan-shift.md) · [L-FAN-WINDOW](lem-fan-window.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-PAIR-CHANGES](lem-pair-changes.md)

Use the nested list of [L-ARM-VARIATION](lem-arm-variation.md)
with the same fixed $R=\sqrt M$ and scaled prices $p$. Set
$$
 4/9<\nu<1/2,\quad Q=\lfloor R^{\nu/(2+\nu)}\rfloor,\quad
 Z=Q/R,\quad N=Z^{-4/3},\quad n=Q^2\asymp Z^{-\nu},
$$
$$
 L=n^2,\quad h=L/N\asymp Z^a,\quad
 a=4/3-2\nu,\qquad 3\nu-1<b<s<1/2 .
$$
In particular $a+s<1$. Take $v$ in a fixed compact subinterval
of $(0,1)$ with $Q\le q\le 2Q$, $z=q/R$. Use the two inverted
grids of [T-FAN-ORDER](thm-fan-order.md#the-coordinate-and-the-reflected-change),
each in increasing order of $j=r/q$. The unit cell at $j$
has a side tree with the usual two letters for its two
children in **this** order.

Divide the whole time interval into consecutive windows of
length $L$, dropping an incomplete last one. Include in each
window the first grid entry at or just beyond its right end
so every transition starting in the window is covered.
All but $o(N/L)$ windows have the following property,
uniformly in $v$, with the exceptional set allowed to depend
on $v$. Let $P$ be the first row of a window and $Q'$ any
row of it, at prices $p_0,p$. Put
$$
             \rho=(p_0/p)^{1/4}=1+O(h),\qquad W_*=Z^s/z .
$$
On either wing and throughout $c Z^b\le zj\le C$ for any
fixed $0<c<C$, we have
$$
 P_{j_-}\supseteq Q'_j\supseteq P_{j_+},\qquad
 j_\pm=j/\rho\pm C_1 h W_*+O(1),                            \tag{1}
$$
rounding outwards on the grid. The constants can depend on
$c,C$. In particular a specified split label present up to
$J$ in $P$ is present up to $\rho J+O(hW_*)$ in $Q'$
when its boundary is in the band. Indeed the split sets in
each row are decreasing with $j$ by
[T-FAN-INTERLACE](thm-fan-interlace.md#applications-at-one-price).
All these grids extend well past the indicated positions.
Here $hW_*\to\infty$ and $W_*=o(j)$.

## Windows with little change far from the vertex

A split is called exterior if it does not retain $v$ as an
endpoint. Count just the changes on our list. For each such
split let $d$ be the distance of its base midpoint to $v$,
in units of $R^{-2}$. Any changed base satisfies both weight
bounds up to constants, so its smaller scaled denominator
is bounded above. The determinant bound gives $d\gg1/z$.
These changes are confined to initial leaves not incident
to $v$. Indeed any new interval cut off by an incident
step has both scaled denominators $\asymp z^{-1/3}$ so
is unsplit. In a changing initial leaf of scaled length
$l$ the number of changes is $O(l^2)$ by
[the leaf estimate](lem-fan-window.md#changes-near-the-base-vertex).
Their midpoint distances are comparable to the initial one:
the smaller denominator $u$ of that leaf gives distance
$\gg1/(zu)$ to its indicated endpoint, and $l\ll u^{-2/3}$.
By [(3) of L-CONTACT-COST](lem-contact-cost.md#contacts-and-all-the-other-disks),
on the **whole list**
$$
 \sum d^{-2}\ll Z,\qquad
 \sum_{d\ge c_2 Z^{-1-b}}d^{-2}\ll Z^{1+b}.                 \tag{2}
$$
Use any sufficiently small fixed $c_2>0$. In the second
bound the tail of the second term of (3) costs
$O(Z^{2+2b/3})$.

Fix $\epsilon>0$ sufficiently small. Exclude windows where
either sum over changes of the window exceeds the corresponding
right hand power in (2) times $h Z^{-\epsilon}$.
There are $O(Z^\epsilon/h)$ exclusions by nesting. On every
window the two incident coordinates move by $O(Nh)$, by
[(1) of L-ARM-VARIATION](lem-arm-variation.md) since
$Z\log(2/Z)=o(h)$. We use these conditions throughout.

## A local comparison inside a larger band

We give the price comparison precisely, since the required
relative error is smaller than the price change. Let $A,B$
be the two rows in either order and $\rho_{AB}=(p_A/p_B)^{1/4}$.
Take a grid position $K$, $t=zK$ in the indicated band
or a fixed enlargement. Translate cell $x+T$ of $B$ back
to cell $x$ of $A$. Here $T$ is a signed integer with
$$
             |T|\ll hK,\qquad
            1+T/K\ge\rho_{AB}+C_3 h W/K,
               \qquad W_*\le W\le c_3 K.                    \tag{3}
$$
We will take the constant $C_3$ sufficiently large, with
$c_3$ sufficiently small that $C_3 c_3\le1$.
We only need $|T|\le C_4 hK$ for an absolute fixed $C_4$
covering the rounded shifts used below, independent of $C_3$.

In the band $K/2\le x\le 3K/2$ index the leaves $i$ of
$A$ refined in the translated $B$, of masses $n_i$ and
midpoints $x_i$ in scaled **original** distance as in
[L-FAN-SHIFT](lem-fan-shift.md). For any subset $S$ of
these indices in cells $|x-K|\le W$, we claim
$$
 \frac{hW}K\sum_{i\in S} n_i\ll M^{-12}+
        \sum_{i\in S,\ l\notin S}\frac{n_i n_l}{|x_i-x_l|^2}.
                                                               \tag{4}
$$
The second sum uses the **whole** comparison band, not
just the narrow region. In all such formulas one may
adjust the two band edges by one unit to use whole cells.


### Keeping the smooth part of the translated difference

Use either the weighted payoff or the Green function at
the fixed circular tip. Write $U_A,U_B,U_0$ for the two
fields and the common smooth one. In the inverted coordinate
$\xi=x+iy$ write $A_0>0$ for the smooth size of $U_0/y$
at $K$. On $|x-K|\le 2K/5$ at height $Y=K/(C_5\log K)$
we have
$$
 U_A(\xi)-U_B(\xi+T)
   \ge U_0(\xi)-U_0(\xi+T)-o(hZ^s) A_0Y .                   \tag{5}
$$
Indeed the all-disk bound in
[L-FAN-SHIFT](lem-fan-shift.md#comparing-the-two-fields-at-a-small-height)
is $O(Z^{2/3}\log^2 K)$ relative to the smooth size, also
on a $Y/4$ neighborhood. The interior derivative estimate
therefore costs $O(h Z^{2/3}\log^3 K)$ for translating the
error of one row. At identical points use the single-leaf
bound (3) there, whose proof uses just the mesh bounds.
The nonincident changes cost $O(h Z^{1-\epsilon}\log^2 K)$
by the window condition. The incident ones cost
$O(Nh z^2 t^2\log^2 K)$. This proves (5). In addition
$U_B(\xi+T)/U_0(\xi+T)=1+O(Z^{2/3}\log^2 K)$.

Pass to any refinement $A^+$ of $A$ and coarsening $B^-$
of $B$ under uniform mesh bounds such that the first domain
contains the translated second one throughout the band.
Put
$$
 r=(1+T/K)^2,\qquad
 H(\xi)=U_0(\xi)-r U_0(\xi+T),\qquad
 V(\xi)=U_{B^-}(\xi+T).
$$
On top, monotonicity, (5) and $|r-1|\ll h$ give
$$
 D(\xi):=U_{A^+}(\xi)-rV(\xi)-H(\xi)\ge -o(hZ^s)A_0Y.
$$
For $0<y\le Y$ in the same horizontal range,
$$
 |H(\xi)|\ll A_0 y\,h\,(1+|x-K|+y)/K.                      \tag{6}
$$
In fact after factoring $y$, the smooth field is a constant
times $(x^2+y^2)^{-1}$ with relative error $O(1/K)$
and $x$ derivative of that error $O(K^{-2})$ by the
[reflected expansion](thm-fan-order.md#three-fields-above-the-row).
For the main term the ratio is exactly $r$ at $(K,0)$
after factoring $y$, and its first derivatives have size
$O(h/K)$.

At height $Y'=W/(C_6\log K)$ on $|x-K|\le 3W$, we obtain
$$
                  D(\xi)\ge -o(hW/K) A_0 Y'.                \tag{7}
$$
To verify this, stop in the part of the translated smaller
domain under the top and between the two vertical sides
at $K\pm 2K/5$. The top probability is at most $Y'/Y$,
by the height martingale. The negative part on the vertical
sides is $O(A_0 y)$, whose contribution is
$O(A_0 Y' K^{-10})$ by the exponential rectangle barriers
of L-FAN-SHIFT, choosing $C_5$ large. At the bottom the
negative part is at most $|H|$ since $V=0$. The graph has
height at most $1$ in unit cells. Starting at $(x,Y')$
the probability of horizontal travel by $d\ge Y'$ before
hitting the real axis is $O(Y'/d)$, by the half-disk
Poisson estimate on a half-disk of radius $d$ centered at
$x$ (use the trivial bound for $d<2Y'$). Thus the expected
absolute displacement up to this stop is $O(Y'\log K)$.
By (6) the bottom costs
$$
 O(A_0h(W+Y'\log K)/K)=o(A_0Y' hW/K).
$$
This proves (7).

On that lower top $V\asymp A_0Y'$ by the mesh bounds:
one may start on the higher top where the estimate holds
by the all-disk bound, compare above the horizontal line
of height one, and use the same barriers at the sides.
Equations (6),(7) now give
$$
 U_{A^+}(\xi)\ge (r-C_7 h W/K) V(\xi)
$$
there, with $C_7$ independent of $C_3$. Apply the
[downward propagation](lem-fan-shift.md#propagating-the-inequality-through-a-region-of-inclusion)
inside this smaller rectangle. Choose the two vertical
lines through disk centers between distances $3W/2$ and
$2W$ from $K$, with radii comparable to $t^{4/3}$,
as in that argument. The exponential barrier now gives
$O(K^{-10})$ relative error on the lines by choosing
$C_6$ large, including at their lower endpoints by the
annulus comparison. Thus the displayed inequality holds
with $C_7+1$ on the tested cells down to the boundary,
and also for the inward derivatives at common zero arcs.
The two barrier constants can first be fixed with
$C_6\ge C_5$, independently of $c_3,C_3$.

In the [two retests](lem-fan-shift.md#retests-at-the-two-rows)
use the rest of the indexed leaves as the extra refinement
on the first row. This supplies the required inclusions
over the full band. The gain multiplier for scaled
fixed-tip loss is at least $(r-(C_7+1)hW/K)^2$ by using
the comparison once for each field. By (3) it exceeds
$p_A/p_B$ by $\gg h W/K$ for $C_3$ large. The two price
bounds have terms $p_A\sum_S n_i,p_B\sum_S n_i$, errors
$O(M^{-12})+O(R^{-2}\sum_S n_i)$ by
[L-PRICE-TRANSFER](lem-price-transfer.md#a-difference-estimate).
Removing the extra refinement costs at most the pair sum
by [L-PAIR-CHANGES](lem-pair-changes.md#pairs-of-changes).
As $R^{-2}=o(h Z^s)$ this proves (4).


## Successively narrower comparisons

First, for a sufficiently large fixed $C_8$,
$$
               A_K\supseteq B_{K+\lceil C_8 hK\rceil}         \tag{8}
$$
in both orders. Indeed take $W=c_3 K$ in (4), averaging
two cuts over the outer quarters of the tested region.
As in [(2),(3) of T-FAN-INTERLACE](thm-fan-interlace.md#first-use-a-longer-translation),
this bounds the missing mass in the middle half by
$$
 O(M^{-12}/h)+O(\log K/(hK))\ \text{ times the full band mass},
$$
where only the second summand multiplies the mass.
We can iterate on the full band by a bounded cover at each
step, keeping $T=\lceil C_8 hK\rceil$ fixed. To order the
constants, $hK\gg Z^{-(1-a-b)}$ throughout, and the final
trivial mass bound is $O(K t^{-2})=O(Z^{-1-b})$.
Choose a fixed number $r_0>(2+b)/(1-a-b)$ of iterations.
All centers needed are between $3^{-r_0}K$ and $3^{r_0}K$.
Choose $C_8$ to ensure (3) for them using $C_3 c_3\le1$,
then allow this finite range of $|T|/(hK)$ when choosing
$C_4$, then $C_3,c_3$. The resulting mass is $o(1)$,
hence zero. This gives (8). Both here and below one can
first work on sufficiently enlarged fixed bands to absorb
the finitely many changes of range.

Choose $\ell>0$ so small that
$$
       6\ell<3a-2s,\qquad \ell<1-2s,\qquad \ell<a .
$$
All three right hand sides are positive. Starting at $W_0=c_3 K$, take
$$
 W_r(K)=\max(W_*,Z^\ell W_{r-1}(K))
$$
until $W_*$ is reached, in a bounded number of steps. We
prove for each $r$ in both orders that
$$
             A_K\supseteq B_{\lceil \rho_{AB}K+C_r h W_r(K)\rceil_j}.
                                                               \tag{9}
$$
The ceiling is to the common grid. In (9) $C_r$ denotes
an error constant for the iteration, with the initial one
large by (8) and all subsequent ones equal to the fixed
constant in (3). The monotone side order allows outward
rounding. One may use $W_*$ for further steps whenever
it has already been reached at some centers.

Use (4) with $W=W_r(K)$ and the shift in (9), $r\ge1$.
For any $W\le u\le K$ the mass of missing splits on
$|x-K|\le u$ inside the comparison band is
$$
                \ll t^{-2} h\big(u+W_{r-1}(K)\big).           \tag{10}
$$
For $D$ a sufficiently large integer of order
$h(u+W_{r-1}(K))$ we have
$$
                B_{x+T}\subseteq A_{x-D}.
$$
This follows from (9) at $x-D$ at the preceding step,
since $|T-(\rho_{AB}-1)x|\ll h(u+W_r(K))$ and
$W_{r-1}(x-D)\asymp W_{r-1}(K)$. Thus the missing counts
are bounded by $\#A_{x-D}-\#A_x$. Sum by telescoping
and use the $O(t^{-2})$ [cell count](lem-fan-window.md).
The integer rounding is harmless since $hW_*\to\infty$.

In each outer quarter of the tested region choose a cut
in scaled original distance so every radius $d>0$ about
the cut has missing mass at most
$$
                D_0 d,\qquad D_0=C_9 h Z^{-\ell}.
$$
For $d\ll Wt^{-2}$ in the immediate neighborhood this
uses (10) with $u=O(W)$ and the
[interval covering argument](thm-fan-interlace.md#a-sparse-set-of-defects-for-translation-by-one).
The possible cut range has length $\asymp W t^{-2}$ and
$W_{r-1}(K)\le Z^{-\ell}W$. For larger radii use (10)
directly, since distances in the band are comparable to
inverted distances multiplied by $t^{-2}$. For radii past
the full band use its total mass.

When $t\ge Z^{(a-2\ell)/2}$ we can additionally require
each cut to have no indexed midpoint within distance
$c_{10}W$ in scaled original units. Indeed a split label
is missing on a single interval of the translated grid,
by the two monotone orders. In $|x-K|\le 2W$ this interval
has length $O(h Z^{-\ell} W)$: the containment
$B_{x+T}\subseteq A_{x-D}$ in (10) means that a missing
label must be within $D$ steps beyond its last position
on the first row. There are $O(t^{-2})$ relevant labels.
Delete these intervals enlarged on both sides by
$c_{11} Wt^2$ unit positions and a fixed number of cells.
The removed fraction in the cut ranges is
$O(h Z^{-\ell}t^{-2}+c_{11}+1/(Wt^2))$.
Here $h Z^{-\ell}t^{-2}\ll Z^\ell$ and $Wt^2\to\infty$
since $a+s<1$. Take $c_{11}$ sufficiently small, and the
constant in the preceding covering argument sufficiently
large. Both requirements can therefore hold at once.

Test every indexed leaf with midpoint between the cuts.
For each such midpoint the sum of $n_l/|x_i-x_l|^2$
on the other side of either cut is $O(D_0^2)$ by dyadic
summation, starting at distance $1/D_0$ from the cut.
When $t<Z^{(a-2\ell)/2}$ this is $o(h W/K)$ since
$$
        D_0^2 K/(hW)\ll h Z^{-2\ell-s} t
                        \ll Z^{3a/2-3\ell-s}=o(1).
$$
For larger $t$ the extra gap instead gives $O(D_0/W)$,
also $o(h W/K)$ since $Z^{-\ell}K/W^2\ll Z^{1-2s-\ell}$.
Thus (4) gives zero missing mass between the cuts.
This proves (9). In the last step use
both orders and invert the change of center, increasing
the fixed error constant to allow both roundings.
This proves (1).
