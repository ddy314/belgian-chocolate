---
id: T-PRICE
status: proved
statement: "For continuous positive split price density a and mesh parameter t→0, the minimum of the fixed-tip loss plus t² times the total price is asymptotic to t κ ∫√(wa). The same limit holds for the balanced gap and for flat capacity with w=1. Moreover 0<κ≤11 and 0≤Iη(1)−κ≤60η^(1/4) for 0<η≤1."
requires: [D-CELL, L-FAREY-SAMPLING, L-MESH-TAIL, L-RESPONSE, L-TIP, L-EXIT-COST]
---

# From a local minimum to the global price limit

[Order and accuracy](main-asymptotic.md) · [D-CELL](def-cell-energy.md) · [L-FAREY-SAMPLING](lem-farey-sampling.md) · [L-MESH-TAIL](lem-mesh-tail.md) · [L-RESPONSE](lem-boundary-response.md) · [L-TIP](lem-tip-weights.md) · [L-EXIT-COST](lem-exit-cost.md)

Let $a>0$ be continuous on $[0,1]$. Charge each split at its
mediant $x$, and include one base charge,

$$
N_a(P)=a(0)+\sum_{x\text{ interior vertex of }P} a(x).
$$

In particular $N_1(P)=|P|$. Use either of two losses $F(P)$.

| Loss on the leaf row | Weight $w$ | Single-interval bound $M\ell^2$ |
|---|---|---|
| Flat capacity $C$ | $1$ | $M=1/4$ |
| Fixed-tip loss $D$ | [response density](lem-boundary-response.md#the-density) | [bound (2)](lem-boundary-response.md#the-density) |

Write $W=\max w$, $A=\max a$, and

$$
p(t)=\min_P\{F(P)+t^2N_a(P)\}.
$$

The minimum exists since bounded price at fixed $t>0$ bounds
the number of leaves. We prove

$$
\lim_{t\downarrow0}p(t)/t=\kappa\int_0^1\sqrt{w(x)a(x)}\,dx. \tag{1}
$$

We will only use the local approximation and separation bounds
from [L-RESPONSE](lem-boundary-response.md) or their
[flat versions](def-flat-capacity.md). In particular the proof
does not replace the energy by a sum over individual leaves.

## Preliminary bounds and blocks

The [auxiliary mesh](lem-mesh-tail.md) with $\rho=L=1$
shows $p(t)\le B_0 t$ for small $t$, where
$B_0=7A+13M$. For any fixed $\rho>0$ we can overlay that
construction with parameter $\rho$ on any partition, by taking
the union of split sets. It adds price at most $7A\rho t$
including the factor $t^2$. For any $L>0$ thereafter,

$$
\sum_{|I|>Lt}|I|^2\le\frac{12t}{\rho^2 L},\qquad
\sum_I|I|^2\le\left(L+\frac{12}{\rho^2 L}\right)t . \tag{2}
$$

Fix $0<\eta\le1$. Take Farey blocks at the denominator cut
$Q=\lfloor\eta/\sqrt t\rfloor$. There are at most $Q^2$
blocks. Keep those contained in $[\beta,1-\beta]$ with both
denominators greater than $\sigma Q$, where $0<\sigma<1/2$,
$0<\beta<1/2$. Allow $\beta=0$ in the flat case.
By [L-FAREY-SAMPLING](lem-farey-sampling.md) the discarded
length is at most $2\beta+4\sigma+o(1)$, including blocks that
cross an endpoint of the retained range. The retained lengths
are $O_{\eta,\sigma}(t)$.

In a retained block $J=[x,b/r]$ with $x=h/q$, the flat minimum
using weight $w(x)$ and leaf charge $t^2a(x)$ is exactly

$$
t^2 a(x)\, E(w(x)/a(x);q\sqrt t,r\sqrt t).
$$

Indeed divide all lengths by $t$. The sum of these minima
divided by $t$ tends to

$$
J_{\eta,\sigma,\beta}=
\frac6{\pi^2}\int_\beta^{1-\beta}\!
\int_{\mathcal T_\eta\cap\{\min(u,v)>\sigma\eta\}}
 a(x) E(w(x)/a(x);u,v)\,du\,dv\,dx . \tag{3}
$$

This follows from the joint sampling law since $Q\sqrt t\to\eta$
and the integrand is continuous on the retained compact range.
All cut boundaries are null. The factor $tQ^2$ tends to $\eta^2$,
the Jacobian of the change from the unit triangle.
The sum is $O(t)$ before dividing, also by the one-leaf bound
for these blocks.

The charge in (3) is per leaf. On any refinement the exact
global charge also sums over leaves, using their **left**
endpoints. Freezing it within each retained block costs $o(t)$
after multiplication by $t^2$ whenever the total number of
retained leaves is $O(1/t)$. This will hold in both comparisons.

## Upper comparison

Use a minimizing flat row on each retained block and leave the
discarded blocks unsplit. Overlay the auxiliary mesh. For the
retained blocks use the energy before that overlay, since
refinement only decreases the loss. Local approximation in
each block gives an aggregate error $o(t)$ by the uniform
relative estimate and the $O(t)$ sum in (3). For the discarded
blocks use the single-interval bound after the overlay. Short
leaves there cost at most $MLt$ times the discarded length
and long leaves are covered by (2). Subadditivity gives

$$
\limsup_{t\downarrow0}\frac{p(t)}t
\le J_{\eta,\sigma,\beta}
   + A(\eta^2+7\rho)
   + M\left(L(2\beta+4\sigma)+\frac{12}{\rho^2 L}\right). \tag{4}
$$

The term $A\eta^2$ covers the price of the unsplit discarded
blocks. The overlay adds at most the price already estimated.

## Lower comparison

Start with an optimizer of $p(t)$, then overlay both the Farey
cut and the auxiliary mesh. The price increases by at most
$A(\eta^2+7\rho)t$, and the energy cannot increase.
In each retained block compare its flat minimum with the actual
row of this refinement. The charges are covered by the global
price up to $o(t)$. To compare flat capacities to the global
energy, discard the following leaves **from the energy estimate
only**, for some $R\ge L$.

1. Leaves longer than $Lt$ cost at most $3Wt/(\rho^2 L)$
   in total flat weighted capacity by (2).
2. Short leaves within $Rt$ of either block end occupy total
   length at most $2(R+L)t$ in a block. Thus their total flat
   weighted capacity is at most $W\eta^2 L(R+L)t/2$ over all
   blocks.

The remaining rows in different blocks are separated by at
least $Rt$. Convert each to its actual loss by the local
estimate, at aggregate error $o(t)$ by (2). Their sum is
bounded by $(1+M_\beta L/R)$ times the energy of their union
by [separation](lem-boundary-response.md#interactions-between-separated-groups).
For flat capacity take $M_\beta=4$ even at $\beta=0$.
The union lies in the original removed set. Its energy is
therefore at most the original energy, itself bounded by $B_0t$.
Consequently

$$
\begin{aligned}
J_{\eta,\sigma,\beta}
\le {}&\liminf_{t\downarrow0}\frac{p(t)}t
+A(\eta^2+7\rho)\\
&+\frac{3W}{\rho^2 L}
+\frac{W}{2}\eta^2 L(R+L)
+B_0 M_\beta \frac{L}{R}. \tag{5}
\end{aligned}
$$

## Passing to the limit

Let $\sigma\downarrow0$ and then $\eta\downarrow0$.
By [D-CELL](def-cell-energy.md#integrating-the-cost) the
integral in (3) tends to
$\kappa\int_\beta^{1-\beta}\sqrt{wa}$. For (4) let
$\beta\downarrow0$ next, then $L\to\infty$ and $\rho\downarrow0$.
For (5) at fixed $\beta$ let $R\to\infty$, then $L\to\infty$,
then $\rho\downarrow0$ and finally $\beta\downarrow0$.
This proves (1).

In the flat case with $a=1$ take $\beta=0$ and pass only
$\sigma\downarrow0$ in (5). Since $B_0\le11$, the substitutions

$$
\rho=\eta^{1/4},\qquad L=\eta^{-3/4},\qquad R=\eta^{-1}
$$

give, using (1),

$$
0\le I_\eta(1)-\kappa\le60\eta^{1/4},\qquad 0<\eta\le1.
$$

In particular $\kappa\le11$. For $D$, each individual loss is
at least a fixed positive constant divided by the leaf count
by [L-EXIT-COST](lem-exit-cost.md#lower-bound). Taking $a=1$
and minimizing this lower bound plus the price gives $p(t)\ge c t$
for some $c>0$. Thus $\kappa>0$.

Finally (1) applies unchanged to $g(P)=s_\infty-s(P)$ with the
same $w$ as for $D$. In fact minimizers for either cost have
loss tending to zero, using the auxiliary mesh and
[L-TIP](lem-tip-weights.md). On both sequences $g/D\to1$,
so testing each minimum on the other's optimizer gives the
same leading term.
