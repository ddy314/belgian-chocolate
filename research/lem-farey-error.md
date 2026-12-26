---
id: L-FAREY-ERROR
status: proved
statement: "In L-FAREY-SAMPLING the normalized counting error on a product of three intervals intersected with the Farey triangle is O(Q^(−1/8)), uniformly in the intervals."
requires: [L-FAREY-SAMPLING]
---

# A uniform error for the Farey samples

[Order and accuracy](main-asymptotic.md) · [L-FAREY-SAMPLING](lem-farey-sampling.md)

This quantitative supplement is used only for a power remainder.
We give an elementary fourth-moment proof. Let $Q$ be a positive
integer. Count consecutive $a/q<b/r$ at the cut $Q$, with each
of $a/q,q/Q,r/Q$ restricted to an interval in $[0,1]$.
For fixed $q>1$, $r$ lies in an integer interval of length at
most $q$ since $Q-q<r\le Q$, and $a$ is determined by
$ar\equiv-1\bmod q$, $0\le a<q$.

## A fourth moment

Write $e_q(t)=\exp(2\pi it/q)$ and let

$$
S_q(h,k)=\sum_{x\bmod q,\ (x,q)=1} e_q(hx+k x^{-1}).
$$

For a prime $p$ the sum over $h,k\bmod p$ of $|S_p(h,k)|^4$
is at most $3p^4$. By orthogonality it is $p^2$ times the
number of two ordered pairs of nonzero residues having the
same sum and the same sum of reciprocals. For sum zero there
are at most $p^2$ choices. Otherwise the sum and the reciprocal
sum determine the product, hence the pair up to order, giving
at most $2p^2$ choices.

If the two frequencies are not both zero modulo $p$, the
$p-1$ pairs $(uh,u^{-1}k)$ for $u$ a unit are distinct with
the same sum value by substitution. Thus
$|S_p(h,k)|\le 2p^{3/4}$. For a general $q$ write $q=ab$,
where $a$ contains the primes of exponent one and $b$ the
remaining prime powers. By the Chinese remainder theorem the
sums multiply over coprime factors with frequencies rescaled
by units. Using the trivial bound on $b$ and at primes dividing
both frequencies gives

$$
|S_q(h,k)|\le 2^{\omega(q)} q^{3/4} b^{1/4}(h,k,q)^{1/4}. \tag{1}
$$

Here $\omega(q)$ counts the distinct prime divisors.

## Restricting the base point

Expand the two interval indicators for $a$ and $r$ in discrete
Fourier series modulo $q$. Their normalized coefficients are
$O(1/(1+|h|))$ for centered residues by the geometric sum.
For $r$ an interval crossing a period one uses the same sum
before reduction. The constant term gives the length of the
base-point interval times the count with no restriction on
$a/q$, up to the following error. One can see this directly
by first subtracting the mean of the indicator for $a$.
The mean differs from the interval length by $O(1/q)$, costing
$O(1)$ points. Now only $h\ne0$ remains.

The sum of the bounds for the other terms of (1), with the
Fourier coefficients, is

$$
O_\epsilon(q^{3/4+\epsilon}b^{1/4}).
$$

Indeed sum the $k$ weights harmonically and bound
$\sum_{1\le h\le q}(h,q)^{1/4}/h$ by
$(1+\log q)\sum_{j\mid q}j^{-3/4}$. The divisor function
and $2^{\omega(q)}$ are $O_\epsilon(q^\epsilon)$ for every
$\epsilon>0$. This follows by bounding each prime-power
factor $l+1$ by $p^{\epsilon l}$ for all sufficiently large
primes and absorbing a fixed multiplier for each smaller prime.

The number of $q\le Q$ with $b>Q^{1/4}$ is $O(Q^{7/8})$.
In fact every such $b$ has the form $v^2w^3$ since all its
prime exponents are at least two. There are $O(\sqrt X)$
such integers through $X$, by summing
$\sqrt X\sum_w w^{-3/2}$. Sum $Q/b$ in dyadic ranges above
$Q^{1/4}$. The exceptional denominators thus cost at most
$O(Q^{15/8})$ by the trivial bound $Q$ per denominator.
For all others the previous estimate summed over $q$ is
$O_\epsilon(Q^{1+3/4+1/16+\epsilon})$, sufficient with
$\epsilon=1/32$. Include $q=1$ separately.

Finally the count without the base-point restriction has error
$O(Q\log(2Q))$ by the coprime lattice calculation on a rectangle
cut by a diagonal. In the Möbius sum, mesh $j/Q$ contributes
boundary error $O(1+Q/j)$ by the perimeter bound, and the
density tail costs $O(Q)$. Dividing by $Q^2$ proves the
uniform error claimed, including any choices of open or closed
ends.
