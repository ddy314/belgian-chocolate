---
id: T-SEVEN
status: proved
statement: "For the pair (h,p) of L-SEVEN-SIGN, δ₇*=√(3+h)/2. This lies strictly above δ₆* and below δ₈*. A boundary triple has degrees (7,2,9)."
requires: [D-STABILIZATION, L-CLOSURE, L-ODD-PART, T-SMALL, L-SEVEN-SIGN, Q-SIX, T-EIGHT]
---

# The sharp seventh-order threshold

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md) · [T-SMALL](thm-small.md) · [L-SEVEN-SIGN](lem-seven-sign.md) · [Q-SIX](conj-six.md) · [T-EIGHT](thm-eight.md)

We use the pair $(h,p)$ of [L-SEVEN-SIGN](lem-seven-sign.md).
Put $c=\sqrt{3+h}$, $T=1+h$, $D=1-h$ and $\delta_0=c/2$.
The isolating bounds give $2A<T<30/17$ with $A$ from
[Q-SIX](conj-six.md), so $\delta_6^*<\delta_0<\delta_8^*$
by [T-EIGHT](thm-eight.md).

## Prefix inequalities

Suppose a strict witness exists at $\delta>\delta_0$. Pad to degree
seven by powers of $s+1$, normalize $x$ to be monic and use reversal
if needed so $y,z$ have nonnegative coefficients. Reversal preserves
strict stability and full degree of $x$. Rescale to monic again.
Write

$$
x=E(u)+sH(u),\qquad u=s^2,\qquad
H=(u+P)(u+Q)(u+r)=(u^2+du+e)(u+r)
$$

where $0<P<Q<r$ by the [parity argument](lem-odd-part.md#a-parity-fact),
$d=P+Q$, $e=PQ$. Use subscripts for coefficients in ascending order,
extended by zeros. Define for $0\le j\le8$

$$
I_j=x_j+2\sum_{i\ge1}x_{j-2i}-c\sum_{i\ge0}x_{j-1-2i}.
$$

The [same-parity sums](thm-small.md#odd-caps) are nonnegative at
$2\delta$ in place of $c$. Hence $I_j>0$ for $1\le j\le8$, since
$x$ has all coefficients positive and $2\delta>c$.

Use the notation of [L-SEVEN-SIGN](lem-seven-sign.md),

$$
w=d+e,\quad v=wd-e,\quad
g=1-hd+De,\quad k=d-he,\quad l=Dw-h .
$$

Expanding gives the identities

$$
\begin{aligned}
I_1+cI_2+I_3&=e+kr,\\
I_3+cI_4+I_5&=k+gr,\\
I_5+cI_6+I_7&=g+lr,\\
2I_7+cI_8&=D(1+w)(1+r)-2.
\end{aligned} \tag{1}
$$

## Locating the two smaller roots

First $d>T$. Otherwise

$$
D(1+w)\le D(1+d/2)^2\le D(1+T/2)^2<1
$$

by the parameter bracket. Then $l=D(1+w)-1<0$ and $g=l+T-d$.
The last two inequalities from (1) imply

$$
0<l(1+r)+T-d<2+T-d-\frac{2}{D(1+w)}.
$$

But $(2+T-d)(1+d/2)^2$ increases for $0\le d\le T$,
with endpoint value $2(1+T/2)^2<2/D$, a contradiction.

Next $k>0$. Indeed

$$
k^2-ge=d^2-hde+(h^2-D)e^2-e
\ \ge\ d^2\left(\frac34-\frac{h^2}{4(h^2-D)}\right)>0,
$$

by completing the square and using $e\le d^2/4$ and the bracket
for $h$. If $k\le0$, the first two lines of (1) force $g>0$ and
$ge>k^2$. Thus $e<d/h$. This gives $g<0$ for $d\ge4$ since
$1-(h-D/h)4<0$. For $T\le d\le4$ the convex upper bound
$1-hd+Dd^2/4$ is negative at both endpoints and hence throughout.
We now have

$$
v>0,\quad g<0,\quad k>0,\qquad r<-k/g. \tag{2}
$$

## Interlacing supplies one more inequality

Let $G=u^2+du+e$. The strict denominator has a decomposition

$$
E=(Bu+C)G+\lambda u(u+P)+\nu u(u+Q),\qquad
\lambda,\nu\ge0. \tag{3}
$$

Indeed $E/H$ has negative residues at $-P,-Q,-r$ since the values
of $E$ there have signs $-,+,-$ by the imaginary-axis argument.
Write $E/H$ as a constant plus positive multiples of $u/(u+t)$
for $t=P,Q,r$. Multiply by $H$ and, for example, replace
$u(u+Q)(u+r)$ by $uG+(r-P)u(u+Q)$.

Consider the positive combination

$$
S=c(w+1)I_4+(2w+1+2v)I_5+cv I_6 .
$$

Its part involving $E$ is $c(E_0+E_1-wE_2+vE_3)$.
This linear form annihilates $G,uG$ and is nonpositive on (3)
since $P,Q<w$. Its part involving $H$ is

$$
\big(D(w+1+v)-2\big)(H_0+H_1)+(2w+1-Tv)H_2
=ar+b
$$

with $a=(w+1)g+vl$ and $b=d(w+1)g-(d-T)v$.
Consequently $0<S\le ar+b$. By (2) and $d>T$ we have $b<0$,
so $a>0$ and $0<a(-k/g)+b$. This means
$ak-bg>0$, contradicting [L-SEVEN-SIGN](lem-seven-sign.md).
This proves the upper bound.

## The equality construction

Take $P=Q=p$, $d=2p$, $e=p^2$ and $r=-k/g$. Use the same $H,G$
and take $E=(Bu+C)G$. To force $I_3=I_4=0$, solve
$E_0+E_1=J$, $E_2=M$ by setting

$$
J=\frac{H_1+2H_0}{c},\qquad M=c(H_1+H_0)-2J,\qquad
B=\frac{wM-J}{v},\qquad C=\frac{dJ-eM}{v}.
$$

The second line of (1) gives $I_5=0$. Now the $E$ part of $S$
is zero and $ar+b=0$ by the tangency identity $ak-bg=0$.
Thus $I_6=0$ as well. It follows by coefficient comparison that

$$
\begin{aligned}
x&=(s^2+p)^2(s^3+Bs^2+rs+C),\\
y&=E_0+(H_0-cE_0)s+(E_1+2E_0-cH_0)s^2,\\
a_{\delta_0}x+(s^2-1)y
 &=s^7\big(1-cB+H_2+(B-c)s+s^2\big).
\end{aligned}
$$

Indeed $y$ cancels the first three prefix sums, the next four
vanish, and the top three coefficients are unchanged by $y$.

For clarity, direct interval substitution of the two brackets in
[L-SEVEN-SIGN](lem-seven-sign.md) and $1.9263263<c<1.9263264$
gives the following rational enclosures. Evaluate $g,k,r,H,J,M,B,C$
in that order, using the original endpoints without intermediate
rounding.

| Quantities | Enclosures in order |
|---|---|
| $g,r$ | $(-0.124,-0.123),\ (10.39,10.40)$ |
| $B,C$ | $(6.22,6.23),\ (5.29,5.30)$ |
| $y_0,y_1,y_2$ | $(5.18,5.19),\ (0.19,0.20),\ (7.32,7.34)$ |
| $z_7,z_8$ | $(1.38,1.39),\ (4.29,4.30)$ |

The cubic is Hurwitz by $Br>C$ and positivity. The two quadratics
in $y,z$ are Hurwitz as well. This proves the matching lower bound
by [L-CLOSURE](lem-closure.md).
