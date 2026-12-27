---
id: L-LOCAL-MARGIN
status: proved
statement: "On a common Farey cell with scaled denominators p,r in [t,2t], R^(−1/2)≤t≤1, the counts of any two rows obeying the mesh bounds and within O(1) of the fixed-tip minimum J_F differ by Oη(t^(−3/2−η)). If t≥R^(−39/79) the difference is Oη(t^(−58/39−η))."
requires: [T-PRICE-COUNT, T-FLAT-SECOND, L-RELATIVE-HITS, L-CONTACT-COST, L-PRICE-TRANSFER, L-PINNED-ARMS, L-FLAT-WALLS, L-PHYSICAL-PRICE]
---

# Removing the two contacts before taking secants

[Order and accuracy](main-asymptotic.md) · [T-PRICE-COUNT](thm-price-count.md) · [T-FLAT-SECOND](thm-flat-second.md) · [L-RELATIVE-HITS](lem-relative-hits.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-PINNED-ARMS](lem-pinned-arms.md) · [L-FLAT-WALLS](lem-flat-walls.md) · [L-PHYSICAL-PRICE](lem-physical-price.md)

Use scaled units and $J_F=R^4D+|P|$ as in L-PRICE-TRANSFER.
Suppose two physical rows obey the mesh bounds and have
$J_F$ within $O(1)$ of the unrestricted minimum. Consider a
cell present in both trees with scaled endpoint denominators
$p,r\in[t,2t]$, $R^{-1/2}\le t\le1$. We prove
$$
 \big|\#(\text{first row in cell})-\#(\text{second row in cell})\big|
                     \ll_\eta t^{-3/2-\eta}.                    \tag{1}
$$
For $t\ge R^{-39/79}$ this improves to $O_\eta(t^{-58/39-\eta})$.
Fixed changes of the comparability and lower-bound constants
are allowed. For $t$ bounded below the split bound leaves
bounded depth. We work with small $t$.

## Holding the exterior constant

The scaled length of the cell is $S=1/(pr)\asymp t^{-2}$.
Both endpoints are interior. The ratio of the actual
length to the distance from the global ends is $O(1/(Rt))$
by their integer denominators. Use the flat objective
$J_*(A)=|A|+w C(A)$ at the weight of any point of the cell.
On the restricted rows and the trials below
$$
 R^4D(A)=w C(A)+O(1/(Rt^3))=w C(A)+O(t^{-1}).                \tag{2}
$$
Indeed the squared lengths sum to $O(S)$ by
[the interval bound](lem-physical-price.md#rows-used-in-the-comparison)
since every endpoint denominator in the cell is at least $t$.
Apply [L-RELATIVE-HITS](lem-relative-hits.md).
This also holds on flat minimizing rows and the replacements
below since they satisfy the mesh bounds with fixed constants.

We use early stops on the incident branches at each endpoint,
within the cell, as in
[L-CONTACT-COST](lem-contact-cost.md#optimizing-the-two-incident-lengths).
The two branches split apart immediately after the root.
For an endpoint of denominator $b$ stop as soon as the
other denominator reaches $\sigma b^{-1/3}$ for a small
fixed $\sigma$. These stops precede every terminal position
in question. The parts beyond them consist of the incident
leaf and the unsplit short side intervals, with total squared
length $O(1)$ for the short intervals. The final incident
lengths are comparable to $t^{-2/3}$ by the mesh bounds.
These facts persist on exchanging the terminal parts of two
rows. Indeed the extra splits after the stop are on a single
branch with the same mesh bounds, and the stop positions
are determined by the cell alone.

On either boundary, the total interaction with the exterior
of the cell equals that of the incident pair up to
$O(t^{-1/3})$. This follows from the
[nonincident estimates](lem-contact-cost.md#contacts-and-all-the-other-disks):
for two nonincident hits one side is restricted to length
$S=O(t^{-2})$, which is all that estimate needs. For the
union of the two exterior sides there can be overlap of
the two events. Its mass is $O(t^{-1/3})$ as well. Outside the
already estimated nonincident events one must hit both of the
cell's incident disks at distance $\asymp S$. The pair bound
gives $O(t^{-8/3}/S^2)=O(t^{4/3})$ for this.
Thus replacing a row in the cell while keeping its two final
incident disks preserves its exterior interaction within
$O(t^{-1/3})$.

Let $A$ be the actual row in this cell and $B$ a flat
minimizer there. Write $A'$ for $A$ with the two terminal
parts from $B$, and $B'$ for the reverse exchange.
Use $B'$ in place of $A$ in the physical tree, with its
exterior fixed. The hypothesis on $J_F$, the exterior
interaction bound, and (2) give
$$
 J_*(A)\le J_*(B')+O(t^{-1/3}+1/(Rt^3)).
$$
In the flat problem the corresponding exchange has
$$
 J_*(A')-J_*(A)=J_*(B)-J_*(B')+O(t^{-1/3}).
$$
The counts cancel exactly. The terminal parts have identical
changes of isolated capacity, their short side leaves have
bounded total cost, and interactions of either long incident
disk with all nonincident disks are $O(t^{-1/3})$ by
L-CONTACT-COST. This proves
$$
 J_*(A')\le \min J_*+O(t^{-1/3}+1/(Rt^3)).                              \tag{3}
$$
The correction of order $t^{-4/3}$ from a one-sided endpoint
would be too large if left in (3).

## Counting the modified rows

The difference in counts of the two original rows changes
by at most $O(t^{-2/3})$ when both undergo this replacement
using the very same $B$. Indeed the two final lengths on
each side differ by $O(1)$ by the
[bounded displacement estimate](lem-pinned-arms.md#summation-without-a-cost-for-every-tested-vertex)
applied separately to the given rows, since (1) of
[L-PRICE-TRANSFER](lem-price-transfer.md) also gives bounded
excess in the balanced price. The count changes
by a difference of $1/(b^2 A)$ at lengths $A\asymp t^{-2/3}$.
The flat position estimate of
[L-FLAT-WALLS](lem-flat-walls.md) also gives the indicated
position range for $B$, after a fixed rescaling.

By [(3) of T-FLAT-SECOND](thm-flat-second.md) the minimum
at price $\lambda$ near one is
$$
 a_0\sqrt\lambda + b_0\lambda^{2/3}
                         +O_\eta(t^{-1-\eta}),\qquad
 a_0=\kappa\sqrt w/(pr),\qquad b_0=O(t^{-4/3}).
$$
Test $A'$ at both prices $1\pm t^{1/2}$, subtract its value
at one and use (3). The linear term between these two
secants gives
$$
 |A'|=a_0/2+2b_0/3+O_\eta(t^{-3/2-\eta}),
$$
since the second derivatives of the displayed powers with
coefficients are $O(t^{-2})$ and the divided error in the
price is $O_\eta(t^{-3/2-\eta})$. Subtract the two estimates
and restore the counts to obtain (1).

For $t\gg R^{-39/79}$, the excess in (3) is
$O(t^{-38/39})$, since $3-38/39=79/39$. Applying
[T-PRICE-COUNT](thm-price-count.md) in the same flat cell
gives
$$
 |A'|=a_0/2+O_\eta(t^{-58/39-\eta}).
$$
Again subtract for the two rows and undo the terminal
replacements. This proves the sharper estimate.
