---
id: T-FAREY-SECOND
status: proved
statement: "For any smooth positive w on [0,1], the logarithmically averaged sum of flat cell differences J over Farey vertices has a leading integral of order R² and coefficient 2g₂ ℒ(w^(1/3))+(g₁−g₂)(w(0)^(1/3)+w(1)^(1/3)) at order R^(4/3), with error O(R^(4/3−1/300)). The functional ℒ is the finite part in (1)."
requires: [L-CELL-TOLL, L-CONTACT-COST, L-INVERSE-AVERAGE, L-FAREY-SAMPLING]
---

# The arithmetic correction to the sum of cell differences

[Order and accuracy](main-asymptotic.md) · [L-CELL-TOLL](lem-cell-toll.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-INVERSE-AVERAGE](lem-inverse-average.md) · [L-FAREY-SAMPLING](lem-farey-sampling.md)

Let $w$ be positive and smooth on $[0,1]$. Put
$p=(\log w)/4$, $\psi=w^{1/3}$, $\bar\psi=\int_0^1\psi$.
Give the two endpoints half weight at denominator one,

$$
A_1=\frac{\psi(0)+\psi(1)}2,\qquad
A_q=\sum_{1\le a<q,\ (a,q)=1}\psi(a/q)\quad(q\ge2).
$$

The required finite part is

$$
\mathcal L(\psi)=\lim_{Y\to\infty}
  \left(\sum_{q\le Y}\frac{A_q}{q^{4/3}}
        -\frac9{\pi^2}\bar\psi\,Y^{2/3}\right). \tag{1}
$$

Indeed $\sum_{q\le Y}A_q=(3/\pi^2)\bar\psi Y^2+O(Y\log(2Y))$
by Möbius inversion of the ordinary Riemann sums. Partial
summation proves convergence with tail $O(Y^{-1/3}\log(2Y))$.
Equivalently, with $T_n=(\psi(0)+\psi(1))/2+
\sum_{j=1}^{n-1}\psi(j/n)$,

$$
\mathcal L(\psi)=\frac{1}{\zeta(4/3)}
 \left(\zeta(1/3)\bar\psi+
 \sum_{n=1}^\infty\frac{T_n-n\bar\psi}{n^{4/3}}\right). \tag{2}
$$

For example, use $T_n=\sum_{d\mid n}A_d$ in the Dirichlet
series at real part above two. Subtraction of the leading
integral by partial summation continues the reduced series
to real part above one, apart from the pole at two. At
$4/3$ the continued value is (1). On the ordinary side the
subtracted series converges absolutely there.

## The vertex sum

For the unique Farey node with denominators $q,r$ let $x_{q,r}$
be its mediant. For $J$ of L-CELL-TOLL define

$$
\mathcal S(R)=\sum_{q,r\ge1,\ (q,r)=1}
 J\left(\frac q{R e^{p(x_{q,r})}},
        \frac r{R e^{p(x_{q,r})}}\right).
$$

This sum is absolutely convergent. In the decomposition $J=K+P$
of that lemma the tail of $K$ is $O((R/(q+r))^4)$, and $P$
is at most $C R^4/(\min(q,r)\max(q,r)^3)$.

For any fixed even smooth probability density $\rho$ of compact
support write $\langle f\rangle_h(R)=
\int f(R e^{hv})\rho(v)\,dv$. Use $h=R^{-17/50}$ or twice
this width. We will show for a finite constant $I(w)$ that

$$
\begin{aligned}
\langle\mathcal S\rangle_h(R)
 &=I(w) R^2+
 R^{4/3}\big[2g_2\mathcal L(\psi)+2(g_1-g_2) A_1\big]
 +O(R^{4/3-1/300}). \tag{3}
\end{aligned}
$$

Only the singular parts of two functions will enter the
coefficient of $R^{4/3}$.

## Two ways to order the nodes

For $K$ use $c=q+r$ and the numerator $a$ of $x_{q,r}$.
The determinant identity gives $aq\equiv1\bmod c$. Thus,
by the [bijection of denominator pairs](lem-farey-sampling.md#counting-without-the-base-point),
we have the sum of

$$
K\left(\log(c/R)-p(a/c),\bar a/c\right)
$$

over $c\ge2$ and the reduced residues. Its singular coefficient
at $s=-\infty$ is $-2(g_1-g_2)$ multiplying $e^{-4s/3}$.

For $P$ order by the **smaller** denominator $q$ and write
$r>q$ for the other one, allowing either orientation. The
single equal pair contributes $O(1)$. Replace $w$ at the
mediant by $w$ at the endpoint $a/q$ of smaller denominator.
The displacement is $1/(q(q+r))$. The summed error is
$O(\log^2(2R))$, since the change is bounded by

$$
\frac{C}{qr}\min(1,R^4/(qr^3)).
$$

Sum first for $r\le R^2$ and then use the second bound for
larger $r$. When $q>1$, the two orientations use respectively
$r\equiv-\bar a,\bar a\bmod q$. Define

$$
V(s,\theta)=\sum_{j\ge1}
 \min\left(1,\frac{e^{-4s}}{2(j+\theta)^3}\right),
\qquad
F(s,\theta)=V(s,\theta)+V(s,1-\theta).
$$

The sum for $q>1$ therefore has exactly the same form as
the one for $K$ with $F$ in its place and $c=q$. When $q=1$
use $r=2,3,\ldots$ at each endpoint. Their combined contribution
is $2g_1 R^{4/3} A_1+O(1)$.

For the last assertion, and uniformly in $\theta$, use the
monotone integral comparison

$$
\int_0^\infty\min(1,e^{-4s}/(2v^3))\,dv=g_1 e^{-4s/3},
\qquad
F(s,\theta)=2g_1 e^{-4s/3}+O(1).
$$

The same comparison shows that $F$ satisfies the bounds
(1) of L-CELL-TOLL. Indeed the radial derivatives of the
unsaturated terms are bounded by four times the terms,
the angular derivatives by three times the terms, and the
whole sum is $O(e^{-4s})$ for $s\ge0$. In particular the
bounds are uniform at both angular ends.

## A common summation argument

Use $G=K$ or $G=F$ and let $d$ be its stated singular
coefficient. In both cases $G(s,\theta)=d e^{-4s/3}+
O(e^{-s/3})$ for $s\le0$. We claim that the averaged
sum starting at denominator two equals

$$
I_G R^2 + d R^{4/3}(\mathcal L(\psi)-A_1)
          +O(R^{4/3-1/300}), \tag{4}
$$

where

$$
I_G=\frac6{\pi^2}\int_0^\infty v
 \int_0^1\int_0^1 G(\log v-p(x),\theta)\,d\theta\,dx\,dv .
$$

This integral converges absolutely by the two size bounds.

To compare with the continuous integral use a smooth dyadic
partition in the denominator, with scales $X=2^j R^{11/20}$,
$j\ge0$. For example choose a smooth nonincreasing $\eta$ equal
to one up to $1/2$ and zero from one onward, and take
$\chi(u)=\eta(u/2)-\eta(u)$. The remaining low cutoff is
$\eta(c/R^{11/20})$. Keep these cutoffs fixed during averaging.
For $X\le R^2$ apply [L-INVERSE-AVERAGE](lem-inverse-average.md)
to $G(s+\log(X/R),\theta)$ multiplied by a fixed smooth
cutoff in $s$ equal to one throughout the arguments used,
including the smoothing shifts. Its bound in that lemma is
a constant times $B(X/R)$ with
$B(Z)=\min(Z^{-4/3},Z^{-4})$. The total error is

$$
O\left(R^{-1/200}\sum_X X^{4/3} B(X/R)\right)
=O(R^{4/3-1/200}\log R).
$$

The tail $X>R^2$ costs $O(1)$ by the large-scale bound.

On the low part put $Q=R^{11/20}$ and use only the singular
term in both the discrete sum and the integral. The combined
error is $O(R^{1/3}Q^{5/3})=O(R^{5/4})$, by summing
$c(R/c)^{1/3}$ or integrating it. Subtracting the integral
for the singular term from its sum gives, before averaging,

$$
d R^{4/3}
\left(\mathcal L(\psi)-A_1+O(Q^{-1/3}\log(2Q))\right)
$$

by (1) and partial summation against the smooth cutoff. The
same formula uses $R e^{hv}$ instead of $R$ inside the
average, with $Q$ fixed. The full continuous integral then
scales as $I_G(R e^{hv})^2$. For either pure power, evenness
of $\rho$ makes the relative averaging error $O(h^2)$.
Here $R^2 h^2=O(R^{1.32})$. This proves (4).

Adding (4) for the two functions, then restoring the
denominator-one contribution for $P$, proves (3) with
$I(w)=I_K+I_F$. This distinction at denominator one is
important. The circular problem still has to replace the
two separate flat endpoint costs by their quadrant costs.
