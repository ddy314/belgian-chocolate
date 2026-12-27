---
id: L-CELL-TOLL
status: proved
statement: "For a=zθ, b=z(1−θ), set J=1+E(1;a,b)−E(1;a,z)−E(1;z,b) and subtract the fan min(1,1/(2 min(a,b) max(a,b)³)). The remainder obeys the radial and angular variation bounds (1) with size z^(−4/3) at zero and z^(−4) at infinity. Its leading singularity is −2(g₁−g₂)z^(−4/3)."
requires: [D-CELL, D-FLAT, L-CONTACT-COST, L-CELL-DISTORTION]
---

# Variation of a difference of flat minima

[Order and accuracy](main-asymptotic.md) · [D-CELL](def-cell-energy.md) · [D-FLAT](def-flat-capacity.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-CELL-DISTORTION](lem-cell-distortion.md)

Use $E(a,b)=E(1;a,b)$ and the forced minimum $E^\times$ of
L-CONTACT-COST. Put $s=\log z$, $a=z\theta$, $b=z(1-\theta)$,
$0<\theta<1$. Subtract a function that can be summed along a
single branch of the tree,

$$
\begin{aligned}
J(a,b)&=1+E(a,b)-E(a,z)-E(z,b),\\
P(a,b)&=\min\{1,1/(2\min(a,b)\max(a,b)^3)\},\\
K(s,\theta)&=J(a,b)-P(a,b).
\end{aligned}
$$

On any interval $I$ of fixed bounded length with $z\asymp Z$
write $B(Z)=\min(Z^{-4/3},Z^{-4})$. Then

$$
\sup_{s\in I}|K(s,\theta)|
+\int_I \left(|K_s|+\theta(1-\theta)|K_\theta|\right)\,ds
\ll B(Z). \tag{1}
$$

Bounds involving both derivatives hold for almost every $\theta$.
The separate radial bound holds for every $\theta$. The functions
are locally Lipschitz by the finite cutoffs in D-CELL and the
[length comparison](lem-cell-distortion.md). The same comparison
applies to a forced split by working on the two children and
applying it to each full row. In particular all integrations of
first derivatives below use absolutely continuous restrictions.
By [the contact calculation](lem-contact-cost.md#optimizing-the-two-incident-lengths)
we already have, uniformly in $\theta$,

$$
K(s,\theta)=-2(g_1-g_2)z^{-4/3}+O(z^{-1/3})
\qquad(z\downarrow0). \tag{2}
$$

The variation estimate needs cancellation between cell energies
that individually can be much larger than the right hand side.

## Relative changes of two positive differences

For an arbitrary finite collection of disks in $|\xi|\le L$
consider the real Möbius map $T(\xi)=\xi/(1-h\xi)$ with
$\epsilon=|h|L$ small. It changes each of the following
nonnegative numbers by at most a relative $O(\epsilon)$,

$$
C(A)-C(B)\quad(B\subset A),\qquad
C(A)+C(B)-C(A\cup B).
\tag{3}
$$

To prove this, pull back the transformed potentials by $T$.
For a single set $A$ one has
$V_{TA}(T\xi)=(1+O(\epsilon))V_A(\xi)$ by comparison of
the two height data on $A$. Both functions are bounded and
have zero data on the rest of the real axis except possibly
at a single pole, which does not affect comparison. The
second potential difference in (3) equals $V_B$ on $A$
and $V_A$ on $B$. Apply the same comparison off their union.

For the first difference the data on $A$ are
$Y_B=\operatorname{Im}\xi-V_B$. On $|\xi|=4L$ the change in
$Y_B$ after pullback is $O(\epsilon)\operatorname{Im}\xi$
by the single-set comparison. There $Y_B$ is at least
$(15/16)\operatorname{Im}\xi$ by the half-disk formula.
Propagate the relative estimate inside the circle by harmonic
comparison with zero data on $B$ and the diameter. This compares
the data on $A$ and hence the bounded differences everywhere.

Finally an original nonnegative difference of potentials is
harmonic outside radius $L$ and vanishes on the exterior
diameter. It has the same relative far-field estimate as
[single potentials](def-flat-capacity.md#far-field-and-continuity)
by the identical positive Poisson integral. At $\xi=T^{-1}(iY)$,
$\operatorname{Im}\xi/|\xi|^2=1/Y$ and $L/|\xi|=O(\epsilon+L/Y)$.
Multiplying the comparisons by $Y$ and sending $Y$ to infinity
proves (3), also when a difference vanishes.

## Variation with a forced split

Call the sum of the separate capacities $C_s$ and the joined
one $C_j$, using subscripts here as labels. Write $S,T$ for
minimizers of the separate and joined problems with the root
split forced in both. They may be chosen with the split set
of $T$ contained in that of $S$. In fact $C_s-C_j$ decreases
under refinement, since it counts paths hitting both sides
as in [the two-hit estimate](lem-contact-cost.md#contacts-and-all-the-other-disks).
For the separate objective $F_s$ and the joint one $F_j$ this
and submodularity of $F_s$ give

$$
F_s(S\vee T)+F_j(S\wedge T)\le F_s(S)+F_j(T).
$$

Minimality gives equality, so use the union and intersection.
Let $N=|S|-|T|\ge0$ and $D=D^\times(a,b)$. With
$A=C_s(T)-C_j(T)$ and $L_0=C_s(T)-C_s(S)$ we have

$$
D=N+A-L_0,\qquad 0\le D\le A,\qquad L_0\le N+A .
$$

Here $A\ll Z^{-4/3}$ for small $Z$, by (4) of L-CONTACT-COST
and the single incident lengths there. It is bounded on compact
positive scales by the same result. When $Z$ is large the shorter
child has length $O(Z^{-2})$, giving $A\ll Z^{-4}$ by its single
cost. Thus $A\ll B(Z)$ everywhere.

At fixed $\theta$ multiplying the objectives by $z^4$ gives
the same two problems at denominators $\theta,1-\theta$
with price $z^4$ per leaf. The derivative of $z^4D$ in that
price equals $N$ almost everywhere, by finite minimization
of affine functions on compact scales. Consequently
$\partial_s D=4(N-D)$, and integration gives
$\int_I (N+|D_s|)\,ds\ll B(Z)$.

Place the new vertex at zero. Increasing $\theta$ by $d$ at
fixed $z$ changes **every** descendant position by $T$ above
with $h=z^2d$. Indeed its initial endpoints are $-1/(az)$
and $1/(bz)$ and the homogeneous columns undergo the same
linear map, which preserves addition. Thus
$\epsilon\le |d|/\min(\theta,1-\theta)$. At differentiability
points differentiate the active minima with the selected
trees fixed. This is valid since an active function touches
the minimum from above. For fixed trees $N$ is constant,
and both $A$ and $L_0$ are sums of differences of type (3).
We conclude

$$
\theta(1-\theta)|D_\theta|\ll A+L_0\ll B(Z)+N .
$$

This proves (1) for $D^\times$ in place of $K$. It immediately
gives (1) for small $Z$ since $K=-D^\times$ there.

## Where the root can be omitted

On compact positive scales an unsplit root requires $\theta$
bounded away from zero and one, by the single split trial
$1/(2abz^2)\le1$. Here the finite cutoff and length comparison
suffice. On the remainder the root is forced and the elementary
term $P$ has bounded logarithmic derivatives.

For large $z$ take $a\le b$ by reflection. Put $J_0=1/(2abz^2)$,
the drop in the sum of single-disk capacities. The right child
is too short to split. If $J_0\le1$ the left child also stays
unsplit in its separate minimum. Indeed the only possible
further splits follow the branch based at $a$, all side
intervals having length at most $1/b^2$. The first drop in
the capacity of the incident disk alone is

$$
\frac{1}{4a^2}\left(\frac1{z^2}-\frac1{(z+a)^2}\right)
=J_0\,\frac{b(2z+a)}{2(z+a)^2}<1
$$

and subsequent drops decrease. The row always costs at least
its incident disk. If $J_0>1$, splitting already improves on
one leaf. These two observations give exactly

$$
J=\min(1-D^\times,J_0).
$$

Subtract $\min(1,J_0)$. The result has size $O(Z^{-4})$.
Its derivatives are controlled by those of $D^\times$ except
in $1-O(Z^{-4})\le J_0\le1$, where they may also include
the derivatives of $J_0$. The latter are bounded in the
directions $\partial_s,\theta(1-\theta)\partial_\theta$ there,
and the set of such $s$ has length $O(Z^{-4})$ for fixed
$\theta$, since $\partial_s J_0=-4J_0$.

It remains to compare $\min(1,J_0)$ with $P$. Before clipping,
the difference is
$(1/(2ab^3))(1-(b/z)^2)=(z+b)/(2b^3z^2)$,
of size $O(Z^{-4})$ with the same derivative bounds.
The possible mismatch of the clipping decisions is handled
by exactly the preceding interval estimate. This proves (1).
