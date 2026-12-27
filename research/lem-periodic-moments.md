---
id: L-PERIODIC-MOMENTS
status: proved
statement: "For the priced rows of L-PERIODIC-AVERAGE, in the periodic chart with both terminal walls in place the first negative coefficient is 1−2βI₂−3BI₀/β+O(p² log⁷(2/p)). About the strip center d the next two are σ_U−d+O(p log⁷(2/p)) and 2I₀/β+O(p^(−1/3) log⁷(2/p)). The constants are integrals of the same periodic capacity, with I₂>0."
requires: [L-PERIODIC-AVERAGE, L-CELL-FIELD, L-PERIODIC-ROW, L-WALL-CENTER, L-FAN-MOMENTS]
---

# Computing three modes by testing the bottom flux

[Structure](main-structure.md) · [L-PERIODIC-AVERAGE](lem-periodic-average.md) · [L-CELL-FIELD](lem-cell-field.md) · [L-PERIODIC-ROW](lem-periodic-row.md) · [L-WALL-CENTER](lem-wall-center.md) · [L-FAN-MOMENTS](lem-fan-moments.md)

Use the priced rows of [L-PERIODIC-AVERAGE](lem-periodic-average.md)
and its notation $p,\beta,N,B$. Use the function $c(u)$ of
(4) in [L-PERIODIC-ROW](lem-periodic-row.md), and set
$$
      I_2=\int_0^\infty\frac{c(u)}{u^2}\,du,\qquad
      I_0=\int_0^\infty(c_\infty-c(u))\,du.
$$
Both are finite and positive since $0\le c(u)\le c_\infty$,
$c(u)=O(u^2)$ near zero and $c(u)=c_\infty>0$ near infinity.

Either normalized field of [L-CELL-FIELD](lem-cell-field.md)
is denoted by $U$. In this proof we allow the two wall
positions of the priced row to be adjusted by bounded
amounts, including noninteger positions **in the periodic
chart** $w=g(z)$ as in [L-WALL-CENTER](lem-wall-center.md).
Write $d$ for the resulting strip center and $H$ for its
half-width. We have $d=O(1)$ and
$H=N+O(Np\log(2/p))$. On any band in L-CELL-FIELD at
distance $\ll1/p$ the same (1),(3),(5) there hold for
the moved walls. Indeed the fields are bracketed between
those for grid walls rounded in and out, also for the
inward derivatives on common arcs. The side cells of
the band are unchanged, so we can still use both
periodic averages on the **original** priced row.

Put $L=\log^7(2/p)$, $\sigma_U=a'(v)/(2q^2a(v))$ with
the corresponding smooth slope, and take the coefficients
$A_{k,d}$ of $\operatorname{Im}(-(w-d)^{-k})$ in the
harmonic Laurent expansion with walls. We will prove
$$
 \begin{aligned}
 A_{1,d}&=1-2\beta I_2-3 B I_0/\beta+O(p^2 L),\\
 A_{2,d}&=\sigma_U-d+O(p L),\\
 A_{3,d}&=2 I_0/\beta+O(p^{-1/3}L).
 \end{aligned}                                               \tag{1}
$$
Here $B=\pi^2/(24N^2)$ is of order $p^{8/3}$.
The center plays no role at the order $p^{5/3}$
in the first line.

## Projection in the original inverted coordinate

Use the signed inverted variable $z$, extending $U$ by
zero below the graph. For $k=1,2,3$ set
$$
 S_k(r)=\frac2\pi\int_0^\pi U(r e^{i\theta})\sin(k\theta)\,d\theta,
 \qquad
 D_k(r)=\frac{r^k}2\left(S_k(r)-\frac r k S'_k(r)\right).
$$
The expression on the right selects a negative Laurent
coefficient when the function is harmonic with zero real
data throughout a half-annulus. Here the distributional
Laplacian contributes on the graph. For $r_0$ large and
$r_0<r_1<r\le C/p$ one has
$$
 D_k(r)-D_k(r_1)=-\frac1{\pi k}
 \int_{r_1<|z|<r}\operatorname{Im}z^k\,\partial_n U(z)\,|dz| .
                                                               \tag{2}
$$
Indeed the derivative of $D_k$ is $-r^{k+1}/(2k)$ times
$S_k''+S_k'/r-k^2 S_k/r^2$. Use the distributional formula
as in (2) of L-PERIODIC-ROW with this sine test. The vertex
cutoff there applies since $U\ll y$ near the graph and
$\operatorname{Im}z^k$ vanishes on the real diameter.
On each fixed compact radial range one can work with
the corresponding finite part of the graph. It suffices
to use (2) after smooth averaging in its two radii.

Average $r_1$ with a smooth probability density supported
on $[r_0,2r_0]$, for a sufficiently large fixed $r_0$.
Denote this average by $\mathbb E_1$. By (3) of L-CELL-FIELD,
integrating one radial derivative by parts, we have
$$
 \mathbb E_1 D_k(r_1)=D_k^{\rm sm}+O(p^2),\qquad
       (D_1^{\rm sm},D_2^{\rm sm},D_3^{\rm sm})=(1,\sigma_U,O(1)).
$$
Use [the smooth expansion](lem-fan-moments.md#the-coordinate-at-infinity)
in this fixed annulus. Independently average $r$ by
giving $T=\beta r$ a smooth probability density on
$[C_0,2C_0]$ with $C_0$ a sufficiently large constant.
Use $\mathbb E$ for this latter average. All cells in
a fixed neighborhood of that band are unsplit by the
mesh bounds. We can take $C_0$ so large that $c(u)$ is
constant there too.

## Evaluating the graph integral

On the two wings take $x>0$ to be the absolute
horizontal coordinate and set
$$
            u(x)=\frac{\beta x}{\sqrt{1-Bx^2}} .
$$
Let $E_k=p^{3-k}L$. We claim that (2) gives
$$
 \mathbb E D_k(r)=D_k^{\rm sm}
    -(1+(-1)^{k-1})\mathbb E\int_0^r
          x^{k-1}(x^{-2}-B)c(u(x))\,dx + O(E_k).
                                                               \tag{3}
$$
The two wings have the same leading integrand even when
their two grids differ.

In fact the radial cutoff of (2) after averaging is
smooth. On a band of unit cells $j\asymp K$ its $a$th
derivative is $O_a(K^{-a})$. On a cell of upward
arc height at most one,
$\operatorname{Im}z^k/k=(\pm j)^{k-1}y+O(K^{k-2}y)$,
with the minus on the left. The cutoff can be evaluated
at $j$ at cost $O(1/K)$ in the weight. By (1) of
L-CELL-FIELD the flux on this cell against $y/\pi$
equals
$$
             (j^{-2}-B)e_j\big(1+O(\log^6(2K)/K)\big)
$$
with $e_j$ in a surrounding finite run. The sum of the
absolute errors of these replacements, including the
powers $j^{k-1}$, is
$$
       O\big(K^{k-3}(pK)^2\log^6(2K)\big)
$$
by (6) of L-PERIODIC-ROW. Apply (2) of L-PERIODIC-AVERAGE
with the resulting smooth weight divided by $K^{k-3}$.
This costs the same bound. Use a smooth dyadic partition
of unity, obtained for example by differencing two dilates
of one smooth cutoff. The estimates allow a different
surrounding run on each part. Sum up to $K\ll1/p$:
the total is $O(E_k)$. Finally removing the inner cutoff
from the integral costs $O(p^2)$ by $c(u)\ll u^2$.
This proves (3).

## The effect of the periodic change of coordinate

Let $\widetilde U$ denote the field in $w=g(z)$, in the
large half-annulus containing the outer averaging band.
Use $A_k$ for its negative coefficients about **zero**
in $w$. Write $b=\pi c_\infty$. By (5) of L-CELL-FIELD
and the bounded displacement of the coordinate,
$$
        \widetilde U(w)=\operatorname{Im}(-1/w)-B\operatorname{Im}w+
                                                   O(p^2).
$$
This holds also below the real line after odd reflection.
In an enlarged band the constants are uniform by first
choosing $C_0$ sufficiently large for the periodic chart
and then taking $p$ small. The derivative of the error
on a smaller band is $O(p^3)$ by the interior estimate,
and the whole field has second derivatives $O(p^3)$.
Thus at $z=r e^{i\theta}$ on the outer band,
$$
 U(z)=\widetilde U(z)-b\cos(2\theta)/r^2+b B+
                         O(p^3+p^2 e^{-c y}).               \tag{4}
$$
For $y\ge1$ use (3) of L-PERIODIC-ROW to replace $w$
by $z-ib$, then differentiate the main term in the
vertical direction. For $y\le1$ both fields are $O(p^2)$
and the stated error suffices.

The angular integral of this error is $O(p^3)$ since
$\int_0^\pi e^{-c r\sin\theta}d\theta\ll1/r$.
In $\mathbb E D_k$ it therefore costs $O(p^{3-k})$
after transferring the radial derivative to the
smooth density. The two correction terms in (4) have
zero second sine coefficient. For odd $k$ use
$$
 \int_0^\pi \sin(k\theta)\cos(2\theta)\,d\theta
       =2k/(k^2-4),\qquad
 \int_0^\pi\sin(k\theta)\,d\theta=2/k.
$$
Substitution yields
$$
 \begin{aligned}
 \mathbb E D_1&=A_1+2c_\infty\mathbb E(1/r+Br)+O(p^2),\\
 \mathbb E D_2&=A_2+O(p),\\
 \mathbb E D_3&=A_3-2c_\infty\mathbb E r+
                   (2c_\infty/3)B\mathbb E r^3+O(1).
 \end{aligned}                                               \tag{5}
$$
In particular both corrections in the first line must
be retained.

## The constants

Put $\epsilon=B/\beta^2\asymp p^{2/3}$. Equations (3),(5)
give $A_2=\sigma_U+O(pL)$. For the first coefficient the
quantity subtracted from one is $2\beta$ times the
average of
$$
 \int_0^T(t^{-2}-\epsilon)
            c(t/\sqrt{1-\epsilon t^2})\,dt
                 +c_\infty(T^{-1}+\epsilon T),               \tag{6}
$$
up to $O(p^2 L)$ in $A_1$. Put
$u=t/\sqrt{1-\epsilon t^2}$. The integral becomes
$$
 \int_0^{T/\sqrt{1-\epsilon T^2}}
                 \frac{c(u)}{u^2}(1+\epsilon u^2)^{-3/2}\,du.
$$
The zeroth order of (6) is exactly $I_2$.
The first derivative at zero is
$$
      -\tfrac32\int_0^T c(u)\,du+
              \tfrac12 c_\infty T+c_\infty T=\tfrac32 I_0 .
$$
The remaining error is $O(\epsilon^2)$ uniformly since the
moving end lies in the constant part of $c$, and the
remaining weights can be differentiated under the
integral. In particular no derivative of a minimizing
tree is taken. As $\beta\epsilon^2\ll p^{7/3}$ this gives
the first line of (1).

For $k=3$ the integral in (3) is
$\beta^{-1}\int_0^T c(t)\,dt+O(\epsilon/\beta)$ by the
same substitution. In (5), $Br^3=O(p^{-1/3})$ on the
band. Consequently $A_3=2 I_0/\beta+O(p^{-1/3}L)$.
Translation to center $d$ gives the three coefficients
$A_1,A_2-dA_1,A_3-2dA_2+d^2 A_1$, respectively.
This proves (1).
