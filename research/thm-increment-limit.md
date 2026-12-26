---
id: T-MARGINAL
status: proved
statement: "With 𝒞 the leading constant, m²(δ*₂ₘ₊₂−δ*₂ₘ) tends to 𝒞/2. In the balanced coordinate m²(s_{m+1}−s_m) tends to b=lim m(s∞−s_m). In every optimal tree the leftmost denominator k satisfies k/m^(2/3)→(d₀/b)^(1/3), with d₀ the slit attachment coefficient."
requires: [T-INCREMENT, T-CONSTANT, L-END-SPLIT, L-BLOCK-MARGINS, L-SPLIT-UPPER, L-RESPONSE, T-TREE, T-PLATEAU]
---

# The exact gain of the next even order

[Order and accuracy](main-asymptotic.md) · [T-INCREMENT](thm-even-increment.md) · [T-CONSTANT](thm-leading-constant.md) · [L-END-SPLIT](lem-end-split.md) · [L-BLOCK-MARGINS](lem-block-margins.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [L-RESPONSE](lem-boundary-response.md) · [T-TREE](thm-tree.md) · [T-PLATEAU](thm-odd-plateau.md)

The average gap need not in general determine consecutive
differences. Here an optimal partition can add or remove any
fixed number of leaves near the slit attachment at almost
the same cost per leaf. This allows us to identify a price
by testing every interior block separately.

## Bounded changes at the first leaf

Take any optimal $m$-leaf partition $P$. Use $t=1/m$,
$b=B^2/4$ and the notation of [L-BLOCK-MARGINS](lem-block-margins.md).
Let $[0,1/k]$ be the leftmost leaf. The mesh tends to zero.
By [L-END-SPLIT](lem-end-split.md) splitting this leaf gains
$(d_0+o(1))/k^3$. This is at most $s_{m+1}-s_m=O(t^2)$ by
[T-INCREMENT](thm-even-increment.md). Hence $k\ge c m^{2/3}$.

For $k/2\le j<k$ each side interval $[1/(j+1),1/j]$ is
itself a leaf for large $m$. Indeed its length is $O(k^{-2})$.
A split below or at it would give a terminal split of cost
$O(k^{-4})=o(t^2)$ by [L-SPLIT-UPPER](lem-split-upper.md),
contrary to $s_m-s_{m-1}\ge c' t^2$. Thus we can undo the
last split. Its cost $(d_0+o(1))/(k-1)^3$ by L-END-SPLIT is at
least $s_m-s_{m-1}$, giving $k\le C m^{2/3}$.

Set $\nu_m=d_0 m^2/k^3$. It stays in a compact subinterval
of $(0,\infty)$. Along a subsequence let $\nu_m\to\nu$.
For every bounded integer $j$, changing the leaf count by $j$
along this branch changes the balanced value by

$$
j\nu t^2+o(t^2). \tag{1}
$$

This applies also **after** an arbitrary replacement of the
subtree on one visited interior block with a bounded number of
leaves. Indeed for fixed block cutoffs the block is away from
zero and shrinks to a point. The modified mesh still tends to
zero and the last finitely many side intervals are untouched.
Every intermediate tree meets the hypotheses of L-END-SPLIT
and $k$ changes by only a bounded amount. This proves uniformity
over all these replacements by taking arbitrary sequences.

## Identifying the price

Keep all cutoffs fixed for now. For each visited block $J$
replace the row on $J$ by the minimizer for $E_J(\nu)$ in
[L-BLOCK-MARGINS](lem-block-margins.md#notation-and-conclusions).
Write $K'_J,N'_J$ for the new row and count, $P'$ for the
resulting partition. Both counts are bounded at fixed cutoffs.
The two changes of exit probabilities at the old tip are
$O(t^2)$, since the entire change lies over an interval of
length $O(t)$ and [the single-disk estimate](lem-boundary-response.md#the-density)
applies separately to both payoffs. Write $F$ for the
weighted loss at the old tip. By the
[balance identity](lem-end-split.md#a-useful-balance-identity)
and subadditivity,

$$
s(P')-s(P)
 =F(K)-F((K\setminus K_J)\cup K'_J)+o(t^2)
 \ \ge\ M_J-F(K'_J)+o(t^2).
$$

Increasing the count by $N_J-N'_J$ along the first branch of
$P'$ now gives a legal $m$-leaf competitor. Optimality and (1)
therefore imply

$$
M_J+\nu t^2 N_J\le F(K'_J)+\nu t^2 N'_J+o(t^2)
                     = E_J(\nu)+o(t^2). \tag{2}
$$

The last equality uses the uniform compact approximation
in [L-BLOCK-MARGINS](lem-block-margins.md#comparison-for-single-block-removals).
All errors are uniform for fixed cutoffs and we sum at most
$O(1/t)$ inequalities.

Sum (2) over the visited blocks, divide by $t$ and take the
successive limits in [that lemma](lem-block-margins.md).
On the left use the lower bound with price $b$ plus the
change $(\nu-b)t\sum N_J$. On the right use the flat minima.
This gives

$$
2b+(\nu-b)\le B\sqrt\nu,\qquad
(\sqrt\nu-\sqrt b)^2\le0 .
$$

Hence $\nu=b$. Every convergent subsequence gives this value.
In particular the endpoint law is uniform over all optimizers,

$$
\frac{k}{m^{2/3}}\longrightarrow (d_0/b)^{1/3}. \tag{3}
$$

## Consecutive differences

From an optimizer at $m$ add one first-branch split, and from
an optimizer at $m+1$ undo one. By (1) with the identified
price this bounds the actual difference on both sides,

$$
(b+o(1))m^{-2}\le s_{m+1}-s_m
                   \le (b+o(1))(m+1)^{-2}.
$$

By [T-TREE](thm-tree.md) and
[T-CONSTANT](thm-leading-constant.md) it follows that

$$
\boxed{\displaystyle\lim_{m\to\infty}
 m^2(\delta_{2m+2}^*-\delta_{2m}^*)=
 \pi\cos(\pi s_\infty)b=\mathcal C/2 .}
$$

Together with [T-PLATEAU](thm-odd-plateau.md) this determines
both subsequential limits of the one-degree gain. With the
**lower** order as index, $n^2(\delta_{n+1}^*-\delta_n^*)$
is eventually zero for even $n$ and tends to $2\mathcal C$
for odd $n$. In particular no constant $c$ can give
$\delta^*-\delta_n^*=\mathcal C/n+c/n^2+o(n^{-2})$
on the full sequence. Subtracting such an expansion at
consecutive indices would give limit $\mathcal C$ for both.
