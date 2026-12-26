# Question and scope

[Q-CONFIGURATION](../research/conj-configuration.md) for even caps and
[Q-SIX](../research/conj-six.md) for every numerator in
[D-STABILIZATION](../research/def-stabilization.md). Work against the
[structure map](../research/main-structure.md). This document is a working
record pending integration.

## Derivations and tentative claims

Write $u=s^2$, $a^+=a_\delta(-s)$ and $Q=a_\delta a^+$.
Apply the odd part divided by $s$ to $a^+z=Qx+(u-1)a^+y$.
The resulting $L=QH+(u-1)K$ consists of polynomials in $u$ with only
nonpositive roots by the argument principle on the imaginary axis.
Degrees at cap $2m$ are bounded by $m+1,m-1,m$ for $L,H,K$.
Reversing the controller switches the gain sign. Homogeneous limits
still yield strict controllers at smaller parameters by clearing the
linear fractional substitution at the budget.

For $m=3$, put $H=u^2+bu+a$, $T=4\delta^2-2$ and $D=2-T$.
The constraints include
$1\le D(1+b+a)$, $b-T+1\le D(1+b+a)$, $b\ge(T-1)a$ and
$4a\le b^2$. Splitting at $b=T$ should give the sharp bound and
identify the projected equality case.

## Proof in progress

Use $t=(u+1)/(u-1)$ and $f=(u-1)K/L$. The exceptional fibers are
$\infty$ over zero and $\pm i\alpha$ over one, where
$\alpha=\delta/\sqrt{1-\delta^2}$. All other points over $0,1,\infty$
are in $[-1,1]$. The main issue is to force $f(1)=0$ for monic
normalization. Count the critical points outside the three fibers.
With at least two, infinitesimal polynomial interpolation and the
implicit function theorem move $i\alpha$ upward while keeping the real
multiplicities and endpoints. With at most one, the faces over the two
half-planes should force the outer face to touch the nonreal one-point
by a modular monodromy estimate. Check the side labels and the order
of the three loops carefully. At caps from eight onward a cubic
construction should give $\alpha>4$ for this estimate.

## Computations

The arithmetic in this draft is exploratory. Expand
$Q(u)(u+p)^3+(u-1)(2p(p^2-1)u+p^3)$ with $T=p+1/(3p)$.
The residual linear coefficient vanishes if $3p^3+3p^2-8p-6=0$.
Check all signs by hand. Use the existing repository checks at
integration. No numerical search is a premise.

## Failed routes and counterexamples

Compactness alone leaves open the loss of the leading term. Nor does a
full-degree pair with equal numerator and denominator degrees automatically
give both leading coefficients equal to one. A proof must address the
position of the endpoint relative to the zero fiber.

## Proposed integration

Give projection, variations and monodromy their own nodes. Update the
existing questions, maps, references and running guide. Keep the
degree-one obstruction separate from the even-cap theorem. Check whether
the variational argument also proves strict improvement and gives a
finite list of isolated systems.
