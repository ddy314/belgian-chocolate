---
id: L-ONE-GAP
status: proved
statement: "In an endpoint-fixed component of T-SIMPLEX, constrain j−1 occurrences of an interior run of multiplicity j≥2 to coincide. Over any closed superlevel strictly above the preceding even threshold and strictly below the tree value, their common location has its two extrema at the cutoff. They occur at the one-gap maps splitting just this run into a singleton and the remaining group. The bounds pass to full-degree maps at the preceding threshold."
requires: [T-SIMPLEX, L-VARIATION, L-SUPERLEVEL, D-FIBERS]
---

# Bounding a marked cluster by two one-gap maps

[Structure](main-structure.md) · [T-SIMPLEX](thm-component-simplex.md) · [L-VARIATION](lem-variation.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [D-FIBERS](def-three-fibers.md)

Fix the endpoints $a=-1$, $b=1$ in the
[simplex theorem](thm-component-simplex.md).
For an interior run of multiplicity $j\ge2$ consider maps
having a group of $j-1$ coincident entries there. The last
entry can be on **either** side or coincide with the others.
When $j=2$ either entry may be the indicated group.
Take the extrema of its location in the segment coordinate
$t$, or equivalently in $A=(1+t)/(1-t)$. The constrained
graphs of locations are compact at the indicated cutoff.

## Excluding other gaps

Suppose there are $h\ge1$ open within-run gaps, so the
remaining critical count is $h+1$. With the marks grouped as
at this point, write $B$ for the [jet divisor](lem-variation.md#local-constraints)
of degree $2d-1-h$. At fixed $\alpha$ and $h\ge2$ the variation
numerator

$$
W=(t^2+\alpha^2)B
$$

is allowed. It moves **every** interior mark with nonzero
velocity. Indeed divide by $P'R-PR'$ in the notation
$f=P/R$ of [D-FIBERS](def-three-fibers.md). At each interior
mark the orders cancel exactly and the negative quotient
is its velocity. The jet and nonreal constraints have full
rank, so these are velocities of actual curves. Neither
extremum can occur here.

Above the cutoff the same exclusion works for $h=1$ with
$\alpha$ free. Take $W$ equal to $B$ times a real linear
polynomial chosen to give the prescribed nonzero imaginary
velocity of the one-point at $i\alpha$. We compute the
velocity explicitly. Let $k$ be the gap critical point and $c>3$ the
outside one. The rational field of mark velocities
$-W/(P'R-PR')$, with $\log\delta$ as parameter, is

$$
v(t)=\frac{1-t^2}{c-t}\left[
\alpha^2+ct+\frac{c(\alpha^2+t^2)}{k-t}\right]. \tag{1}
$$

Indeed it has the required poles, zeros at the two endpoints,
growth at most linear, and value $i\alpha(1+\alpha^2)$ at
$i\alpha$. These determine it uniquely by the two real
degrees of freedom. The bracket cannot vanish on the segment
away from $k$. After multiplication by $k-t$ it is
$\alpha^2(k+c-t)+ckt>0$, since $c>3$, $\alpha>4$ and
$|k|,|t|\le1$. Thus only the cutoff can supply the extrema
when there is a gap.

## Splitting at first order

If the chosen run is entirely coincident and another gap
is open, keep $\alpha$ fixed. One can separate the run into
a group of $j-1$ and a singleton, placing their weighted
center at the old mark to first order. More precisely,
write the group's parameter as $x+\tau$, the singleton's as
$x-(j-1)\tau$, with $x$ now an unknown center. The derivative
of their product at $\tau=0$ vanishes for fixed $x$.

To justify the perturbation, use the three product lists as
in [the ordinary-distance chart](thm-component-simplex.md#global-coordinates).
With the existing multiplicities the coefficient equations
have full row rank at fixed $\alpha$ since there is at least
one open gap. This is the jet calculation with the nonreal
pair fixed. Equivalently the $d+h-1$ unknowns are the
$d+h-2$ interior positions and numerator scale, with $d$
equations whose kernel has dimension $h-1$ by the divisibility
and the two nonreal conditions. Split the product as above
and solve for a nonsingular block, holding the other variables
constant. All corrections are $O(\tau^2)$. Both signs of
$\tau$ are possible, excluding an extremum. At the tree use
the same argument with $\alpha$ free, since the tree is
strictly above the cutoff and its square system is nonsingular.

Thus at either extremum the **only** gap is in the chosen
run, with multiplicities $1,j-1$ in one of the two orders.
There is exactly one map per such slot at the cutoff by
[T-SIMPLEX](thm-component-simplex.md). For $j=2$ the same
map gives both bounds. In general the two bounds are the
positions of the larger groups, with the smaller position
coming from the singleton on the right. This follows near
the tree from the weighted-center calculation and throughout
by (1), which moves the left mark to the right and the right
mark to the left as $\delta$ increases.

## Taking the lower level

If $\delta(P)>\delta_{2m}^*$, the one-gap bounds have one-sided
limits as the cutoff decreases to $\delta_{2m}^*$, by nesting
of the superlevels. A full-degree map of the same runs at that
last level is a limit from above preserving the grouped
multiplicities. Indeed it has an open gap, since otherwise it
is the tree. The jet calculation permits increasing $\alpha$
locally with the same real groups and marked endpoints.
This proves the asserted bounds there as well.

For computing the limiting bounds there are two useful
certificates. A full-degree ordered solution with the one
specified gap at the preceding level suffices, because it
continues upward and uniqueness then holds. A degeneration
to an optimal tree of the preceding degree can also be
certified by an [ear insertion](lem-ear-insertion.md).
