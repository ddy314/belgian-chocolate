---
id: L-BLOCK-MODULUS
status: proved
statement: "For a split interval [L,U] and scale m with the two mesh bounds at √m there is a polynomial bit calculation grouping the free splits into O(K log(m+1)) blocks and giving θ≫K²/m² in (1), for 1≤K≤m. Every positive returned bound is valid without assuming the mesh bounds."
requires: [T-SPLIT-INTERACTION, T-TWO-SPLIT-SIZE, T-TREE-BITS, L-HARMONIC-BITS, L-EVALUATE, T-OPTIMAL-MESH, L-SPLIT-UPPER, D-BALANCE]
---

# A computable lower bound on the interaction in each block

[Fixed orders](main-fixed-order.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-TREE-BITS](thm-tree-bits.md) · [L-HARMONIC-BITS](lem-harmonic-bits.md) · [L-EVALUATE](lem-harmonic-evaluation.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [D-BALANCE](def-balance.md)

Let $L\subseteq U$ in split sets, with $|L|\ge2$ leaves.
Use $G=\alpha^2$ and $m\ge2$, a rational $\mu>0$,
and an integer $1\le K\le m$. We group the free splits
$U\setminus L$ into disjoint blocks. For $L\subseteq P,Q
\subseteq U$ let $a_B,b_B$ count the elements of
$P\setminus Q,Q\setminus P$ in block $B$ respectively.
We will compute a nonnegative rational $\theta$ such that
$$
 \frac{G(P\vee Q)+G(P\wedge Q)-G(P)-G(Q)}{\mu}
                   \ge \theta\sum_B a_B b_B .               \tag{1}
$$
The calculation takes polynomial bit time in $m$, the sizes
of $L,U$ and the bit length of $\mu$. Its validity is
unconditional. For its asymptotic quality suppose
$\mu\asymp m^{-2}$, $|U|=O(m)$, and both rows obey the two
mesh bounds at $R=\sqrt m$ with fixed constants. Then,
uniformly in $K$, there are $O(K\log(m+1))$ blocks and
$$
                  \theta\gg K^2/m^2                         \tag{2}
$$
for all large $m$. A qualitative lower bound would also
follow directly from [T-TWO-SPLIT-SIZE](thm-two-split-size.md)
on blocks of equal length. We give the details of a rational
bound so no unevaluated constants enter the search.

## A partition and two edge masses

Use the usual physical logarithmic coordinate on $[0,1]$,
with no dilation. Group splits by the midpoint of their
base. For every dyadic $e=2^{-l}$, $l\ge2$, divide each
of $[e,2e]$ and $[1-2e,1-e]$ into $K$ equal blocks, using
a fixed convention at a shared endpoint. Only nonempty
blocks are stored. For each one write $d_B=e/K$.
Call a block active if it contains two incomparable splits
in the ancestry order. Only these can contribute to (1).

For the scale $e$ of an active block, use the domain of
$L$ with logarithmic slit height four, so the radial
parameter is $\exp(-4\pi)$. At either end of $[0,1]$ take
all whole leaf intervals lying between distances $e/4$
and $e/2$ from that end and of lengths at most $e/64$.
Enclose the two exit probabilities on these groups of arcs
from zero to width $m^{-6}$ by [L-HARMONIC-BITS](lem-harmonic-bits.md).
Let $u_e$ be one quarter of the smaller lower endpoint,
clipped below at zero. If $K<8$ we may instead use the
partition for $K=8$, allowing this fixed enlargement also
when $m<8$. Below $K$ denotes the resulting parameter.

Consider any two incomparable splits $i,j$ in this block
at a square of partial openings as in
[T-SPLIT-INTERACTION](thm-split-interaction.md#two-cuts),
with the closed row containing $L$ and the full row
contained in $U$. Write $k,l$ for their two tips in the
marked half-plane of the partially opened row.
We claim
$$
                |k-l|\le 2^{30}d_B,\qquad
                1-kl\ge u_e.                                \tag{3}
$$
In fact the bases are disjoint in their interiors and
each has length at most $2d_B$. The whole bottom between
the tips, including any intervening banks, stays within
$5d_B$ of the first midpoint in the logarithmic coordinate.
Its exponential image is within $16d_B$ of the corresponding
unit circle point, by the bound $\pi$ for the derivative.
The [unit disk estimate](lem-harmonic-evaluation.md#two-geometric-bounds)
bounds its harmonic measure by $1600d_B$. In the segment
coordinate the density at the pole on $[-1,1]$ lies between
$2^{-17}$ and one, since $3\le\alpha\le2^{14}$ by bracketing
the opened row by its two completed rows and
[L-SPLIT-UPPER](lem-split-upper.md). This proves the first bound.

For the second, the old test domain is contained in the
opened domain: its slit is longer by the
[tip estimate](lem-harmonic-evaluation.md#a-uniform-range-and-modulus-for-the-tip),
which applies also to partial openings as their balanced
measure is at least $1/3$. At the first exit on any of
the indicated arcs, continue the path in the larger
domain if necessary. In the logarithmic chart its height is
at most $e/128$. Until leaving the upper half-disk of radius
$e/8$ about the vertical projection of this point, the
path stays clear of both cuts and both global ends.
The probability of reaching the diameter before the curved
edge is at least $1-(4/\pi)\arctan(1/16)>1/4$
by the half-disk formula. The actual bottom must be hit
no later along each such path. This chart is disjoint from
the slit and upper arc, and its whole horizontal range
on the chosen side is before both cut bases or after both,
since $K\ge8$. By stopping, each part of the bottom beyond
the two tips thus has mass at least $u_e$. The segment density
is at most one, so $1\pm k,1\pm l\ge u_e$. This proves (3).

## A numerical coefficient in the mixed derivative

Let $g=\log\alpha$ and let $u,v$ increase with the two
openings, using the two cut values with reversed signs.
The tables in [T-SPLIT-INTERACTION](thm-split-interaction.md#sign-and-integration)
give the explicit estimate
$$
         g_{uv}\ge2^{-64} \frac{1-kl}{(k-l)^2}\,g_u g_v .   \tag{4}
$$
Here is one check of the slack in this coefficient. Use
the two endpoints of the allowed radial derivative.
After clearing the denominator
$(c-k)^2(c-l)^2(k-l)^2 c^j$ at endpoint $j=0,1$, every
coefficient in the two tables for the constant term
in $\alpha^2-9$, apart from the two equal corners, is at
least one at every power from zero to $4+j$ of $c-4$.
The coefficients in $\alpha^2-9$ are nonnegative.
Since $c\ge4$,
$\max(1,c-4)^{4+j}\ge(c/5)^{4+j}$. After the inverse
substitutions the basis terms are
$$
 2^{-8}(1+k)^a(1-k)^{4-a}(1+l)^b(1-l)^{4-b},
                   \qquad 0\le a,b\le4.
$$
Their sum outside the two equal corners is at least
$(1-kl)/72$. Indeed weight each by
$\binom4a\binom4b\le36$ and view them as probabilities
for two independent binomial counts with the two success
probabilities $(1+k)/2,(1+l)/2$. The first trials differ
with probability $(1-kl)/2$. Also
$(c-k)^2(c-l)^2 c^j\le16 c^{4+j}$.
To pass from formula (3) of T-SPLIT-INTERACTION to
$g_{uv}/(g_u g_v)$ divide by $1+\alpha^2\le2^{29}$.
These inequalities give (4) at either endpoint and hence
throughout by affinity.

For each free split $i$ take its least preceding row,
namely $L$ with all its missing proper ancestors added.
Enclose its gain in $G$ there to width $m^{-6}$ using
[T-TREE-BITS](thm-tree-bits.md). Let $d_0$ be the least
of the lower endpoints, clipped below at zero. The gain
on any other preceding row is at least $d_0$ by strict
supermodularity. Each full side increment of $g$ is then
at least $2^{-29}d_0$, since $G=e^{2g}\le2^{28}$.

In the open square both derivatives $g_u,g_v$ are positive
and increase in the other variable. As in
[the integration argument](thm-two-split-size.md#integrating-the-derivative),
$\int\!\int g_u g_v$ is at least the product of the two
lower side increments, by exhaustion by interior rectangles.
Since $G_{uv}\ge 2G g_{uv}$, (3),(4) give (1) with
$$
 \theta=\min\left(1,\ 2^{-200}\frac{d_0^2}{\mu}
                    \min_{\mathrm{active}\ B}\frac{u_e}{d_B^2}\right).
                                                               \tag{5}
$$
If no block is active use $\theta=1$.
Indeed insert both differences from $P\wedge Q$ in
parent-first orders, use this lower bound on each square
with splits in the same block and nonnegativity on every
other square. All pairs contributing to $a_B b_B$ are
incomparable by the ideal property. Summing telescopes.

## Why the rational bound is large enough

Now assume the stated size and mesh bounds. The two bounds
continue to hold between $L,U$ by monotonicity of $W$.
Every free split has scaled weight bounded above and below.
The full single-split estimate in T-TWO-SPLIT-SIZE gives
$d_0\gg m^{-2}$ even after the rounding.
All relevant bases have length $\gg1/m$, so only
$O(\log(m+1))$ dyadic scales occur.

Every active scale satisfies $e\gg m^{-1/2}$. To see this
take the two incomparable bases, each of length $\le2e/K$.
They cannot reach a global end. The smaller integer
denominator of either one is $O(\sqrt m)$ by the split
bound. That endpoint has distance $\gg m^{-1/2}$ from the
nearby end and distance at most $3e$ from it.
The maximum length of any leaf of $L$ is $O(m^{-2/3})$
by [T-OPTIMAL-MESH](thm-optimal-mesh.md), hence $o(e)$.
At the fixed test slit the probability of exit on each
of the two indicated arc groups is $\gg e^2$.
Indeed take a subinterval of length $e/16$ in the middle
of the indicated band. All its covering leaves belong
to the group. Use the
[lower mass estimate](thm-two-split-size.md#two-positions-on-the-segment)
with both distance and length comparable to $e$.
Its proof uses the smooth domain with this same fixed slit:
the squared corner charts give Green function $\gg e^2$
on the small patch, and the masking fraction from the row is
$O(m^{-2/3}/e)=o(1)$. The slit need not be balanced.
This gives $u_e\gg e^2$ also after the certified error.
Substitution in (5) proves (2).

The dyadic index of a midpoint is at most linear in the size
of $U$, by column addition. All block tests and the two sets
of rational enclosures therefore take polynomial bit time
even without a mesh hypothesis.
