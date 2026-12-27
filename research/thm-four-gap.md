---
id: T-FOUR-GAP
status: proved
statement: "In T-FOUR-BLOCKS if AC and BD obey the two mesh bounds at √m then max(gAD,gBC)−min(gAC,gBD)≫m⁻⁷. In particular any two m-leaf trees within m⁻⁸ of the optimal squared height avoid the alternating balanced word (2) of that theorem, for all large m."
requires: [T-FOUR-BLOCKS, L-SPACED-TURNS, L-TURN-MONGE, L-CROSSING-GAP, T-OPTIMAL-MESH, T-TREE]
---

# A power bound for the four-block exchange

[Structure](main-structure.md) · [T-FOUR-BLOCKS](thm-four-blocks.md) · [L-SPACED-TURNS](lem-spaced-turns.md) · [L-TURN-MONGE](lem-turn-monge.md) · [L-CROSSING-GAP](lem-crossing-gap.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-TREE](thm-tree.md)

Use $A,B,C,D$, their four paths, $F,H,W,Z,J$ of
[T-FOUR-BLOCKS](thm-four-blocks.md), and assume both
mesh bounds at $\sqrt m$ on $AC,BD$. We will prove
$$
       \max(g_{AD},g_{BC})-\min(g_{AC},g_{BD})\gg m^{-7}.     \tag{1}
$$
Only the base size scale and the two mesh constants enter.
Write $S=\min(g_{AC},g_{BD})$, and $\epsilon>0$ for the
left side, already positive by T-FOUR-BLOCKS. We can
suppose $\epsilon\le m^{-6}$.

## The start and end of the contour

Use $F(a,b)=S$ again. Since
$F(0,1)\le S+\epsilon$, $F(1,0)\ge S$ and each full
step gains $\gg m^{-2}$ by [L-SPACED-TURNS](lem-spaced-turns.md),
the contour ends at some $(a_1,0)$. It starts on $b=1$
if $F(0,1)\le S$, otherwise on $a=0$ at $b=b_0<1$.
In this latter case it omits at most a piece of the last
$B$ step with $F$ gain at most $\epsilon$. Along the
contour $W=H-S$ has
$$
                   W_{\rm start}\ge -C\epsilon,\qquad
                   W_{\rm end}\le \epsilon.                  \tag{2}
$$
The end uses $H(1,0)=g_{AD}\le S+\epsilon$ and the start
on $b=1$ uses $H(0,1)=g_{BD}\ge S$.

To check the trimmed start use $H_b(0,b)\ll F_b(0,b)$
on open steps. Indeed at fixed $b$ start with $C,D$
both absent. Adding $C$ increases the derivative in $b$.
Adding $D$ alone increases it by at most a constant factor:
by (1) of [L-TURN-MONGE](lem-turn-monge.md) the log of
this factor is the integral of $K_{bd}g_d$ over the $D$
steps. By [the separated bounds](lem-spaced-turns.md#distance-and-number-of-steps)
the step integrals are $O(L_{ij}^{-2})$, summable with the
$B$ step $i$ fixed. Integrating in $b$ proves (2).

## The two portions of definite gain

The following uses only the old bank patches of
[L-CROSSING-GAP](lem-crossing-gap.md#mesh-bounds-and-a-partial-opening).
Take the **first** step in any one of the four paths,
opening from right to left on the old semicircle. Follow
the portion from horizontal position $0.510$ to $0.500$
in units of the base interval, with zero at its left end.

* During this portion a patch at $[0.495,0.496]$ of the old
  bank stays between this tip and any cut in an earlier
  group. Thus the separation in segment positions is
  $\gg m^{-3/2}$. Use the exit bound in that lemma and
  bounded Poisson density, with the same radial tip.
* Integrated over the portion, the positive differential
  from this coordinate alone is $\gg m^{-2}$ even while
  other coordinates move, provided the portion is traversed
  once. Use the patch at $[0.505,0.506]$ with the other
  forests closed, and the fact that the derivative in this
  coordinate only increases with any other opening. A
  further patch at $[0.491,0.492]$ gives another gain
  $\gg m^{-2}$ **after** the portion.

In particular the contour traverses this portion of the
first $B$ step, in the reverse direction. Denote that
subarc by $E$. From the second observation and
$J=H_b|b'(a)|$,
$$
                      \int_E J\,da\gg m^{-2}.                \tag{3}
$$

Fix a point on the contour in open $a,b$ steps. In the
right replacement at fixed $a,b$ of T-FOUR-BLOCKS, first
suppose $W\le\kappa m^{-2}$ with a sufficiently small
fixed $\kappa>0$. The equal-height part traverses the
indicated portion of the first $D$ step, since if $W>0$
the final trimming has gain just $W$. It can only trim the
last step by the full step bound, and the patch after the
portion still gains more than the trimming if the list
consists of that single step. For $W\le0$ it traverses
the whole $D$ list.

If also $a\in E$, the two tip separations for $A,B$
and $C,D$ on this portion are both $\gg m^{-3/2}$.
Apply (3) of L-TURN-MONGE inside the derivative of the
log ratio on the right replacement. On integrating
$g_d\,dd$ over the portion we get a factor $\gg m^{-2}$.
The equal-height part of the replacement therefore
increases the ratio's logarithm by $\gg m^{-5}$.
Outside $E$ we retain nonnegativity.

## Controlling the loss after the equal-height movement

In the remaining right replacement there is no loss for
$W\le0$. For $0<W\le\kappa m^{-2}$ only the **last**
$D$ step can still be incomplete and $C$ is closed.
Let $j$ be this last step, fixed independently of $a,b$.
Use (1) of L-SPACED-TURNS, with $i$ the current step of $B$.
Since the remaining gain is $W$, we obtain on this whole
range, including negative $W$,
$$
 Z\ge c_* m^{-5}\mathbf1_E-\Lambda_i W_+,\qquad
                    \Lambda_i=C_*m^2/L_{ij}^2.              \tag{4}
$$
Moreover
$$
                  \int\Lambda_i J\,da=O(1).                 \tag{5}
$$
Indeed on each $B$ step $\int J\,da\le\int H_b(1,b)\,db
\ll m^{-2}$. Use the other direction of the sum bound
of L-SPACED-TURNS with $j$ fixed. In particular (5)
does not grow with the number of changes.

As in the contour proof of T-FOUR-BLOCKS,
$$
 W'=J(e^Z-1)\ge c_*m^{-5}\mathbf1_E J-\Lambda_i J W_+ .
                                                               \tag{6}
$$
If $W$ ever reaches $\kappa m^{-2}$, use the last point at
that value, since the end is smaller by (2). Until the
end it stays positive and bounded below by
$\kappa m^{-2}\exp(-\int\Lambda_i J)$ by (6) and
continuity, contradicting (2),(5). Hence (6) holds on the
entire path. Its negative part estimate gives
$W\ge-C\epsilon$ throughout, by (2) and monotonicity
where $W<0$. Put $U=W+C\epsilon\ge W_+$. Multiply
$U'+\Lambda_i J U\ge c_*m^{-5}\mathbf1_E J$ by the
integrating factor and integrate, taking limits at step
ends as before. By (2),(3),(5) we have
$$
             (1+C)\epsilon\ge U_{\rm end}\gg m^{-7}.
$$
This proves (1).

For size-$m$ trees within $m^{-8}$ of the optimum in
$G=\alpha^2$, the [mesh argument](thm-optimal-mesh.md)
still applies as in L-CROSSING-GAP, and $g=\tfrac12\log G$
is Lipschitz on the range. If the difference word were
as in (2) of T-FOUR-BLOCKS, the two exchanged rows
would have the same size $m$. Formula (1) would make one
of them better than the [maximum](thm-tree.md) for large
$m$. Thus the four-block exclusion, and in particular
the noncrossing edge bound there for global competitors,
are valid in that entire neighborhood.
