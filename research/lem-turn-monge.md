---
id: L-TURN-MONGE
status: proved
statement: "At balanced partial openings let g=log α. The normalized mixed derivative gᵢⱼ/(gᵢgⱼ) is the same symmetric rational kernel K evaluated at the two turns. On −1<k<l<1 it satisfies Kₖ>0, Kₗ<0, Kₖₗ<0. The last inequality is uniform away from zero in magnitude and applies to any common state of up to four cuts."
requires: [T-SPLIT-INTERACTION, L-VARIATION, T-SIMPLEX, D-BALANCE, T-TREE, L-EVALUATE, L-SPLIT-UPPER]
---

# Increasing differences for a pair of movements toward one another

[Structure](main-structure.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-VARIATION](lem-variation.md) · [T-SIMPLEX](thm-component-simplex.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md) · [L-EVALUATE](lem-harmonic-evaluation.md) · [L-SPLIT-UPPER](lem-split-upper.md)

Work with a full tree with at least two leaves. At up to
four distinct leaves use the [partial openings](thm-split-interaction.md#two-cuts)
of T-SPLIT-INTERACTION. Increase each coordinate $u_i$
from zero to one, for instance by taking $u_i=1/(1+\xi_i)$
in its own cut chart. Balance the radial slit throughout
and put
$$
 g=\log\alpha,\quad T=\alpha^2,\quad D=f'''(c)/(2 f''(c))
$$
with $c$ the radial turn. For any two open coordinates at
a common state we have
$$
                    \frac{g_{ij}}{g_i g_j}=K(k_i,k_j)         \tag{1}
$$
with one and the same kernel $K$ depending on $c,D,T$.
These three parameters are **held fixed** in differentiating
$K$. With $-1<k<l<1$ we prove
$$
 K_k(k,l)>0,\qquad K_l(k,l)<0,\qquad
 -K_{kl}(k,l)\gg\frac{1-kl}{(l-k)^4}\gg1 .                  \tag{2}
$$
The mixed derivative also has the reverse bound up to an
absolute factor. In particular if the four turns are in
order $a,b,d,e$, increasing or decreasing, then
$$
 K(a,e)-K(b,e)-K(a,d)+K(b,d)
                  \gg |a-b|\,|d-e|.                          \tag{3}
$$
Integrate $-K_{kl}$ on the two intervals. Both endpoints
reverse when reversing the order. Also $K(a,d)<K(b,d)$
for three turns in either order.

## More than two cuts

Here are details justifying the use of (1) in several
variables and on lower dimensional faces. Start cuts
at the left endpoint in partition order, as in the
two-cut proof. Continuity up to deletion or full opening
follows from the same stopping argument, taking the union
of the shrinking neighborhoods for the finitely many cuts.
In particular the two probabilities at a fixed tip converge,
and strict bracketing in [D-BALANCE](def-balance.md)
gives convergence of the balancing tip. At a nontrivial
cut each open subarc of the old bank has positive hitting
probability.

With $j$ cuts in progress the [reflection construction](thm-tree.md#from-a-tree-to-a-rational-map)
gives $j+1$ simple turns, counting the radial one, and
no further critical points outside the three fibers. Each
cut tip has the local quadratic form. The [jet count](lem-variation.md#local-constraints)
with both ends fixed gives dimension $j+1$ before imposing
zero real part at the moving nonreal one-point, or $j$
with it imposed and the height free. For the rank, the
possible fields $-\dot f/f'$ have at most these $j+1$
simple poles, vanish at both ends and have at most linear
growth. These fields exhaust the indicated dimension by
injectivity, and the field $(t^2-1)/(t-c)$ has nonzero
real part at $i\alpha$. With every cut value stationary
only multiples of this last field remain. Thus the $j$
cut values are local coordinates by the inverse function
theorem. They can be varied independently even at equal
critical **values**, with distinct critical points.

Each $g_i$ is strictly positive. Monotonicity is strict
at fixed radial tip, and a zero derivative after balancing
would give a nonzero velocity with four zeros $\pm1,\pm i\alpha$,
at most two simple poles and at most linear growth.
In varying just one cut the other stationary cuts introduce
no poles. The field, the motion of $c$, and the variation
of the second derivative at a second tip are therefore
exactly those in [the two-cut calculation](thm-split-interaction.md#differentiating-one-gain).
The bound $c\ge1+\sqrt{1+T}>4$ uses only the upper bank
comparison of [T-SIMPLEX](thm-component-simplex.md).
The univalence argument for $-3/(c-1)\le D\le0$ is
unchanged, since all additional cuts are on the bottom.
The heights have $9\le T\le2^{28}$ by bracketing with
the two complete trees and [L-SPLIT-UPPER](lem-split-upper.md).
Also $c$ is bounded above. The balancing tips are in a
fixed compact subinterval by [L-EVALUATE](lem-harmonic-evaluation.md).
At the same tip the upper bank has mass at least its mass
in the two-leaf domain, bounded below on that compact
interval. Its mass in the segment coordinate is
$\arctan(\alpha/c)/\pi$.

If a cut remains interior, $g_i$ extends continuously
and positively as any **other** cuts reach their ends.
Indeed on any compact
subinterval of the $i$th open step, the distance of its
turn from every other cut turn is bounded below for the
fixed finite lists. On the starting side keep a short patch
of its old bank. On the far side keep a patch of a child
arc beyond its turn, accessible through the part which is
open even at the least opening in the compact subinterval.
In both cases one may keep just paths exiting at that
patch when the other cuts are closed. Their probabilities
have a positive minimum on the compact radial range.
This gives positive mass separating the tips, hence
positive distance on the segment.

Consequently $K$ is bounded for every pair involving this
surviving cut by the formula below. Integrating
$\partial_j\log g_i=K(k_i,k_j)g_j$ gives a bound on the
log derivative change by a constant times the change in
$g$ as $u_j$ varies. By continuity of $g$ this proves
uniform convergence of the positive derivatives to positive
limits on compact subintervals, also for several simultaneous
limits by varying one cut at a time. Integrating in $u_i$
identifies the limit with the derivative on the face.
This argument uses no bound on the derivative **of the
vanishing cut**. It applies piecewise if a coordinate runs
through a list of parent-first splits, each in one unit of
that coordinate. At an integer use the full intermediate row.

## A finite check of all the signs

Take $N_j$ for $j=0,1$ from
[the two polynomials](thm-split-interaction.md#sign-and-integration)
of T-SPLIT-INTERACTION with $y=l$. At $D=0,-3/(c-1)$
respectively, (1) is
$$
 K=\frac{N_j}{(1+T)c^j(c-k)^2(c-l)^2(l-k)^2}.
$$
The extra factor $1+T$ converts the two first derivatives
to log height derivatives. The kernel is symmetric by
these polynomials or the mixed derivative calculation.
Put
$$
\begin{aligned}
 U_j&=(c-k)(l-k)\partial_k N_j+2(l-k+c-k)N_j,\\
 W_j&=-(c-l)(l-k)\partial_l U_j+(3(c-l)-2(l-k))U_j.
\end{aligned}
$$
The numerators of $K_k$ and $-K_{kl}$ are $U_j,W_j$
when the three powers of $c-k,c-l,l-k$ in the denominator
are increased from $(2,2,2)$ to $(3,2,3)$ and $(3,3,4)$
respectively.

The following is a short coefficient table. For $U$ use
degrees $(a,b)=(4,5)$ in $k,l$, and for $W$ use $(5,5)$.
In each polynomial replace $k^i$ by
$(x-1)^i(x+1)^{a-i}$, and similarly for $l$ with $y,b$.
Put $c=4+z$, $T=9+w$. At each power of $z$ from zero
upward the table gives the least coefficient over all
powers of $x,y$ in the rectangle **except** $(0,0),(a,b)$,
which both have coefficient zero.

| Polynomial | Power of $w$ | Minima in ascending order |
|---|---:|---|
| $U_0$ | 0 | 12960, 17480, 9808, 2848, 416, 24 |
| $U_0$ | 1 | 1296, 2052, 1296, 408, 64, 4 |
| $W_0$ | 0 | 233280, 447120, 356400, 151200, 36000, 3840, 160 |
| $W_0$ | 1 | 23328, 44712, 35640, 15120, 3600, 384, 16 |
| $U_1$ | 0 | 51840, 95040, 72360, 29280, 6640, 800, 40 |
| $U_1$ | 1 | 5184, 9504, 7236, 2928, 664, 80, 4 |
| $W_1$ | 0 | 556800, 1554560, 1543280, 773008, 218496, 35456, 3088, 112 |
| $W_1$ | 1 | 93312, 202176, 187272, 96120, 29520, 5264, 448, 16 |

For example an original monomial $k^i l^h c^r T^s$
contributes at $x^p y^q z^t w^v$ the product
$$
 B_{a,i,p} B_{b,h,q}\binom rt4^{r-t}\binom sv9^{s-v},
 \qquad
 B_{a,i,p}=\sum_f (-1)^{i-f}\binom if\binom{a-i}{p-f}.
$$
Take zero for indices out of range. This gives all entries
using the displayed differentiations and integer arithmetic.

Undoing the substitution gives positive factors
$2^{-a}(1+k)^p(1-k)^{a-p}$ and the corresponding ones
for $l$. Their sum of products outside the two corners
is comparable to $1-kl$. For instance, multiplying each
term by $\binom ap\binom bq$ gives binomial probabilities
with success parameters $(1+k)/2,(1+l)/2$. The first
trials differ with probability $(1-kl)/2$. If the two
counts do not give an equal corner, some pair of trials,
one from each group, must differ. Use the union bound,
then remove the bounded binomial coefficients.
All factors depending on the compact parameters are bounded
above and the constant coefficients give a positive lower
bound. This proves (2) at both endpoints, and hence by
affinity in $D$. The sign of $K_l$ follows by interchanging
the arguments in $K_k$ and using the odd denominator power.
In particular the positive mixed derivative in (1) is
strictly ordered even in a comparison at **equal height**.
