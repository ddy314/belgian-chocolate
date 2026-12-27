---
id: L-CYLINDER
status: proved
statement: "In logarithmic coordinates the two probabilities at any dyadic slit height in [2⁻¹⁶,4] can be certified to error 2^(−2p) by local linear inequalities on a grid of size 2^O(p), p≥16. The stencil of each column uses just that column and the two adjacent columns."
requires: [D-BALANCE, L-EVALUATE]
---

# Local constraints for the exit probabilities

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md) · [L-EVALUATE](lem-harmonic-evaluation.md)

We need a certificate that can be tested **one interval at a
time** with only two columns of shared values at each cut. We
give the details of the absorbing boundary, the artificial top
and the amount of slack in the tests.

## Grid and constraints

Use the cylinder $\zeta=x+iy$ of period two in $x$ and the map
$z=-\exp(\pi i\zeta)$. Take a partition of the kind in
[D-BALANCE](def-balance.md). Let $U$ denote either exit
probability pulled back to the cylinder. Above $[-1,0]$ the
bottom is the upper arc, above $[0,1]$ it consists of the lower
leaf arcs. Over any interval $[a,b]$ the height is

$$
g(x)=\sqrt{(x-a)(b-x)} .
$$

The slit lies at $x=0$ up to height $H$, where
$2^{-16}\le H\le4$ and $h=\exp(-\pi H)$. Endpoints in $x$ are
understood modulo two. The desired probabilities are the limits
as $y\to\infty$, the values at $z=0$.

For integer $p\ge16$ put

$$
\rho=2^{-4p},\qquad \eta=2^{-200p},\qquad
\tau=2^{-2000p},\qquad Y=10^4p,\qquad
\xi=2^{-5000p},\qquad e=2^{-4p}.
$$

Use columns $x\in\tau\mathbb Z$ modulo two and heights
$y\in\tau\mathbb Z$ from $g(x)$ through $Y$ inclusive.
Keep a number in $[0,1]$ at every site for each probability.
The following inequalities define our tests.

* Stop at sites with $y\le g(x)+\eta$ or with
  $|x|\le\eta,\ y\le H+\eta$ (using $-1\le x\le1$).
  The first rule assigns the bottom label of the column, the
  second the slit label. Break ties arbitrarily in a fixed way.
  At stops of distance at most $\rho$ from $(0,0)$ or $(1,0)$
  impose just the unit bounds. At all other stops require error
  at most $e$ from the indicated zero or one boundary datum.
* At every other site require the difference from the mean of
  the four neighbors to have absolute value at most $\xi$.
  At the top reflect the upward step downwards, so the lower
  neighbor is used twice.

All tests are rational for rational vertices and height $H$,
using squaring for comparisons with the graph. A nonstopped
site has distance at least $d=\eta^2/16$ from the actual boundary.
Indeed $g^2$ is globally $1$-Lipschitz, and hence
$|g(x)-g(x')|\le\sqrt{|x-x'|}$. The slit condition gives
distance at least $\eta$ there. In particular the neighboring
sites needed for an average always exist, even across a cut
at a vertex. No column needs the bottom formula of its neighbor
to decide its own tests.

## Consistency

The true functions, including the appropriate data at regular
boundary points, satisfy the tests with errors at most $e/4$
and $\xi/4$. Values at isolated corner points can be arbitrary.

At any tested stop the corresponding true boundary point is
within $2\eta$. Within radius $R=\rho^2/1000$ of that point
all boundary parts have the same label. In fact any bottom
point at distance at least $\rho/2$ from the two global ends
has horizontal distance at least $\rho^2/8$ from each end,
using $y^2\le\operatorname{dist}(x,\{0,1\})$ on the arcs.
This separates the two sides and the vertical slit, including
when starting near the slit. The boundary contains a continuous
barrier from the point to radius $R$. Thus the probability
of a different label is at most $2(2\eta/R)^{1/16}<e/4$
by [the barrier estimate](lem-harmonic-evaluation.md#two-geometric-bounds).

At nonstopped sites the averaging error is bounded by

$$
100(\tau/d)^4+10^9\exp(-\pi Y)<\xi/4 .
$$

The first term follows from the disk Poisson expansion, as
in [the four-neighbor estimate](lem-harmonic-evaluation.md#a-finite-rational-computation).
For the second, the original disk $|z|<\exp(-5\pi)$ is inside
the domain since $H\le4$. On the last two levels and one
level beyond the top, the deviation from the value at zero
is at most $10\exp(-\pi(Y-\tau-5))$ by the same expansion.
This also bounds the effect of reflecting the top step.

## Soundness

Conversely every array satisfying the tests recovers both
probabilities at **any** top site to error at most $2^{-2p}$.
Use the four-neighbor walk with the indicated reflection and
stopping. Its mean stopping time is at most $2Y^2/\tau^2$.
Indeed the expected decrease per unstopped step of the
nonnegative function $2Yy-y^2$ is at least $\tau^2/2$, also at
the top. Stop first at a bounded time and pass to the limit.

The total probability of the stops without label constraints
is at most $10^5\rho+100\,\xi Y^2/\tau^2$ from any top site.
To see this, these sites map to distance at most $2\pi\rho$
from one of the two unit-circle endpoints. Use the two
unit-disk Poisson tests of [L-EVALUATE](lem-harmonic-evaluation.md#two-geometric-bounds)
with radius $2\pi\rho$, multiplying by $4\pi$ to majorize one.
Their sum is at most $10^5\rho$ on the top by the unit-disk
formula there. Its averaging error is at most $10\xi$ by
the consistency estimate rescaled by $8\pi$. Summing until
absorption proves the probability bound.

Compare the array and the true probability along this walk.
The errors at tested stops are at most $2e$, and the exceptions
cost their probability. The total accumulated stencil error
is at most $4\xi Y^2/\tau^2$. The true top value differs from
the value at zero by at most $10^9\exp(-\pi Y)$. The sum of
these bounds is less than $2^{-2p}$. This argument is uniform
in the number and spacing of the lower arcs.
