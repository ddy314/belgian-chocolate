---
id: T-ODD-TREE
status: proved
statement: "At n=2m+1≥9 every positively oriented primitive maximum has the tree of a next-even candidate. An interior vertex v of color H,K,L contributes exactly j_v−1 copies of a single imaginary pair to x,y,z respectively. The endpoint multiplicities give loss 2j₀−1 in y and order 2j₁−1 at zero in z. All other roots are strictly stable and their three degrees follow from the vertex counts."
requires: [L-MOVING, L-BOUNDARY-RANK, T-ODD-STRUCTURE, T-TREE-FACTORS, L-CLOSURE]
---

# The odd rule for the same colored polygon

[Structure](main-structure.md) · [L-MOVING](lem-moving-root.md) · [L-BOUNDARY-RANK](lem-boundary-rank.md) · [T-ODD-STRUCTURE](thm-odd-structure.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-CLOSURE](lem-closure.md)

Take the [polygon rule](thm-tree-factors.md#the-rule) at cap
$2m+2$. Let $p,q,r$ count its vertices of colors $H,K,L$,
**including** the endpoints of the latter two colors.
For a positive primitive maximum at cap $2m+1\ge9$ the
[associated tree](lem-moving-root.md) has the following rule.

| Part of the data | $x$ | $y$ | $z$ |
|---|---|---|---|
| Interior vertex of its color | $(s^2+A_v)^{j_v-1}$ for $H$ | $(s^2+A_v)^{j_v-1}$ for $K$ | $(s^2+A_v)^{j_v-1}$ for $L$ |
| Degree lost | $0$ | $2j_0-1$ | $0$ |
| Order at zero | $0$ | $0$ | $2j_1-1$ |
| Strictly stable degree | $2p+1$ | $2q-2$ | $2r-2$ |

Here $j_0,j_1$ are the corrected incidences at the vertices
$0,1$ of the Farey partition. Omit factors of exponent zero.
The remaining $A_v$ are positive and strictly decreasing in
the polygon order. The values of these parameters can differ
from those of the even solution. The point is to determine
**all** the multiplicities, including the two ends, from the
same combinatorial data.

[L-MOVING](lem-moving-root.md) gives the strict degrees and
the number of fixed entries per run. We prove that those entries
cannot split, and that the end entries must occur at the ends.

## A signed stationarity condition

Keep the notation $x=D_x X$, $y=D_y Y$, $z=s D_z Z$ of
[L-MOVING](lem-moving-root.md) and set

$$
A=a_\delta D_x,\qquad B=(s^2-1)D_y,\qquad C=-sD_z.
$$

Then $AX+BY+CZ=0$. The three row entries are pairwise coprime.
The strict degrees $k_x,k_y,k_z$ sum to $n$.
For the coefficient matrix of [L-BOUNDARY-RANK](lem-boundary-rank.md)
the kernel and cokernel are one-dimensional. A concrete real
functional on the output polynomials is

$$
\Lambda(h)=\sum_{C(\zeta)=0}\operatorname{Res}_{s=\zeta}
\frac{h(s)Y(s)}{C(s)A(s)}\,ds .
$$

It annihilates each column. For $C$ this is immediate. For
$A$ the residues of $wY/C$ sum to zero when $\deg w\le k_x$
because $\deg C=n+2-k_z$ and the quotient is $O(s^{-2})$.
For $B$ use $BY=-AX-CZ$ and the same reasoning for $wX/C$,
$\deg w\le k_y$.

Write $A_i=A,B,C$ and $X_i=X,Y,Z$ in the order $x,y,z$.
At a finite root $v$ of the boundary factor in row entry $A_i$
put $g_i(v)=\Lambda(A_i X_i/(s-v))$. Then, with evaluations at $v$,

$$
g_x=-XY/C,\qquad g_y=-YZ/A,\qquad g_z=-ZX/B . \tag{1}
$$

For $x$ take the missing residue at $v$ of $XY/(C(s-v))$.
For $y$ use $BY=-AX-CZ$ to get $XY/C$ at $v$ and then
$AX=-CZ$ there. For $z$ the sole residue gives $ZY/A$ and
$AX=-BY$ there. In particular $g_z(0)>0$ since $B(0)<0$,
so the functional is nonzero.

At every interior fixed entry with $v=i\omega$, $\omega>0$,
we claim

$$
g_i(i\omega)>0\quad\text{and real}. \tag{2}
$$

At the simple rank defect the differential of the determinant
is a fixed nonzero scalar times $\Lambda(\dot M(X,Y,Z)^t)$
by the adjugate formula. Varying the common frequency parameter
of a factor $(s^2+\omega^2)^j$ gives, up to the positive factor
$j$, the imaginary part of $g_i(i\omega)$ divided by $\omega$.
This must vanish by [stationarity](lem-boundary-rank.md#at-a-maximum).

For the sign, replace one copy of $s^2+\omega^2$ by
$s^2+2\tau s+\omega^2$ and one origin factor $s$ of $z$ by
$s+\sigma$. The corresponding functional derivatives are
$2\operatorname{Re}g_i(i\omega)$ and $g_z(0)>0$.
If the former were negative, prescribe the new parameter
$\delta+\tau^2$ and solve the determinant equation for $\sigma$
by the implicit function theorem. Then $\sigma(0)=0$ and
$\sigma'(0)>0$. For small $\tau>0$ both factors are stable.
A nonzero maximal minor persists, so the residual kernel vector
can be chosen continuously with unchanged strict stability and
degrees. This contradicts [maximality](lem-closure.md).
None of the quantities in (1) can vanish at the indicated
points. This proves (2).

## The phase at a fixed entry

Read the runs in **increasing** $t$, the reverse of polygon
order. Write $N_i$ for the number of earlier runs of color
$i=x,y,z$ corresponding to $H,K,L$. Write $\nu_i$ for the
sum of $j_v-1$ on those runs, and $b_i=N_i+\nu_i$ for their
total multiplicity. Let $N=N_x+N_y+N_z$. In the following
table the congruences are modulo two.

| Current color | Prefix parities |
|---|---|
| $x$ | $b_z\equiv N,\ b_y\equiv N+1$ |
| $y$ | $b_x\equiv b_z\equiv N+1$ |
| $z$ | $b_x\equiv b_y\equiv N$ |

Indeed at a mark in the current run, the signs of the two other
projected entries in $u$ are $(-1)^{b_i}$ for their respective
colors. Start just before $u=0$ with positive constant factors
and count roots from $t=-1$ including that endpoint. Since
$L=QH+(u-1)K$ with $Q>0$ and $u-1<0$, those two signs are
opposite at an $x$ mark and equal in the other two cases.
At $-1$ the other two signs are positive. On passing to the
next, different, color one of the two counts stays unchanged.
The sign rule determines the second, giving the table by
induction. One may use any interior pencil parameter avoiding
collisions.

Use the phases $\psi_i,\theta$ of [L-MOVING](lem-moving-root.md#the-moving-roots).
For a positive finite fixed frequency in the current run of
color $i$, take $j=y,z,x$ respectively when $i=x,y,z$.
Then

$$
\psi_i(\omega)+\psi_j(\omega)-\theta(\omega)
=(N_i+N_j+1/2)\pi . \tag{3}
$$

To verify the congruence modulo $2\pi$, at an $x$ entry use
$g_x=XY/(sD_z)>0$. Thus $\arg X+\arg Y$ equals
$(\nu_z+1/2)\pi$ modulo $2\pi$. At a $y$ entry use
$g_y=-YZ/(a_\delta D_x)>0$ and
$\arg a_\delta(i\omega)=-\theta$ modulo $2\pi$. This gives
$\psi_y+\psi_z-\theta\equiv(\nu_x+3/2)\pi$ modulo $2\pi$.
At a $z$ entry $g_z=ZX/((1+\omega^2)D_y)>0$ gives
$\psi_z+\psi_x-\theta\equiv(\nu_y+1/2)\pi$.
Here the signs of the other $D$ factors count precisely the
earlier fixed entries, including any at zero. The parity table
turns all three expressions into the right side of (3).

For equality in (3), the moving root in every other run stays
on its prescribed side of the fixed entry for the **whole**
pencil. Using the ranges of the moving phases and taking
limits at both ends of the pencil gives

$$
N_j\pi\le\psi_j\le(N_j+1/2)\pi,\qquad
N_i\pi\le\psi_i\le(N_i+3/2)\pi .
$$

For the second bound only the moving root of the current run
can lie on either side. If a preceding or following root of
that color is absent, the initial or final phase gives the
corresponding bound. Since $0<\theta<\pi$, subtracting
$(N_i+N_j)\pi$ from the left of (3) gives a number in
$(-\pi,2\pi)$. The congruence forces exactly $\pi/2$.

## Coalescence and the endpoints

The three left sides of (3), in the order $x,y,z$, are

$$
\arg X+\arg Y,\qquad
\arg Y+\arg Z+\theta+\pi/2,\qquad
\arg Z+\arg X+\pi/2 .
$$

They increase strictly with frequency. In the first and third
use $\deg X\ge1$, and in the second use the strictly increasing
$\theta$. Thus all finite positive fixed frequencies in one run
coincide. In the first run, of color $z$, equation (3) holds
already at zero by the starting phases. In the last run, of
color $y$, its limiting equality holds at infinity, with
$N_y=q-1$ and $N_z=r$. Neither run permits an interior fixed
frequency. Only the first and last runs can contain the two
endpoints. Each carries its $j_v-1$ fixed entries there, and
the extra odd order at each end from [T-ODD-STRUCTURE](thm-odd-structure.md)
gives the table.

## Use in exact selection

For a given tree one now has a single ordered list of positive
frequencies, one per interior vertex with $j_v>1$.
Use the square matrix of [L-BOUNDARY-RANK](lem-boundary-rank.md)
with exactly the factors in the table. Impose determinant zero
and its frequency derivatives zero, retain rank $n+2$, the
strict residual degrees, signs, stability and the indicated
order. Every retained solution gives a genuine relaxed triple.
For the maximum take the largest attained parameter from these
systems and the preceding even value. The proof of necessity
covers every primitive maximum, and
[T-ODD-STRUCTURE](thm-odd-structure.md) handles all nonprimitive
ones. Equivalently one can use the [uniform selector](thm-common-selector.md)
without a discrete tree stage.
