---
id: L-WALL-OFFSET
status: proved
statement: "Truncate both wings of an interior vertex at inverted distances ≍p^(−3/5) from the center. For two choices of terminal walls ≍p^(−4/3), subtract the change of the two incident disks alone from the flat capacity change. A bounded common translation of the inverted grid and walls changes this remainder by O(p^(−4/3) p^(8/5) log(2/p)), uniformly under the mesh bounds."
requires: [D-FLAT, L-PINNED-ARMS, L-CONTACT-COST, L-ARM-PRECISION]
---

# The effect of a fractional grid offset on the two-wall cost

[Order and accuracy](main-asymptotic.md) · [D-FLAT](def-flat-capacity.md) · [L-PINNED-ARMS](lem-pinned-arms.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-ARM-PRECISION](lem-arm-precision.md)

Use the flat half-plane and length units of L-CONTACT-COST.
At a vertex of scaled denominator $p$ put
$$
 N=p^{-4/3},\quad K_0=p^{-3/5},\quad D=1/(p^2 K_0)=p^{-7/5}.
$$
Use the inverted coordinate $z=1/(p^2\bar X)$ about this
vertex, placed at $X=0$. Keep on either side only the unit
cells starting at absolute inverted distance $\asymp K_0$
and continuing out to the terminal wall, including all
their subtrees. This retains two contiguous wings, leaving
a central gap in $z$. In $X$ these are just the two rows
from the vertex out to distances $\asymp D$.

Compare two choices $k,\tilde k$ of the two wall positions
in absolute inverted coordinates, all comparable to $N$,
on their prescribed unit progressions. As in
[L-ARM-PRECISION](lem-arm-precision.md#interpolating-at-one-or-two-walls)
the rows agree up to early stops at fixed small multiples
of $N$ after rounding. The later unit cells are unsplit.
All rows have the two mesh bounds. Write $E$ for the
flat capacity change of the truncated rows **minus** the
change of their isolated incident pairs.

Translate the entire inverted picture by a real $s$,
including both wall configurations. Use the same definition
of $E(s)$ with **the translated incident lengths** in the
subtraction. Thus the right wall distances increase by $s$,
the left ones decrease by $s$. We claim
$$
 |E(s)-E(0)|\ll N p^{8/5}\log(2/p)\qquad (|s|\le 2).          \tag{1}
$$

## A real bound

For real $|s|\le c K_0$, all four rows are transformed in
the $X$ variable by $T_h(X)=X/(1+hX)$, $h=p^2s$, with
$|h|D\le c$. Denominators acquire factors $1+hX$ at
their respective real positions, bounded above and below
for small $c$. This follows by shearing homogeneous
columns. The mesh and determinant estimates persist.
Uniformly,
$$
                         |E(s)|\ll Np.                       \tag{2}
$$
Indeed the outer parts are the same for the two trials.
All unsplit cells after the early stops cost $O(1)$ in
total by [the sum of their squared lengths](lem-pinned-arms.md#one-local-comparison).
The interaction of either incident disk with all
nonincident disks is $O(p^{-1/3})=O(Np)$ by
[the dyadic mass estimate](lem-contact-cost.md#contacts-and-all-the-other-disks).
The proof uses just the determinant separation and length
bound on each side, also for truncated rows.

## Holomorphy on the scale of the gap

For a fixed row in $|X|\le C D$ use the conformal map $g$
from its upper complement to the upper half-plane,
normalized at infinity by
$$
 g(X)=X+c_1/X+O(X^{-2}).
$$
The exterior of the graph is simply connected.
Reflection on the real line near infinity gives this
normalization, with $c_1$ equal to its [capacity](def-flat-capacity.md):
$\operatorname{Im}(X-g(X))$ is bounded and has the
required boundary data. On $|X|\ge C' D$,
$g-X=O(D^2/|X|)$ with the corresponding derivative
bounds, after increasing $C'$. For example the imaginary
part has this bound by comparison with the containing disk
and odd reflection, its gradient gives
$g'-1=O(D^2/|X|^2)$, and radial integration gives the
stated estimate.

For $0<|h|\le c/D$ real, the new capacity is
$$
 -\frac1{6h^4}\{g,-1/h\},\qquad
 \{g,u\}=\frac{g'''(u)}{g'(u)}
                 -\frac32\left(\frac{g''(u)}{g'(u)}\right)^2. \tag{3}
$$
Indeed precompose with $T_h^{-1}$ and postcompose with a
real fractional linear transformation normalizing infinity.
The Schwarzian derivative is unchanged by postcomposition
and multiplies by the squared derivative under this
precomposition, by direct differentiation. Its coefficient
at $X^{-4}$ is minus six times the capacity. Since
$T_h^{-1}$ tends to $-1/h$ with derivative asymptotic to
$1/(h^2X^2)$, this proves (3). The transformed real
intervals have no pole and the semicircles stay on their
finite sides. Formula (3) extends holomorphically to
complex $|h|\le c/D$, bounded by $O(D^2)$, by the derivative
estimates just given and the removable singularity at zero.

Apply (3) to the four capacities in $E(s)$. On a complex
disk of radius $c K_0$ we have $|E(s)|\ll D^2$.
The ratio $D^2/(Np)$ grows at most polynomially in $1/p$.
The [half-disk estimate](lem-arm-precision.md#the-small-analytic-remainder)
applied to (2), or the two-constants inequality for
$\log|E|$ followed by Cauchy's formula at radius
$c'K_0/\log(2/p)$, gives
$$
 |E'(s)|\ll (Np/K_0)\log(2/p)
$$
throughout the real segment $[-2,2]$. This proves (1).
