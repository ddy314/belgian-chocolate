---
id: T-ONE-CROSSING
status: proved
statement: "Let P,Q be incomparable trees. Suppose every mediant in P outside Q is to the right of every mediant in Q outside P. Then on −1<x<1 their center-dependent heights cross at most once. At any equality c(P)<c(Q) for the two radial turns and Y'_P(x)>Y'_Q(x). This includes every pair of distinct single splits of the same tree."
requires: [L-TURN-DISTORTION, L-TREE-GERMS, T-SPLIT-INTERACTION, T-TREE, D-BALANCE, L-VARIATION]
---

# A single crossing for changes on opposite sides

[Structure](main-structure.md) · [L-TURN-DISTORTION](lem-turn-distortion.md) · [L-TREE-GERMS](lem-tree-germs.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-TREE](thm-tree.md) · [D-BALANCE](def-balance.md) · [L-VARIATION](lem-variation.md)

A split is identified by its mediant in $(0,1)$.
For a tree $P$ put $Z=x+iY_P(x)$ at the disk center as in
[L-TREE-GERMS](lem-tree-germs.md#the-marked-family).
We use the whole interval $-1<x<1$.
Call $P$ the right change and $Q$ the left change when
each has at least one split absent from the other, and all
the mediants in $P\setminus Q$ are greater than all those
in $Q\setminus P$. Split sets are meant in all set operations.
The sizes may differ.

We show that every zero of $Y_P-Y_Q$ on this interval
has strictly positive derivative. In particular there is
at most one zero. A comparison at zero is still needed to
locate a crossing relative to the original center.

## Varying the center

The equations
$$
 (1-x)\cot(\pi A)=(1+x)\cot(\pi B),\qquad
 y=(1+x)\tan(\pi A)=(1-x)\tan(\pi B)
$$
have a unique positive solution for the tip and height
at every fixed $-1<x<1$. Indeed the two sides of the first
equation move strictly in opposite directions and have
opposite ordering at the two ends of the range of tips.
Both cotangents at the solution are positive since $A+B<1$.
These arguments work for full and partial attachments using
[the same stopping argument](thm-split-interaction.md#two-cuts)
and imply continuity throughout. At fixed $x$, $y$ increases
strictly as a partial attachment opens since both $A,B$
increase strictly at fixed radial tip. The ray formulas
justify this assertion also when one probability at a
trial tip exceeds $1/2$, by comparing each to its prescribed
value at the old height.

For a fixed tree, the velocity field of the inverse
in [L-TREE-GERMS](lem-tree-germs.md) is a real multiple of
$(t^2-1)/(t-c)$. Its real part at $Z=x+iy$ is nonzero
for a nonzero multiple because
$$
 B_*=(c-x)(1-x^2)+(c+x)y^2>0.
$$
The same jet proof gives analyticity on the whole interval.
In particular for either tree
$$
 Y'(x)=\frac{y(x^2+y^2+1-2cx)}{B_*}.
$$
At fixed $x,y$ the derivative of the right side with respect
to $c$ is
$$
 -\frac{y\big((1-x^2)^2+2(1+x^2)y^2+y^4\big)}{B_*^2}<0.    \tag{1}
$$

## A path at a common height

Let $I=P\cap Q$. Each leaf of $I$ is further split on
at most one side, otherwise it would already be split in $I$.
The right and left changes therefore take place under two
disjoint groups of leaves, ordered in the indicated way.
Both trees contain the two-leaf tree, hence so does $I$.

List the extra splits on either side in parent-first order.
Within each unit step interpolate by the two-cut construction
of [T-SPLIT-INTERACTION](thm-split-interaction.md), one cut
at a time on each side. Use the left endpoint in partition
order as the start of each cut. The parameters increase from
deletion to full attachment. Use the two lists as the
coordinates in a rectangle of possible changes. The tip
is chosen to keep $x$ fixed.

Suppose $Y_P(x)=Y_Q(x)=y$. By strict monotonicity in
each variable the constant-height set $y$ in the rectangle
is a single continuous path from $Q$ to $P$, opening on
the right and closing on the left. Indeed for every fixed
right parameter the values at the two ends of the left
range bracket $y$. The left parameter is a strictly
decreasing continuous function of the right parameter.
It meets each integer grid line at most once.
The radial turn $c$ is continuous along this path by
the Poisson formula for the measure of the upper bank.
At a closing triangle this also follows from the same
shrinking-neighborhood argument as for the two probabilities.

In each open square use the two cut values as smooth
coordinates, with $x$ fixed and $y$ free.
The [rank argument](thm-split-interaction.md#two-cuts)
applies since $B_*>0$. In detail, before imposing $x$
there are three real dimensions by
[the local constraints](lem-variation.md#local-constraints).
A stationary cut value removes its pole in the inverse
velocity. Fixing both values leaves only multiples of
$(t^2-1)/(t-c)$, none nonzero preserving $x$. Each partial
derivative of $y$ in an opening direction is positive.
It cannot vanish since the velocity with one cut fixed
would have at most two poles, growth at most linear at
infinity and four zeros $\pm1,Z,\bar Z$. Thus the path
is smooth within each open square.

## The transport of the radial turn

In increasing real $t$ order the two cut tips are $k<l$.
The right change in partition order comes first in $t$,
so the cut at $k$ opens and that at $l$ closes.
For a positive parametrization along the path the velocity
field is
$$
 V(t)=-\frac{\dot f(t)}{f'(t)}
  =K\,\frac{(t^2-1)((t-x)^2+y^2)}
                {(t-c)(t-k)(t-l)},\qquad K>0.               \tag{2}
$$
Indeed the four zeros and three simple poles determine its
form. In the chart in which the old side goes from zero to
positive infinity, its value at a cut tip is a local
maximum along the two banks. The residue is minus the
velocity of the cut value divided by the negative second
derivative there. Thus an opening gives negative residue,
as does (2) at $k$.

Differentiate $f'(c)=0$ using $\dot f=-V f'$.
As in T-SPLIT-INTERACTION the result is the constant Laurent
coefficient of $V$ at $c$ plus $D$ times the residue, where
$D=f'''(c)/(2 f''(c))$. Consequently
$$
 \frac{\dot c}{\operatorname{Res}_c V}
  = D+\frac{2c}{c^2-1}+\frac{2(c-x)}{(c-x)^2+y^2}
       -\frac1{c-k}-\frac1{c-l}<-\frac1{8(c-1)}.            \tag{3}
$$
For the inequality use $k,l>-1$ followed by
[(1) of L-TURN-DISTORTION](lem-turn-distortion.md).
The residue at $c$ is positive. Integrating on compact
subarcs and using continuity at their ends gives
$c(P)<c(Q)$ at the common height.

Formula (1) gives $Y'_P(x)>Y'_Q(x)$ there. A function
cannot have two zeros both crossed from negative to positive
if all its zeros are crossed in that direction, proving the
claim.

In particular, among all the children of a fixed tree,
as the center increases the position of a best single
split can only move to the right, with the whole possible
tie set at an earlier center lying weakly to the left of
the one at a later center. This statement concerns variation
of the **center** at fixed parent. It does not require a
nested chain of winners as the leaf count increases.
