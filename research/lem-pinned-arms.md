---
id: L-PINNED-ARMS
status: proved
statement: "For a row satisfying the two scaled mesh bounds with excess E above Π(R), let v=a/q have z=q/R small. Its incident lengths A in units R² satisfy ∑( |A−(24/(π² w(v)))^(1/3) z^(−2/3)|−C )₊² ≤ C E, summing over all such sides. Changing bounded displacements of both incident lengths to other bounded displacements costs O(1) in the priced objective."
requires: [L-DISK-CHANGE, L-CONTACT-COST, L-PHYSICAL-PRICE, T-OPTIMAL-MESH]
---

# Bounded errors in the lengths of long arms

[Order and accuracy](main-asymptotic.md) · [L-DISK-CHANGE](lem-disk-change.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-PHYSICAL-PRICE](lem-physical-price.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md)

Use the scaled lengths, denominators and $F$ of L-DISK-CHANGE.
Take a row with $W\le C_0$ on leaves and $W\ge c_0>0$ on
splits in scaled denominators. The constants below may depend
on $c_0,C_0$. By the [squared-length bound](lem-physical-price.md#rows-used-in-the-comparison)
the unscaled fixed-tip loss is $O(R^{-2})$. Hence (1) of
L-DISK-CHANGE gives

$$
{\cal J}(P)=R^4(s_\infty-s(P))+|P|=F(P)+|P|+O(1).
$$

Here $F(P)$ denotes the weighted cost of hitting any disk.
Write $\Pi(R)=\min_P{\cal J}(P)$ as usual.

## One local comparison

Fix a sufficiently small $z_0>0$. Every reduced $v=a/q$
in the interval with $z=q/R\le z_0$ is present by the
leaf bound, since $W(p,r)\ge4/(p+r)^4$. Every incident
length $A$ is comparable to $L=z^{-2/3}$ and its other
denominator to $z^{-1/3}$. Set

$$
A^*=A^*(v)=\left(\frac{24}{\pi^2 w(v)}\right)^{1/3} L .
$$

Stop the incident progressions when their other denominator
first reaches $\eta_0 z^{-1/3}$ for a small **fixed**
$\eta_0>0$, as in [L-CONTACT-COST](lem-contact-cost.md#optimizing-the-two-incident-lengths).
They then still extend far enough to include the trial
$A^*$ as well as the actual lengths. To justify independence
of all the stops, two such vertices of denominators $z,p$
are separated by at least $1/(zp)$ in scaled lengths. For
$z_0$ small this exceeds the sum of the stopped lengths
$\ll_{\eta_0} z^{-2/3}+p^{-2/3}$. Every side interval in
the stopped part has length $O_{\eta_0}(z^{2/3})$, too
short to split by the lower bound on $W$. These side leaves
have total squared length $O(1)$ at the chosen vertex.
All bounds persist under replacing the tails by any of
the trial lengths below.

Let $\boldsymbol A$ be the vector of the two lengths at $v$
or the single one at a global end. Up to the error specified
below, the change in $F(P)+|P|$ on replacing
$\boldsymbol A$ by $\boldsymbol A'$ is that of

$$
J_v(\boldsymbol A)=\sum_{A\in\boldsymbol A}\frac{1}{z^2 A}+
 \begin{cases}
 w(v) C(A,B)&\text{at an interior vertex},\\
 \pi^2 w(v)A^2/48&\text{at a global end}.
 \end{cases}
$$

The count terms are exact differences by the
[branch formula](lem-contact-cost.md#optimizing-the-two-incident-lengths).
The error of this replacement is bounded by

$$
C_1\left(1+z^{1/3}\sum |A-A'|\right). \tag{1}
$$

In fact discarding the side disks costs $O(1)$ in either row.
The isolated disk or pair has the cost above to $O(1)$
by [(5) of L-DISK-CHANGE](lem-disk-change.md#a-local-cost-with-bounded-absolute-error).
The outside row is identical. The interaction changes only
on paths hitting the outside and changing a hit decision
on one of the two sides. By (3) of that lemma the mass is
$O(1+\sum \eta z^{-1/3})$, with $\eta\ll |A-A'|/L$
on each changed side. This gives (1).

## Lower and upper quadratic bounds

By the [reflected pair inequality](lem-contact-cost.md#optimizing-the-two-incident-lengths),
$J_v$ is bounded below by the sum over sides of
$1/(z^2 A)+\pi^2 w(v) A^2/48$, with equality for equal
lengths. Each summand has minimum at $A^*$ and second
derivative bounded below by a positive constant. Conversely,
in the indicated comparable ranges the Hessian of $J_v$
is bounded by a constant. For the capacity this follows
by homogeneity and smoothness for positive lengths. Explicitly,
put $D=1/A+1/B$ and $e=(1/B-1/A)/2$ for disks extending
left and right by $A,B$ respectively. Then

$$
C(A,B)=\frac{\pi^2}{D^2}
 \left(\frac16+\frac14\tan^2(\pi e/D)\right).
$$

Indeed after inversion the strip has endpoints $-1/A,1/B$.
For $p(u)=\sin(\pi(u-e)/D)$ take
$p'(0)/(p(1/\xi)-p(0))$ with its real constant term at
infinity removed. It maps the exterior to the upper half-plane.
The coefficient of $1/\xi$ is
$p''(0)^2/(4p'(0)^2)-p'''(0)/(6p'(0))$, which gives the
formula by the same height potential argument as in
L-CONTACT-COST. Thus writing $\Delta^2=\sum(A-A^*)^2$,

$$
c_2\Delta^2\le J_v(\boldsymbol A)-J_v(\boldsymbol A^*)
                    \le C_2\Delta^2 . \tag{2}
$$

Rounding each trial at $A^*$ to the nearest accessible
length costs $O(1)$ in (2) since a step changes a comparable
length by $O(z^{2/3})$.

## Summation without a cost for every tested vertex

From (1) and (2) the test at the rounded minimum saves at
least $c_2\Delta^2-C_3(1+\Delta)$ in $F(P)+|P|$. If
$\Delta$ exceeds a sufficiently large fixed $C_4$, this
is at least $c_2\Delta^2/2$. Make this replacement at
**just those** vertices, one at a time. The stops are
disjoint and the mesh bounds hold with fixed changed
constants at all intermediate rows. Apply the $O(1)$
balancing comparison just at the beginning and end.
Consequently for $E={\cal J}(P)-\Pi(R)$,

$$
\sum_{\Delta>C_4}\Delta^2\le C_5(1+E).
$$

If $E<1$, every displacement is therefore absolutely bounded,
so increasing the constant in the positive part gives

$$
\boxed{\displaystyle\sum_{v,\ {\rm sides}}
 (|A-A^*(v)|-C)_+^2\le C E.} \tag{3}
$$

In particular all displacements are $O(1)$ for bounded
excess. Whenever both old and new displacements are bounded,
(1) and (2) bound the absolute change of the priced objective
by a constant, even if the two lengths on opposite sides
were taken from different rows. This last conclusion requires
the same mesh bounds and unchanged exterior, with no assumption
about the excess of that exterior.
