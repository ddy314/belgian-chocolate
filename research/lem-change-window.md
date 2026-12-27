---
id: L-CHANGE-WINDOW
status: proved
statement: "Use J_G at scale R, and two nested rows satisfying the mesh bounds and within O(R⁻²) of its minimum. Give each changed leaf of the coarser row mass equal to the number of new splits inside. Every window of scaled length X between R^(1/2) and R^(78/79) has mass Oη(X^(39/49+η)). The total mass is Oη(R^(58/39+η))."
requires: [L-PRICE-TRANSFER, L-LOCAL-MARGIN, T-PRICE-COUNT, T-FAN-INTERLACE, L-ARM-PRECISION, L-FAREY-SAMPLING]
---

# Where two close priced optima can differ

[Order and accuracy](main-asymptotic.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-LOCAL-MARGIN](lem-local-margin.md) · [T-PRICE-COUNT](thm-price-count.md) · [T-FAN-INTERLACE](thm-fan-interlace.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [L-FAREY-SAMPLING](lem-farey-sampling.md)

Fix the scale $R$ and $J_G,J_F$ of L-PRICE-TRANSFER. Take
$P\subset Q$ in split sets, assuming both rows have the two
mesh bounds and $J_G$ within $O(R^{-2})$ of minimum.
The $J_F$ costs are within $O(1)$ of minimum by that lemma.

Index the leaves of $P$ split in $Q$ by $i$.
Let $I_i$ have scaled length $l_i$, midpoint $x_i$ in scaled
coordinates and $n_i$ splits in its subdivision in $Q$.
Then, for every $\eta>0$, for $R^{1/2}\le X\le R^{78/79}$,
$$
 n_i\ll l_i,\qquad
 \sum_{x_i\in B}n_i\ll_\eta X^{39/49+\eta}
 \quad\text{for every interval $B$ of length }X.              \tag{1}
$$
The total mass is $|Q|-|P|=O_\eta(R^{58/39+\eta})$ by
[the averaged price secants](thm-price-count.md).

## The individual masses

Each changed interval has scaled weight $c\le W\le C$
and so $l_i\gg1$. If its smaller denominator $p$ is bounded
below, the two denominators are bounded above by $W\ge c$.
All further split denominators are bounded for the same
reason, so only a bounded number of steps are possible.

For small $p$ the other denominator is comparable to
$p^{-1/3}$ by the two bounds on $W$, and $l_i\asymp p^{-2/3}$.
All further steps retain the small endpoint, since the
side intervals are too short to split. By
[L-ARM-PRECISION](lem-arm-precision.md#applying-the-price-tests)
we have
$$
n_i\ll p^{-1/3}\log(2/p). \tag{2}
$$
These bounds prove the first inequality of (1).

## Counting in a window

Take $U=\lfloor R X^{-1/2}\rfloor/R$. Both rows contain
the [Farey cut](lem-farey-sampling.md) at integer denominator
$RU$ by the leaf bound. A cut cell has scaled denominators
$p\le r$ with $U/2<r\le U$. Its scaled length is at least
$U^{-2}\ge X$, so the window meets only a bounded number
of cells. By nesting we may always upper bound the mass in
part of a common cell by its full count difference.

If $p\ge r/2$, use [L-LOCAL-MARGIN](lem-local-margin.md)
on the cell. The cost is $O_\eta(U^{-58/39-\eta})$, enough
since $29/39<39/49$ and $U\asymp X^{-1/2}\gg R^{-39/79}$. Otherwise follow the branch retaining
$p$ until the last incident leaf of $P$. Its common side
intervals have denominators $u,u+p$ with $u=r+jp$ for
$j\ge0$. Their lengths are comparable to $u^{-2}$.
The at most two partial side intervals at the window ends
have the same bound as above by L-LOCAL-MARGIN for small
$u$, and bounded counts for $u$ bounded away from zero.

Put $t_0=X^{-39/98}$. For the whole side intervals contained
in the window with $u<t_0$ apply L-LOCAL-MARGIN separately
and add their lengths. This gives at most
$$
 C_\eta X t_0^{20/39-\eta}\ll_\eta X^{39/49+\eta}.
$$
Here we may assume $\eta<1/2$. For
$t_0\le u\le C_0$ use
[interlacing](thm-fan-interlace.md#applications-at-one-price)
on the consecutive run inside the window, one dyadic band
$[t,2t]$ at a time. Its cost is $O(t^{-2})$, since
$K=t/p\ll R$ and $\epsilon\ll R^{-2}$. The sum of these
bounds is $O(t_0^{-2})=O(X^{39/49})$. Larger $u$ cannot contribute
for sufficiently large $C_0$ by the split bound.

There remains just the single incident leaf of $P$ on
this progression. Its mass is at most $O(R^{1/3}\log(2R))$
by (2) since $p\ge1/R$, which is $O(X^{39/49})$. This proves (1).
