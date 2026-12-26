---
id: T-TEN-TWELVE
status: computer-assisted
statement: "The unique maximizing ordered words at caps 10 and 12 are respectively L1H3K2H1 with q=5 and H1L2H3K2H1 with q=5 in the notation below. They give 0.9744992985<δ₁₀*<0.9744992988 and 0.9764743455647679<δ₁₂*<0.9764743455647680."
requires: [D-STABILIZATION, T-TREE, T-TREE-FACTORS, L-TREE-BOX, C-IMPROVEMENTS]
---

# Comparing all the trees at orders ten and twelve

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-TREE-BOX](lem-tree-box.md) · [C-IMPROVEMENTS](con-improvements.md) · [Rational tables](index-tree-boxes.md)

There are fourteen ordered trees at order ten and forty-two at
order twelve. By [T-TREE](thm-tree.md) they suffice, and by
[T-TREE-FACTORS](thm-tree-factors.md) each has a unique solution
with $\alpha\ge3$. We use a common error estimate and
a finite rational calculation for the comparisons. The
[table](index-tree-boxes.md) supplies every input, the case order
and the intermediate bounds. The comparison requires no floating
point root search as a premise.

## Applying the gap test

Take the words, vertex ratios, gap coordinates and Jacobian $J$
of [L-TREE-BOX](lem-tree-box.md). For all fifty-six cases the
[rational calculations](index-tree-boxes.md) give

$$
0<D(0)<0.34,\qquad E=\max_i|R_i(0)-1|\le5\cdot10^{-10},\qquad
\|J^{-1}\|_\infty\le15.
$$

Thus the test applies with radius $10^{-8}$ since
$15E/(1-E)<7.6\cdot10^{-9}$. The same calculation works for
all the cases irrespective of the spacing of the roots.

By the gap test the correction in $D$ is less than $10^{-7}$. The smallest
two floors of $10^6D(0)$ at order ten are $201404,218221$, with
the smallest at row 5. At order twelve they are $185991,186091$,
with the smallest at row 21. Thus the winners are strict.

At order ten row 5 has inverse norm at most three and ratio error
below $9\cdot10^{-12}$. The same contraction works in radius
$10^{-10}$, with displacement below $3\cdot10^{-11}$. The finer
center bound in the table and [inequality (1)](lem-tree-box.md#a-uniform-second-derivative-bound) give
$0.2014044671<D<0.2014044683$, yielding the claimed interval.
In particular $0.9744993$ rounds **up**. At order twelve the winning
word is case B of [C-IMPROVEMENTS](con-improvements.md). Its tighter
interval applies by the same uniqueness.

These comparisons determine the exact algebraic parameters by their
ordered words and the cutoff. A separate [recursive comparison](thm-even-twenty.md)
covers these cases again and goes on through order twenty.
