---
id: L-PAIR-CHANGES
status: proved
statement: "For two nested physical rows obeying the two mesh bounds, the scaled weighted mass of paths losing hits on two distinct old leaves is O(nᵢ nⱼ/dᵢⱼ²), with nᵢ the number of new splits inside each and dᵢⱼ the scaled midpoint distance."
requires: [L-DISK-CHANGE, L-CONTACT-COST, L-SHIELD]
---

# Losing hits in two different leaves

[Order and accuracy](main-asymptotic.md) · [L-DISK-CHANGE](lem-disk-change.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-SHIELD](lem-shielding.md)

Use the scaled lengths and denominators of L-DISK-CHANGE.
Let $P\subset Q$ in split sets, with the two mesh bounds
on both rows. For every leaf $I_i$ of $P$ further split
in $Q$, write $l_i$ for its length, $x_i$ for its midpoint
and $n_i$ for the number of splits in its subdivision.
Then $W\asymp1$ on $I_i$. In particular if $l_i$ is large,
the smaller scaled denominator $p$ is small, the larger is
comparable to $p^{-1/3}$, and $l_i\asymp p^{-2/3}$.
Every further split retains that small endpoint, since
the side cells have both denominators large and violate
the split bound. No price hypothesis is required.

## Pairs of changes

Let $E_i$ be the event of hitting the original disk over
$I_i$ but none of the disks of its subdivision. Use the
nonnegative measure on paths weighted by the final boundary
payoff in the smooth domain and multiplied by $R^4$, as
in [L-DISK-CHANGE](lem-disk-change.md). We claim that
$$
\operatorname{mass}(E_i\cap E_j)
 \ll \frac{n_i n_j}{|x_i-x_j|^2},\qquad i\ne j. \tag{3}
$$

For bounded lengths use the [ordinary pair estimate](lem-contact-cost.md#contacts-and-all-the-other-disks)
and $n_i,n_j\ge1$. At a long disk of smaller denominator
$p$, the event requires missing its shortened incident disk.
The relative shortening $\rho_i$ is $O(n_i/l_i^2)$ since
one step changes length by $O(p^{2/3})$ throughout.
At two long disks incident to the same smaller endpoint
use (4) of L-DISK-CHANGE, which gives (1) by comparability.

Otherwise a sufficiently long changed disk has every other
changed disk at distance much greater than its length, unless
they share this smaller endpoint. Indeed the smaller endpoint
of the other disk has denominator bounded above by $W\ge c$
there. Distinct such endpoints are at distance at least
$c'/p$ by the determinant bound. If the second disk is
also long the distance is at least $1/(p p')$, dominating
both lengths. Take the fixed long-length cutoff large
enough. Thus the midpoint separation $d$ is at least any
required fixed multiple of both lengths in this case.

The [two orders of hitting](lem-disk-change.md#a-changed-hit-and-another-distant-hit)
then give
$$
\operatorname{mass}(E_i\cap E_j)
 \ll \rho_i l_i^2 \rho_j l_j^2/d^2
$$
with $\rho=1$ for bounded disks. To see both factors together,
after a first hit of a long disk require escape from its
neighborhood without hitting its smaller disk, giving the
first factor $\rho_i$ in that proof. At the later hit of
a long disk its conditional remaining payoff is at most
$C\rho_j a_j/(e_j+a_j)$ there, with physical length
$a_j=l_j/R^2$ and physical distance $e_j$ to an end.
The [far-obstacle probability](lem-shielding.md#one-obstacle)
multiplied by this last bound costs at most
$C\rho_j(l_j/d)^2$ times the local payoff at escape.
For a bounded disk omit its escape requirement or use the
ordinary payoff bound at the second hit. Reversing the order
proves the same estimate. This gives (1).
