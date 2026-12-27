---
id: C-IMPROVEMENTS
status: proved
statement: "At caps 12 and 20 there are quasi-stable witnesses with 0.9764743455647679<δ<0.9764743455647680 and 0.9808727246213234<δ<0.9808727246213235 respectively. In particular 0.9764743455 belongs to F₁₂ and 0.9808727246 to F₂₀. The reported order-12 pattern has a witness between 0.9764615200458556 and 0.9764615200458557."
requires: [D-STABILIZATION, L-CLOSURE, L-ODD-PART, C-TWENTY]
---

# Improved witnesses at orders twelve and twenty

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md) · [C-TWENTY](con-twenty.md) · [Pattern comparison](fail-reported-optima.md)

Here are two configurations beating the corresponding entries in
[Charles and Boston](../docs/REFERENCES.md#cb), Figure 1, and the
worked example in §5. We also enclose a solution for the old
order-twelve configuration. The three certificates use only
polynomial multiplication, rational inequalities and the contraction
principle. The lower bounds are independent of the classification.

## Factor data

Write $n=2m$ and $u=s^2$. A letter with subscript $j$ at position
$i$ of the word means a factor $(u+A_i)^j$ of the indicated polynomial.
Use decreasing $A_i$ throughout. Multiply $K$ by $k$ and $L$ by
$u^q$. Take $H,L$ monic.

| Case | Cap | Ordered word | $q$ |
|---|---:|---|---:|
| A, reported pattern | 12 | $L_1 H_3 K_2 H_2 K_1$ | 6 |
| B, improvement | 12 | $H_1 L_2 H_3 K_2 H_1$ | 5 |
| C, improvement | 20 | $L_1 H_2 L_2 H_3 K_2 H_2 K_2 H_2 K_1$ | 8 |

For example case C uses

$$
\begin{aligned}
H&=(u+A_2)^2(u+A_4)^3(u+A_6)^2(u+A_8)^2,\\
K&=k(u+A_5)^2(u+A_7)^2(u+A_9),\\
L&=u^8(u+A_1)(u+A_3)^2.
\end{aligned}
$$

Let $F$ be the coefficients in ascending order, through $u^m$, of

$$
(u^2+(2-4\delta^2)u+1)H+(u-1)K-L.
$$

The leading term cancels. Here are the rational centers in variable
order $\delta,A_1,\ldots,A_{m-1},k$.

~~~text
A
0.97646152004585562268997522626512902
2.40854065959671286669188712769156876
1.19945257258524907297769623280869130
0.43902395219995217077307982037896908
0.31204567118100862801320348370208539
0.28240684213086898349240651610281502
3.08698074512985547291666634835962372

B
0.97647434556476792524249611494940686
5.08110452600181819151148812984410299
4.13082147926247323022576325649032699
1.50403625109917343856742306665515382
0.57967051911945040901795426714773418
0.48243826941017517353902330078407842
24.82060509133245496590241475264769137

C
0.98087272462132340181399784288474068
7.59401356246400936643957876243391610
6.74360283603969256790298977424173813
4.50127238374032734224306703021695183
1.37064863901983446827166559873193407
0.41384107858579078107287259663727389
0.25601792918276575405455701925754059
0.19389591682577679168510478195484528
0.16690804503223906435886718104208570
0.15913708758928288035831365804445776
208.68044830882318909676628852281893703
~~~

## Arithmetic and contraction

At each center $a$ put $J=DF(a)$. Use the
[coefficient, derivative and minor recurrences](con-twenty.md#finite-arithmetic)
with the current factor lists and matrix $J^tJ-10^{-12}I$.
For each leading principal minor $\Delta_j$ the last row of its
pair gives $\lfloor 10^{-e_j}\Delta_j\rfloor$, in order from
$j=1$ to $m+1$.

| Case | Quantity | Values |
|---|---|---|
| A | $e_j$ | $3,3,5,6,7,6,4$ |
| A | Floors | $5,5,3,9,7,7,6$ |
| B | $e_j$ | $5,7,8,11,14,16,14$ |
| B | Floors | $3,1,7,3,3,2,2$ |
| C | $e_j$ | $7,10,13,15,20,25,29,31,32,31,23$ |
| C | Floors | $4,1,9,3,1,1,1,5,1,1,4$ |

The corresponding values of
$\lfloor10^{35}\|F(a)\|_\infty\rfloor$ are $4,48,1554$.
For example all terms can be formed with integer coefficient rows
by clearing $10^{35}$ in each linear factor and $10^{70}$ in the
quadratic, matching denominators before addition.
Sylvester's criterion gives $\|J^{-1}\|_\infty\le\sqrt{11}\,10^6$
in the induced maximum norm.

On the box of radius $10^{-21}$ around each center, the sum of
absolute second partials of any coordinate is bounded by

$$
11^2(8\cdot9^9+2\cdot210\cdot9^5+9^3)<10^{12}.
$$

Indeed bound coefficients by the sum norm of each product.
There are at most eleven factors per term and each individual
factor norm, also after up to two derivatives, is bounded by its
majorant in the display. The power of $u$ has norm one.

Consequently $x\mapsto x-J^{-1}F(x)$ has derivative norm below
$4\cdot10^{-3}$ there. Its displacement at the center is below
$4\cdot10^6\cdot2\cdot10^{-32}<10^{-25}$. The box maps into itself,
with a unique fixed point. Positivity and strict order of the root
parameters persist. The first coordinates give the claimed intervals.
The [inverse projection](lem-odd-part.md#projection-and-converse)
gives proper quasi-stable witnesses, and the
[budget perturbation](lem-closure.md) gives the asserted strict
bounds. No comparison with every other tree is needed here.
