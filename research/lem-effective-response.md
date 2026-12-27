---
id: L-EFFECTIVE-RESPONSE
status: proved
statement: "The balanced gap differs from D by O(D^(3/2)) at small D. The response estimate on [β,1−β] has relative error O(√ℓ+ℓ/β²) for block length ℓ=o(β²), and the separated-row constant there can be taken O(β⁻⁵)."
requires: [L-RESPONSE, L-TIP, L-INCLUSION, L-EVALUATE, L-CONSTANT-EVAL]
---

# Rates for the slit and the lower boundary

[Order and accuracy](main-asymptotic.md) · [L-RESPONSE](lem-boundary-response.md) · [L-TIP](lem-tip-weights.md) · [L-INCLUSION](lem-inclusion-motion.md) · [L-EVALUATE](lem-harmonic-evaluation.md) · [L-CONSTANT-EVAL](lem-constant-evaluation.md)

## Rebalancing

Write $D=D(P)$ and use the two tip functions from
[L-TIP](lem-tip-weights.md), the probability of upper exit and
one minus the probability of slit exit. For $h$ near $H$ their
differences at zero between the smooth and partition domains,
in absolute value, are $O(D+\sqrt{|h-H|})$. This follows
by [the tip modulus](lem-harmonic-evaluation.md#a-uniform-range-and-modulus-for-the-tip)
and the two positive weights at $H$.

We need the same bound on the change of their **linear
coefficients** at the opened tip between $\Omega(P,h)$ and
$\Omega(\infty,H)$. We spell out the uniformity. First compare
the two domains at $h$. The two unsigned differences of the
probabilities are nonnegative harmonic in $\Omega(P,h)$ and
vanish on the slit. Open the tip by $\xi=\sqrt{z+h}$.
In a fixed small right half-disk, their inward derivatives
at the center are bounded by a constant times their values
at a fixed interior point on the positive radius. Indeed by
odd reflection in the diameter, the Poisson kernel difference
on the semicircle at half radius is bounded below by a positive
constant times the kernel derivative at the center, as in the
[inverted disk argument](def-flat-capacity.md#far-field-and-continuity).
Harnack along the real segment connects the interior point
to zero in the original domain. The constants are uniform for
small $D$ and $|h-H|$, since the mesh tends to zero.

Next compare the two smooth domains in their respective opened
coordinates. On a fixed small semicircle in $\xi$ the original
arguments $\xi^2-h$ and $\xi^2-H$ are a fixed distance from
the tips, and their displacement is $|h-H|$. At the same
argument the difference of probabilities is $O(\sqrt{|h-H|})$
by stopping on the changed slit portion and using the cut-disk
estimate with a fixed smaller radius. Moving the argument
horizontally adds $O(|h-H|)$ there, by smooth harmonic estimates
including reflection on each bank. At the diameter endpoints
use the common zero data. Thus the same square-root bound holds
for the difference of the two linear coefficients by the
Poisson formula on the opened disk.

If $h=h_P$ then both smooth probabilities there are at least
$s(P)$. The [factor-two comparison](lem-inclusion-motion.md#how-far-can-the-common-tip-be-from-balance),
the positive lower slope of $A_\infty$ [near balance](lem-constant-evaluation.md#circular-quantities)
and [L-TIP](lem-tip-weights.md) imply $|h_P-H|=O(D)$.
In the proof of the [tip weights](lem-tip-weights.md#the-weights-at-the-tip),
the error relative to the linear term on the exposed interval
is $O(\sqrt{|h_P-H|})$ by bounded harmonic reflection.
Thus the weight $b/(a+b)$ there differs from $\lambda$ by
$O(\sqrt D)$. Both individual losses are $O(D)$, proving

$$
g(P)=D(P)+O(D(P)^{3/2}). \tag{1}
$$

More generally, suppose $D=O(t)$ and the two smooth probabilities
at $h$ are $s_\infty+O(t)$. Then $|h-H|=O(t)$. The changes
of the probabilities for $P$ between $h$ and $H$ are $O(t)$
by domination of the upper change by its smooth counterpart
and the factor-two comparison. The same derivative argument
shows that their combination with weights $\lambda,1-\lambda$
changes by only $O(t^{3/2})$. The conclusion still holds when
the weights are perturbed by $O(\sqrt t)$ keeping their sum one.

## Shrinking the compact interval

Keep the notation $f,p,d,w$ of [L-RESPONSE](lem-boundary-response.md#the-density).
The corner charts give a holomorphic extension of $f$ to a
neighborhood of the whole real interval. On
$[\beta,1-\beta]$ we have $c\beta\le |f'|\le C$ and bounded
higher derivatives. The weight $w$ is positive and Lipschitz
on $[0,1]$ by the removable factors in the formula for it.
The inward derivative $d$ is bounded below by a positive
constant. By reflection in disks of radius comparable to
$\beta$, the second derivatives of $U$ are $O(\beta^{-2})$
within a sufficiently thin collar there.

In the [local comparison](lem-boundary-response.md#uniform-local-approximation)
use outer radius $R=c_0\beta$ and inner radius $r=\sqrt\ell$
for $\ell=o(\beta^2)$. The payoff error relative to $d(x)y$
is $O(\ell/\beta^2)$. The flat far field contributes
$O(\ell/r)$ and the outer boundary comparison contributes
$O(r^2/R^2)$. The smooth Poisson kernel is
$y/(\pi r^2)+O(y/\beta^2)$. Indeed the analytic remainder of
$f'(x)/(f(\zeta)-f(x))-1/(\zeta-x)$ is $O(1/\beta)$ on a disk
of radius comparable to $\beta$ by Taylor expansion and the
lower derivative bound. Its imaginary part on the smaller disk
is $O(y/\beta^2)$ by reality on the diameter and Cauchy's estimate.
Together these give the asserted relative error.

For separation at maximum length $a=o(\beta^2)$ the Poisson
kernel at a midpoint $s$ is bounded below on its own disk by
$c\beta^2 y/|I|^2$ and above on another group by
$C\beta^{-2}y/|x-s|^2$. In the latter bound use
$|f(x)-f(s)|\ge c\beta|x-s|$ and the $O(y^2)$ change in
the real part, since $|x-s|\ge a$ and $y\le a$. In both
bounds $|\operatorname{Im} f(x+iy)|$ lies between $c\beta y$
and $Cy$. Also $c y\le U\le C y/\beta$ by reflection and
the inward derivative estimates. Substitution in
[the group comparison](lem-boundary-response.md#interactions-between-separated-groups)
gives $M_\beta=O(\beta^{-5})$, as claimed.
