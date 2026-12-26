---
id: T-SPLIT-INTERACTION
status: proved
statement: "On finite ancestor-closed sets of Farey splits, log α and α² are strictly supermodular. That is, G(S∪T)+G(S∩T)>G(S)+G(T) for incomparable sets, with α=tan(πs) at the separately balanced slit for each set. In particular each admissible split gains strictly more after any other admissible splits."
requires: [D-BALANCE, T-TREE, T-TREE-FACTORS, L-VARIATION, T-SIMPLEX]
---

# A split gains more on a finer tree

[Structure](main-structure.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-VARIATION](lem-variation.md) · [T-SIMPLEX](thm-component-simplex.md)

Identify a partition with the set of intervals already split.
We first compare two distinct leaves of one partition. The
position of the balancing slit will vary throughout the comparison.

## Two cuts

Attach the two triangles of the proposed splits as in
[T-TREE](thm-tree.md#reflecting-the-lower-sides). On each old
side cut from its left endpoint in partition order to a variable
tip on that side. Use the absolute value $\xi$ of the value map
at the tip in a real Möbius chart sending the initial and final
values on the side to zero and infinity. Thus $0$ means full
attachment and $\infty$ means deletion of the new triangle.
The cuts have different initial vertices even for adjacent leaves.

The argument of [D-BALANCE](def-balance.md#balance-and-comparison)
gives a unique balancing radial slit for each point of the closed
parameter square $[0,\infty]^2$. At a fixed radial slit both
measures increase strictly when a cut is shortened. Indeed a path
can cross at the newly opened part and reach either target with
positive probability. Moving a tip affects the events only for
paths reaching a shrinking neighborhood of it before exit. This
also works for deletion, taking the component of zero at the limit.
Continuity at a fixed radial tip and strict bracketing on its two
sides give continuity of the balanced tip and the common measure.
The initial partition has at least two leaves. Thus throughout,
by [T-TREE-FACTORS](thm-tree-factors.md#why-there-is-exactly-one-solution-above-the-cutoff),

$$
\alpha=\tan(\pi s)>3,\qquad T=\alpha^2>9.
$$

In the open square use the boundary normalization of
[T-TREE](thm-tree.md#from-a-tree-to-a-rational-map), following
both banks of each cut along the lower boundary. In particular
at a cut starting at the radial attachment the copy incident on
the lower central triangle still corresponds to $1$. These
are simply connected domains with a finite number of analytic
sides and tips. The boundary correspondence is in prime ends,
with the two sides of a cut distinct. Reflection gives a
rational map $f$ of the doubly refined degree. The sectors
at the ends of cuts are counted separately. Both endpoints
of the segment are marked, the nonreal one-points are
$\pm i\alpha$, and the only critical points outside the fibers
are the three simple turns at the tips. This follows directly
from local conformality on the open triangles and across each
glued side, and the quadratic local form at a slit tip.

Write $c>1$ for the radial turn and $k,y\in(-1,1)$ for the
two other turns. The Green function comparison of
[T-SIMPLEX](thm-component-simplex.md#the-outside-critical-point)
applies since both open central triangles are present and
the upper one is the whole upper part. Here the right endpoint
is fixed, giving the sharper bound

$$
\arctan(\alpha/c)\le\tfrac12\arctan\alpha,\qquad
c\ge 1+\sqrt{1+T}>4. \tag{1}
$$

The maps vary continuously in the open square. Indeed the
boundary positions are determined by cumulative harmonic
measures at zero and the half-plane Poisson kernel. The same
shrinking-neighborhood argument gives continuity for each
marked arc, including individual banks. The real fiber
positions determine the monic denominator and the numerator
up to scale, which is fixed at $i\alpha$.

For smoothness use the [jets](lem-variation.md#local-constraints).
With three turns and two fixed endpoints the dimension before
the nonreal conditions is three. The nonreal conditions have
rank two, leaving dimension two with $\alpha$ variable.
The velocity field $-\dot f/f'$ is $O(t)$ at infinity, vanishes
at the endpoints and takes value $i\dot\alpha$ at $i\alpha$.
Its only possible poles are simple ones at the turns.
A stationary critical value removes the corresponding pole.
With both cut values stationary the field would be a real
multiple of $(1-t^2)/(c-t)$. Its value at $i\alpha$ forces it
to vanish. Thus the two cut values are smooth coordinates by
the inverse function theorem and continuity just proved.

## A bound at the radial turn

Let $w(t)$ be the developing map from the lower half-plane,
$-h$ the radial tip and $u(t)=\sqrt{w(t)+h}$ with positive
real part. Then $u$ is univalent in the plane cut along
$(-\infty,1]$. In fact reflection across $(1,\infty)$ puts
the upper half-plane in the left half-plane, and the two
banks map injectively to opposite imaginary intervals. The
square root removes the turn at $c$. Since $f$ is a locally
conformal function of $w$ at the tip, expansion gives

$$
D=\frac{f'''(c)}{2f''(c)}=\frac{3u''(c)}{2u'(c)},\qquad
-\frac3{c-1}\le D\le0. \tag{2}
$$

For the bound compose $u$ with
$t=1+(c-1)((1+z)/(1-z))^2$ and normalize to $g(z)=z+a_2z^2+\cdots$.
Then $a_2=2+2(c-1)u''(c)/u'(c)$ is real and $|a_2|\le2$.
For completeness, $F(z)=\sqrt{g(z^2)}$ with $F'(0)=1$ is odd
and univalent by injectivity of $g$. The univalent exterior
function $1/F(1/z)=z+\sum_{n\ge1} b_n z^{-n}$ has $b_1=-a_2/2$.
Integrating $\bar w\,dw/(2i)$ on the image of $|z|=R>1$
gives nonnegative enclosed area
$\pi(R^2-\sum n|b_n|^2R^{-2n})$. Let $R$ decrease to one.

## Differentiating one gain

Put $r=-\log(\alpha/\sqrt{1+T})$, $b_j=\partial r/\partial\xi_j$
for $j=k,y$, with indices naming cuts. Hold $\xi_y$ fixed
and differentiate in $r$. This is a valid parameter since
a stationary $r$ would give four zeros of the field with
at most two simple poles and growth at most linear. Strict
monotonicity thus gives $b_k,b_y>0$. We have $T_r=-2T(1+T)$
and by interpolation at $\pm1,\pm i\alpha$ the field is

$$
F_k(t)=-f_r/f'=
\frac{(1-t^2)[T(c+k-t)+ckt]}{(c-t)(t-k)},\qquad
H(k)=\operatorname{Res}_k F_k=\frac{c(1-k^2)(T+k^2)}{c-k}.
$$

With $g_y$ the chart for the other cut, taking the residue
when that cut varies gives
$b_y=1/(H(y)|(g_y\circ f)''(y)|)$. In the current variation,
$y_r=F_k(y)$ and
$\partial_r\log |(g_y\circ f)''(y)|=-2F_k'(y)$ by
differentiating the transport equation twice. At $c$, the
derivative of $f'(c)=0$ gives the constant Laurent coefficient
of $F_k$ plus $D$ times its residue. Thus

$$
\begin{aligned}
c_r&=\frac{c A}{(c-k)^2}+D\frac{k(T+c^2)(c^2-1)}{c-k},\\
A&=T(1-c^2+2ck-2k^2)+2c^3k-3c^2k^2+k^2.
\end{aligned}
$$

Put $B=T(c+k-y)+cky$. Since $\partial_r\log\alpha=-(1+T)$,
substitution gives

$$
\begin{aligned}
\frac{\partial_{\xi_k}\partial_{\xi_y}\log\alpha}{(1+T)b_k b_y}
&=2T-2F_k'(y)+\partial_r\log H(y)\\
&=\frac{2yB+2T(1-y^2)}{(c-y)(y-k)}
 +\frac{(1-y^2)B(2c-3y+k)}{(c-y)^2(y-k)^2}
 -\frac{yc_r}{c(c-y)}. \tag{3}
\end{aligned}
$$

## Sign and integration

Check both ends of (2) by affinity. Multiply (3) by
$(c-y)^2(c-k)^2(y-k)^2$ at $D=0$ and by the same factor
times $c$ at $D=-3/(c-1)$. The resulting polynomials are

$$
\begin{aligned}
N_0={}&(c-k)^2\big[(2yB+2T(1-y^2))(c-y)(y-k)
              +(1-y^2)B(2c-3y+k)\big]\\
      &-yA(c-y)(y-k)^2,\\
N_1={}&cN_0+3ky(T+c^2)(c+1)(c-k)(c-y)(k-y)^2 .
\end{aligned}
$$

The plus sign in $N_1$ comes from the product of $-yc_r$
in (3) with the negative endpoint of (2).
Here is the coefficient check. In $N_e$ replace $k^i$ by
$(u-1)^i(u+1)^{4-i}$, and likewise $y^j$ with variable $v$.
This clears positive denominators at $u=(1+k)/(1-k)>0$ and
$v=(1+y)/(1-y)>0$. Expand $c=4+b$ and $T=9+w$. For rows
and columns of degrees zero through four in $u,v$, the
least coefficient over powers $b^0,\ldots,b^{4+e}$ at
$w^0$ is respectively

$$
\begin{pmatrix}
0&40&104&104&40\\40&240&432&336&104\\104&432&656&432&104\\
104&336&432&240&40\\40&104&104&40&0
\end{pmatrix},\quad
\begin{pmatrix}
0&40&116&104&28\\40&216&432&360&104\\116&432&632&432&116\\
104&360&432&216&40\\28&104&116&40&0
\end{pmatrix}.
$$

For $w^1$ both give

$$
\begin{pmatrix}
0&4&12&12&4\\4&24&48&40&12\\12&48&72&48&12\\
12&40&48&24&4\\4&12&12&4&0
\end{pmatrix}.
$$

For instance the multiplier for output degree $l$ from input
degree $i$ is $\sum_a(-1)^{i-a}\binom ia\binom{4-i}{l-a}$.
These two substitutions and the binomial theorem suffice
for the tables. The [exact replay](../scripts/check_split.py) also checks
the cleared expressions against direct differentiation of
the velocity and residue on a rational interpolation grid.
Both polynomials are strictly positive by (1).

Integrating (3) gives a positive rectangular difference for
$\log\alpha$. Exhaust the open square by compact rectangles.
Their differences are increasing and the four corner values
converge by continuity. Thus the gain of a full split increases
strictly after a second split. The same holds for $\alpha^2$
by strict increase of height and convexity of $x\mapsto e^{2x}$.

For incomparable sets, insert the splits of $S\setminus T$ in
parent-first order starting once at $S\cap T$ and once at $T$.
The second insertion gains strictly more at each step, by
applying the two-split comparison successively to the additional
splits of $T$. Summation proves the statement.

## A bound from any chain

For any parent-first listing of a finite tree let $P_j$ contain
the first $j$ splits and $a_j=G(P_j)-G(P_{j-1})$. For every
ancestor-closed subset $S$ of this tree,

$$
G(S)\le G(\varnothing)+\sum_{j:\,\text{split }j\in S}a_j .
$$

Indeed insert its own splits in the same order and compare
each increment with that at the full prefix. The inequality
is strict unless $S$ is a prefix. This gives an upper bound
on competitors along any chain, including chains with a step
that is [suboptimal](fail-greedy.md).
