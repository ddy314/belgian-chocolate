---
id: L-FLAT-REMAINDER
status: proved
statement: "After removing both the elementary fan and the leading contact singularity, the flat difference K₀ of (1) has uniform size and integrated radial and weighted angular variation O(min(z^(−1/3),z^(−4))). At small z its derivatives are bounded by (3) in terms of the number of changed splits outside the two terminal branches."
requires: [L-CELL-TOLL, L-FLAT-WALLS, L-CONTACT-COST, D-FLAT, D-CELL]
---

# Variation after removing the contact singularity

[Order and accuracy](main-asymptotic.md) · [L-CELL-TOLL](lem-cell-toll.md) · [L-FLAT-WALLS](lem-flat-walls.md) · [L-CONTACT-COST](lem-contact-cost.md) · [D-FLAT](def-flat-capacity.md) · [D-CELL](def-cell-energy.md)

Use $s=\log z$, $a=z\theta$, $b=z(1-\theta)$ and
$J,P,K=J-P$ of L-CELL-TOLL. Fix a smooth function $\omega$
equal to one on $[0,1]$ and zero on $[2,\infty)$. Put
$$
 K_0(s,\theta)=K(s,\theta)+
       2(g_1-g_2)\omega(z) z^{-4/3},\qquad
 A(Z)=\min(Z^{-1/3},Z^{-4}).                                \tag{1}
$$
On any fixed-length band $z\asymp Z$ we prove
$$
 \sup_s |K_0|+\int \big(|\partial_s K_0|+
           \theta(1-\theta)|\partial_\theta K_0|\big)\,ds
      \ll A(Z).                                             \tag{2}
$$
The radial estimate holds at every $0<\theta<1$, the other
at almost every $\theta$. The size and all bounds away from
zero are already given by L-CELL-TOLL. The essential point
is to remove the singularity also in the **variation**.

## Counts on and off the incident branches

For small $z$ the parent split is compulsory and $K=-D$,
where $D$ is the saving of the joint minimum over the sum
of the separate minima. Use nested minimizers $T\subset S$
in split sets, $T$ joined and $S$ separate, as in
[the forced comparison](lem-cell-toll.md#variation-with-a-forced-split).
Call their count difference $N$. On each of the two incident
branches at the vertex $z$, use the common early stop in
L-CONTACT-COST. Past this stop both trees have only the
branch itself, with short side leaves. Write $N_0$ for the
number of extra splits in $S$ on these two terminal parts,
and $N_1=N-N_0\ge0$. Put
$$
 D_0=2(g_1-g_2)z^{-4/3}.
$$
By [the two wall constants](lem-flat-walls.md),
$$
 N_0=2\big((1/2)^{1/3}-(\pi^2/24)^{1/3}\big)z^{-4/3}
                          +O(z^{-1/3})
       =\tfrac23 D_0+O(z^{-1/3}).
$$
Since $D=D_0+O(z^{-1/3})$ and $\partial_s D=4(N-D)$,
at differentiability points
$$
 \partial_s K_0=-4N_1+O(z^{-1/3}),\qquad
 \theta(1-\theta)|\partial_\theta K_0|
                      \ll N_1+z^{-1/3}.                    \tag{3}
$$
For the first identity use $K_0=D_0-D$. The sign of
$N_1$ and the size bound give $\int N_1\,ds\ll Z^{-1/3}$
on the band. Piecewise choices of minimizers can be made
measurably since only finitely many are needed on compact
parameter ranges. It remains to prove the second estimate
in (3).

## A positive interaction with an excluded set

In addition to the two differences of L-CELL-TOLL we can
use the same relative comparison for
$$
 I(A,B\mid C)=C_{\rm cap}(A\cup C)+C_{\rm cap}(B\cup C)
             -C_{\rm cap}(A\cup B\cup C)-C_{\rm cap}(C).
$$
Here $C_{\rm cap}$ denotes capacity. This is the reversible
mass of hitting $A$ and $B$ but missing $C$, by
[L-FLAT-WALLS](lem-flat-walls.md#a-finite-reversible-measure).
Under $\xi\mapsto\xi/(1-h\xi)$ with all disks in
$|\xi|\le l$, $|h|l$ small, its relative change is $O(|h|l)$.
Indeed form the same combination of potentials. Its data
on $C$ are zero, on $A$ they are $V_{B\cup C}-V_C$,
and on $B$ they are $V_{A\cup C}-V_C$. These are exactly
the positive differences compared after pullback in
[(3) of L-CELL-TOLL](lem-cell-toll.md#relative-changes-of-two-positive-differences).
Comparison and the identical far-field limit apply.

In particular, the interaction of two sides minus that
of their two incident disks has this relative bound.
Split the excess into the hits of the rest of the left
side and the whole right side missing the left incident
disk, and the hits of the left incident disk and the rest
of the right side missing the right incident disk.

## Angular derivatives

For the fixed optimizing trees write $C_s,C_j$ for separate
and joined capacity, and
$$
 D=N+A_T-L_T,\quad A_T=C_s(T)-C_j(T),\quad
 L_T=C_s(T)-C_s(S).
$$
At fixed $z$ a change $d\theta$ acts by the Möbius map
above with $h=z^2d\theta$ about the new vertex.
The relative bound is $O(|d\theta|/(\theta(1-\theta)))$
on the whole parent. On just the terminal parts it is
$O(z^{4/3}|d\theta|)$ since their lengths are
$O(z^{-2/3})$. We may differentiate fixed active values
at differentiability points because they touch the minima.

For $A_T$, the interaction of its incident disks is
$O(z^{-4/3})$ and so has angular derivative $O(1)$ by
the terminal estimate. The excess is $O(z^{-1/3})$
by [(4) of L-CONTACT-COST](lem-contact-cost.md#contacts-and-all-the-other-disks)
and has the relative bound just proved.

In $L_T$ first insert only the $N_0$ terminal splits
to obtain a row $T'$. Write $L_0=C_s(T)-C_s(T')$ and
$L_1=C_s(T')-C_s(S)$. On each side keep the exterior
of the stop fixed. Its contribution to $L_0$ cancels
except for the two interactions with the terminal parts,
each $O(z^{-1/3})$ by the same-side estimate of
L-CONTACT-COST and the $O(1)$ total cost of short side
leaves. These have the whole-parent relative bound.
The terminal parts by themselves cost $O(z^{-4/3})$
and have angular derivatives $O(1)$.

Finally $0\le L_1\le N_1+O(z^{-1/3})$. Indeed replace in
$T$ just the exterior by the one from $S$, retaining the
terminal parts of $T$. Its joined capacity decreases by
$L_1+O(z^{-1/3})$: the changed separate capacities have
the same exterior difference as in $L_1$, and the
interactions across the vertex have the same incident
pair before and after, leaving just the estimated excess.
The count increases by $N_1$. Optimality of $T$ proves
the bound. Now $L_1$ is a sum of positive differences for
nested hulls and so has the whole-parent relative bound.
This proves (3), hence (2).
