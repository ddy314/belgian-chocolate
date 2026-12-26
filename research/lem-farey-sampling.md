---
id: L-FAREY-SAMPLING
status: proved
statement: "For consecutive Farey endpoints a/q<b/r at cutoff Q, the triples (a/q,q/Q,r/Q) with mass Q⁻² each converge to density 6/π² on [0,1] times the unit Farey triangle. The part with min(q,r)≤σQ has total interval length at most 4σ for 0<σ≤1/2."
requires: [D-BALANCE]
---

# Sampling the base point and the two denominators

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md)

Split a [mediant interval](def-balance.md) with denominators
$q,r$ exactly when $q+r\le Q$, for $Q\ge1$. The leaves of this
cut have $q,r\le Q$ and $q+r>Q$. Write

$$
\mathcal T_\eta=\{(u,v):0<u,v\le\eta,\ u+v>\eta\}.
$$

The local distribution below is a form of Farey equidistribution.
Here is a proof using only the coprime lattice count and smaller
copies of the tree.

## Counting without the base point

The ordered denominator pairs of all nodes run exactly once over
the coprime positive integer pairs. The children of $(q,r)$ are
$(q,q+r),(q+r,r)$, and subtraction recovers a unique path to
$(1,1)$. The normalized count on the whole square, without the
condition $q+r>Q$, thus tends to density $6/\pi^2$. Indeed
Möbius inversion on rectangles gives the density
$\sum_{j\ge1}\mu(j)/j^2=1/\zeta(2)$, with tail beyond $M$
bounded in normalized count by $\sum_{j>M}1/j^2$. The identity
also follows by summing the absolutely convergent Euler product.

At the cut, the length of a leaf is $1/(qr)$. For $q\le\sigma Q$,
there are at most $q$ choices $Q-q<r\le Q$, all larger than or
equal to $Q/2$. The resulting lengths sum to at most $2\sigma$.
Exchanging the two coordinates gives the stated bound.
The maximum mesh tends to zero since $qr\ge q+r-1>\lfloor Q\rfloor-1$.

## Almost balanced subintervals

Fix $0<\epsilon<1$. Call a node nearly balanced if its two
denominators differ by a factor at most $1+\epsilon$. In every
subtree a finite collection of such descendants with disjoint
interiors covers at least a fraction $c_\epsilon>0$ of the base
length, uniformly over the starting pair.

Indeed take $q\le r$.

* If $q\le\epsilon r$, the pair $(q+r,r)$ already meets the
  ratio condition but may have small relative length. In this
  case take **all** the side branches
  $(r+(j+1)q,r+jq)$ off the path $(q,r+jq)$, $j\ge0$.
  They are nearly balanced, disjoint apart from endpoints and
  exhaust the interval up to one point.
* If $q>\epsilon r$, take $J=\lceil1/\epsilon\rceil$ steps
  to $(q,r+Jq)$ and then take the side branch
  $(r+(J+1)q,r+Jq)$. Its relative length is
  $qr/((r+(J+1)q)(r+Jq))\ge\epsilon/((J+2)(J+1))$.

Reflect for $q>r$. Thus in the first case one uses a finite
**collection** of descendants covering at least half, and in the
second a single descendant suffices. Iterating on the remaining
subtrees covers all but arbitrarily small length by finitely many
nearly balanced intervals. They may be required to be small by
first taking a sufficiently deep common level, since $qr$ grows
by at least one per step. The same argument works inside any real
subinterval, up to arbitrarily small loss at its ends.

## Local counting

For a fixed node with denominators $b,d$, its descendant indexed
by $(q,r)$ in the original tree has denominators in

$$
[\min(b,d)q,\max(b,d)q]\ \times\
[\min(b,d)r,\max(b,d)r].
$$

This follows by the addition rule. In a nearly balanced node the
number of descendants with denominators at most $XQ,YQ$
respectively, divided by $Q^2$, is therefore bounded in the limit
between $6XY/(\pi^2\max(b,d)^2)$ and $6XY/(\pi^2\min(b,d)^2)$.
Both differ from $6XY/(\pi^2 bd)$ by a relative factor tending
uniformly to one as $\epsilon\downarrow0$.

For fixed $0\le X,Y\le1$ sum the lower counts over the packing
inside any interval of base points. These nodes have their left
endpoints inside the chosen interval. Let the uncovered length and
then $\epsilon$ tend to zero. This gives the desired lower density
$6XY/\pi^2$ times interval length. The complementary intervals
and the global count give the upper density. Boundary points can
be avoided by first using slightly smaller open intervals.

This proves the joint distribution on boxes for all nodes with
$q,r\le Q$. Cutting by $q+r>Q$ has boundary of measure zero.
Consequently for bounded Riemann integrable test functions on the
resulting region,

$$
Q^{-2}\sum_{[a/q,b/r]\text{ at the cut}}\Phi(a/q,q/Q,r/Q)
\longrightarrow\frac6{\pi^2}\int_0^1\int_{\mathcal T_1}
  \Phi(x,u,v)\,du\,dv\,dx .
$$
