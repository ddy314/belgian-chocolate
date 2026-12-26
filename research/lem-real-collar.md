---
id: L-REAL-COLLAR
status: proved
statement: "If a real rational function of degree d has only real poles and critical points, then off an exceptional real set of length <1/20 it is holomorphic and injective in the disk of radius 1/(10000d) about each real point. Up to d specified real points can be avoided by the same disks."
requires: []
---

# A real collar for a rational function

[Structure](main-structure.md) · [Application to odd caps](thm-odd-plateau.md)

Let $F$ be the function in the statement. All the finite zeros
and poles of $F'$ are real. Write

$$
F'(z)=c\prod_a(z-a)^{p_a},\qquad
\sum_a |p_a|\le4d .
$$

The bound follows by writing the derivative over the squared
denominator before cancellation.

First recall a simple estimate. For distinct real $a$ and
positive weights $v_a$, the function $H(t)=\sum_a v_a/(t-a)$
has

$$
|\{t:H(t)>T\}|=\frac{\sum v_a}{T},\qquad T>0.
$$

Indeed $H$ decreases from $+\infty$ on the right of each pole
until it crosses $T$ before the next pole, or before infinity
on the last interval. The sum of the crossing locations minus
the sum of the poles is $\sum v_a/T$ by clearing denominators
in $H(t)=T$ and comparing the two leading coefficients.
Reflect for $H<-T$. Separate the positive and negative exponents
of $F'$ and use the estimate at $T=500d$. The set where

$$
\left|\sum_a\frac{p_a}{t-a}\right|>1000d
$$

has length at most $0.016$.

Also exclude the intervals of radius $1/(1000d)$ around the
$a$ and around the at most $d$ specified points. This removes
length at most $0.010$. On the remainder the integral of
$\sum |p_a|/|t-a|^2$ is at most $8000d^2$, by integration outside
each excluded interval. Thus we can impose
$\sum |p_a|/|t-a|^2\le10^6d^2$ at a further cost of at most
$0.008$ in length.

At every remaining $t$ and $|h|\le1/(10000d)$ use the logarithms
at one to obtain

$$
\left|\log\frac{F'(t+h)}{F'(t)}\right|
\le 1000d|h|+2\cdot10^6d^2|h|^2<1/4 .
$$

Indeed $|h/(t-a)|\le1/10$, and the linear term was bounded
before taking absolute values of the separate exponents.
The derivative divided by $F'(t)$ has positive real part on
the disk. Integration along any chord gives injectivity.
The excluded length is less than $1/20$.

In particular a point of this disk taking a real value is real,
by reflection and injectivity. The estimate allows arbitrarily
tight clusters of multiple real poles.
