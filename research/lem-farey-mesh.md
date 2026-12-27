---
id: L-FAREY-MESH
status: proved
statement: "For every m≥1 there is a Farey partition P with at most m leaves and sum over its intervals I of |I|²/(|I|+dist(I,{0,1})) at most C/m for an absolute constant C."
requires: [D-BALANCE]
---

# A weighted mesh of mediant intervals

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md)

This is a construction using only the mediant rule.
Write $\ell(I)=|I|$, $d(I)=\operatorname{dist}(I,\{0,1\})$.
All implied constants below are absolute.

## Quadratic cost without weights

First construct a partition with at most $M$ intervals and
$\sum \ell(I)^2=O(1/M)$. A node with ordered denominators $q,r$
has length $1/(qr)$. The child denominator pairs are
$(q,q+r)$ and $(q+r,r)$. Splitting decreases the sum of squares by

$$
\Delta(q,r)=\frac{2}{qr(q+r)^2}.
$$

Ordered pairs do not repeat, since subtracting the smaller
denominator from the larger recovers the parent.

For $R\ge1$ split exactly the nodes satisfying $qr(q+r)^2\le R^4$.
This rule includes all ancestors. The number of splits is $O(R^2)$.
Indeed, up to interchange take $q\le r$. For $r\le R$ count all
pairs, and for $r>R$ sum the upper bounds $R^4/r^3$ on $q$.

The remaining cost is the sum of $\Delta$ over the unsplit nodes
and all their descendants, by telescoping. To justify the infinite
sum, at depth $k$ we have $qr\ge k+1$ by the child rule, so the
sum of squares there is at most $1/(k+1)$.
Group the remaining nodes by

$$
2^j R^4<qr(q+r)^2\le2^{j+1}R^4,\qquad j\ge0.
$$

The counting bound gives $O(2^{j/2}R^2)$ such nodes, each
contributing at most $2^{1-j}/R^4$. Summation gives $O(R^{-2})$.
Taking $R$ a small absolute constant times $\sqrt M$ gives the claim,
using one interval for bounded small $M$.

The same construction on a node $J$ whose endpoint denominators
are within a factor of two gives
$\sum_{I\subset J}\ell(I)^2=O(\ell(J)^2/M)$
with at most $M$ leaves inside $J$.
Indeed for $J=[a/b,c/d]$ use

$$
x\longmapsto\frac{a(1-x)+cx}{b(1-x)+dx}.
$$

It carries mediants to mediants by unimodularity and addition of
primitive columns. Its derivative is at most $2\ell(J)$.

## Allowing for both endpoints

Let $N\ge3$ be an integer. Split first at $1/2$ and then along
both outermost branches until the end intervals have length $1/N$.
The other intervals on the left are

$$
J_k=[1/(k+1),1/k],\qquad 2\le k<N,
$$

with reflected copies on the right. Allocate
$M_k=\lceil N/k^{3/2}\rceil$ leaves as a budget inside each $J_k$
and its copy. This costs $O(N)$ leaves in total. The weight
$1/(\ell(I)+d(I))$ is at most $k+1$ inside $J_k$, and the endpoint
denominators of $J_k$ are comparable. Thus its contribution is

$$
O\left(\frac{(k+1)\ell(J_k)^2}{M_k}\right)
=O\left(\frac{1}{N k^{3/2}}\right).
$$

Both end intervals together contribute $2/N$. This gives the
required weighted sum by taking $N$ proportional to $m$ with a
sufficiently small constant, and enlarging the bound for small $m$.
The use of **at most** $m$ leaves suffices because the balanced
measure increases under refinement.
