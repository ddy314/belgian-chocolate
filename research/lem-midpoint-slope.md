---
id: L-MIDPOINT-SLOPE
status: proved
statement: "For the balanced response density w, the derivative of log(w(x)/w(1−x)) exceeds 0.03 in (0,1). The logarithmic derivative of w is positive at 1/2 and bounded in absolute value by 7 on the unit interval. At reduced a/q with q at least 3 its absolute value is at most 1.97q."
requires: [L-SECOND-SIGN, L-RESPONSE, L-TIP, D-BALANCE]
---

# Breaking the midpoint symmetry

[Structure](main-structure.md) · [L-SECOND-SIGN](lem-second-sign.md) · [L-RESPONSE](lem-boundary-response.md) · [L-TIP](lem-tip-weights.md) · [D-BALANCE](def-balance.md)

Use the smooth balanced tip $H$ of [L-TIP](lem-tip-weights.md)
and the density $w$ of [L-RESPONSE](lem-boundary-response.md).
We first record the upper estimates. The central point itself
will require a different comparison.

## Absolute bounds

Use the rectangle of [L-SECOND-SIGN](lem-second-sign.md#two-derivatives-on-the-middle-line),
including the notation in its last section. For the derivative
of $\log w$ the two bounds directly from (2),(4) there are
$$
  2(m_--d_+L/D_-)-3 f_- d_+D_+,\qquad
  2(m_++d_+U/D_-)+3 f_+ d_+D_+ .
$$
Indeed $w$ is a constant times $(dD)^2 A(Q)^3$.
On the same twenty intervals, grouping five consecutive
entries per row, these give

| First index | Lower bound | Upper bound |
|---:|---:|---:|
|0| $-6.90$ | $2.86$ |
|5| $-6.61$ | $3.38$ |
|10| $-4.58$ | $5.23$ |
|15| $-3.02$ | $5.48$ |

This suffices for $q\ge4$ and for $x=2/3$ (where
$0.580<u<0.581$). At $x=1/3$ use the same formulas on
$0.272\le u\le0.273$, replacing $f_-$ by $0.27\pi/24$.
Indeed $Q\le 2.13u<0.582$, so $\cos(\pi Q)>-0.27$.
They give a lower bound greater than $-5.9$. This proves
the absolute estimates.

## Two quadrants

For a variable slit parameter $h$ put $b=(1-h)/(2\sqrt h)$.
Open the slit in the unit disk by the coordinate
$$
 s=\sqrt{(1+b^2)\left(\frac{1+u}{1-u}\right)^2-b^2}
 \qquad(\operatorname{Re}s>0),
$$
where $u$ is the physical disk variable. This is a bijection
onto the right half-plane for the slit disk, by the successive
half-plane, square and square-root maps. Zero goes to one,
the banks to $[-ib,ib]$, and the lower circular boundary to
$-iY$, where
$$
        Y=Y(x)=\sqrt{(1+b^2)\sec^2(\pi x/2)-1},
        \qquad u=-e^{\pi i x},\quad 0<x<1.
$$
The upper arc goes from $ib$ to infinity in the open
right half-plane. We will use the following elementary
height bounds whenever $b\ge6/5$,
$$
             3b/5\le \operatorname{Im}s\le b
                    \quad\text{on the upper arc}.             \tag{1}
$$
A calculation independent of the harmonic estimates is given
at the end. Thus the smooth domain in this coordinate
contains the quadrant $D_{3b/5}$ and is contained in
$D_b$, where $D_d$ means $\operatorname{Re}s>0$,
$\operatorname{Im}s<d$.

In $D_d$ the map $s\mapsto(d+i s)^2$ takes values in the
upper half-plane. At $b=6/5$, $d=b$ the top of this
quadrant has measure
$2\arctan(1/b)/\pi$ at $s=1$ and the top together with
the vertical part above $-ib$ has measure
$\arg((b+i)^2-4b^2)/\pi$. The first exceeds half the
second, as seen by comparing the arguments of $(b+i)^4$
and $(b+i)^2-4b^2$, both in $(0,\pi)$. Inside the actual
domain the upper measure can only increase and the bank
measure only decrease. Therefore by [strict balance](def-balance.md#balance-and-comparison)
the balanced $b$ is larger than $6/5$. We now fix it.

## Comparing logarithmic derivatives

Write $G$ for the positive Green function of pole 1,
$A$ for the upper measure and $D$ for the upper and bank
measures combined, as functions of the point in the domain.
Use subscripts $d$ for the same quantities in the quadrant
with top at $d$, taking the vertical segment from $-ib$ up
to this top as its bank. With $d=3b/5$, in the inner quadrant
we have
$$
 G_d\le G\le G_b,\qquad A_d\ge A\ge A_b,\qquad D_d\ge D\ge D_b.
$$
The boundary values give all comparisons, canceling the
Green poles. For any of these functions $F$ let $f(Y)$
be the inward derivative at $-iY$, $Y>b$, and put
$m_F=-Y f'(Y)/f(Y)$. The quantities $f$ are positive.
The quadrant formulas up to fixed positive factors are
$$
 g_d(Y)=\frac{d(d+Y)}{(Y^2+1)((Y+2d)^2+1)},\quad
 a_d(Y)=\frac1{Y+d},\quad
 f_{D_d}(Y)\ \propto\ \frac{Y+d}{(Y+d)^2-(b+d)^2}.
$$
For the first use the half-plane Green function with
pole $(d+i)^2$ and multiply its derivative by $2(Y+d)$.

Each of $G-G_d,A_d-A,D_d-D$ in the inner quadrant has
zero vertical data and nonnegative bounded top data.
The inward derivative of its Poisson extension at $-iY$
is the integral of the top data against
$$
           \frac{4(Y+d)t}{\pi((Y+d)^2+t^2)^2}\,dt,\qquad t>0 .
$$
The logarithmic derivative $-Y\partial_Y\log$ of this
kernel is between $-Y/(Y+d)$ and $3Y/(Y+d)$. These bounds
pass to the positive integrals by differentiation.


For every $0<x<1$ put $u=\tan(\pi x/2)$, $\rho=1/b^2<0.7$ and
$$
 r=b/Y=(1+(1+\rho)u^2)^{-1/2},\qquad J=1/Y^2=\rho r^2,\qquad
 h_0=3r/5,\quad R_0=1+h_0,\quad T=1+2h_0.
$$
Define three functions of the dimensionless height $h$ by
$$
 P(h)=\frac{h(1+h)}{(1+2h)^2+J},\qquad
 Q(h)=\frac{1+h}{(1-r)(1+r+2h)},\qquad S(h)=\frac1{1+h}.
$$
They give the ratios of the quadrant derivatives for $G,D,A$,
respectively. With
$$
\begin{aligned}
 g&=-1/R_0+2/(1+J)+2T/(T^2+J),\\
 g_*&=3/R_0+(g-3/R_0)P(h_0)/P(r),\\
 v_*&=2Q(h_0)^2/Q(r)-1/R_0,
\end{aligned}
$$
we claim
$$
 m_G\le\max(g,g_*),\qquad m_D,m_A\le v_* .                   \tag{2}
$$
For $G$, $g=m_{G_d}$ and the weight of this term in the
logarithmic derivative is in $[P(h_0)/P(r),1]$. For $D$
subtract the positive integral from the inner derivative.
This gives
$m_D\le(m_{D_d}+1/R_0)Q(h_0)/Q(r)-1/R_0$, equal to $v_*$.
For $A$ the bound is the same with $S$ in place of $Q$,
which is smaller. For example the difference between the
two bounds is
$$
 \frac{8r^2(817r^3+1869r^2+1235r+175)}
 {(1-r^2)(3r+5)^2(11r+5)^2}>0.
$$
This proves (2).

## Comparing the two reflected densities

The fixed-tip payoff is
$U=(2\lambda-1)A+(1-\lambda)D$ with both weights positive,
so $m_U\le v_*$. By [the product formula](lem-boundary-response.md#the-density)
the density in the logarithmic coordinate is a positive
constant times $Y'(x)^2 f_G(Y) f_U(Y)$. Using
$Y'/Y=(\pi/2)(1+J)u$, $1/u^2=(1+\rho)r^2/(1-r^2)$, gives
$$
 \frac{(\log w)'(x)}{\pi u}
 =2-J+\frac{(1+\rho) r^2}{1-r^2}
                  -\frac{1+J}{2}(m_G+m_U).
$$
We claim the following lower bound on the whole open interval,
$$
      \frac{(\log w)'(x)}{\pi u}\ge
            r(C(\rho)-r),\qquad C(\rho)=0.74-0.15\rho.       \tag{3}
$$
Here are details of the rational inequality. For $j=1,2$
replace $m_U$ by $v_*$ and $m_G$ by $g,g_*$ respectively,
subtract $r(C(\rho)-r)$, then multiply by
$$
 \frac{(1+r)(3r+5)(11r+5)^2}{r}
                   (25\rho r^2+36r^2+60r+25)^j .
$$
After cancellation the results are polynomials in $r,\rho$
of bidegrees $(7,2),(9,3)$, respectively. In the Bernstein
basis on $0\le r\le1$, $0\le\rho\le0.7$ of these bidegrees,
the minima over the first coordinate's indices for each
second index are respectively
$$
     (187.5,351.5625,515.625),\qquad
     (4687.5,7421.875,10156.25,12890.625).
$$
They can be checked by the formula at the end of this proof
applied successively to $r$ and $\rho/0.7$. This proves (3).

At $1-x$ replace $u$ by $1/u$ and $r$ by
$r'=u/\sqrt{u^2+1+\rho}$. Write $a=1+\rho<2$.
For $u\ge1$, $r+r'$ is nonincreasing: differentiating
reduces this to $(1+a u^2)/(a+u^2)\le u^{2/3}$. Set
$t=u^{2/3}$ and use $(t^2-1)(t^2-at+1)\ge0$. Hence
$$
 \frac{r+r'}2\le (2+\rho)^{-1/2}\le C(\rho)-0.02 .
$$
The last bound follows by convexity and checking $0,0.7$.
Also $r\le r'$ but $u r\ge r'/u$ for $u\ge1$.
Thus (3) paired with its reflection gives
$$
      \frac{d}{dx}\log\frac{w(x)}{w(1-x)}
        \ge 0.02\pi (u r+r'/u)>0.03.                         \tag{4}
$$
Indeed $u r\ge 1/\sqrt{2.7}$, and for $u<1$ interchange
the two points. In particular the midpoint derivative is
positive and $w(1)>w(0)$ by continuity. The parametrization
starts at the bank end $x=0$, which fixes the sign.

## Verification of the height bounds

Here are details using just low degree polynomials. Put
$t\in(0,1)$, $x=1-t$, $z=tx$, $u=\exp(\pi i t-\pi\sqrt z)$,
and $\ell+i m=(1+u)/(1-u)$. Both $\ell,m$ are positive.
Set
$$
 F=\frac{2(\cosh(\pi\sqrt z)-\cos(\pi t))}{\pi^2t},\qquad
 L=\frac4{\pi^2}\left(\frac{\sinh(\pi\sqrt z)}{\pi\sqrt z}\right)^2,
 \qquad M=\frac4{\pi^2}\left(\frac{\sin(\pi t)}{\pi z}\right)^2 .
$$
Then $\ell^2=x L/(tF^2)$ and $m^2=x^2 M/F^2$.
For $a=1+b^{-2}\in[1,1.7]$, the number
$y=(\operatorname{Im}s/b)^2$ is the positive root of
$$
          y^2+(a(\ell^2-m^2)-1)y-a^2\ell^2m^2=0 .
$$
We check the signs at $1$ and $0.36$. Use the bounds
$$
\begin{aligned}
 F_\pm&=1+0.822t(x^2-t^2)+0.271t^2(x^3+t^3)
                   +0.048t^3(x^4-t^4)\ \pm 0.008,\\
 L_-&=0.405(1+1.64z+0.81z^2)^2,\quad
 L_+=0.406(1+1.65z+0.87z^2)^2,\\
 M_-&=0.405(1+z)^2,\qquad M_+=0.406(1+z+0.55z^2)^2 .
\end{aligned}
$$
For $F$ the terms with index $n\ge5$ cost at most
$\sum_{n\ge5}2\pi^{2n-2}/(2n)!<0.0057$ and the three
roundings cost less than $0.0013$. For $L$ expand the
hyperbolic sine using $z\le1/4$. For $M$ the identity
$\sin(\pi t)/(\pi z)=\prod_{n\ge1}(1+z/(n(n+1)))$
follows by pairing factors in the sine product, so the
unsquared ratio is between $1+z$ and $e^z$.

For clarity, the finite polynomial inequalities used are
listed below. All entries in the last column are strict
lower bounds for **every** coefficient in the Bernstein
basis of the displayed degree. The formula for checking
a polynomial $\sum c_j t^j$ of degree at most $n$ is simply
$\sum_{j\le i} c_j\binom i j/\binom n j$ for $0\le i\le n$.

| Polynomial | Degree used | Lower bound |
|---|---:|---:|
| $F_-$ | 6 | $0.39$ |
| $(L_--zM_+)F_-^2-1.7x^2 L_+M_+$ | 22 | $0.06$ |
| $0.2304t F_-^4-0.36a x(L_+-zM_-)F_+^2+A x^3 L_- M_-$ | 25 | $0.005$ |

The last line is taken at each of
$(a,A)=(1,1),(1.35,1.7),(1.7,2.89)$. These are the
three coefficient pairs for $a,a^2$ in the quadratic
Bernstein basis on $[1,1.7]$. In the second line
$L_--zM_+>0$ already by $z\le1/4$. Thus the second line
bounds the polynomial at $y=1$ from below after multiplying
by $tF^4/(a x)$, and the last line bounds its negative at
$y=0.36$ from below after multiplying by $tF^4$. This
proves (1), including the limiting heights.
