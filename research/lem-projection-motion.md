---
id: L-PROJECTION-MOTION
status: proved
statement: "In a tree component take an endpoint-fixed full-degree map of height α≥5 with τ=log(A/α) in (0,1/10000], where A is the tree height. In its own uncut tree half-plane the embedding moves points of [−1,1] by less than 22τ except on a set of length at most 4.12/18.9. The uncut real marks differ from the balanced marks by at most 6.1τ."
requires: [L-COMPONENT-DOMAIN, T-TREE, L-INCLUSION, D-BALANCE]
---

# A Cauchy transform for the inclusion

[Structure](main-structure.md) · [L-COMPONENT-DOMAIN](lem-component-domain.md) · [T-TREE](thm-tree.md) · [L-INCLUSION](lem-inclusion-motion.md) · [D-BALANCE](def-balance.md)

Use upper half-planes by conjugating the
[component construction](lem-component-domain.md#comparing-with-a-larger-tree-domain).
Keep the radial tip $h$ of the given map and remove the
additional cuts on the lower part of the tree. Write $\Phi$
for the resulting inclusion in half-plane coordinates. Its
target is the half-plane of the uncut tree **at this tip**.
Write $F$ for the rational map there, so $f=F\circ\Phi$.

## Representing the displacement

The inclusion fixes $-1,1,\infty$. Indeed the endpoints are
marked and the two exterior rays cover exactly the upper arc
and the two banks. The junction of the upper arc and upper bank
corresponds to infinity in both charts. The inclusion extends
by reflection across the open rays, including the radial turn
where both charts open the same slit. At infinity it has a
simple pole by the simple zeros there of $f,F$. In particular

$$
\Phi(z)=az+b+\int_{-1}^1\frac{d\mu(u)}{u-z},
\qquad \mu\ge0 .
$$

For example, use the positive harmonic representation of its
imaginary part in the half-plane. This follows by mapping to
the disk and taking weak limits of boundary measures on
concentric circles of radii increasing to one, with fixed total
mass by the mean value property. The pole at infinity gives
$az$, and the finite measure is supported on the segment by
reflection and real boundary values. The real constant follows
by harmonic conjugation. The endpoint limits from outside,
by monotone convergence, give
$\int (1-u^2)^{-1}d\mu(u)<\infty$. Thus with
$d\nu=d\mu/(1-u^2)$ the two endpoint equations give

$$
\Phi(z)-z=(1-z^2)\int\frac{d\nu(u)}{u-z}
         =\int(z+u)\,d\nu(u)+\int\frac{d\mu(u)}{u-z}. \tag{1}
$$

Put $T=\alpha^2$ and
$d\lambda(u)=(1+T)d\nu(u)/(T+u^2)$. At the nonreal
one-point this gives

$$
\Phi(i\alpha)=x+i\alpha(1+M),\qquad
M=\int d\lambda,\qquad x=\int u\,d\lambda .
$$

## Measuring the mass by the height gap

Write $s=\arctan(\alpha)/\pi$, $s_*=\arctan(A)/\pi$ and
$\Delta=s_*-s$. The two ray probabilities in the target
from $\Phi(i\alpha)$ are

$$
a_\mp=\tfrac12-\frac{1}{\pi}
          \arctan\frac{1\pm x}{\alpha(1+M)}
$$

with $a_-$ on the left. Both are at least $s$, since
$|x|\le M$. By [the two tip comparison](lem-inclusion-motion.md#how-far-can-the-common-tip-be-from-balance)
there is $1/2\le w\le2/3$ with
$s_*=w a_-+(1-w)a_+$. Use the minimum derivative of the
arctangent between the relevant arguments, all in
$[-1/\alpha,1/\alpha]$. Since $d\log\alpha/ds$
is increasing here,

$$
\tau \ge \pi(\alpha+1/\alpha)\Delta
   \ge \frac{M-(2w-1)x}{1+M}. \tag{2}
$$

Thus $M\le\tau/(2/3-\tau)<1.501\tau$. For the non-affine
part we can retain the factor $1-u^2$. For
$0\le l\le1/3$ and $|u|\le1$,

$$
1-u^2\le 1.0295(1-lu)
$$

by completing the square. It follows from (2) that

$$
\mu([-1,1])\le\int(1-u^2)d\lambda
          \le 1.0295(1+M)\tau<1.03\tau . \tag{3}
$$

For a finite positive measure of mass $b_0$ its Cauchy
transform $Q(z)=\int d\mu(u)/(u-z)$ satisfies

$$
|\{t:|Q(t)|\ge r\}|\le 4b_0/r .
$$

Here only boundary values of the above inclusion are needed,
which exist off finitely many points by the chart description.
For the proof let $V$ be the harmonic measure of the exterior
of $[-r,r]$ in the upper half-plane. It is at least $1/2$
outside the open half-disk of radius $r$, with real endpoint
limits interpreted from the exterior when necessary.
To avoid any issue at $Q(t)=\pm r$, first use a slightly
smaller radius. The nonnegative harmonic function $V\circ Q$
dominates the Poisson integral of its boundary data by Fatou.
Multiply the inequality at $iY$ by $\pi Y$ and let
$Y\to\infty$, using $Q(iY)\sim ib_0/Y$ and
$V(iu)\sim 2u/(\pi r)$ as $u\downarrow0$. This gives the
bound by monotone convergence, with the zero measure immediate.
On the segment the affine part of (1) has modulus at most
$2M<3.1\tau$. Taking $r=18.9\tau$ and using (3) gives the
claimed exceptional length.

## Moving the uncut tip

Let $v$ be a real mark in $F$ and $v_*$ its position at
balance. The cumulative probability from the left through
the corresponding vertex is the sum of the upper probability
and that of a fixed portion of the lower boundary. Both vary
monotonically in the same direction as the radial tip moves,
by stopping at the longer slit. Together they change by at
most the absolute change of the entire non-bank probability.
The latter is $|a_+-s_*|\le 2\Delta$, by the tip comparison
and $a_\mp\ge s$. Thus the ray formulas give

$$
\left|\arctan\frac{v-x}{\alpha(1+M)}
              -\arctan\frac{v_*}{A}\right|\le 2\pi\Delta .
$$

Both arguments are at most $1/\alpha$ in modulus. Hence
$|(v-x)/(1+M)-e^{-\tau}v_*|\le 2\tau$ by (2).
Consequently $|v-v_*|\le 2M+\tau+2(1+M)\tau<6.1\tau$.
This estimate permits two inclusions to use different radial
tips while sharing one exceptional set for the balanced marks.
