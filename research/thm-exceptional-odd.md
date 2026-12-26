---
id: T-EXCEPTIONAL-ODD
status: proved
statement: "At each of the caps 1, 3, 5 and 7 the positive relaxed maximizer with x monic is unique. It is the triple displayed in L-CLOSURE, T-SMALL, T-FIVE or T-SEVEN, respectively. All relaxed maximizers are obtained by common nonzero scaling and possible reversal at the given cap."
requires: [D-STABILIZATION, L-CLOSURE, T-SMALL, T-FIVE, T-SEVEN, L-SEVEN-SIGN]
---

# Equality at the four improving odd caps

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [T-SMALL](thm-small.md) · [T-FIVE](thm-five.md) · [T-SEVEN](thm-seven.md) · [L-SEVEN-SIGN](lem-seven-sign.md)

Orient a relaxed maximizer to have nonnegative coefficients
by scaling and reversal. We show that its denominator $x$
has full degree and that making it monic determines the triple.
Write $c=2\delta$, $T=c^2-2$, $D=2-T$, and use the prefix slacks

$$
I_j=x_j+2\sum_{i\ge1}x_{j-2i}-c\sum_{i\ge0}x_{j-1-2i}
   =y_j+\sum_{i\ge0}z_{j-2i}\ge0,
$$

extending coefficients by zero. The simple thresholds and
the two constructions at five and seven give strict improvement
at these odd caps. Thus $x_0>0$, since otherwise $I_0=0$
gives a common factor $s$ and lowers the cap. At cap zero
positive constants would give a negative linear coefficient
in $z$. In particular $x_1\ge c x_0>0$.

At one, $I_1,I_2$ must vanish by [T-SMALL](thm-small.md#odd-caps).
At three, equality in $(T-1)(1+T)\le1$ requires both
$x_2=Tx_0$ and $(T-1)(x_0+x_2)=x_0$. Thus all the
inequalities at indices one through four in the same proof
are equalities. In both cases $I_1,\ldots,I_{n+1}$ vanish.
They determine $x$ successively from $x_0$ and give
$y=x_0$ and $z=x_n s^{n+2}$. These are precisely the triples
in [L-CLOSURE](lem-closure.md#from-a-relaxed-triple-to-strict-feasibility)
and [T-SMALL](thm-small.md#odd-caps).

## Passing to the boundary at five and seven

Use the [strict perturbation](lem-closure.md#from-a-relaxed-triple-to-strict-feasibility)
with the clearing degree $n$, letting the substitution parameter
decrease to zero. It preserves the positive orientation,
has full degree and converges coefficientwise to the given triple.
In each perturbed denominator put $x=E(s^2)+sH(s^2)$.
The leading coefficient $x_n$ of $H$ is positive. We will
bound the positive parameters of its negative roots uniformly
before passing to the limit. Since $x_1$ is $x_n$ times their
product and has positive limit, this also prevents loss of
leading degree. We may then make $x$ monic in the limit.

### Five

For every sufficiently close perturbation $T>\phi=(1+\sqrt5)/2$.
The [root bounds](thm-five.md#excluding-the-larger-roots)
therefore give $0<p<q<\phi$ for the two parameters of the
monic odd part. Indeed that argument uses only $T>\phi$,
including the strict increase in $T$ of the expression tested
at $\phi$. At the limit the product is positive and
$p\le q\le\phi$. The [two closing inequalities](thm-five.md#closing-the-bound)
give $p=q=P$ since the quadratic there decreases strictly
also up to the closed endpoint $\phi$. Consequently
$H=(u+P)^2$ and $E(-P)=0$ by the opposite signs of the
perturbed $E$ at the two roots.

In the notation of that proof $a=P^2,b=2P$, and

$$
I_3+cI_4+I_5=1-(T-1)b+Da=0,\qquad
2I_5+cI_6=D(1+b+a)-2=0 .
$$

Thus $I_3,\ldots,I_6$ vanish. The first two determine
$E_0+E_1$ and $E_2$. The root at $-P$ determines $E_0,E_1$.
The last two slacks force $z=s^7$, determining $y$ by
the plant identity. The [construction](thm-five.md#a-cubic-times-a-quadratic)
is therefore unique.

### Seven

Use $h$ from [L-SEVEN-SIGN](lem-seven-sign.md). On the
strict perturbations use a slightly smaller value of $c$
than their actual $2\delta$, chosen to tend to $\sqrt{3+h}$.
Then $c^2-3$ is in the same open bracket as $h$ eventually.
The argument [locating the smaller roots](thm-seven.md#locating-the-two-smaller-roots)
uses only this bracket and positive prefix slacks. With the
notation there, $0<P<Q<r$ and

$$
d=P+Q>T,\qquad k>0,\qquad g<0,\qquad r<-k/g .
$$

This bounds $r$ uniformly. For $T\le d\le4$ the convex
quadratic upper bound for $g$ is strictly negative at both
ends uniformly near the given parameter. For $d\ge4$ use
$k\le d$ and $-g\ge(h-D/h)d-1$, with the varying parameters.
The coefficient $h-D/h$ stays strictly above $1/4$.
The limiting parameters are therefore finite and positive.

Now use the exact $h$ and the limiting monic polynomials.
We have $d\ge T$, $g<0$, $r\le-k/g$ and
$b=d(w+1)g-(d-T)v<0$. The [interlacing inequality](thm-seven.md#interlacing-supplies-one-more-inequality)
passes to the limit as

$$
0\le S\le ar+b .
$$

Hence $a>0$ and $ak-bg\ge0$. By [L-SEVEN-SIGN](lem-seven-sign.md)
this forces $P=Q=p$, $r=-k/g$ and $S=ar+b=0$.
The positive coefficients of $S$ give $I_4=I_5=I_6=0$,
and $I_3+cI_4+I_5=k+gr=0$ gives $I_3=0$.

Again $E(-p)=0$ by interlacing before passage to the limit.
Equality in $S\le ar+b$ gives
$E_0+E_1-wE_2+vE_3=0$. On cubics divisible by $u+p$,
this functional kills $G=(u+p)^2$ and $uG$ but takes
the nonzero value $p-w$ on $u(u+p)$. Thus
$E=(Bu+C)G$. Now $I_3=I_4=0$ give the unique $B,C$ from
[the equality construction](thm-seven.md#the-equality-construction),
since $v>0$.

Finally $z_0,\ldots,z_6$ and $y_3,\ldots,y_6$ vanish by
the zero slacks. Also $y_0=x_0>0$. If $y_7>0$, its
quasi-stable factorization would give $y_5>0$. Indeed two
degrees can be dropped from the leading product by taking
the constant of one quadratic or those of two linear factors,
all positive. This contradicts $y_5=0$. Hence $\deg y\le2$,
and the zero coefficients of $z$ through degree two determine
$y$. This completes the uniqueness proof, including possible
degree losses before normalization.
