---
id: L-TIP
status: proved
statement: "Let H be the balanced circular tip parameter. As the Farey mesh tends to zero, s(∞)−s(P) is asymptotic to the loss at fixed H with weights (c+1)/(2c) and (c−1)/(2c) on the upper arc and the slit, where c>1 is the half-plane coordinate of the tip. A vanishing balanced gap forces vanishing mesh."
requires: [D-BALANCE]
---

# Holding the slit fixed to first order

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md)

Use the [balanced domains](def-balance.md). Write $H=h_\infty$,
$\Omega=\Omega(\infty,H)$ and $s_\infty=s(\infty)$. Map $\Omega$
to the lower half-plane by $\phi$, with the following three markings
on the boundary opened at the slit.

| Boundary point | Image |
|---|---:|
| Meeting of the upper bank and upper arc | $\infty$ |
| Meeting of upper and lower arcs | $-1$ |
| Meeting of lower arc and lower bank | $1$ |

The upper arc maps to $(-\infty,-1)$ and the two banks to
$(1,\infty)$. By balance, $\phi(0)=-i\alpha$ with
$\alpha=\tan(\pi s_\infty)$. Define

$$
c=\phi(-H)>1,\qquad
\lambda=\frac{c+1}{2c},\qquad 1-\lambda=\frac{c-1}{2c}.
$$

For any partition define its **fixed-tip loss**

$$
D(P)=s_\infty-\lambda A_P(H)-(1-\lambda)B_P(H).
$$

Both individual losses at $H$ are nonnegative. We show

$$
g(P):=s_\infty-s(P)=(1+o(1))D(P) \tag{1}
$$

along every sequence with mesh $\max_{I\in P}|I|\to0$.

## Convergence to the circular domain

If the mesh tends to zero and $h\to H$, the harmonic measures
of the upper arc and slit in $\Omega(P,h)$ converge locally
uniformly in $\Omega$ to those in $\Omega$. This holds also
with $H$ replaced by any fixed interior tip parameter.
For instance couple the Brownian motions. Before any time
strictly earlier than the limiting exit the path eventually
stays inside every approximating domain, by compactness.
Away from the finitely many corners, attachment and tip, a path
hitting a smooth arc enters the opposite open side immediately.
A hit on the interior of the limiting slit is a hit on all nearby
slits. Thus the time, site and boundary label of the first exit
converge almost surely. Bounded harmonic interior estimates give
local uniform convergence from pointwise convergence.

In particular $h_P\to H$ by testing at fixed parameters just below
and above $H$. Conversely, $g(P)\to0$ forces $h_P\to H$ by

$$
s(P)\le\min\{A_\infty(h_P),B_\infty(h_P)\}
$$

and strict monotonicity on the two sides of balance. It also
forces the mesh to tend to zero. Otherwise pass to a subsequence
with a fixed positive length subinterval contained in one leaf
at every step. The removed half-disk over that subinterval in
the logarithmic coordinate $w=-\exp(\pi i\zeta)$ contains a fixed
open disk inside the smooth domain. Paths hitting that disk and
then exiting on the upper arc have uniformly positive probability
for $h_P$ near $H$, by using a slightly longer fixed slit. They
cannot exit on the upper arc in the smaller domain before first
meeting a removed obstacle. This contradicts convergence to
$s_\infty$. The same argument at $H$ applies if $D(P)\to0$.

## The weights at the tip

Take the two parameters $H,h_P$ in increasing order $h_1<h_2$,
omitting equality for now. Denote the changes by

$$
a=A_P(h_2)-A_P(h_1),\qquad b=B_P(h_1)-B_P(h_2).
$$

Both are positive. Stop at exit from $\Omega(P,h_1)$. Only exits
on the newly exposed interval $(-h_2,-h_1)$ contribute to the
changes. Integrate there, against the same exit measure, the upper
arc probability and the probability of avoiding the slit at exit,
respectively, in $\Omega(P,h_2)$.

Both functions vanish on the slit. In the right half-disk
coordinate $\xi=\sqrt{w+h_2}$ they admit odd harmonic reflection
across the imaginary diameter in a disk of fixed radius for all
sufficiently fine meshes. The reflected functions converge with
all interior derivatives to their limiting versions by boundedness,
interior convergence and uniqueness of harmonic continuation.
Thus along the positive real radius each function is its linear
coefficient times $\xi$ plus $O(\xi^2)$ uniformly. The linear
coefficients converge to positive numbers.

Indeed the map $\phi$ in this opened coordinate extends conformally
at the tip by reflection. The two limiting inward derivatives,
apart from the common positive conformal factor, are the Poisson
integrals differentiated at $c$ for $(-\infty,-1)$ and
$(-\infty,1)$, respectively. They are

$$
\frac{1}{\pi(c+1)},\qquad \frac{1}{\pi(c-1)}.
$$

It follows by integrating the uniform expansions that
$b/(a+b)\to\lambda$. The combination of $A_P,B_P$ with weights
$b/(a+b),a/(a+b)$ is identical at both parameters, hence is
$s(P)$ at $H$. If $h_P=H$ use the limiting weights directly.
Subtracting from $s_\infty$ proves (1) since both individual
losses are nonnegative and both limiting weights are positive.
