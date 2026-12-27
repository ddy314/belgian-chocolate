---
id: T-PREFIX-SEARCH
status: proved
statement: "For every m one can print a list containing all winning m-leaf trees in exp(Oη(m^(94/255+η))) deterministic bit operations for every η>0, in polynomial working space. For large m the list contains every tree within 2⁻⁶⁰m⁻⁸ of the optimum squared height and only trees within m⁻⁸. Enclosing the threshold to width 2⁻ᵖ and attaining this accuracy adds a factor polynomial in m,p."
requires: [L-PREFIX-RANK, L-CONSTRAINED-PROFILE, T-TREE-BITS]
---

# Enumerating a narrow band by constrained profile searches

[Fixed orders](main-fixed-order.md) · [L-PREFIX-RANK](lem-prefix-rank.md) · [L-CONSTRAINED-PROFILE](lem-constrained-profile.md) · [T-TREE-BITS](thm-tree-bits.md)

The [rank estimate](lem-prefix-rank.md) counts near winners
without saying which trees they are. The goal here is an
actual list with a comparable bound on **bit time**, including
the work done on rejected branches.

Use the sole tree when $m=1$. Otherwise write
$$
 s_m=\max_{|P|=m}s(P),\quad G_m=\tan^2(\pi s_m),\quad
 v=2^{-60}m^{-8},\qquad
 k=80+12\lceil\log_2 m\rceil,\quad \xi_0=2^{-k}.
$$
On the range of all tree scores the derivative of
$s\mapsto G=\tan^2(\pi s)$ is between $1$ and $2^{46}$ by
[the height bounds](lem-split-upper.md#an-effective-range)
and the one-leaf value. We will screen using $s$.

Use [the constrained profile search and the certificate for the
full cut](lem-constrained-profile.md) at this tolerance $v$.
Write $l_m$ for the certified lower endpoint for $s_m$.
On failure of the certificate enumerate all trees as there.
Suppose it succeeds in what follows.

## Charging each test to a completion

List the possible splits inside the cut in any fixed order.
Run a depth-first search deciding presence or absence of
one more split at a time. At each prefix use the constrained
search. Prune if it has no completion, or if its upper
endpoint for $s$ is less than $l_m-v$. At full depth print
the tree of each retained word once. The rule keeps every
tree with $s(P)\ge s_m-v$, hence every tree with
$G(P)\ge G_m-v$.

Conversely **every retained prefix** has an actual
completion with $s(P)\ge s_m-v-2\xi_0$. This uses the
upper endpoint error and $s_m-l_m\le\xi_0$. Its squared
height loss is at most $2^{46}(v+2\xi_0)<m^{-8}$.
At a fixed depth different retained prefixes have disjoint
sets of completions. Thus their number is at most
$\exp(O_\eta(m^{94/255+\eta}))$ by
[L-PREFIX-RANK](lem-prefix-rank.md). Every failed test
apart from a possible root test has a retained parent,
with only two children to test. The polynomial depth,
the bit cost of each test and even a fixed power of the
number of retained nodes fit the asserted bit bound.
The recursion need store only one path and the current
constrained computation.

Finally apply [T-TREE-BITS](thm-tree-bits.md) to each
printed tree and take maxima of interval endpoints.
A tree giving the best lower endpoint attains the requested
accuracy. This gives the stated width bound including
precision costs. To select exactly one winner in an
algebraic box use [T-BIT-SELECTOR](thm-bit-selector.md).
Printing an ordinary winning word still requires resolving
the signs left in that theorem.
