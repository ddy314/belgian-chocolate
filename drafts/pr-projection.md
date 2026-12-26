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

## Integration review

The degree loss is resolved by a single extra critical point on the
positive exterior ray. In the disk, use the outer trace with a primitive
column of both variable entries. This handles the range from cap eight
on. Real inverse faces determine the necessary side of the exterior
triangle. The ratio of discarded even parts also forces every equality
case after reversal.

At odd caps, fixing imaginary-axis factors and maximizing their count
including infinity gives a residual rank bound. Same-parity coefficient
sums and interlacing yield sharp answers at five and seven. In the
seventh-order calculation, optimizing only the projected cubic misses
the constraint from the even part. Use the two smaller roots for the
interlacing test, reduce to a polynomial inequality, and check the
unbounded range separately. Exploratory numerical optimizations using
nonnegative prefix sums suggested the active indices. They did not
certify stability. The final identities and rational bounds are self-contained.

The face decomposition also yields an exact binary tree formula.
Compare exit probabilities at a common tip, then use a mesh weighted
at both endpoints. This proves the two-sided order of the gap.
Recheck the single-annulus estimate, root brackets and linear
combinations at integration. Promote the validated arguments in
separate logical commits and remove this working record.

## Final review additions

The fixed boundary matrix admits a stronger rank argument via the
cross product of two kernel vectors. For primitive odd triples three
parity minors give the opposite inequality. At an improving odd
maximum the number of strictly stable roots is therefore exactly
the cap, ruling out even the two-exception extension of the displayed
family. An odd lift is equivalent to the signed residue inequalities.

For even caps the residue calculation survives splitting of multiple
roots in a first-order coefficient limit. This gives strict local
maximality of every tree and a linear global distance bound. Use
the tighter two-cusp estimate when the negative ray covers the
negative axis to identify all trees above the lower cutoff.

The lists at twelve and twenty have strict improvements with separate
rational contraction certificates. For the computer-assisted appendix
the first attempt solving from uniformly spaced vertices missed many
cases. Inserting a vertex into an already treated smaller tree,
updating the relative gaps and then testing a contraction box
recovers all cases. Recheck the centers independently with exact
rational ratios, inverse norm bounds and a separate enumeration of
the Farey triangles. Use no sampled assertion in the comparison.
