---
id: D-BALANCE
status: proved
statement: "For every finite Farey partition P and for the circular lower boundary, there is a unique slit length balancing the harmonic measures at zero of the upper arc and the two banks. The common measure s(P) increases strictly under every proper refinement."
requires: []
---

# Balancing a finite lower boundary

[Order and accuracy](main-asymptotic.md) · [Tree formula](thm-tree.md) · [Ji, Wang and Yu](../docs/REFERENCES.md#jwy)

Start with $[0/1,1/1]$. Repeatedly replace one interval
$[a/b,c/d]$ by its two children, cutting at the mediant
$(a+c)/(b+d)$. Here $bc-ad=1$, preserved at each step.
Call the resulting partition $P$ a Farey partition. It is encoded
by a full ordered binary tree, with one leaf per interval.

## Domains

Take the upper arc $C$ and a lower arc $L_P$ in the unit disk,
including the endpoints on the circle, as follows.

$$
\begin{aligned}
C:\ &-\exp\big(\pi i x-\pi\sqrt{(x+1)(-x)}\big),
       && -1\le x\le0,\\
L_P:\ &-\exp\big(\pi i x-\pi\sqrt{(x-a)(b-x)}\big),
       && a\le x\le b,\quad [a,b]\in P .
\end{aligned}
$$

Here $a,b$ in the second line are the endpoints themselves.
Write $L_\infty$ for the lower unit semicircle, given by deleting
the square-root term. The arcs are exponential images of semicircles
in the upper half-plane, or of a real interval for $L_\infty$.
They are radial graphs. Inside the Jordan curve $C\cup L_P$ remove
the slit $[-1,-h]$ for $0<h<1$. Write $\Omega(P,h)$ for the resulting
domain containing zero, allowing $P=\infty$. The limit domain uses
the normalization of [Ji, Wang and Yu](../docs/REFERENCES.md#jwy),
§3, with their slit tip equal to $-h$.

Let $A_P(h),B_P(h)$ be harmonic measures at zero of $C$ and the
two slit banks combined. Equivalently these are first-exit
probabilities for planar Brownian motion from zero. Individual
endpoints have zero probability. For conformal boundary correspondence
one can open the slit by the square root of $w+h$ with positive real
part. The opened domain is Jordan, with two copies of the attachment
point $-1$ and one copy of the tip. Thus the three boundary arcs
$C$, the two banks taken together, and $L_P$ correspond to three
intervals on the boundary of a disk.

## Balance and comparison

As $h$ increases the slit shortens, $A_P$ strictly increases and
$B_P$ strictly decreases. Indeed paths that previously hit the
removed piece can now reach either of the outer arcs with positive
probability. Both functions are continuous. To see this, a change
of tip tending to zero in size can affect the exit event only for
paths hitting a shrinking disk about that tip before leaving the
unit disk. This probability tends to zero since a point is polar
(or use the logarithmic annulus bound). The same argument gives
$B_P(h)\to0$ as $h\uparrow1$, whereas $A_P$ stays positive.

As $h\downarrow0$, $B_P(h)\to1$. Indeed a disk of fixed small radius
about $-h$ stays within the outer curve. Before reaching the outer
curve a path avoiding the slit must escape this disk cut along its
negative radius. By the square root this probability is bounded by
the harmonic measure of the curved edge of a half-disk from a point
tending to the middle of its diameter, which tends to zero.

There is therefore a unique $h_P$ with

$$
s(P)=A_P(h_P)=B_P(h_P)\in(0,1/2).
$$

For any fixed $h$, $s(P)$ lies between $A_P(h)$ and $B_P(h)$.
Refining the partition moves each changed lower arc strictly outward
except at its old endpoints. Both $A_P(h)$ and $B_P(h)$ strictly
increase, by the positive probability of exiting on that open arc
and then reaching either of the two unchanged boundary parts in
the enlarged domain. Balancing preserves strict improvement, by
comparison at the old tip. This applies also to passage from any
finite partition to $L_\infty$.
