---
id: T-ONE-STEP
status: proved
statement: "For two mesh-bounded rows within ε≤1 of the J_G minimum at scale R, the spread h in terminal integer steps on either side of a vertex of small scaled denominator p=q/R satisfies h≤1+C p^(−2/3)√ε. At an exact price switch the step on each such side is at most one, and the number of splits inside any changed leaf is bounded. For fixed m-leaf maximizers the one-step conclusion holds for m^(13/85+η)≤q≤c√m for each η>0 and sufficiently large m."
requires: [L-FAN-WINDOW, L-PRICE-TRANSFER, L-ARM-PRECISION, L-PINNED-ARMS, L-PAIR-CHANGES, T-SPLIT-INTERACTION, T-OPTIMAL-MESH, T-PRICE-DEFECT, L-CONTACT-COST, L-PRICE-GAP, T-LOCAL-PRICE]
---

# A jump of at most one on each sufficiently long branch

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-FAN-WINDOW](lem-fan-window.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [L-PINNED-ARMS](lem-pinned-arms.md) · [L-PAIR-CHANGES](lem-pair-changes.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-PRICE-DEFECT](thm-price-defect.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-PRICE-GAP](lem-price-gap.md) · [T-LOCAL-PRICE](thm-local-price.md)

Use the scaled prices of L-PRICE-TRANSFER and take any two
trees with the two mesh bounds and $J_G$ excess at most
$\epsilon\le1$ at the same price. They need not be nested.
For a reduced vertex $v=a/q$ put $p=q/R$. When $p$ is
sufficiently small both trees contain this vertex by the
leaf bound, since every ancestor has denominator sum
at most $p$ in these units. On each incident side the
terminal wall coordinate is the last neighboring integer
denominator divided by $q$. Thus on each side the step
difference is an integer. Put $h$ equal to the maximum
of the absolute step differences at this vertex, using
the one available side at a global end. We prove
$$
 h\ge 2\quad\Longrightarrow\quad
 h^2\le C p^{-4/3}\epsilon .                                \tag{1}
$$

By [supermodularity](thm-split-interaction.md) replace the
two trees by their intersection $P$ and union $Q$ in split
sets. Their mesh bounds persist as all leaves and splits
come from the two original trees. They have excess at most
$2\epsilon$ each. Since the terminal branches are chains
of successive insertions, the new positions are the
coordinatewise minima and maxima of the original ones.
Thus we may work with $P\subset Q$ and their nonnegative
vector of step differences $\boldsymbol h$. By
[L-PRICE-TRANSFER](lem-price-transfer.md) the two rows
are within bounded excess of the $J_F$ minimum.

## Exterior changes are smaller than a unit curvature

Put $N=p^{-4/3}$,
$k_*=(\pi^2w(v)/24)^{1/3} N$, and let $k$ be the vector
of terminal positions of $P$ at $v$. The two rows have
all positions $k_*+o(N)$ by the
[bounded displacement](lem-pinned-arms.md#summation-without-a-cost-for-every-tested-vertex)
and the change of coordinate $A=1/(p^2 k_i)$ from lengths.
Stop all incident branches at the same early places,
before either row terminates and beyond all further side
splits. Retain the two exteriors $P_0,Q_0$. The terminal
parts may now be changed independently on either exterior.

Let $C_E(j)$ denote the scaled fixed-tip loss $F$ with
exterior $E$ and positions $j$ between $k$ and
$k+\boldsymbol h$. Write $\Delta_i$ for the forward unit
difference in coordinate $i$, whenever both grid points
are in this box. Then
$$
 |\Delta_i C_{Q_0}(j)-\Delta_i C_{P_0}(j)|
       \ll p^{3/2}\log(2/p)=o(1/N).                          \tag{2}
$$
Indeed a difference requires losing the unit-step hit and
also a hit on a changed leaf of the exterior. For the latter
leaves write $n_l$ for the number of additional splits and
$d_l$ for the midpoint distance from $v$. All have
$d_l\gg1/p$: their smaller denominators are bounded above
by the split bound, and their endpoints differ from $v$.
For long leaves the distance dominates both lengths
by the same determinant argument as in
[the pair estimate](lem-pair-changes.md#pairs-of-changes).
That proof gives $O(n_l/d_l^2)$ per term. It uses the
mesh bounds, the loss of one hit after each subdivision
and the fractions of shortening, without a price assumption
on the hybrid rows. Those rows satisfy the same mesh
bounds with fixed changed constants. The exterior list
is exactly the list of nonincident changes of $P,Q$ at
$v$: beyond the early stops the only changes are truncations
or extensions of their incident leaves. Apply
[(5) of L-FAN-WINDOW](lem-fan-window.md#changes-near-the-base-vertex)
to get (2).

## A strict diagonal bound

In the whole box of terminal positions on exterior $P_0$,
the Hessian of the interpolated scaled loss in $j$ is
$$
 \nabla^2 C_{P_0}(j)=\frac1{k_*}(A+o(1)),\qquad
 A=\begin{pmatrix}a&-b\\-b&a\end{pmatrix},
 \quad a-b=3,\qquad a+b=3\pi^2/8 .                          \tag{3}
$$
In the one-sided case $A=(3)$. For the error, apply
[the holomorphic interpolation](lem-arm-precision.md#the-small-analytic-remainder)
after division of both positions and values by $N$.
The bounded holomorphic error on a fixed neighborhood
is $O(p)$ on a real box. Its second derivatives are
$O(p\log^2(2/p))$ on a smaller real box by applying
the half-disk estimate twice, including to first derivatives
on a smaller complex neighborhood. The price is affine
in the terminal steps. The leading Hessian therefore
comes from the isolated capacity at $k_*\mathbf1$.
Along equal displacement it gives eigenvalue $3$ by
homogeneity and the unit price. At opposite displacements
$s,-s$ the [touching formula](lem-pinned-arms.md#lower-and-upper-quadratic-bounds)
gives exactly
$$
 k_*\big(1+\tfrac32\tan^2(\pi s/(2k_*))\big),
$$
which proves the other eigenvalue in (3). At a global
end use the one-sided inverse square. In particular
$b>0$ and $a/2-b>0$.

Take a coordinate $i$ with $h_i=h\ge2$ and put
$r=\lfloor h/2\rfloor$. Increase $k_i$ in $P$ by $r$,
and decrease it in $Q$ by $r$, keeping all the newly cut
side intervals unsplit. The two moves are legal. The sum
of the two changes of $J_F$ is, by (2), at most
$$
 C_{P_0}(k+r e_i)-C_{P_0}(k)
  + C_{P_0}(k+\boldsymbol h-r e_i)-C_{P_0}(k+\boldsymbol h)
  +o(r/N).
$$
Counts cancel exactly. Integrate (3) on the parallelogram
spanned by $r e_i$ and $\boldsymbol h-r e_i$. The four
terms give
$$
 -\frac r{k_*}\big(a(h-r)-b h_j+o(h)\big)
       \le -c\,h^2/N ,
$$
with $j$ the other coordinate, its term omitted in one
dimension. This uses $0\le h_j\le h$ and $a/2-b>0$.
Transfer the two changes to $J_G$ at cost $O(r/R^2)$
by [L-PRICE-TRANSFER](lem-price-transfer.md#a-difference-estimate).
This is $o(h^2/N)$ since $R\ge1/p$. Both new costs are
at least the minimum, and the sum of the two original
excesses is at most $2\epsilon$. This proves (1).

## Consequences for integer decisions

At an exact switch of the priced optimum all active rows
attain their fixed-count optima and hence satisfy the mesh
bounds by [T-OPTIMAL-MESH](thm-optimal-mesh.md) and the
[price scale](thm-price-defect.md#supporting-prices-and-a-finite-bracket).
They are nested by strict supermodularity.
At every $q\le cR$ with a sufficiently small fixed $c$,
(1) gives at most one new step on either side. The same
holds at a consecutive price transition in the finite
grid of [L-PRICE-GAP](lem-price-gap.md) as used by
T-PRICE-DEFECT, when the returned counts are comparable
to the grid's scale $M=R^2$ up to constant factors:
at the first price the scaled excess is $O(R^{-14})$,
and $N\le R^{4/3}$. Here one takes the actual price scale
in (1), comparable to $\sqrt M$.

In particular at such a switch, the number of extra splits
inside **each** changed old leaf is uniformly bounded. If
the smaller scaled denominator is sufficiently small, only
the one terminal progression can advance there, by the
mesh bounds of [L-CONTACT-COST](lem-contact-cost.md).
Otherwise the split lower bound leaves bounded further
depth. This does not bound the number of leaves that can
change at once.

## Fixed-count winners

Let $P,Q$ now be two size-$m$ winners, or even within $m^{-3}$
in $G$ of $G_m$. At any supporting price, or at the first
computed bracket, put $R^4=\Phi'(s_\infty)/\mu\asymp m^2$.
We claim the sharper estimate, for every $\eta>0$,
$$
 h\ge2\quad\Longrightarrow\quad
 h\ll_\eta p^{-4/3}m^{-118/255+\eta}.                            \tag{4}
$$
The two rows have the mesh bounds by the
[optimal mesh proof](thm-optimal-mesh.md), since the upper
test for adding a split and lower test for deleting a
terminal split both tolerate an extra $O(m^{-3})$ change
in $G$. Their excesses are $o(1)$ by
[T-PRICE-DEFECT](thm-price-defect.md). By
[T-LOCAL-PRICE](thm-local-price.md), any retest changing
the count by $r\ge1$ can lower either cost $J_G$ by at most
$O_\eta(r m^{-118/255+\eta})$, including the $O(m^{-1})$
error of a near winner.

For clarity, here we keep the two original rows for the
retests. Orient them so that $h_i=h\ge2$ on a coordinate
where the spread is attained. The other signed change may
be negative. Stop both branches early as above. Estimate
(2) holds on the rectangular hull of both terminal vectors:
sandwich the two exteriors between their intersection and
union. The difference of marginal gains on the two original
exteriors is bounded by the one on these extremes, by the
hit interpretation. The two extreme rows still have
bounded excess and mesh bounds, so the identical proof
of (2) applies. The positions throughout the rectangle
are $k_*+o(N)$, so (3) applies as well.

Exchange $r=\lfloor h/2\rfloor$ steps as before. The very
same upper bound $-c h^2/N$ holds since $h_j\le h$ is all
the off-diagonal term needs. The retest bound now gives
$h^2/N\ll_\eta r m^{-118/255+\eta}$, proving (4). In particular
for
$$
               m^{13/85+\eta}\le q\le c'\sqrt m
$$
and all sufficiently large $m$, there are at most two
consecutive positions per incident side among all these
trees. Indeed in (4) use an arbitrarily small exponent
loss relative to $\eta$.

The absolute position also improves. The two unit changes
in the argument of [L-ARM-PRECISION](lem-arm-precision.md#applying-the-price-tests)
now give the normalized gradient bound
$O_\eta(N^{-1}+R^{-2}+m^{-118/255+\eta})$. Keeping its
derivative estimate for the analytic remainder yields
$$
 \left|R^2 |I|-\left(\frac{24}{\pi^2w(v)}\right)^{1/3}
                       p^{-2/3}\right|
 \ll_\eta p^{1/3}\log(2/p)+p^{-2/3}m^{-118/255+\eta}.
$$
Here $I$ is the incident leaf in a specified direction.
The two possible integer positions in (4) may still differ.
