---
id: L-BLOCK-MARGINS
status: proved
statement: "For an optimal m-leaf partition at its balanced tip, the sum over central Farey blocks of their marginal losses plus b/m² per leaf has lower limit at least 2b/m in the normalized sense below, where b=lim m(s∞−s_m). The blocks have uniformly bounded leaf counts at each fixed scale and cover asymptotically all leaves in successive limits."
requires: [T-INCREMENT, T-PRICE, T-CONSTANT, L-RESPONSE, L-MESH-TAIL, L-FAREY-SAMPLING, L-CELL-DISTORTION, L-SPLIT-UPPER, L-INCLUSION]
---

# Local costs when the rest of the tree is kept

[Order and accuracy](main-asymptotic.md) · [T-INCREMENT](thm-even-increment.md) · [T-PRICE](thm-price-limit.md) · [T-CONSTANT](thm-leading-constant.md) · [L-RESPONSE](lem-boundary-response.md) · [L-MESH-TAIL](lem-mesh-tail.md) · [L-FAREY-SAMPLING](lem-farey-sampling.md) · [L-CELL-DISTORTION](lem-cell-distortion.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [L-INCLUSION](lem-inclusion-motion.md)

A sum of **marginal** costs measures how much can be gained
by separate local changes. An estimate of the entire cost
alone need not give the same bound. We account for paths
visiting obstacles in more than one block.

## Notation and conclusions

Take any sequence of optimal $m$-leaf partitions $P$,
$t=1/m$, $h=h_P$, and put

$$
B=\kappa\int_0^1\sqrt w,\qquad b=B^2/4
$$

as in [T-CONSTANT](thm-leading-constant.md).
Use the loss $F$ of [L-RESPONSE](lem-boundary-response.md)
at this **current** tip in place of $H$, with the same fixed
weights $\lambda,1-\lambda$. Write $K$ for the full row
of removed half-disks and $U$ for the smooth harmonic payoff
in $\Omega(\infty,h)$. Thus $F(K)=O(t)$ by the
[tip comparison](lem-inclusion-motion.md#how-far-can-the-common-tip-be-from-balance)
and $s_\infty-s_m=O(t)$.

Take blocks at [Farey cut](lem-farey-sampling.md)
$Q=\lfloor\eta/\sqrt t\rfloor$. Keep blocks $J$ in
$[\beta,1-\beta]$ with both denominators greater than
$\sigma Q$, where $0<\beta,\sigma<1/2$, $0<\eta\le1$.
Call this list $\mathcal B$. From it take the sublist
$\mathcal V$ of blocks which are nodes of $P$, allowing
actual leaves. For $J\in\mathcal V$ let $N_J$ count the
leaves over $J$, $K_J$ denote their row, and define

$$
M_J=F(K)-F(K\setminus K_J).
$$

For $J=[x,x+|J|]\in\mathcal B$ and $c>0$ write
$E_J(c)$ for the minimum over all subdivisions of $J$
of $w(x)$ times flat capacity plus $ct^2$ times leaf count.
We prove, in successive limits,

$$
\begin{aligned}
t\sum_{J\in\mathcal V}N_J&\to1,\\
t^{-1}\sum_{J\in\mathcal B}E_J(c),\quad
t^{-1}\sum_{J\in\mathcal V}E_J(c)&\to B\sqrt c,\\
\liminf\ t^{-1}\sum_{J\in\mathcal V}(M_J+b t^2N_J)&\ge2b . \tag{1}
\end{aligned}
$$

First let $m\to\infty$, then $\eta\downarrow0$ with the other
cutoffs fixed, and finally send the position and denominator
cutoffs to zero. A limit in this notation means the same bound
for iterated upper and lower limits as appropriate. At fixed
cutoffs the $N_J$ and the minimizing leaf counts for $E_J(c)$
are bounded independently of $m$.

## Numbers of leaves and the flat minima

Every split of $P$ has
$W(q,r)=\min(q,r)^{-3/2}\max(q,r)^{-5/2}\ge c_1 t^2$
by [T-INCREMENT](thm-even-increment.md#consequence-for-the-possible-split-set).
In particular its length is at least $c_2 t$. In a retained
block the initial denominators are both at least
$\sigma\eta/(2\sqrt t)$ for large $m$. All split denominators
there have product $O(1/t)$, so their indices in the tree
starting from $(1,1)$ are bounded by constants depending
only on the cutoffs. This gives the asserted bound on $N_J$.
The one-leaf cost $O_{\sigma,\eta,c}(t^2)$ gives the other
leaf-count bound directly.

The number of leaves of length below $u t$, $0<u<c_2/2$,
is $O(u^{1/4}m)$. Each is the small child of a split with
$q\le r$ up to interchange and $q/r\le 2u/c_2$. But
$r\le C m^{4/5}q^{-3/5}$ by the split bound. Hence
$q\le C' u^{5/8}\sqrt m$. Summing the bound on $r$ to
that cutoff gives the assertion.

The length lost by passing to $\mathcal B$ is at most
$2\beta+4\sigma+o(1)$ by [L-FAREY-SAMPLING](lem-farey-sampling.md).
A retained block missing from $\mathcal V$ lies in a strictly
larger leaf of $P$ of length at least $4/Q^2$, since that leaf
was split at the cut. By the [interior sum of squares](thm-even-increment.md#many-well-proportioned-leaves)
the total length of these larger leaves is $O_\beta(\eta^2)$.
The leaves outside $\mathcal V$ of length at least $u t$
are bounded in number by the uncovered length divided by $u t$.
Now take the stated limits, then let $u\downarrow0$. This
proves the first line of (1).

By the [block sum formula](thm-price-limit.md#preliminary-bounds-and-blocks)
with constant price density $c$, the normalized full sum
converges to $B\sqrt c$ in the stated limits, by cell scaling.
For fixed $\sigma,c$, $E_J(c)\le C_{\sigma,c}t|J|$
uniformly for small $\eta$. Indeed use the
[thin-end bound](lem-cell-distortion.md#the-thin-ends)
with entries $q\sqrt t,r\sqrt t$ between $\sigma\eta/2$ and
$\eta$ and weight $w(x)/c$. This bounds the cell cost by
$O_{\sigma,c}(\eta^{-2})$ while $|J|\ge t/\eta^2$.
The missing length estimate therefore proves the second line
of (1) also for $\mathcal V$.

## Comparison for single-block removals

The estimates for the smooth domain in
[L-RESPONSE](lem-boundary-response.md) on fixed compact
subintervals are uniform when $h\to H$. To justify this
directly, the normalized half-plane maps converge on compact
subsets by the kernel theorem with the three markings.
Alternatively use the harmonic measures of the two marked rays.
They converge in the interior by the [exit argument](lem-tip-weights.md#convergence-to-the-circular-domain).
Their cotangents recover the normalized half-plane point as
in [L-INCLUSION](lem-inclusion-motion.md#a-first-derivative-estimate).
On a compact lower subarc the two measures extend by zero-data
reflection, with convergence of derivatives. The quotient of
their normal derivatives determines the real boundary coordinate
by the half-plane formula. For convergence of the maps through
the arc, write the cotangent formulas after multiplying numerator
and denominator by both sines and divide out the common normal
coordinate. The resulting denominator stays away from zero
by positivity of the two limiting inward derivatives. This
gives uniform chart and derivative bounds through the compact
arc. In particular $U$ is comparable to height there, and the
relative local estimate holds with the limiting $w$ and error
$o(1)$ on shrinking blocks.

Inside each $K_J$ take any row $A_J$ of smaller half-disks
over disjoint intervals of lengths at most $a=Lt$, at distance
at least $d=Rt$ from either block end, with $R\ge L>0$ fixed.
We claim

$$
\sum_{J\in\mathcal V} F(A_J)
\le \sum_{J\in\mathcal V} M_J+C_\beta (L/R)t+o(t). \tag{2}
$$

Indeed a loss is the expectation of the final nonnegative
smooth boundary datum times the indicator of a hit before
exit, by the strong Markov property. Thus $M_J$ counts paths
that hit $K_J$ but no other old block or old leaf outside $J$.
A hit of $A_J$ qualifies unless the path also hits an outside
leaf. We bound these shared hits, in either temporal order.

First consider outside leaves $I$ meeting
$[\beta/2,1-\beta/2]$, all in a slightly larger compact interval
for large $m$. Their squared lengths sum to $O_\beta(t)$ as
above. Write $V_I$ for the hit potential with payoff $U$.
In the collar the [Poisson kernel comparison](lem-boundary-response.md#interactions-between-separated-groups)
gives, off the base of $I$,

$$
V_I(x+iy)/U(x+iy)\le
 C_\beta |I|^2/|x-\operatorname{mid} I|^2 .
$$

In using this estimate at heights possibly greater than the
horizontal separation, the smooth chart is bi-Lipschitz on a
sufficiently narrow compact collar, so the denominator of
the Poisson kernel is bounded below by a fixed multiple of
$|x-\operatorname{mid} I|^2+y^2$. This proves the displayed
bound without comparing the lengths of the two intervals.

* From a point on $I$, sum the hit potentials of all eligible
  small intervals $D$ in the rows $A_J$ for which $I$ is outside.
  The sum divided by $U$ is at most $C_\beta a/d$ since
  $|D|\le a$ and $\sum_D |D|/|x-\operatorname{mid} D|^2\le C/d$
  by integration over disjoint bases at distance at least $d$.
  Stopping first at $I$ and summing costs at most
  $C_\beta (a/d)\sum_I |I|^2$.
* In the other order fix $I$ again. From $D$ the comparison
  costs at most $C_\beta |I|^2/
  |\operatorname{mid}D-\operatorname{mid}I|^2$ times $U$,
  since $|D|\le d$. Multiply by $F(D)\le C |D|^2$ and sum
  over $D$ as above. The same total bound results.

For the remaining outside leaves use their union $O$.
It is a fixed positive horizontal distance from all the small
intervals for large $m$. Its potential is $O_\beta(ty)$ on
the small intervals. Indeed $F(O)\le F(K)=O(t)$, and Harnack
from zero gives this order at fixed interior points of the
compact collar. On a half-disk with zero diameter data the
value at height $y$ over its center is at most a constant
times $y$ times the value at half radius, by the reflected
Poisson formula. Use a uniform radius in this collar.
This accounts for hitting a small interval first at total
cost $O_\beta(t)\sum_D F(D)=O_{\beta,L}(t^2)$.

In the opposite order $\sum_D V_D\le C_\beta a U$ on $O$.
For example surround the small intervals by a fixed collar
rectangle disjoint from $O$, with vertical sides between
the two compact ranges. On its sides and top each $V_D/U$
is at most $C_\beta |D|^2$ by the same kernel bound, using
positive height on the top. Compare harmonically in the
exterior. Since $\sum_D |D|^2\le a$, stopping on $O$ proves
the claim at cost $O_\beta(a) F(O)$. This proves (2).

## Lower bound on the sum of margins

Overlay the [auxiliary mesh](lem-mesh-tail.md) of parameter
$\rho$ on $P$. It adds at most $7\rho/t$ leaves. In each
visited block take for $A_J$ the refined leaves of length
at most $Lt$ at distance at least $Rt$ from the block ends.
Their disks are contained in $K_J$. The weighted flat capacity
of the discarded refined leaves in total is at most

$$
\left(\frac{3\max w}{\rho^2 L}
 +\frac{\max w}{2}\eta^2 L(R+L)\right)t
$$

by the [long-leaf and two-end estimates](thm-price-limit.md#lower-comparison).
The local estimate converts the retained weighted flat capacities
to $F(A_J)$ with total error $o(t)$, since
$\sum_D |D|^2\le Lt$. Test each flat minimum at $c=b$ on the
full refined row in that block and use (2). This gives

$$
\begin{aligned}
\frac1t\sum_{J\in\mathcal V}E_J(b)
\le{}& \frac1t\sum_{J\in\mathcal V}(M_J+b t^2N_J)\\
&+7b\rho+C\left(\frac1{\rho^2 L}+\eta^2 L(R+L)\right)
+C_\beta L/R+o(1).
\end{aligned}
$$

After $m\to\infty$ and $\eta\downarrow0$ one can take $R$
arbitrarily large at fixed $L,\beta$, then $L$ large and
$\rho$ small. The second line of (1) at $b$ now gives the
last inequality there since $B\sqrt b=2b$.
