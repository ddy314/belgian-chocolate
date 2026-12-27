---
id: L-SECOND-SIGN
status: proved
statement: "For the balanced circular response density w, the finite part ℒ(w^(1/3)) of T-FAREY-SECOND is strictly negative. In particular (α/π)^(1/3) ζ(4/3) ℒ(w^(1/3)) < −0.01."
requires: [T-FAREY-SECOND, L-RESPONSE, L-TIP, D-BALANCE, T-EIGHT, T-CONSTANT, L-BANK-BOUND]
---

# The arithmetic coefficient has negative sign

[Order and accuracy](main-asymptotic.md) · [T-FAREY-SECOND](thm-farey-second.md) · [L-RESPONSE](lem-boundary-response.md) · [L-TIP](lem-tip-weights.md) · [D-BALANCE](def-balance.md) · [T-EIGHT](thm-eight.md) · [T-CONSTANT](thm-leading-constant.md) · [L-BANK-BOUND](lem-bank-bound.md)

We give bounds by comparison in one rectangle. In particular
the sign does not require a numerical value of the conformal
map, any of the large-order comparisons, or an estimate of
the universal flat constant.

## A criterion for the sign

For a continuously differentiable $V$ on $[0,1]$, put
$b(x)=\{x\}-1/2$ and
$K(x)=\sum_{n\ge1}n^{-4/3} b(nx)$. The endpoint convention
in [the finite part](thm-farey-second.md#the-arithmetic-correction-to-the-sum-of-cell-differences)
gives by integration on the $n$ equal intervals

$$
\zeta(4/3)\mathcal L(V)=
 \zeta(1/3)\int_0^1 V(x)\,dx+\int_0^1 K(x)V'(x)\,dx .
$$

The Fourier coefficients $-1/(2\pi i k)$ for $k\ne0$
give $\int b(mx)b(nx)\,dx=(m,n)^2/(12mn)$ on this interval.
Extracting the greatest common divisor in the double sum gives

$$
\|K\|_2^2=\frac{\zeta(8/3)\zeta(7/3)^2}{12\zeta(14/3)}
 <0.455^2,\qquad \zeta(1/3)<-0.97 .
$$

For explicit scalar checks, with $N=10$ subtract from
$\zeta(s)$ the expression
$\sum_{j=1}^N j^{-s}+N^{1-s}/(s-1)-N^{-s}/2$.
The remainder lies between zero and $s N^{-s-1}/8$ by the
trapezoid error on the tail, also for $0<s<1$ by subtracting
the divergent integral. This gives respectively upper bounds
$1.285,1.416$, lower bound $1.046$ and the claimed negative
upper bound.

Use $\alpha,c,H$ of L-TIP and set
$V=(\alpha w/\pi)^{1/3}$. We prove

$$
\int_0^1 V>0.866,\qquad \|V'\|_2<1.82. \tag{1}
$$

Cauchy–Schwarz will then give the stated strict bound.

## The strip coordinate

By T-EIGHT and T-CONSTANT, $\alpha>4$. The upper bank has
measure at most half the total bank measure.
In the upper half of the domain compare
the Green function $G(z)$ of pole zero with $G(\bar z)$.
The second is at least the first by the maximum principle,
since the reflected domain fits below, the functions agree
on the real boundary, and the singularities cancel. Normal
derivatives on the banks give the asserted comparison.
Consequently $\arctan(\alpha/c)\le\frac12\arctan\alpha$
and $c\ge1+\sqrt{1+\alpha^2}>5$.
The [slit unit disk comparison](lem-bank-bound.md#the-comparison)
gives
$\arctan\alpha\le\pi-4\arctan\sqrt H$,
so $l=-\log H/\pi>0.456$.

Let $f(\zeta)=\phi(-\exp(\pi i\zeta))$ in the lower
logarithmic collar, with the marked map of L-TIP.
Write $q(x)=\arccos(f(x))/\pi$ for $0\le x\le1$.
It increases from zero to one. The analytic branch in the
physical domain takes values in $0<\operatorname{Re}q<1$,
$\operatorname{Im}q>0$, since cosine maps this half-strip
onto the lower half-plane after multiplying by $\pi$.
On the bottom it continues by reflection. By
[the density formula](lem-boundary-response.md#the-density),

$$
V(x)=q'(x)^{2/3} A(q(x)),\qquad
A(t)=\left(\frac{1-\cos(\pi t)/c}
 {1+\cos^2(\pi t)/\alpha^2}\right)^{1/3}. \tag{2}
$$

Put $a=\operatorname{arsinh}(1)$,
$\zeta=\sqrt2\tanh(a(u+iv))$ and $H_0=1.33$.
On the rectangle $0<u<1$, $|v|<H_0$ let $Q(u,v)$ be the
real part of $q(\zeta)$, extended evenly across $v=0$.
It is harmonic between zero and one. Indeed at $u=1$
the logarithmic coordinate traces the circle on $[1,2]$.
For $0<u<1$, $v>0$, it is above the real line and outside
this disk, as seen from
$|(\sqrt2+\zeta)/(\sqrt2-\zeta)|=\exp(2au)$.
Moreover $0<\operatorname{Re}\zeta<2$ since
$2aH_0<3\pi/4$ and
$\operatorname{Re}\zeta=\sqrt2\sinh(2au)/
(\cosh(2au)+\cos(2av))$. The side $u=1$ has data one.
At $u=0$ the data vanish for
$|v|\le a^{-1}\arctan(l/\sqrt2)$ because this is the slit.
In particular they vanish up to $v_0$ with
$\cosh(\pi v_0)=C=1.68$. These elementary inequalities follow
already from $0.88137<a<0.88138$ and the lower bound on $l$.

## Two derivatives on the middle line

Extend the even data at $u=0$ by zero beyond the rectangle
and denote them by $L(v)$. Subtract from $Q$ the infinite-strip
solution with these data and right data one. On the middle
line the result is

$$
Q(u,0)=u+\int_{v_0}^{\infty}
   L(v)\frac{\sin(\pi u)}{\cosh(\pi v)-\cos(\pi u)}\,dv
   +\sum_{n\ge1} b_n\frac{\sin(n\pi u)}{\cosh(n\pi H_0)} . \tag{3}
$$

The strip kernel follows by exponentiating to a half-plane.
The last sum is the zero-side solution with the residual
top and bottom data. These are equal and bounded by one in
absolute value, so $|b_n|\le4/\pi$ by the sine coefficients.
The series and its first two derivatives converge uniformly.

Set $t=\cos(\pi u)$, $s=\sin(\pi u)$ and $S=\sqrt{C^2-1}$.
Define
$$
F(t)=\frac S{C-t}-1,\qquad
P(t)=\begin{cases}
0&t\le0,\\
(1-t^2)^{-1/2}-1&0<t<1/C,\\
F(t)&t\ge1/C,
\end{cases}
\qquad N(t)=F(t)-P(t).
$$

For the first derivative of the integral in (3), the range
is between $N(t)$ and $P(t)$. In fact the differentiated
kernel is $\pi(bt-1)/(b-t)^2$ with $b=\cosh(\pi v)$.
Its full integral from $v_0$ is $F(t)$, by differentiating
$\sinh(\pi v)/(b-t)$ with respect to $v$. The positive part
integrates to $P(t)$ by starting at the change of sign if
one occurs. Both $P,N$ are nondecreasing. For $N$ on the
middle interval this follows also because the negative
part before the sign change increases toward zero as $t$
increases there.

The second derivative kernel is
$-\pi^2 s(b^2+bt-2)/(b-t)^3$. Its full integral is
$-\pi S s/(C-t)^2$. Its positive part integrates to at most
$0.015s$. Indeed a positive part occurs only up to
$b_*=(\sqrt{t^2+8}-t)/2$ when $b_*>C$. After division by
$\pi s$ its integral is
$\sqrt{b_*^2-1}/(b_*-t)^2-S/(C-t)^2$.
This difference is largest at $t=-1$. Differentiate, using
stationarity in $b_*$ and
$\sqrt{b^2-1}/(b-t)^3$ decreasing for $C\le b\le b_*$
in this range. At $-1$ the bound is
$\pi(\sqrt3/9-S/(C+1)^2)<0.015$ before restoring $s$.

The series in (3) contributes at most
$0.124|t|+0.004$ to the absolute first derivative and
$0.435s$ to the second. Use $|\sin(n\pi u)|\le n s$
and bound the series by $4n/\cosh(n\pi H_0)$ and
$4\pi n^3/\cosh(n\pi H_0)$ respectively, summing the
geometric majorants with $\exp(-\pi H_0)<0.015325$.
Thus with $D=Q_u(u,0)$,

$$
\begin{aligned}
1+N(t)-0.124|t|-0.004 &\le D\le
    1+P(t)+0.124|t|+0.004,\\
-\left(\frac{\pi S}{(C-t)^2}+0.46\right)s
 &\le Q_{uu}(u,0)\le0.46s. \tag{4}
\end{aligned}
$$

We also have $u-0.128s/\pi\le Q(u,0)\le2.13u$.
For the series use again $|\sin(n\pi u)|\le ns$.
For the nonnegative integral bound $L$ by one and expand
the kernel in sines. It costs at most
$2r s/(\pi(1-r))$ with $r=C-S<0.331$.


## Scalar bounds for the norm

We include the arithmetic of (1) so that fairly rough bounds
on the strip solution suffice. Along the middle line
$x=\sqrt2\tanh(au)$ put

$$
d=\frac{du}{dx}=\frac{\cosh^2(au)}{\sqrt2 a},\qquad
m=\frac{d'(x)}d=\frac{\sinh(2au)}{\sqrt2}.
$$

These increase with $u$. Then $q'=dD$ and
$q''=m dD+d^2 Q_{uu}$. By (2), $A<1.063$ and
$$
\frac{A'(Q)}{A(Q)}=\frac{\pi\sin(\pi Q)}3
 \left(\frac1{c-\cos(\pi Q)}
  +\frac{2\cos(\pi Q)}{\alpha^2+\cos^2(\pi Q)}\right).
$$

The following table bounds $|V'(x)|/\sqrt d$ on the twenty
successive intervals of length $1/20$ in $u$. Throughout,
$0.5<dD<1.9$.

| First index | Five successive upper bounds |
|---:|---|
| 0 | 0.98, 1.73, 2.21, 2.31, 2.29 |
| 5 | 2.21, 2.03, 1.84, 1.65, 1.47 |
| 10 | 1.34, 1.33, 1.46, 1.59, 1.72 |
| 15 | 1.80, 1.85, 1.88, 1.90, 1.89 |

Here are explicit substitutions for every entry. On $[u_0,u_1]$
use subscripts $-,+$ for the smaller and larger endpoints
of each range of $d,m,t$, and $s_+$ for the largest sine.
Set
$$
\begin{aligned}
e&=0.124\max(|t_-|,|t_+|)+0.004,\\
D_-&=1+N(t_-)-e,\qquad D_+=1+P(t_+)+e,\\
t_*&=\min(t_+,\max(t_-,(\sqrt{C^2+8}-C)/2)),\\
U&=0.46s_+,\qquad
L=U+\pi S\sqrt{1-t_*^2}/(C-t_*)^2,\\
b&=\min(1,\max(0,t_++0.128s_+)),\\
\sigma&=\min(1,2.13\pi u_1,\pi(1-u_0)+0.128s_+),\\
f_+&=(\pi/3)\sigma\big(1/(5-b)+b/8\big),\qquad
 f_-=(\pi/24)\sigma .
\end{aligned}
$$
Here $t_*$ maximizes $\sqrt{1-t^2}/(C-t)^2$ on the indicated
interval by differentiation, $-L\le Q_{uu}\le U$, and
$-f_-\le A'/A\le f_+$ by the bounds following (4).
The entries round up the larger of the next two expressions,
bounding respectively the positive and negative derivatives
after division by $\sqrt d$,

$$
\begin{aligned}
1.063\left[
 \frac23\left(m_+ d_+^{1/6} D_+^{2/3}
 +U d_+^{7/6}D_-^{-1/3}\right)
 +f_+d_+^{7/6}D_+^{5/3}\right],\\
1.063\left[
 \frac23\left(L d_+^{7/6}D_-^{-1/3}
              -m_-d_-^{1/6}D_-^{2/3}\right)_+
 + f_-d_+^{7/6}D_+^{5/3}\right].
\end{aligned}
$$

For replication, $d_-D_->0.52$ and $d_+ D_+<1.82$
by the same substitutions. One may use
$0.88137358<a<0.88137359$, $3.14159265<\pi<3.14159266$
and the degree 22 Taylor polynomials for sine, cosine,
hyperbolic sine and hyperbolic cosine with error bounded by
$24(3.142)^{23}/23!$. The bounds on $a$ follow from
$\sinh a=1$. For fractional powers round outwards to
multiples of $10^{-5}$ by powering, using the exact values
at zero and one. The indicated decimal upper bounds have
slack for these operations.

Since $dx=du/d$, the mean of the squares in the table,
$3.26266$, bounds $\|V'\|_2^2$. For the mean use the chord
of $t^{2/3}$ on $[0.5,1.9]$ and $\int_0^1q'=1$.
Equation (2) gives
$$
\int_0^1 V\ge
 \left(\frac{0.8}{1+1/16}\right)^{1/3}
 \frac{0.9(0.5)^{2/3}+0.5(1.9)^{2/3}}{1.4}>0.866 .
$$
This proves (1). Finally
$-0.97\cdot0.866+0.455\cdot1.82<-0.01$,
so the finite part is strictly negative, as claimed.
