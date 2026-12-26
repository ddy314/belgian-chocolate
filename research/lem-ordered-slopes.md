---
id: L-ORDERED-SLOPES
status: proved
statement: "At a positively oriented primitive odd maximum of order ≥9 write v_i=ω_i² for the distinct finite positive fixed squared frequencies and r_i for the common parity ratio of the two other colors there. The numbers v_i/r_i strictly increase with v_i. At each i, multiplying by s(s+v_i/r_i), taking the odd projection and removing u+v_i gives a full-degree map in the same component at the same height, with both endpoint runs unsplit."
requires: [L-PENCIL-ENDS, T-PENCIL-RESIDUES, T-ODD-TREE, L-MOVING, L-ODD-PART, D-FIBERS, L-SUPERLEVEL, T-CANCELLATION-EDGES, T-TREE-FACTORS, T-LIFT-EQUALITY]
---

# An ordered family of quadratic projections

[Structure](main-structure.md) · [L-PENCIL-ENDS](lem-pencil-ends.md) · [T-PENCIL-RESIDUES](thm-pencil-residues.md) · [T-ODD-TREE](thm-odd-tree.md) · [L-MOVING](lem-moving-root.md) · [L-ODD-PART](lem-odd-part.md) · [D-FIBERS](def-three-fibers.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [T-CANCELLATION-EDGES](thm-cancellation-edges.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Let $n=2m+1\ge9$, $d=m+2$. Use the two rows $E+sB$ of
$(x,a_\delta(-s)y,a_\delta(-s)z)$, with $u=s^2$.
In increasing $t$ order the distinct interior fixed
positions $y_i$ have squared frequencies
$v_i=(1+y_i)/(1-y_i)$. The current color has $j_i-1\ge1$
fixed copies there. By [the local phases](lem-pencil-ends.md#local-phases)
the other two have common ratio $r_i=E/B=\sqrt{v_i}\cot b_i>0$.
For the current phase $a_i$ we have
$0<\sigma_i=a_i-b_i<\pi$ by
[T-PENCIL-RESIDUES](thm-pencil-residues.md#the-fixed-poles).
Put $c_i=v_i/r_i=\sqrt{v_i}\tan b_i$.

## Removing one common factor

Fix $i$. For $0\le C\le c_i$ set $D=v_i-Cr_i$ and take

$$
W(s)=s^2+Cs+D,\qquad
F_i(C)=\frac{(u+D)B+C E}{u+v_i}. \tag{1}
$$

This is a polynomial row. Before division it is the odd
projection after multiplication by the quasi-stable $W$.
At $u=-v_i$ the two other entries vanish by the choice of
$D$, and the current one has the fixed factor.
By [L-ODD-PART](lem-odd-part.md) the resulting three
polynomials have nonnegative coefficients and only
nonpositive real roots. The original odd row degree bounds
are restored, and the identity [D-FIBERS](def-three-fibers.md#equivalence)
is preserved. Thus (1) gives unreduced lists of degree
parameter $d$ at the same height. At $C=0$ it is the original
odd projection, of full degree by [L-PENCIL-ENDS](lem-pencil-ends.md).

For $C>0$ there is no common factor at either end. At zero
the first two entries have positive constants. At infinity
the denominator retains full degree in $u$ since the original
odd denominator does, and all signs in the sum are positive.
In the interior an extra cancellation can occur only at a
different fixed position $y_j$, with

$$
v_j=D+C r_j. \tag{2}
$$

Indeed a common zero before division must annihilate the
[two-row determinant](lem-pencil-ends.md#the-determinant-and-orientation).
At any position satisfying (2), including $i$, the two other
entries have simple zeros before division. After stripping
their fixed factors they are strictly stable factors, possibly
times $s$, multiplied by $W$. Their phase crosses a multiple
of $\pi$ with positive derivative at the positive frequency.
Here $W$ has no zero at a positive imaginary frequency and
its phase derivative is positive, also for $D=0$.

For the current color the fixed multiplicity before division
is exactly $j_j-1$. In fact $\arg W(i\sqrt{v_j})=\pi-b_j$
and the prefix-subtracted current phase becomes $\pi+\sigma_j$.
This also rules out any further cancellation at $i$.

## Why two simultaneous removals are impossible

Suppose some projection first has a second cancellation
at $C=C_*>0$. Before that time each unreduced degree-$d$
map after the first removal has the original run word by
[L-SUPERLEVEL](lem-superlevel-tree.md), including at equality.
After the second removal the reduced degree is at most $d-1$.
Thus equality with the preceding even threshold is necessary,
and the reduced degree is exactly $d-1$ by
[T-LIFT-EQUALITY](thm-lift-equality.md). In particular only
one other position $j$ can satisfy (2).

Track the runs along the path from $C=0$ to $C_*$. In run
$i$, $j_i-2$ fixed copies stay at $y_i$ and two additional
marks straddle $y_i$ strictly, even in the limit. To see
the latter count, use [L-MOVING](lem-moving-root.md#the-moving-roots).
At $y_i$ the phase of the varying factor has reached
$(N_i+1)\pi+\sigma_i$, with $N_i$ the number of earlier runs
of this color. Of its moving roots exactly $N_i+1$ precede
$y_i$. For the initial color $L$ at $D=0$, count the
crossing at zero as the first, by continuity. As $C$
decreases to zero, the varying factor acquires the extra
root at $y_i$ from $u+v_i$, in addition to the original
moving root of run $i$. The ordered roots with indices
$N_i+1,N_i+2$ thus belong to that run. They straddle $y_i$
by the strict phase inequalities, and cannot leave their run
before the first cancellation. This argument counts the moving
roots separately even when one coincides with a fixed copy.
In the distinct run $j$ there are $j_j-1$ fixed copies and
one movable copy away from $y_j$ at the limit, by the same
phase calculation. Hence both runs are split.

By [the collision description](thm-cancellation-edges.md#what-a-collision-can-look-like)
a collision at an old vertex has only one split run.
A collision in the interior of an old leaf has exactly
two split runs, the two enlarged neighbors of the inserted
ear. Each has just two distinct positions. The straddling
in run $i$ therefore forces $j_i=2$. In run $j$ only
one copy can be at the cancellation position, forcing
$j_j=2$ as well. Removing the ear leaves two adjacent
interior vertices of multiplicity one. This is impossible
in a triangulation with at least four vertices by the
[polygon rule](thm-tree-factors.md#the-rule).

## Ordering and endpoints

If $v_i<v_j$ but $c_i\ge c_j$, then $r_j>r_i$ and
$C=(v_j-v_i)/(r_j-r_i)$ belongs to $(0,c_i]$.
It would give (2), which we just excluded. Thus the
$c_i$ increase strictly.

Finally $C=c_i$ gives $W=s(s+c_i)$. The first $L$ run
is fully at $-1$ because $(uB+c_iE)_L$ has one extra
zero at zero compared with $B_L$. The last $K$ run is
fully at $1$ because $(uB+c_iE)_K$ gains exactly one
degree in $u$ before division, leaving the original odd
row degree after division. These statements follow from
the [odd endpoint orders](thm-odd-tree.md). At this
projection the extra two moving copies in run $i$ are
strictly on opposite sides of $y_i$. All maps in (1)
are of full degree, whether the odd maximum improves
or ties.
