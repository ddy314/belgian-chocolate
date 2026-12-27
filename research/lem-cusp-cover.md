---
id: L-CUSP-COVER
status: proved
statement: "For one m-leaf domain in the logarithmic cylinder (also the circular limit with m set to one) and integer P≥2²⁰(m+1), all cusps and the slit tip can be truncated at harmonic cost below 2^(−10P) from height 100P². The remaining cylinder up to height 200P² has a polynomial-size dyadic cover with bounded harmonic continuation on every enlarged square, separately on the two slit banks."
requires: [D-BALANCE, L-CYLINDER, L-EVALUATE]
---

# A polynomial cover of a single tree domain

[Fixed orders](main-fixed-order.md) · [D-BALANCE](def-balance.md) · [L-CYLINDER](lem-cylinder-grid.md) · [L-EVALUATE](lem-harmonic-evaluation.md)

Work in the [cylinder](lem-cylinder-grid.md#grid-and-constraints)
of horizontal period two, with $m$ lower leaves, one upper arc
and a slit at $x=0$ of height $H\in[2^{-16},4]$. Here $H$ is
dyadic of at most $P$ bits. Give each open bottom arc constant
data in $[0,1]$, and likewise each bank of the slit.
Let $U$ be the bounded harmonic solution. Set

$$
B=2^{16}P,\qquad K=P^2,\qquad Y=200K .
$$

Our aim is accuracy exponential in $P$ with cost polynomial
in $P$. We may use small squares at very small heights, as
long as their number there is controlled.

## Truncating the ends

At a vertex $v$ where arcs of lengths $l,r$ meet take
$L=\min(l,r)$. At zero treat each side of the slit separately,
taking $L$ to be the smaller of $H$ and the incident arc length
on that side. In each case discard the part of the domain with
$|x-v|\le L/B$ and $y\le L/B$ on the specified side or sides.
Also discard the disk of radius $2^{-100P}$ about $iH$.
Truncate the whole cylinder at the horizontal line $y=Y$.

From height $Y/2$ the probability of hitting any of the discarded
ends before exiting the original domain is less than $2^{-10P}$.
For the slit tip this follows from the
[cut-disk estimate](lem-harmonic-evaluation.md#a-uniform-range-and-modulus-for-the-tip).
In the log coordinate use radius $2^{-18}$ and the downward
cut. Additional absorbing arcs can only decrease the probability.
Explicitly the proof there bounds the probability by
$10\sqrt{2^{-100P}/2^{-18}}$.

At a vertex use $w=-1/(\zeta-v)$. Above height $4/L$ in $w$
the channel is exactly a vertical strip of width at most $2/L$.
The semicircles become vertical lines at $1/l$ and $-1/r$.
At a slit bank one line is at zero. This description holds
throughout that height range since $|\zeta-v|< L/4$ there,
away from the other endpoints. A point in the discarded
part has $|x-v|\le 2y^2/L$ by the arc equation, hence
$\operatorname{Im}w\ge B/(2L)$. A first entry from outside
must pass the level $B/(4L)$. Before hitting a side, the
chance of reaching either $B/(8L)$ or $B/(2L)$ from that
level is at most $8\exp(-B/16)$. For instance use the rectangle
of half-height $B/(8L)$ and the harmonic majorant

$$
\frac{\cos(L X)\cosh(L Z)}{\cos(1)\cosh(B/8)}
$$

with $X,Z$ measured from the strip center and the initial
level. The bound for leaving that rectangle through a horizontal
side already suffices. Summing over at most $m+2$ channels
and adding the tip estimate proves the claim.

Every base length is at least $2^{-2m}$ since denominators
at most double at each split. Every remaining point therefore
has $y\ge2^{-2m-16}/(2B)$. Indeed at a smaller height the
nearer endpoint of its base is within $2y^2/l\le y$ for
base length $l$, putting it in a discarded end.

## Local clearance

Use the scale function

$$
d(\zeta)=\min(1,y,|\zeta-iH|),\qquad J=2^{160}P^4,
$$

taking periodic distance to the tip. It is $1$-Lipschitz.
About a retained point $z$ the disk of radius
$R=2^{60}d(z)/J$ sees at most one physical boundary on the
relevant side of the slit. Here we disregard the artificial
boundaries of the truncation, since the true function extends
across them. We justify this geometric assertion.

At a meeting with an arc the base length is at least $y$
where $y=\operatorname{Im} z$, since the height of the meeting
exceeds $y/2$. Two different arcs met by the disk must have
adjacent bases. For disjoint nonadjacent bases of lengths
$l,r$ and gap $a$, the cross ratio gives

$$
\frac{a(l+r+a)}{lr}\ge1.
$$

Indeed after clearing the four denominators this quotient
is the product of the positive integer determinants of the
two inner and the two outer endpoint columns. The determinants
of the bases are one. This includes the upper arc and translates
on the periodic cover. Thus $a\ge\min(l,r)/3$, impossible
since $a\le2R$.

If the bases share a vertex $v$ then $|x-v|\le R$ and
$y^2/4\le2R\min(l,r)$ by the two arc equations. This forces
$y<L/B$ and $|x-v|<L/B$ at a vertex other than zero.
At zero a vertical slit separates the sides if $y<H-R$.
If the disk meets the slit and an arc on the same side,
that arc must end at zero. In fact any other such base is
at least its own length from zero by the denominator formula.
The arc equation gives $y^2/4\le2R l$ with $l\le1$.
It follows that $y<2^{-16}/B$ and $y<l/B$.
This again puts the point in the discarded channel on its
own side. The two-arc case at zero with $y\ge H-R$ is
excluded by the same inequalities and $H\ge2^{-16}$.
A disk crossing the straight part of the slit can be used
on either side separately. The other side is ignored in
the reflection on that bank. No such disk contains the tip.

## Dyadic squares

Start with unit squares up to height $Y$, in the periodic
cover. Visit only squares whose interiors meet the open retained
region. Bisect both dimensions until the side length $s$ satisfies

$$
s\le d(c)/J
$$

at the center $c$. Use a closed core square and an open support
of half-side $2s$ about the same center. At any point in this
support $d$ is between $Js/2$ and $4Js$ by the test and the
parent's failure, using the Lipschitz bound. The sides of
meeting supports thus differ by at most a factor eight.
All sides are at least $2^{-150P}$ by the truncation bounds.
The closed cores cover the closure of the open retained region.

When a support crosses the slit split the supported part
into two sides, keeping those meeting the open retained region.
Allow separate descriptions on the two sides. The clearance
argument at any such point applies to a disk about the square
center of radius $2^{50}s$, including the margin for reflection.
If the slit only meets the enlargement, use the side containing
the support. Thus on each supported part $U$ agrees with a
harmonic function on this full disk of absolute value at most
two. For a straight boundary subtract its constant datum and
reflect oddly. For an arc use circle inversion and odd reflection.
The circle's radius is at least half the local height when
encountered. Inversion of the portion just across it moves
points at most five times the enlargement radius, well inside
the clearance margin. If the support itself misses the
physical boundary but the disk reaches it, the same continuation
applies. Extensions belonging to two patches used at a common
interior point agree throughout the intersection of the two
extension disks by harmonic uniqueness on an open overlap.

## Counting and producing the cover

For clarity, at height scale $a$ with $a/2\le y\le 2a$ the
horizontal projection of the allowed set has length $O(a)$
per base interval and at most two pieces per base. Indeed if
the base is longer than $8a$, only distances at most
$8a^2/l$ from its ends are possible. Otherwise use its whole
length. Thus at any dyadic side $s$ with $Js<1/8$, the
squares meeting retained points with $d$ controlled by height
occupy at most $O((m+1)J^2)$ places by the same argument on
a fixed-factor larger height range. Those with $d$ controlled
by distance to the tip occupy $O(J^2)$ places near that tip.
For the largest scales the crude bound $O(YJ^2)$ suffices.
There are at most $150P+1$ levels. Counting also rejected
children multiplies this bound by at most a constant, apart
from the $2Y$ initial squares. In particular a generous bound
on the number of supports is $2^{500}P^{16}$, using the
scale comparisons above. Enumeration never visits a full
uniform grid at the smallest scale.

The operations are polynomial in $P$. All comparisons defining
the subdivision use rationals and square roots. Intersection
of the open region with one or two supports can be checked by
a vertical sweep over circle and line arcs. Split the horizontal
axis at endpoints, extrema in $x$ and pairwise intersections
of these curves. Coincident pieces need only be kept once.
On each open strip the order of graphs is fixed, so one test
of the vertical intervals suffices. The critical abscissas
are rational or quadratic algebraic numbers of polynomial
bit size. Comparisons and a separating dyadic sample between
distinct abscissas take polynomial bit cost by squaring or
isolation of constant-degree roots. The same construction
recovers the portions of physical boundary in each support.
It suffices to test all physical pieces on the pertinent side,
even if part of a piece was cut off artificially.

## The circular lower boundary

For the circular limit take $m=1$ in the size bounds. The
lower arc becomes the straight interval $[0,1]$ on $y=0$.
Keep the channel cutoff on the upper side of the slit at
zero and the tip disk. Instead of any other channels, discard
disks of radius $2^{-100P}$ at zero and one. These two disks
cost at most $2000\cdot2^{-100P}$ in total probability by
exponentiation and the [unit disk bound](lem-harmonic-evaluation.md#two-geometric-bounds).
For starts at height $Y/2$ the same bound with this slack
follows by Harnack in the disk of radius $1/2$ for the unit
disk hitting probabilities.

In the definition of $d$ replace $y$ by the distance to
$\{0,1\}$ with periodic translates. The new scale is still
$1$-Lipschitz and at least $2^{-100P}$ on the retained set.
If a disk of radius $R=2^{60}d/J$ meets the straight bottom
and another boundary, then $y\le R$ and its horizontal
coordinate is within $R$ of an endpoint, impossible by the
definition of $d$. If it meets both the upper arc and the slit
on the upper side, then $|x|\le R$ and $d\le y+R$. Thus
$R\le 2^{61}y/J$, and the same arc equation as before forces
the point into the discarded channel. All extensions used
above are consequently still available. For the upper circle
the inversion estimate now follows simply from its fixed
radius $1/2$. The small scales are confined to neighborhoods
of three points, at most $O(J^2)$ squares per scale for each.
This proves the same size and error bounds.
