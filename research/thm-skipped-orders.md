---
id: T-SKIPPED-ORDERS
status: proved
statement: "For every sufficiently large M, at least cM sizes m∈[M,2M] are missed by every maximizing price for G=α², even allowing a loss of c′m⁻⁴ in G−μ|P|, with absolute c,c′>0. Thus the least concave majorant has a strict gap at a positive proportion of the sizes on every large dyadic interval. No choice of size-m maximizing trees stays nested for all consecutive sizes there."
requires: [L-PAIRED-WALLS, T-PRICE-DEFECT, L-PRICE-GAP, L-ARM-PRECISION, T-OPTIMAL-MESH, T-SPLIT-INTERACTION, T-CONSTANT]
---

# A positive proportion of sizes cannot be selected by pricing

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-PAIRED-WALLS](lem-paired-walls.md) · [T-PRICE-DEFECT](thm-price-defect.md) · [L-PRICE-GAP](lem-price-gap.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-CONSTANT](thm-leading-constant.md)

Write $G_m=\max_{|P|=m}\alpha(P)^2$,
$V(\mu)=\max_P(G(P)-\mu|P|)$, $G(P)=\alpha(P)^2$.
There are absolute $c,c'>0$ such that for all large $M$
at least $cM$ integers $m\in[M,2M]$ satisfy
$$
              \inf_{\mu>0}(V(\mu)+\mu m)-G_m
                                   \ \ge c' m^{-4}.          \tag{1}
$$
The sizes in (1) may still have unique winning trees.
This concerns the operation of imposing a leaf price.

## A chain allowing a small error

Use $a>0$ such that $G_\infty-G_j\sim a/j$ from
[T-CONSTANT](thm-leading-constant.md). Choose
$b_1=6/5$, $b_2=9/5$, and put
$$
 \mu_i=a/(b_i M)^2,\qquad
 \mathcal I=[\mu_2,\mu_1],\qquad
 \mathcal I^+=[a/(3M)^2,\,4a/M^2].
$$
Take **all** rows with
$$
             G(P)-\mu |P|\ge V(\mu)-c_0 M^{-4}              \tag{2}
$$
at some price in $\mathcal I^+$, where $c_0>0$ is a
sufficiently small absolute constant. By
[L-PRICE-GAP](lem-price-gap.md) each is the unique winner
at its size. These sizes satisfy
$|P|\sim\sqrt{a/\mu}$ uniformly by
[the price-scale argument](thm-price-defect.md#supporting-prices-and-a-finite-bracket).
The rows obey both mesh bounds by
[T-OPTIMAL-MESH](thm-optimal-mesh.md), and their scaled
excesses are $O(M^{-2})$.

All these finitely many trees form one chain in split sets.
Indeed if two incomparable rows $P,Q$ occur at $\mu\ge\nu$,
put $I=P\wedge Q$, $U=P\vee Q$. Replace $P,Q$ by $I,U$
at these prices. The sum of the two priced scores increases
by at least
$$
 \frac{(G(P)-G(I))(G(Q)-G(I))}{G(I)}
$$
by [strict interaction in log height](thm-split-interaction.md)
and the price term $(\mu-\nu)(|P|-|I|)\ge0$.
The two factors in the numerator are at least
$\mu-c_0 M^{-4}$ and $\nu-c_0 M^{-4}$ by (2).
Since $G(I)\le G_\infty$, for small $c_0$ this contradicts
the allowed total error $2c_0 M^{-4}$.

Select any exact price optimizers $P_1,P_2$ at $\mu_1,\mu_2$.
They have sizes asymptotic to $b_1 M,b_2 M$.
Take the ordered portion of this chain from $P_1$ to $P_2$,
including its endpoints. Any intermediate size with
gap less than $c_0 M^{-4}$ must appear in this portion:
at a supporting price it satisfies (2), and every such
support for $m\in[M,2M]$ belongs to $\mathcal I^+$ for
large $M$ by the same price-scale argument.

## Counting two simultaneous steps as one transition

Fix a sufficiently small constant $\delta_0>0$ and put
$Q_0=\delta_0\sqrt M$. Use the interior reduced vertices
$$
 \frac1{1000}\le v=\frac{u}{q}\le1-\frac1{1000},\qquad
 Q_0\le q\le 2Q_0,\qquad 0<\bar u/q\le1/40 ,
$$
where $\bar u$ is the inverse modulo $q$. There are
$\gg Q_0^2$ of them. Before imposing the two ends on
$v$, inversion permutes the reduced residues, and counting
in the interval for $\bar u$ gives
$\varphi(q)/40+O(d(q))$ at each denominator by Möbius
inversion. Here $d(q)$ counts the positive divisors.
Summing gives $(9/(40\pi^2)+o(1))Q_0^2$ by the totient
estimate. The discarded ends cost at most
$(3/1000+o(1))Q_0^2$, even without coprimality.

All these vertices occur in every tree of the chosen chain.
The price scales $R$ are comparable to $\sqrt M$, and
$p=q/R$ lies in a fixed range of positive multiples of
$\delta_0$. Thus the mesh bounds force the vertices
when $\delta_0$ is small, and the lower cutoff
$p\gg R^{-5/7}$ holds for large $M$. By
[the forced difference](lem-paired-walls.md#forced-difference),
at each designated vertex the two terminal coordinates
are increased by **equal** integers on every transition.

From $P_1$ to $P_2$ each coordinate increases by at least
$c_1\delta_0^{-4/3}$. Indeed at these endpoints it equals
$$
 \left(\frac{\pi^2 w(v)}{24}\right)^{1/3}(R_i/q)^{4/3}
       +O(\delta_0^{-1/3}\log(2/\delta_0))
$$
by [the wall estimate](lem-arm-precision.md#applying-the-price-tests).
Here $R_2/R_1=(b_2/b_1)^{1/2}>1$ and $w$ is bounded below.
Take $\delta_0$ fixed sufficiently small before letting
$M$ increase. All these steps are distinct splits across
the chosen vertices. In fact the opposite endpoint
denominator throughout the counted advances is
$\gg\delta_0^{-1/3}\sqrt M$, strictly above $2Q_0$.
A step is counted at only one endpoint and only one side.

If $h$ new splits occur on a transition, the number
of counted advances is even and at most $h$. When it
is positive, $h-1\ge h/2$ intervening sizes are missed.
Summing over the disjoint gaps gives at least
$$
 c_2 Q_0^2\delta_0^{-4/3}=c_2\delta_0^{2/3} M
$$
missed sizes. This proves (1).

## A consequence without using priced rows

The same set of vertices also rules out a nested choice
of unpriced winners for every consecutive count from
$\lfloor b_1 M\rfloor$ to $\lfloor b_2 M\rfloor$.
At all these counts (3) of
[L-PAIRED-WALLS](lem-paired-walls.md#fixed-sizes) applies.
Here $q\asymp\delta_0\sqrt M$ is above its lower cutoff.
At the two ends of the count range the terminal positions
again differ by $\gg\delta_0^{-4/3}$ by the position
estimate there, using supports
$\mu\sim a/(b_iM)^2$. In a nested choice each consecutive
transition adds just one split, so it cannot change either
position at any of the designated vertices. This is a
contradiction. More generally the sum of the numbers of
new splits, counting just the transitions which are not
nested, is $\gg M$ for every choice of winners there.
Every positive coordinate change counts distinct new
splits, by the same denominator separation. This statement
does not identify a particular nonnested pair in advance.
