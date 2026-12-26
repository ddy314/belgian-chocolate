---
id: T-PENCIL-RESIDUES
status: proved
statement: "At a positively oriented primitive odd maximum of order ≥9 the inverse velocity of the projection pencil is quadratic in its parameter. A fixed combination of the three coefficients is affine, strictly increasing and negative on [−1,1]. A second is a constant plus simple fractions with positive residues at all fixed marks. Their total residue exceeds δ(2d−3), where d=(n+3)/2."
requires: [L-PENCIL-ENDS, T-ODD-TREE, L-MOVING, T-ODD-LIFT, L-PENCIL]
---

# Two identities for all fixed frequencies at once

[Structure](main-structure.md) · [L-PENCIL-ENDS](lem-pencil-ends.md) · [T-ODD-TREE](thm-odd-tree.md) · [L-MOVING](lem-moving-root.md) · [T-ODD-LIFT](thm-odd-lift.md) · [L-PENCIL](lem-parity-pencil.md)

Use the full pencil of [L-PENCIL-ENDS](lem-pencil-ends.md)
in the parameter $r$ multiplying the even row. Put
$T=\alpha^2$ and $K=k(\infty)>L=l(\infty)>0$. Write

$$
U_r(t)=\frac{f_r'(t)}{\partial_r f_r(t)}
=u(t)+r v(t)+r^2 w(t).
$$

Indeed the numerator after clearing the squared denominator
of the quotient map is quadratic in $r$ and the denominator
is the fixed [row determinant](lem-pencil-ends.md#the-determinant-and-orientation).
Define

$$
\begin{aligned}
B&=(1-t)w-(1+t)u, &N&=(1-t)w+(1+t)u,\\
M&=tB-\delta(1-t^2)v, &D&=t v+\delta B,\\
Z(t)&=\delta^2+(1-\delta^2)t^2 .
\end{aligned}
$$

The identities are

$$
\begin{aligned}
M(t)&=a_0(t-c_*),\qquad c_*>1,\qquad
 a_0=\frac{1+KL-\delta(K+L)}{K-L}>0,\\
D(t)&=\frac{\delta(1+KL)-(K+L)}{K-L}
         +\sum_y\frac{d_y}{t-y},\\
N(t)&=\frac{KL-1}{K-L}+\frac{2T}{\delta(t^2+T)}+\sum_y\frac{n_y}{t-y}. \tag{1}
\end{aligned}
$$

Here $y$ ranges over the distinct **fixed** positions, one
per run with $j_y>1$. Put $m_y=j_y-1$. At the endpoints
$d_y=m_y$, $n_y=0$. At every interior position

$$
\frac{d_y^2}{Z(y)}-\frac{n_y^2}{1-y^2}=m_y^2,
\qquad d_y>0 . \tag{2}
$$

In particular $D$ maps the upper half-plane into the lower
one, with exactly one simple zero between each two consecutive
fixed marks. The residue sum is at least
$\delta\sum_y m_y=\delta(2d-3)$, strictly greater because of
the endpoint terms. The same positive-residue assertion holds
for $D\pm\delta N_0$ with $N_0=N-2T/(\delta(t^2+T))$, by (2).

## The two nonreal poles

By [the velocity formula](lem-pencil-ends.md#the-determinant-and-orientation)
$U_r$ has only possible simple poles at the fixed marks and
$\pm i\alpha$. It has leading term at infinity

$$
-\frac{(1+rK)(1+rL)}{(K-L)t}.
$$

Put $z=i\alpha$, $q=\delta-i\sqrt{1-\delta^2}$ and
$q'=h(z)$ for $h=H_e/H$. By
[L-PENCIL](lem-parity-pencil.md#an-exact-sign-displacement)
we have $k(z)=l(z)=q$. The cleared numerator of $U_r$
at the nonreal one-point is the derivative of the
difference of the entries times the denominator, up to a
sign. One factor scales by $1+rq'$, the other by $1+rq$.
Also by [the ratio identity](thm-odd-lift.md#necessity),

$$
h-l=-V_0 f_0'/(1-f_0),\qquad q'-q=V_0'(z)\ne0.
$$

Here $V_0=1/u$ has a simple zero by the determinant and
the simple one-point. Thus the residues of $(u,v,w)$
are $(1,q+q',qq')/(q'-q)$. At $t=z$ we have

$$
(1-t)q^2=-(1+t),\qquad \delta(1-t)q=-t .
$$

Direct substitution cancels the poles of both $M$ and
$D$, since also $tq=\delta(1+t)$. For $N$ it gives
$(1-z)q=-z/\delta$. Together with the conjugate this
produces precisely the quadratic-denominator term in (1).
The constants at infinity follow from the leading term
of $U_r$.

## The fixed poles

At an interior $y$ let $a,b$ be the two prefix-subtracted
phases in [the local phase formula](lem-pencil-ends.md#local-phases).
The other-color phase satisfies $0<b<\pi/2$ by full degree
at both ends. Put $\sigma=a-b$. We claim

$$
0<\sigma<\pi .
$$

For $s=\arctan(r\omega)$, $0<s<\pi/2$, the residue of $U_r$
at $y$ is

$$
-m_y\,\frac{\sin(a+s)\sin(b+s)}
                 {\omega\sin(a-b)\cos^2s}. \tag{3}
$$

Indeed divide the entry of the current color by one of
the others and use the ratio of its logarithmic derivatives
in $t$ and $r$. This leaves $U_r$ unchanged. After stripping
the fixed factor, its $r$ dependence at $y$ is proportional
to $(\sin a+r\omega\cos a)/(\sin b+r\omega\cos b)$.
The two linear forms are independent by the exact order of
the determinant at $y$. The numerator logarithmic derivative
in $t$ has residue $m_y$ for a generic $r$, giving (3).
By (2) of L-PENCIL-ENDS the sign of this residue is that of
$y-b_v$, with $b_v$ between $y$ and the moving position.
It is negative for $a+s<\pi$ and positive for $a+s>\pi$
by [the moving phase rule](lem-moving-root.md#the-moving-roots).
Since $0<a+s<2\pi$ and $0<b+s<\pi$, this proves the claim
using the phase ranges.

Expanding (3) and using $a+b=\pi/2+\theta$ gives the
residues of $v,B,N$ respectively as

$$
\frac{m_y}{\sqrt{Z(y)}\sin\sigma}
 \big(y,\ \delta(1-y^2),\ -\sqrt{(1-y^2) Z(y)}\cos\sigma\big).
$$

Here $\cos\theta=-y/\sqrt{Z(y)}$. Thus $M$ has zero
residue, and for the two others we obtain

$$
d_y=m_y\sqrt{Z(y)}/\sin\sigma,\qquad
n_y=-m_y\sqrt{1-y^2}\cot\sigma .
$$

At $-1$ the current ratio $l$ is zero and the common other
ratio is $r_->0$. At $1$ the current ratio $k$ has a pole
and the common other ratio is $r_+>0$. These facts follow
from [the end orders](thm-odd-tree.md), or the respective
starting and final phases with full degree at both ends.
The same logarithmic calculation gives the residues
of $(u,v,w)$

$$
m_{-1}(-1/r_-,-1,0),\qquad m_1(0,1,r_+).
$$

Thus $M$ has no pole at either end, and $d_y=m_y,n_y=0$
there. This calculation proves that $M$ is affine. Its
leading term follows from that of $U_r$.

## The sign of the affine function

By [the residue formulas](thm-odd-lift.md#necessity),
both constants $K,L$ lie in $[\delta,1/\delta]$.
Indeed the weighted mean of the pole positions is
nonnegative by the nonnegative value at $-1$ and
$x/(1+x)\le x$. The numerator of $a_0$ is
$1-\delta^2+(K-\delta)(L-\delta)>0$.

At the right endpoint, let $\rho$ be the positive residue
of $k$ at $1$. Then $0<\rho\le1/\delta$ by the same
formulas. Directly from $f_0'/[f_0(k-l)]$ one gets
$u(1)=j_1/\rho$, where the index here is the **segment
position** $1$. Finally

$$
M(1)=-m_1 r_+-2u(1)+2\delta m_1<-2\delta .
$$

This proves $c_*>1$.
