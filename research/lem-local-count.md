---
id: L-LOCAL-COUNT
status: proved
statement: "Uniformly for r→0, r^(1+1/100000)≤p≤r, E(w;p,r)=(κ√w+O(r^(1/1000)))/(pr) for fixed compact positive weights. In a physical Farey cell in this range with r≥R^(−1/40), rows under the two mesh bounds within O(1) of the scaled fixed-tip price have (κ√w/2+O(r^(1/2000)))/(pr) leaves."
requires: [D-CELL, L-FAREY-ERROR, L-CELL-DISTORTION, L-CONTACT-COST, T-PRICE, L-PRICE-TRANSFER, L-PHYSICAL-PRICE]
---

# Counting in a cell away from a very small denominator

[Order and accuracy](main-asymptotic.md) · [D-CELL](def-cell-energy.md) · [L-FAREY-ERROR](lem-farey-error.md) · [L-CELL-DISTORTION](lem-cell-distortion.md) · [L-CONTACT-COST](lem-contact-cost.md) · [T-PRICE](thm-price-limit.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-PHYSICAL-PRICE](lem-physical-price.md)

Let $\lambda_0=1/100000$. Suppose
$r^{1+\lambda_0}\le p\le r\to0$. We allow reflection throughout.
First we prove, uniformly in $w$ on compact positive intervals,

$$
E(w;p,r)=\frac{\kappa\sqrt w+O(r^{1/1000})}{pr}. \tag{1}
$$

The real ratio $p/r$ may vary with scale. This feature matters
for applying the estimate in a short moving window.

## Changing the initial denominators

In the integer tree on $[0,1]$ a vertex $a/j$ now has
denominator $j\,b(a/j)$, where $b(x)=p(1-x)+rx$.
This follows from column addition. Take the ordinary Farey
cut at $N=\lfloor r^{-9/10}\rfloor$, so every cut denominator
in the changed tree is at most $Nr\to0$.
The flat minimizer contains this cut by the leaf bound in
[L-CONTACT-COST](lem-contact-cost.md#uniform-bounds-on-leaves).

The difference between the sum of the independent block
minima and the original minimum is nonnegative and at most

$$
C\sum_{j\le N}j(jp)^{-4/3}\ll p^{-4/3}N^{2/3}.
$$

Test the whole minimum on its restrictions to the blocks
and charge the interaction across each separating split to
the new vertex, by [the pair bounds](lem-contact-cost.md#contacts-and-all-the-other-disks)
including its own incident pair. The displayed error multiplied
by $r^2$ is $O(r^{1/15-4\lambda_0/3})$.

For neighboring cut denominators $j,k$ and left endpoint $x$
replace the new denominators by $j b(x), k b(x)$. The relative
error of this replacement is $O(r^{-\lambda_0}/N)$ by the
maximum cut length and [L-CELL-DISTORTION](lem-cell-distortion.md).
This is a relative bound on a positive sum, which we now estimate.

## Sampling

Normalize by $r^2$. On $[0,1]$ times the unit Farey triangle
the test with mass $N^{-2}$ per sample is

$$
\Psi(x,u,v)=(Nr)^2 E(w;N b(x)u,N b(x)v).
$$

Suppress $\min(u,v)<\sigma=r^{1/100}$. The discrete and
continuous tails are both

$$
O\big(r^{-2\lambda_0}\sigma+
       r^{-4\lambda_0/3}(Nr)^{2/3}\sigma^{2/3}\big).
$$

Indeed at $j<\sigma N$ there are at most $j$ other denominators
$k>N-j$. Use the [thin-end estimate](lem-cell-distortion.md#the-thin-ends)
with arguments at least $jp$ and $Np/2$ respectively, and
sum. The integral uses width $u$ at the same end.
The estimate also bounds the full sum and integral by
$O(r^{-2\lambda_0})$ if extended to a fixed cutoff and
the central part is included.

On the remaining triangle $\sup\Psi\ll r^{-1/50}$.
Use intervals of length at most $r^{1/250}$ in $x$ and
geometric intervals with ratio $1+r^{1/250}$ in the other
two variables. There are $O(r^{-3/250}\log^2(1/r))$ boxes.
The relative oscillation in each is $O(r^{1/250-\lambda_0})$
by L-CELL-DISTORTION, since $b\ge p$.
Replacing each test by a constant there and using
[L-FAREY-ERROR](lem-farey-error.md) gives total error

$$
O\left(r^{1/250-3\lambda_0}
 +r^{-1/50-3/250}\log^2(1/r) N^{-1/8}\right).
$$

Thus, including the discarded terms, we have error
$O(r^{1/1000})$ in the normalized cost. The full integral
with density $6/\pi^2$ is

$$
\int_0^1 \left(\frac r{b(x)}\right)^2
       I_{N b(x)}(w)\,dx
 =\frac rp\left(\kappa\sqrt w+O((Nr)^{1/4})\right).
$$

Use [the truncation of the flat integral](thm-price-limit.md#passing-to-the-limit)
and $\int_0^1 b(x)^{-2}\,dx=1/(pr)$. This proves (1).

## A physical window

Now take the scale of [L-PRICE-TRANSFER](lem-price-transfer.md).
Suppose a row has the two mesh bounds and is within $O(1)$
of the unrestricted minimum of $J_F$. Take a Farey cell with
the denominators above in scaled units, $r\ge R^{-1/40}$.
It occurs in the row's tree by the leaf bound. Let
$S=1/(pr)$ be its scaled length and take $w$ at any point
of this cell. We prove that the number of leaves inside is

$$
S\big(\kappa\sqrt w/2+O(r^{1/2000})\big). \tag{2}
$$

The physical cell is interior since $Rp>1$. Its length divided
by its distance to a global end is at most $1/(Rp)$.
Thus [the local estimate](lem-physical-price.md#local-approximation-with-a-moving-distance-to-an-end)
compares its isolated cost with $w$ times the flat capacity
to relative error $O((Rp)^{-2/3})$ on any subrow.
The squared lengths of the original subrow total $O(S)$
by (2) of L-PHYSICAL-PRICE, since $p^{-4/3}\ll S$ here.
The trial flat optimizer costs $O(S)$ by (1).

We bound the interaction of the original subrow with the
outside, separately at each endpoint of scaled denominator
$z=p$ or $r$. Within midpoint distance $d$ of that endpoint
the squared-length sum on either side is

$$
O\left(\min\{d^2,\ d+(zd)^{4/3}+z^{-4/3}\}\right)
$$

by disjointness and (3) of L-CONTACT-COST including incident
disks. Up to $d=S$ the term $(zd)^{4/3}$ is $O(d)$ since
$z^4 S\ll1$. For crossing pairs group by the larger distance
dyadically. By the [two-hit bound](lem-contact-cost.md#contacts-and-all-the-other-disks)
the charge through $S$ is $O(z^{-4/3}+\log(2S))$:
use $d^2$ up to $z^{-2/3}$ and
$O(1+z^{-8/3}/d^2)$ thereafter. For $d>S$ the inside sum
is $O(S)$ and the outside sum is bounded as displayed.
Thus the remaining charge is $O(1)$ by geometric summation.

Retest the row with its interior replaced by the independent
flat minimizer. In the trial simply discard outside interaction
for an upper bound. It follows that the original subrow's
price in the flat problem is within $O(S r^{1/1000})$ of the
flat minimum, including its $O(1)$ retest error. Indeed
$(Rp)^{-2/3}=O(r^{1/1000})$ and
$p^{-4/3}+\log(2S)=O(S r^{1/1000})$. With leaf price $v$
near one the flat minimum is
$v E(w/v;p,r)=S(\kappa\sqrt{w v}+O(r^{1/1000}))$ by (1).
Test the same row at $v=1\pm r^{1/2000}$ and use both
secants. This proves (2).
