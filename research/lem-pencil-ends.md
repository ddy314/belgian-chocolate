---
id: L-PENCIL-ENDS
status: proved
statement: "At every positively oriented primitive maximum of odd order n=2m+1≥9 the whole projection pencil has full degree, including both endpoints even in a tie. For f_r=f_0(1+rk)/(1+rl) the leading scale p_r of the monic-denominator pair is strictly increasing. The determinant of the two rows has just the fixed real factors and t²+α²."
requires: [T-ODD-TREE, L-MOVING, L-PENCIL, L-PENCIL-CANCEL, L-ODD-DISPLACEMENT, T-CANCELLATION-EDGES, L-SUPERLEVEL, T-ODD-LIFT, T-TREE-FACTORS]
---

# The two end projections cannot cancel

[Structure](main-structure.md) · [T-ODD-TREE](thm-odd-tree.md) · [L-MOVING](lem-moving-root.md) · [L-PENCIL](lem-parity-pencil.md) · [L-PENCIL-CANCEL](lem-pencil-cancellation.md) · [L-ODD-DISPLACEMENT](lem-odd-displacement.md) · [T-CANCELLATION-EDGES](thm-cancellation-edges.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [T-ODD-LIFT](thm-odd-lift.md) · [T-TREE-FACTORS](thm-tree-factors.md)

Put $d=m+2$, $T=\alpha^2$. In the notation of the
[projection pencil](lem-parity-pencil.md) let $r=\eta/(1-\eta)$.
Use the unreduced pairs $(P_0,R_0),(P_\infty,R_\infty)$
of the odd and even rows respectively, **with the same**
positive normalization. Then

$$
f_r=\frac{P_0+rP_\infty}{R_0+rR_\infty}
=f_0\frac{1+rk}{1+rl}.
$$

Here and below $k,l,h$ are the ratios for $K,L,H$,
including the ratio of the two differences $R-P$ for $h$.
For $0<r<\infty$ there is full degree by
[L-PENCIL-CANCEL](lem-pencil-cancellation.md) in a tie,
or by the preceding even bound in an improvement.
There is one moving mark per run. In a run $v$ of
multiplicity $j_v>1$ write $y_v$ for the position of
its $j_v-1$ fixed marks, from [T-ODD-TREE](thm-odd-tree.md).
These positions are distinct.

## The determinant and orientation

The determinant is

$$
P_\infty R_0-P_0 R_\infty
=C(t^2+T)\prod_{v:\,j_v>1}(t-y_v)^{j_v-1}. \tag{1}
$$

Indeed it has these factors by taking any two of the
three entries as the two coordinates of a row.
There are $3d-3-d=2d-3$ fixed marks with multiplicity.
The nonreal factors bring the degree to the upper bound
$2d-1$. The determinant is nonzero since a moving root
in the interior pencil precludes a constant map in $r$.

Write $p_r$ for the coefficient of $1/t$ at infinity in
$f_r$. In a generic interior member let $b_v$ be the
critical point between $y_v$ and its moving mark, and $c$
the outside critical point. By (1) and the
[critical count](lem-superlevel-tree.md#every-remaining-critical-point-is-real),

$$
V_r=\frac{\partial_r f_r}{f_r'}
=\lambda_r\frac{t^2+T}{c-t}
 \prod_{v:\,j_v>1}\frac{t-y_v}{t-b_v},
\qquad \lambda_r=\frac{d\log p_r}{dr}. \tag{2}
$$

For the constant compare at infinity. At any moving
mark the left side is strictly positive by
[L-MOVING](lem-moving-root.md). Each fraction in the
product is positive there, so $\lambda_r>0$. In particular

$$
K=k(\infty)>L=l(\infty)>0,\qquad
\lambda_r=\frac{K-L}{(1+rK)(1+rL)}.
$$

Formula (2) also works when the moving mark meets the
fixed one, taking $b_v=y_v$ there and canceling the factor.
This follows by continuity and the location of $b_v$.

## The only possible collision

Endpoint cancellation can occur only in a tie. The tree
is strictly above that level by
[L-ODD-DISPLACEMENT](lem-odd-displacement.md), and its
full-degree members there are limits from above as in
[T-CANCELLATION-EDGES](thm-cancellation-edges.md#limiting-vertices).
Use the [collision description](thm-cancellation-edges.md#what-a-collision-can-look-like).
The common factor must be $t-b$ on an old leaf that was split.

First suppose $b$ equals an old mark of multiplicity $j$.
Its enlarged run has all $j+1$ marks at $b$, including
$j$ fixed ones. The other colors also have marks at $b$
in this row. Taking the enlarged color as one coordinate
and one of the others as the second, the determinant would
then vanish to order at least $j+1$, contradicting (1).

Thus $b$ is strictly inside an old leaf. There must be
a fixed mark there by (1). Only one of the three new
occurrences at $b$ can be fixed, since distinct fixed
positions stay apart and the three colors are different.
The middle singleton cannot supply it. The enlarged run
supplying it has only one fixed mark, so its old
multiplicity was **one**. Its moving mark in this row is
at the old position. This case needs more than the degree
count in (1).

## Local phases

At a finite interior fixed position $y$ use the phases
of [T-ODD-TREE](thm-odd-tree.md#the-phase-at-a-fixed-entry)
with the prefix of each color subtracted, in units of
$\pi$. Let $a$ be the resulting phase of the current
color, $b'$ that of either other color. Put
$\omega=\sqrt{(1+y)/(1-y)}$. Then

$$
0\le a\le3\pi/2,\quad 0\le b'\le\pi/2,\qquad
a+b'=\pi/2+\theta,\qquad
\cot\theta=\frac{-y}{\delta\sqrt{1-y^2}},\quad 0<\theta<\pi. \tag{3}
$$

The corresponding parity ratios are $\omega\cot a$ and
$\omega\cot b'$ as projective values, by taking the even
and odd parts on the imaginary axis after stripping the
fixed factors. Both other colors give the same phase $b'$.
Indeed their projections are proportional at $y$ by the
two row identities and the fixed entry. At least one row
is nonzero there in the other colors, since otherwise
every interior member would cancel. Thus the projective
ratios agree, and cotangent distinguishes the phases in
$[0,\pi/2]$. In particular (3) holds for either choice.
The current moving mark at $r=0$ is given by phase $\pi$
after subtracting its prefix. At $r=\infty$ it is given
by $\pi/2$.

## An exceptional fixed mark is impossible

Take first $r=0$. As $r$ increases the moving marks move
to the left. Thus at the collision the fixed mark must be
the **rightmost** of the three occurrences at $b$, or
a moving occurrence to its right would cross it.
The first run of the whole list, color $L$, has a fixed
group at $-1$ and its moving mark at $r=0$ is strictly
above $-1$ by [the initial phase](lem-moving-root.md#the-moving-roots).
So the first run is split in this row. The collision word
has only the two enlarged runs split. The old leaf must
therefore be the first leaf in increasing $t$ order,
with left endpoint of color $L$.

Call the right neighbor in the old polygon $A$. It was
a singleton. Its moving position at $r=0$ is the old
position, strictly to the right of $b$. At the fixed
position $b$ in this enlarged run, $a<\pi$ while the
other two ratios have poles, giving $b'=0$. By (3)
we must have $b<0$.

The next old neighbor $y$ after $A$ is interior, of
the third color, and has multiplicity at least two.
Indeed the old singleton is an ear, so its neighbors
are joined by a triangle. Adjacent interior ears are
impossible here since the polygon has at least five
vertices. Use the [polygon rule](thm-tree-factors.md#the-rule).
The run at $y$ is unchanged. Its moving mark is at its
fixed position in the row $r=0$, so $a=\pi$ there.
By (3), $y\ge0$ and $b'=\theta-\pi/2$. The case $y=0$
would force another pole of the other colors at $y$,
impossible away from the collision. Thus $y>0$ and

$$
l(y)=\omega\cot(\theta-\pi/2)=\delta(1+y)/y .
$$

But [the partial fractions](thm-odd-lift.md#necessity)
for $l$ give

$$
l(y)=\delta+\frac{\delta}{T}
\sum_x w_x\frac{T+yx}{y-x},\qquad
w_x\ge0,\quad \sum_x w_x=1. \tag{4}
$$

This uses just the positive residues and $l(i\alpha)$,
valid before cancellation. A pole $x$ can occur only
at a moving $L$ mark of this row. The sole such position
to the left of $y$ is $b<0$. For $x<0$ the fraction is
strictly less than $T/y$, and for $x>y$ it is negative.
Thus (4) contradicts the required value.

At $r=\infty$ read in increasing $-t$, replace each
ratio $q$ by $1/q(-t)$ and interchange the two rows.
The motion again goes to the left. At a fixed position
replace $a,b',\theta,\omega$ respectively by
$3\pi/2-a,\pi/2-b',\pi-\theta,1/\omega$.
These satisfy (3) in the new coordinate with the new
ratios. The initial run now has color $K$, and its
moving mark starts strictly above the initial endpoint
by the final phase of $Y$ with the quadratic included.
The same order argument and ear rule apply. The
transformed $K$ ratio has (4) since it has positive
residues at the reflected zeros, is regular at infinity
and still takes the value $\delta-i\sqrt{1-\delta^2}$
at $i\alpha$. Positivity follows from the negative
derivative of the old ratio at a zero. This gives the
same contradiction at the other end.

Hence both end projections have full degree. In particular
the values $b'=0,\pi/2$ at an interior fixed position
are now excluded. They would put a moving mark of another
color there in one of the two end projections.
