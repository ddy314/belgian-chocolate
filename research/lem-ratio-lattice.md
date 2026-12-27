---
id: L-RATIO-LATTICE
status: proved
statement: "Let X,Y lie in a fixed compact subinterval of the positive reals, each with log spacing ≫1/n. For every pair choose arbitrary u,v,λ with |u|≤C n² and |λ|≤C n⁻⁴. The number of x∈X,y∈Y and integers A,B with 0≤B≤C n² and |By/x+λ(B+u)²+v−A|≤C/n is Oη(n^(3+η)) for every η>0."
requires: [L-RATIO-PRODUCT]
---

# Counting curved strings of nearly simultaneous returns

[Structure](main-structure.md) · [L-RATIO-PRODUCT](lem-ratio-product.md)

Use the hypotheses in the header. We allow shifts and
curvatures depending on the pair, with no spacing or
regularity conditions on these parameters. It suffices to
work with $n=Q^2$, $Q$ large, rounding to the next square
and changing fixed constants if necessary.

## A variable tolerance for the product estimate

For $1\le U\le C_0 n^2$ we claim
$$
 \sum_{x\in X,y\in Y}\sum_{\substack{a,b\ge1,\ b\le n\\
      |\log(y/x)-\log(a/b)|\le C_1 U/n^3}}\frac1b
                 \ll_\eta n^{1+\eta}\sqrt U .                \tag{1}
$$
Take first the same set twice, with log spacing at least
$c/n$. Use the dyadic energies $Z_D$ and maximum $H\ge n$
of [L-RATIO-PRODUCT](lem-ratio-product.md) with
$\Delta=C_1 U/n^3$ and enlarged fixed label bounds.
Doubling the tolerance still costs at most five by binning.
In the count of paths of length two the intermediate
logarithm has $O(1)$ choices since $\Delta\ll1/n$.
For the reduced product denominators above $n$, on a
dyadic range $B\asymp E$ the sum of reciprocal denominators
over the two ends and reduced fractions is now
$$
 O(n^2(E^{-1}+E\Delta))\ll n(1+U)
                    \qquad (n<E\ll n^2).
$$
Every smaller dyadic range still costs $O(H)$.
The same divisor count and degree inequality therefore
give $H^2\ll_\epsilon n^{1+\epsilon}(H+nU)$ for each
$\epsilon>0$, absorbing logarithms and including the
possibility $H=n$. This gives the claimed square root
of $U$. For different sets count products $xa,yb$ in
log bins of width $\Delta$. For each of the three relevant
displacements between their bin indices, Cauchy–Schwarz
bounds the count divided by $D$ by the geometric mean
of the two same-list sums of squared populations divided
by $D$. Each is bounded by its own $Z_D(\Delta)$ when
both labels are allowed in a common enlarged dyadic range.
Sum over $D$, decreasing the arbitrary exponent.

## An integer residue on each horizontal strip

Fix $x,y$ and put $\xi=y/x$. Choose a reduced fraction
$a/b$ with $1\le b\le n$ and $|\xi-a/b|\le1/(bn)$ by
the pigeonhole principle. Its numerator is positive for
large $n$. Put $\delta=\xi-a/b$ and let $U$ be the next
dyadic integer at or above
$$
                    \max(1,n^3|\delta|,n^5|\lambda|).
$$
We have $U\ll n^2/b$ and the logarithmic condition of
(1) holds. For every counted pair define $j=bA-aB$.
Thus $B$ is fixed modulo $b$ for each $j$ and
$$
       |b(\delta B+\lambda(B+u)^2+v)-j|\le C b/n .
$$
There are $O(1+Ub/n)=O(n)$ possible $j$. For each,
the admissible real $B$ form at most two intervals,
so the count for this $x,y$ is at most
$$
                        O(n+n^2/(b\sqrt U)).                 \tag{2}
$$
We give the length calculation for (2).

Use $r=B/n^2$ and write the expression before subtracting
$j$ as $b v+(b/n)P(r)$, where
$$
            P(r)=n^3\delta r+n^5\lambda(r+u/n^2)^2 .
$$
For bounded $U$ the total length in $r$ counted with
multiplicity is bounded, since $b/n\le1$. For larger $U$,
if $|n^5\lambda|$ is less than a sufficiently small
constant times $U$, then $|P'|\gg U$ on the fixed range.
Each strip costs $O(1/U)$, for total $O(1/U+b/n)$.
Otherwise complete the square. The vertex is in a bounded
range of $r$, and if $j_*$ denotes the value there of
$bv+(b/n)P$, each strip within $2Cb/n$ of $j_*$ costs
$O(1/\sqrt U)$, with only a bounded number of such strips.
The closest integer on each side can always be charged
this bound. For the remaining strips the cost is
$$
                O\left(\frac{\sqrt{b/n}}{\sqrt{U|j-j_*|}}\right).
$$
Summing to distance $O(1+Ub/n)$ gives
$O(U^{-1/2}+b/n)$ in total. Multiply by $n^2/b$
and add the two endpoint errors per strip to obtain (2).

Sum (2) on the dyadic classes of $U$. The first term
costs $O(n^3)$ over all pairs. The second costs
$O_\eta(n^{3+\eta})$ per class by (1), since every pair
can use its chosen approximating fraction there. Absorb
the number of classes by decreasing $\eta$. This proves
the assertion, also for $\lambda=0$ and for $x=y$.
