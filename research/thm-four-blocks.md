---
id: T-FOUR-BLOCKS
status: proved
statement: "Let A,B,C,D be four nonempty groups of extra splits, each including all required ancestors outside a common base row, under disjoint groups of its leaves in this order. Write gAC for the log height after just A and C, and similarly. Then min(gAC,gBD)<max(gAD,gBC). In particular two equal-size winners cannot differ by two successive balanced pairs of opposite changes in alternating order."
requires: [L-TURN-MONGE, T-SPLIT-INTERACTION, T-TREE]
---

# Four ordered groups of changes cannot tie across both exchanges

[Structure](main-structure.md) · [L-TURN-MONGE](lem-turn-monge.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-TREE](thm-tree.md)

Take a common base tree. At four disjoint groups of its
leaves, in left-to-right order, attach four nonempty
forests $A,B,C,D$. Each forest can be attached on its own.
Unused base leaves are allowed between or within the groups.
Write $g_{AC}$ for $g=\log\alpha$ after attaching $A,C$
and no others, and similarly for the other combinations.
The four numbers obey
$$
             \min(g_{AC},g_{BD})<\max(g_{AD},g_{BC}).         \tag{1}
$$
No equality of the four counts is needed. In particular
if $A,B$ have equal numbers of extra splits and $C,D$
also have equal numbers of extra splits, the first two
trees cannot both be global winners at that size, by
[the tree rule](thm-tree.md).

For a pair of trees one can take their intersection as
the base. In each of its further split leaves all changes
belong to just one of the two trees. Order these leaves
from left to right and write a plus for each new split of
the first tree, a minus for each new split of the second.
It follows that the difference word of two winners cannot be
$$
             +^r -^r +^s -^s \quad(r,s\ge1)                 \tag{2}
$$
or the word with all signs reversed.

## The two replacements on the right

Run a parent-first path through each forest, one opening
per unit step, rescaling its whole interval to $[0,1]$.
Use coordinates $a,b,c,d$ for the four paths, independent
of each other. In particular $c$ now denotes the third
path parameter and not the radial turn. Denote log height
by $g(a,b,c,d)$. It is continuous, strictly increasing in
each variable, and smooth on each open grid cell or face.
Use subscripts in lower case for derivatives. Write
$$
           F(a,b)=g(a,b,1,0),\qquad H(a,b)=g(a,b,0,1).
$$
For $a,b$ in open steps set
$$
 W=H-F,\qquad
 Z=\log(H_a/H_b)-\log(F_a/F_b).
$$
We show, for a finite $L$ depending only on the four
lists and base, that
$$
                      Z>-L W_+,\qquad W_+=\max(W,0).          \tag{3}
$$

Hold $a,b$ fixed and start at $c=1,d=0$. Increase $d$,
decreasing $c$ to keep $g=F$, until $c=0$ or $d=1$.
This path exists uniquely by monotonicity and continuity.
On each open piece
$$
 \frac{d}{d d}\log\frac{g_a}{g_b}
  =g_d\big(K_{ad}-K_{bd}-K_{ac}+K_{bc}\big)>0               \tag{4}
$$
where $K_{ij}$ is the kernel of
[L-TURN-MONGE](lem-turn-monge.md) at the indicated turns.
In fact $dc/dd=-g_d/g_c$, so (4) is just the normalized
mixed derivative identity followed by its strict rectangle
inequality. The segment order reverses the partition order,
as allowed there. At grid endpoints the first derivatives
in $a,b$ are continuous by the same lemma. Integrating by
exhaustion therefore gives a strictly positive change.

If $W\le0$, one reaches $d=1$ first. Finish by decreasing
$c$ to zero. The log ratio cannot decrease in this part,
since $K_{ac}<K_{bc}$. If $W>0$, one reaches $c=0$ first.
Finish by increasing $d$ to one. On this part the derivative
of the log ratio with respect to height $g$ is
$K_{ad}-K_{bd}\ge-L$, and the remaining increase of $g$
is exactly $W$. Indeed an unchanged base leaf belonging
to $C$ separates the two turns of $A,B$ from any in $D$.
A fixed patch of its arc on the old base domain at the
same radial tip keeps positive harmonic mass uniformly on
the compact tip range. This bounds the separating segment
distances below, and the mixed derivative formula gives a
finite common $L$. These conclusions prove (3).

## A level curve on the left

Suppose (1) fails. Choose any $S$ in the closed interval
from $\max(g_{AD},g_{BC})$ to $\min(g_{AC},g_{BD})$.
Then
$$
 F(0,1)\le S\le F(1,0),\qquad H(1,0)\le S\le H(0,1).
$$
Follow the contour $F(a,b(a))=S$ from the edge $b=1$
to the edge $b=0$. For each $0\le b\le1$ the values at
$a=0,1$ bracket $S$, and $a$ increases strictly as $b$
decreases. The contour meets the finitely many grid lines
only once each. At its two ends $W=H-S$ satisfies
$$
                        W_{\rm start}\ge0,\quad W_{\rm end}\le0.
$$
On every open piece, put $J=H_b|b'(a)|>0$.
Since $b'=-F_a/F_b$, we have
$$
          W'=J(e^Z-1)\ge J Z >-L J W_+.                     \tag{5}
$$
The crucial endpoint fact is
$$
               \int J\,da\le\int_0^1 H_b(1,b)\,db
                              =H(1,1)-H(1,0)<\infty .
$$
Indeed $H_b$ increases with $a$ by
[positive interaction](thm-split-interaction.md)
and its extension to several cuts in L-TURN-MONGE.
The integrals at unit-step ends are improper, with the
identity following from continuity and monotonicity of
the height. The derivative itself need not be bounded there.

By (5) no component where $W<0$ can start at $W=0$:
$W$ would be strictly increasing on each open piece of it.
Thus $W\ge0$. Then $W\exp(L\int J)$, with the integral
taken from the start, increases strictly along each open
piece and is continuous on the whole closed contour.
It follows that $W_{\rm end}>0$, a contradiction.
This proves (1) with the strict sign even if several
proposed corner heights were equal.

## Two further splits of the same tree

Fix a tree with $n$ leaves. Among its extensions using
exactly two new splits, draw an edge between two old
leaves if splitting those two is optimal for these
extensions. Place the $n$ leaves on a circle in their
natural order. There are no crossing edges by (1).
For $n\ge2$ there are thus at most $2n-3$ such pairs,
by completing the noncrossing diagonals to a triangulation
when $n\ge3$. There are at most $2n$ other extensions with
both splits in one old leaf. This conclusion also holds
if optimality is required among all trees of the new size.

The argument requires four nonempty groups. In particular,
the two-sign word $+-$ for equal-size trees still needs
a separate comparison.
