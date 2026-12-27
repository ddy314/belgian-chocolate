---
id: L-END-DISK
status: proved
statement: "At an endpoint v of the logarithmic bottom, the isolated incident disk with diameter a in physical units costs (π² w(v)/48+O(a))a² in the weighted loss D of L-RESPONSE at the circular balanced tip."
requires: [L-RESPONSE, L-END-SPLIT, T-RATIONAL-LAW]
---

# One isolated disk at a global corner

[Order and accuracy](main-asymptotic.md) · [L-RESPONSE](lem-boundary-response.md) · [L-END-SPLIT](lem-end-split.md) · [T-RATIONAL-LAW](thm-rational-law.md)

Use $F=R^4 D$, where $D$ is the weighted loss defined
at the smooth balanced tip. In the notation below $\alpha$
is the smooth height, $\lambda$ the weight of the upper arc
and $A=R^2 a$ the rescaled diameter, with $a\to0$.

For an isolated global incident disk of scaled length $A$ at
$v=0$ or $1$, its physical cost in scaled units is

$$
F(K_A)=(\pi^2 w(v)/48+O(A/R^2)) A^2. \tag{1}
$$

To see this, work at zero and put $a=A/R^2$ in physical
coordinates. Write $g=1-\lambda$. The payoff $U$ from L-RESPONSE
equals $U_0=g\arg(\zeta^2)/\pi$ plus $O(\operatorname{Im}\zeta^2)$
in a fixed quadrant by squaring and reflection, where
$\operatorname{Im}\zeta^2$ denotes $\operatorname{Im}(\zeta^2)$.
On the disk arc this is a relative $O(a^2)$ error. For data
$U_0$ on the disk and zero on the other sides, the infinite
quadrant solution is

$$
V_0(\zeta)=\frac g\pi\left(\arg(\zeta^2)-
  \arg\mathcal F(\zeta/a)\right),\qquad
\mathcal F(v)=\frac{\pi^2}{2(1-\cos(\pi/v))},
$$

by the [strip map](lem-end-split.md#a-scaled-corner).
Let $K$ be the smooth-domain Poisson kernel normalized to
have leading term $\operatorname{Im}(\zeta^2)/|\zeta|^4$.
In the squared chart $\xi=(1-f)/b$,
$f=1-b\zeta^2+O(\zeta^4)$, take $K=\operatorname{Im}(-1/\xi)$.
The analytic remainder in $K$ is $O(\operatorname{Im}(\zeta^2))$.
At the original pole $K=b\alpha/(1+\alpha^2)=\gamma/2$.

The physical solution with data $U_0$ on the disk is bounded
by $C a^2 K$, by comparison on that arc. Indeed there
$|\zeta|=a\cos\theta$ with $\theta=\arg\zeta$ and
$\sin(2\theta)/\cos^2\theta=2\tan\theta\ge2\theta$.
The infinite quadrant solution is also $O(a^2)$ at any fixed
small radius by expansion. Thus the difference of the two
solutions in the fixed local quadrant is
$O(a^2\operatorname{Im}(\zeta^2))$ within half its radius. Compare with $O(a^2)$ times the escape probability through
the outer arc, using zero difference on the disk and sides.

On $|\zeta|=\sqrt a$, expanding
$\mathcal F(v)=v^2+\pi^2/12+O(v^{-2})$ gives
$V_0=(g\pi a^2/12)K(1+O(a))$. This relative estimate
is uniform up to the straight sides since the logarithm
of $\mathcal F(v)/v^2$ has a convergent series in $v^{-2}$
with real coefficients and $|\sin(jt)|\le j|\sin t|$.
The preceding difference estimate and the original change
of payoff are smaller errors. Comparison outside this radius
proves (1) using $w(0)=2g\gamma/\pi$ as in
[T-RATIONAL-LAW](thm-rational-law.md#endpoints-and-maximum-mesh).
At one the reflected chart $(1-\bar\zeta)/(2-\bar\zeta)$
changes the diameter to $a/(1+a)$ and uses $g=\lambda$.
This introduces another relative $O(a)$ error.
