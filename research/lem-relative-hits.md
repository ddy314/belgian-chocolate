---
id: L-RELATIVE-HITS
status: proved
statement: "On a block of length l at distance e from the physical ends with l/e small, the fixed-tip loss, positive differences of nested losses, and savings from joining two rows agree with the corresponding flat quantities times w(x) up to relative O(l/e), uniformly over finite rows and x in the block."
requires: [L-RESPONSE, L-EFFECTIVE-RESPONSE, D-FLAT]
---

# Relative local estimates even for small differences

[Order and accuracy](main-asymptotic.md) · [L-RESPONSE](lem-boundary-response.md) · [L-EFFECTIVE-RESPONSE](lem-effective-response.md) · [D-FLAT](def-flat-capacity.md)

Use an interval of physical length $l$ at distance $e$ from
the nearer end in the logarithmic coordinate, and $x$ in
that interval. Assume $l/e$ small. Write $F$ for the
unscaled fixed-tip loss of L-RESPONSE and $C$ for the
flat capacity in the same physical lengths.
Each of the following three nonnegative quantities is
$w(x)(1+O(l/e))$ times the expression with $F$ replaced by
$C$:
$$
 F(A),\qquad F(A)-F(B)\quad(B\subset A),\qquad
 F(A)+F(B)-F(A\cup B).                                      \tag{1}
$$
The sets are finite unions of bottom disks on the given
interval. We do not subtract two relative-error formulas.

## Passing positive data to the original pole

On such a union $K$ prescribe bounded nonnegative hit data.
Use identical data in the half-plane and in the smooth
physical domain, with zero on the remaining boundary.
Write $V,W$ for the two solutions. In the exterior of $K$
the former has a far-field coefficient $a$ in the sense of
[D-FLAT](def-flat-capacity.md#far-field-and-continuity).
We prove
$$
 W(0)=\pi p(x)a(1+O(l/e)),                                  \tag{2}
$$
where $0$ on the left is the original disk pole, and $p$ is
the smooth exit density. We may assume $a>0$ since otherwise
the first angular moment of the nonnegative exterior solution
is zero and the same identically zero exterior solution works
in the physical domain.

For a sharper comparison than the leading far field, expand
about $x$, writing $\zeta-x=r e^{i\theta}$:
$$
 V(\zeta)=a r^{-1}\sin\theta
     +b r^{-2}\sin(2\theta)+O(a l^2 r^{-3}\sin\theta),
 \qquad |b|\ll a l \quad(r\ge 4l).
$$
Indeed on the circle of radius $2l$ each sine coefficient is
bounded in modulus by the first times its index, by positivity
and $|\sin j\theta|\le j\sin\theta$. Expand outward by the
sine series as in D-FLAT. With $x'=x+b/a$ we obtain, for
$r$ larger than a sufficiently large multiple of $l$,
$$
 V(\zeta)=a\,\frac{\operatorname{Im}\zeta}{|\zeta-x'|^2}
             (1+O(l^2/r^2)).
$$
This follows by expanding the translated kernel to two terms.

Use an outer radius $c e$ as in
[the uniform local comparison](lem-boundary-response.md#uniform-local-approximation).
On half this disk, off $K$, that argument gives
$$
 |W-V|\ll a\,\operatorname{Im}\zeta/e^2.                     \tag{3}
$$
For clarity, the supremum of $W$ on the outer half-circle
is at most its supremum on the concentric half-circle of
half the radius, by exterior comparison. From the latter
stop on $K$, the diameter or the outer half-circle.
The contribution from $K$ is at most $V=O(a/e)$, by
nonnegativity, and the probability for the last event
is bounded away from one. This gives the same $O(a/e)$
bound on the outer circle. Apply comparison to the
difference, which vanishes on $K$ and the diameter, using
the half-disk escape probability $O(\operatorname{Im}\zeta/e)$
in the smaller half-disk.

At $r=\sqrt{le}$, (3) and the translated expansion compare
$W$ to $\pi a$ times the smooth Poisson kernel at $x'$
to relative $O(l/e)$ by
[the analytic remainder estimate](lem-effective-response.md#shrinking-the-compact-interval).
Here $|x'-x|=O(l)$ and the distance from $x'$ to either
end is $\gg e$, so its kernel has additive remainder
$O(\operatorname{Im}\zeta/e^2)$ after the leading term.
Comparison outside this circle evaluates the result at
the pole. The corner charts give
$p(x')=p(x)(1+O(l/e))$. This proves (2).

## Which data occur in the differences

The smooth payoff $U$ satisfies
$U(\zeta)=d(x)\operatorname{Im}\zeta(1+O(l/e))$
throughout the block and on the half-circle of radius $4l$
about $x$. This follows from $d(x)\asymp1/e$ and
second derivatives $O(e^{-2})$ by reflection.
For a single hit (2) immediately proves (1), since
$w=\pi p d$. Locally, (3) also gives
$$
 V_B^\Omega=d(x)V_B+O\big((l/e)d(x)\operatorname{Im}\zeta\big)
$$
throughout the half-circle and its interior off $B$:
use $a=C(B)\ll l^2$ for the problem with height data.
On the half-circle $V_B\le \operatorname{Im}\zeta/16$
by the single half-disk of radius $l$. Thus there
$$
 U-V_B^\Omega=d(x)(\operatorname{Im}\zeta-V_B)(1+O(l/e)).
$$
Comparison with zero data on $B$ and the diameter propagates
this **relative** estimate inside. For $B\subset A$ these
are the data of the potential difference on $A$. Now (2)
applied to the nonnegative flat data
$\operatorname{Im}\zeta-V_B$ on $A$ proves the second claim
in (1). For the third the data on $A$ are $V_B^\Omega$ and
on $B$ are $V_A^\Omega$. We need a relative estimate
for these, not the preceding additive estimate.

For this last comparison use (3) again with the appropriate
single capacity $a$. On the whole region $|\zeta-x|\le4l$
the flat potential off its hull is at least
$c' a\,\operatorname{Im}\zeta/l^2$. Indeed on a fixed
sufficiently large multiple of $l$ this follows by the
positive far-field expansion. Propagate inward by comparison
with $c'a\,\operatorname{Im}\zeta/l^2$, using $a\le l^2$
and the height data. For an empty hull it is immediate.
Thus the additive error of (3) is a relative $O(l^2/e^2)$
there. Allowing for the payoff approximation, the data
on both sets are $d(x)$ times their flat versions up to
relative $O(l/e)$. Apply (2) once more. This proves (1).
