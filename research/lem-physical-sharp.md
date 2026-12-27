---
id: L-PHYSICAL-SHARP
status: proved
statement: "Averaged in log R at widths R^(−1/2) and 2R^(−1/2), the balanced price Π differs from the weighted flat sum 𝒮 by −(g₁−g₂)(w(0)^(1/3)+w(1)^(1/3))R^(4/3)+O(R log³(2R))."
requires: [L-RELATIVE-HITS, L-DISK-CHANGE, L-CONTACT-COST, L-CELL-TOLL, L-PHYSICAL-PRICE, L-PRICE-TRANSFER, T-OPTIMAL-MESH, L-SHIELD, L-RESPONSE, T-FAREY-SHARP]
---

# Localizing the price one split at a time

[Order and accuracy](main-asymptotic.md) · [L-RELATIVE-HITS](lem-relative-hits.md) · [L-DISK-CHANGE](lem-disk-change.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-CELL-TOLL](lem-cell-toll.md) · [L-PHYSICAL-PRICE](lem-physical-price.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [L-SHIELD](lem-shielding.md) · [L-RESPONSE](lem-boundary-response.md) · [T-FAREY-SHARP](thm-farey-sharp.md)

Use $h=R^{-1/2}$ or twice that width, $R'=R e^{hv}$ and
the averaging notation of T-FAREY-SHARP.
In physical space use the circular tip, fixed weights
and pole of L-RESPONSE. Multiply the loss by $(R')^4$,
lengths by $(R')^2$, and divide denominators by $R'$.
For each Farey cell $I$ use only its own bottom row, with
no obstacles elsewhere. Denote the minimum of the scaled
loss plus the leaf count by $E_\Omega(I)$. It is finite
and attained since a single leaf gives a count bound.
Write
$$
 J_\Omega(I)=1+E_\Omega(I)-E_\Omega(I_{\rm left})
                          -E_\Omega(I_{\rm right}).
$$
We will prove
$$
 \langle\Pi-\mathcal S\rangle_h(R)=
 -(g_1-g_2)(\psi(0)+\psi(1))R^{4/3}+O(R\log^3(2R)),
 \qquad \psi=w^{1/3}.                                       \tag{1}
$$
By [L-PRICE-TRANSFER](lem-price-transfer.md) the global
$E_\Omega$ differs from $\Pi(R')$ by $O(1)$. Since
$0\le E_\Omega(I)-1\ll (R')^4 |I|^2$ in physical length,
telescoping on the tree gives
$E_\Omega([0,1])=1+\sum_I J_\Omega(I)$. The sum of boundary
terms tends to zero by the vanishing mesh. The absolute
tail for $c=q+r>R^4$ in integer denominators is
$O(R^4\sum_{r>R^4/2} r^{-2}\sum_q q^{-2})=O(1)$,
ordering by $q\le r$, and the same holds for the flat sum.

## Mesh and small denominators

For every restricted minimum above, including those with
the root split forced, the bounds $W\le C$ on leaves and
$W\ge c_0>0$ on splits except a forced root hold in scaled
denominators. Here are uniformity details. The physical mesh
tends uniformly to zero: compare to independent refinements
of a fixed fine Farey cut, restricted to the cell, or to the
unsplit cell if it is below the cut. By the single-obstacle
bound the unscaled total cost, with price $(R')^{-4}$,
can be made arbitrarily small. If the root split is required,
apply the argument to its two children. A leaf of physical
length bounded below would have cost bounded below by a fixed
positive number, by stopping on one of finitely many
subintervals of that length scale. This proves the assertion
on the mesh.

The [maximal leaf estimate](thm-optimal-mesh.md#a-leaf-on-which-a-split-works-well)
and its [central arc proof](thm-optimal-mesh.md#a-lower-bound-linear-in-the-smaller-fraction)
apply verbatim before balancing with the circular tip.
The summation uses only the maximal weight, denominator
separation and disjoint bases. The omitted exterior disks
can only help the two lower bounds. Splitting that leaf
therefore saves at least a fixed multiple of $W$ in
scaled units, which must be at most one in the minimizing
row. In reverse, use [the upper bound on a single split](lem-shielding.md#the-smaller-child-enters-linearly)
at the same tip on terminal splits, and monotonicity of $W$
on descent. This proves the two bounds.

Whenever $Z=c/R$ is small, the root is forced by the leaf
bound. At the new vertex $x$ the two incident lengths are
comparable to $Z^{-2/3}$. The two stops and all estimates
for nonincident interactions in
[L-CONTACT-COST](lem-contact-cost.md#contacts-and-all-the-other-disks)
apply to the restricted rows. By
[the isolated-disk estimate](lem-disk-change.md#a-local-cost-with-bounded-absolute-error)
the two incident disks, individually or together, have
physical costs within $O(1)$ of $w(x)$ times their flat
costs. Indeed $\min(x,1-x)\ge1/c$ and the same proof
works for a single incident disk. Therefore exactly the
two retests of the terminal parts in L-CONTACT-COST give
$$
 J_\Omega(I)=1-2(g_1-g_2)\psi(x)(R'/c)^{4/3}
                       + O((R/c)^{1/3}).                    \tag{2}
$$
This includes cells adjacent to a global end. The contact
itself is at the interior mediant.
By comparing (2) with its flat version the total error
up to $Q=\lfloor R^{2/5}\rfloor$ is
$O(R^{1/3}Q^{5/3})=O(R)$.

## Two comparison inequalities for an interior cell

Suppose $c>Q$, with neither endpoint a global end.
Use physical length $l=1/(qr)$, distance $e$ to the nearer
end, and $\delta=C_1 l/e$. This is uniformly small for
large $R$. In fact if the endpoint of smaller denominator
$q$ has numerator $a$, put $j=\min(a,q-a)\ge1$.
Then $e\ge j/q-l$ and $\delta\ll1/(c j)$.

Compare with flat capacity times $w(x)$ at the mediant,
in the same scaled units. Write $-$ and $+$ for multiplying
that capacity by $1-\delta$ and $1+\delta$ respectively.
By [L-RELATIVE-HITS](lem-relative-hits.md), with suitably
large $C_1$, all capacity **drops under refinement** are
ordered as
$$
 \text{flat }-\ \le\ \text{physical}\ \le\ \text{flat }+.
$$
The same comparison holds for the interaction of the two
child rows. All three models are submodular in split sets
by the union-of-hits interpretation.

In any of these models write $f$ for the sum of the two
separate child objectives, $g$ for the joint forced
objective and $A=f-g$ for the interaction, a decreasing
function of the split set. Denote the saving by
$D=\min f-\min g$. We have
$$
 D_+-O(\delta B(Z))\le D_\Omega\le D_-+O(\delta B(Z)),
 \qquad B(Z)=\min(Z^{-4/3},Z^{-4}).                         \tag{3}
$$
To verify this, let $F$ be the model with larger drops
and $C$ the one with smaller drops. Take $S$ minimizing
$f_C$ and $T$ minimizing $g_F$. By the ordering of drops
and submodularity,
$$
 f_F(S\vee T)-f_F(T)\le f_C(S\vee T)-f_C(T)
                         \le f_C(S)-f_C(S\wedge T).
$$
Also $A_C(S\wedge T)\ge A_C(T)\ge A_F(T)-O(\delta B(Z))$.
For the last step use (1) of L-RELATIVE-HITS and the bound
on the interaction at $T$ by the mesh estimates. For small
$Z$ use the contact calculation, for compact positive $Z$
use its bounded-interaction case, and for large $Z$ the
shorter child has scaled length $O(Z^{-2})$.
Subtract the interaction at the intersection, then test
the two minima at $S\vee T,S\wedge T$. This gives
$D_F\le D_C+O(\delta B(Z))$ and proves (3).

The cost of forcing the root is
$P^\times=(\min g-\text{unsplit cost})_+\in[0,1]$,
since a first split adds one charge and never increases
the loss. It decreases when every drop from the unsplit
cell increases. In particular
$$
 P^\times_+\le P^\times_\Omega\le P^\times_-,
 \qquad J=1-D-P^\times.                                    \tag{4}
$$
Here the last identity applies separately in every model.


## Averaging the comparison

Write $s=\log(c/R')-\log w(x)/4$ at fixed
$\theta$ given by the denominator ratio. The two flat
comparisons shift $s$ by $-\tfrac14\log(1\pm\delta)$.
For the saving with a forced root, (3) now compares
averages of a single function $D(s,\theta)$. On small
scales it is $2(g_1-g_2)e^{-4s/3}+O(Z^{-1/3})$.
On other scales it is $O(B(Z))$ as above.
Moving the average by $O(\delta)$ costs at most
$$
 C\delta\big(B(Z)+h^{-1} A(Z)\big),\qquad
 A(Z)=\min(Z^{-1/3},Z^{-4}).
$$
Indeed differentiate the pure power directly on small
scales, and use the $L^1$ norm $O(h^{-1})$ of the
differentiated averaging kernel on the remaining bounded
function. On the intermediate compact range enlarge
the constant. The shift for (4) costs $O(\delta/h)$
since $0\le P^\times\le1$. All flat arguments in these
estimates are shifted within a fixed log band.

On a dyadic band $Y\le c<2Y$ the sum of $\delta$ over
the interior cells is $O(\log^2(2Y))$. For each $q\le Y$
and each numerator $a$ there are $O(Y/q)$ possible
$r$ in either orientation by the residue condition.
Use $\delta\ll1/(Y j)$ and sum first over $a$.
Since $Q<c\le R^4$,
$$
 B(Z)\ll R^{4/5},\qquad h^{-1}A(Z)\ll R^{7/10}.
$$
The entire averaged discrepancy from these cells is
therefore $O(R^{4/5}\log^3 R)$.

## The two boundary runs

It remains to deal with cells having a global endpoint,
one run at each end $v=0,1$. Let
$J_0=\lfloor\eta R\rfloor$ with a small fixed $\eta>0$,
so (2) holds through $c=J_0$. Comparing its two versions
on the two runs through this point costs only
$O(\sum_{c\le J_0}(R/c)^{1/3})=O(R)$.
For each remaining run use the pairs $(1,j)$ in the
chosen orientation with $j\ge J_0$.

The physical sum of $J_\Omega$ along this run telescopes
to $E_\Omega(1,J_0)-1$ minus the sum of the $E_\Omega-1$
on all side intervals. Here we show integer denominators
and the chosen orientation. The latter sum is
$O(R^4\sum_{j\ge J_0}j^{-4})=O(R)$ by the unsplit trial.
We have
$$
 E_\Omega(1,J_0)= g_2\psi(v)(R')^{4/3}+O(R).
$$
Indeed an optimal terminal denominator $k$ is comparable
to $R^{4/3}$ by the two mesh bounds. Its progression costs
$k-J_0$ steps. The single incident disk has scaled length
$A=(R')^2/k$ and costs $\pi^2 w(v)A^2/48+O(1)$ by
[the corner formula](lem-physical-price.md#the-two-outside-blocks).
Retain only that cost for a lower bound. Conversely take
the rounded minimizer of $k+\pi^2 w(v)(R')^4/(48 k^2)$,
leaving each side interval a single leaf for the upper
bound. Their total cost is $O(R)$ as just proved.
This gives the asserted coefficient.

In the flat sum on this run use $J=P+K$ of L-CELL-TOLL.
The $K$ sum costs $O(R)$ by the bound $B(c/R)$ starting
at $c\ge J_0$. Replace $w$ by $w(v)$ in the clipped fan
$P$, with total error $O(\log R)$ by the displacement
$1/(j+1)$ and decay on the unsaturated tail. The sum
of $P$ is $g_1\psi(v)(R')^{4/3}+O(R)$ by the monotone
integral comparison, since starting at $J_0$ omits only
$O(R)$ terms. This gives the two endpoint corrections
in (1). Averaging $(R')^{4/3}$ changes $R^{4/3}$ by
$O(R^{4/3}h^2)$, completing the proof.
