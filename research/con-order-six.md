---
id: C-SIX
status: proved
statement: "For the largest real root d of 16d⁶−16d⁴+1=0, a quasi-stable triple of degrees (6,2,8) exists at d. Strictly feasible parameters approach d with degree cap six, so δ₆*≥d."
requires: [D-STABILIZATION]
---

# The order-six boundary construction

[Route](main-six.md) · [D-STABILIZATION](def-stabilization.md)

**Provenance.** [Charles and Boston](../docs/REFERENCES.md#cb), Figure 1 and Theorem 3.5, and [Ji, Wang and Yu](../docs/REFERENCES.md#jwy), Example 6.1. The following records the construction in the notation used here.

Let $A$ be the root of $1+2A-2A^2-2A^3=0$ in $(0.854637,0.854638)$. Put

$$
d=\sqrt{(1+A)/2},\qquad k=3A^2-1.
$$

Substituting $A=2d^2-1$ gives $p(d)=16d^6-16d^4+1=0$. Since $p'(u)=32u^3(3u^2-2)$ is positive for $u>\sqrt{2/3}$, this is the largest real root.

## Boundary identity

$$
X=(s^2+2ds+1)(s^2+A)^2,\qquad Y=ks^2+A^2,\qquad a_dX+bY=s^8.
$$

To check the identity set $u=s^2$. The product $(u^2-2Au+1)(u+A)^2$ has coefficients $1,0,1-3A^2,2A-2A^3,A^2$ in descending order. Adding $(u-1)(ku+A^2)$ leaves $u^4$ by the cubic equation. Both $A$ and $k$ are positive. The triple is quasi-stable.

## Strict approximation

For small $h>0$ set $T=(s+h)/(1+hs)$, $K=1+h^2-2dh$ and $\delta_h=(d(1+h^2)-2h)/K$. Define

$$
x_h=K(1+hs)^6 X(T),\qquad y_h=(1-h^2)(1+hs)^6 Y(T).
$$

Substitution gives $a_{\delta_h}x_h+b y_h=(s+h)^8$. For $0<h<1$, $T$ maps the closed right half-plane into the open right half-plane, since the numerator of its real part is $h(1+|s|^2)+(1+h^2)\operatorname{Re}s$. The clearing factor vanishes only at $-1/h$. Both transformed polynomials have degree six because $X(1/h)$ and $Y(1/h)$ are positive. Thus all three are strictly Hurwitz. Finally $d-\delta_h=2h(1-d^2)/K$ tends to zero from above.

[Arithmetic check](../scripts/check_six.py) · [Coverage](../docs/RUNNING.md) · [Matching upper-bound question](conj-six.md)
