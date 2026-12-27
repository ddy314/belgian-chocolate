---
id: T-PERIODIC-WALL
status: proved
statement: "At any interior vertex v of small scaled denominator p, put N=(π²w(v)/24)^(1/3)p^(−4/3). On rows of J_G excess O(R⁻²) under the mesh bounds the two wall positions satisfy the quadratic lattice tests with center N−a N^(1/4)+b N^(−1/4) shifted by ∓(log w)′(v)/(4q²). The constants a,b are strictly positive and universal, and the error in the tests is O(N^(−1/2) log⁷(2N))."
requires: [L-PERIODIC-MOMENTS, L-PERIODIC-ROW, L-WALL-CENTER, L-PRICE-TRANSFER, L-ARM-PRECISION, T-INCIDENT-ORDER, T-ONE-STEP]
---

# A common nonlinear time for all small-denominator vertices

[Structure](main-structure.md) · [L-PERIODIC-MOMENTS](lem-periodic-moments.md) · [L-PERIODIC-ROW](lem-periodic-row.md) · [L-WALL-CENTER](lem-wall-center.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [T-INCIDENT-ORDER](thm-incident-order.md) · [T-ONE-STEP](thm-one-step.md)

Take a row with the mesh bounds and $J_G$ excess $O(R^{-2})$
and an interior reduced vertex $v$ with $p=q/R$ sufficiently
small. Use the constants $I_2,I_0$ of
[L-PERIODIC-MOMENTS](lem-periodic-moments.md) from the
[periodic minimum](lem-periodic-row.md#periodic-optimization).
Set
$$
 \begin{aligned}
 A_0&=(\pi^2/24)^{1/3},\qquad \beta=p/w(v)^{1/4},
        \qquad N=A_0\beta^{-4/3},\\
 \Theta(x)&=x-a x^{1/4}+b x^{-1/4},\\
 a&=\tfrac43 A_0^{3/4}I_2>0,\qquad
 b=\tfrac{3\pi^2}{20} A_0^{-3/4} I_0>0,\qquad
 \sigma=\frac{(\log w)'(v)}{4q^2}.
 \end{aligned}
$$
Write $k=(k_-,k_+)^t$ for the two terminal neighboring
denominators divided by $q$ in left, right order. Use
the [matrix of T-ONE-STEP](thm-one-step.md#a-strict-diagonal-bound)
$$
 A=\begin{pmatrix}a_1&-b_1\\-b_1&a_1\end{pmatrix},
              \qquad a_1-b_1=3,\quad a_1+b_1=3\pi^2/8 .
$$
Then with $\mathbf1=(1,1)^t$ and $r=\Theta(N)\mathbf1+(-\sigma,\sigma)^t$,
for any bounded integer vector $h$,
$$
 \boxed{\
 N\big(J_G(k+h)-J_G(k)\big)
  = h^t A(k-r)+\tfrac12 h^t A h
                +O(N^{-1/2}\log^7(2N)).\ }                 \tag{1}
$$
The trials vary only these two positions in the given
exterior; they are available by [L-ARM-PRECISION](lem-arm-precision.md).
In particular $k-r=O(1)$ and the quadratic difference on
the right is at least $-O(N^{-1/2}\log^7(2N))$.
The only dependence of the common time on the location
and price is through the single number $N$.

## The derivative at either wall

Take the fixed-tip differentiated loss $\mathcal D$
in [L-WALL-CENTER](lem-wall-center.md#translating-both-walls).
Let $H=(k_-+k_+)/2=N+O(Np\log(2/p))$,
$d=(k_+-k_-)/2=O(1)$ by the arm estimate and
[the four tests of T-INCIDENT-ORDER](thm-incident-order.md).
Throughout bounded moves in the periodic coordinate write
$\omega=\pi/(2H)$, $\omega_0=\pi/(2N)$ and $B=\omega_0^2/6$.
At either wall and height $y$, put $v_y=\omega y$,
$s=\operatorname{sech}v_y$ and $D_y=\omega^2\sinh(v_y)s^2$.
The inward derivative of each normalized field divided by
$D_y$ is
$$
 A_{1,d}\ \pm\ 2s\omega A_{2,d}
       +(3s^2-\tfrac12)\omega^2 A_{3,d}+O(p^2),              \tag{2}
$$
with plus on the right. Indeed expand the generating
function in [L-WALL-CENTER](lem-wall-center.md#evaluating-the-gradients-on-the-two-verticals)
one term further. For $j\ge4$ the coefficient bounds
$C^j p^{2-j}$ there give a sum $O(p^{-2}/H^3)=O(p^2)$.

For the payoff and Green function multiply (2) using
(1) of L-PERIODIC-MOMENTS; the sum of their two
$\sigma_U$ is $2\sigma$. Take the average with weight
$D_y^2\,dy$. Its mass is $\omega^3/3$, and $s,s^2$
have averages $3\pi/16,2/5$, respectively. For instance
the substitution $u=\tanh v_y$ gives weight $u^2 du$
up to a constant. Consequently the product average is
$$
 1-4\beta I_2+\frac95\omega_0^2 I_0/\beta
              \ \pm\ \frac{3\pi}4\omega_0(\sigma-d)
                             +O(p^2\log^7(2/p)).             \tag{3}
$$
The third-mode term of the product is
$4(6/5-1/2)\omega^2 I_0/\beta$. The first modes contribute
$-6B I_0/\beta$. In both corrections and in the signed
term one can replace $\omega$ by $\omega_0$ by the
displayed bound on $H-N$. These computations give the
coefficient $9/5$.

## From the derivative to a discrete difference

On varying one wall outwards, the one-sided version
of the stopping formula in L-WALL-CENTER gives
$\partial_{k_\pm}\mathcal D$ equal to minus (3) times
$$
               \frac{w(v)\omega^3}{3\pi p^4}=(N/H)^3 .
$$
Only one vertical now moves. For a positive increment
use the old Green function and the new payoff at that
vertical, and pass to the derivative by the same strip
kernel bound. For the other direction reverse the
comparison. Add the two linear count terms and
multiply by $N$. Expanding $(N/H)^3$ at one gives
$$
 N\partial_{k_\pm}(\mathcal D+k_-+k_+)
      =3(H-\Theta(N))\ \pm\ (3\pi^2/8)(d-\sigma)
                   +O(N^{-1/2}\log^7(2N)).
$$
Indeed $N p^2\asymp N^{-1/2}$ and
$$
        \Theta(N)-N=\frac N3\left(-4\beta I_2+
                                     \frac95\omega_0^2 I_0/\beta\right).
$$
The two displayed affine functions in $(k_-,k_+)$ form
exactly $A(k-r)$. Integrate over the bounded line segment
from $k$ to $k+h$. At the grid positions this gives the
difference in the fixed-tip cost. Transfer by
[L-PRICE-TRANSFER](lem-price-transfer.md#a-difference-estimate),
using a bounded number of nested steps, at additional
cost $O(N/R^2)=O(N^{-1/2})$ in (1).
The lower bound in the lattice tests follows with
the same error from the original excess. Both signs
of the two unit vectors show $A(k-r)=O(1)$, and $A$
is invertible. This proves all assertions.

The negative first correction to $\Theta$ is important:
its strict sign supplies curvature even when two of the
leading slopes have a low-denominator rational ratio.
