---
id: L-MOVING
status: proved
statement: "At any positive primitive odd maximum of order n=2m+1≥9, each run of the parity pencil has exactly one moving root. Only z vanishes at zero and only y loses degree. With p,q,r runs of colors H,K,L, the strict degrees of x,y,z are 2p+1,2q−2,2r−2 respectively."
requires: [T-ODD-STRUCTURE, L-PENCIL, L-PENCIL-CANCEL, L-SUPERLEVEL, L-ODD-PART]
---

# One moving root per vertex

[Structure](main-structure.md) · [T-ODD-STRUCTURE](thm-odd-structure.md) · [L-PENCIL](lem-parity-pencil.md) · [L-PENCIL-CANCEL](lem-pencil-cancellation.md) · [L-SUPERLEVEL](lem-superlevel-tree.md) · [L-ODD-PART](lem-odd-part.md)

Let $n=2m+1\ge9$, $d=m+2$. Orient a primitive relaxed maximum
positively. Use $\eta$ for the parameter of the
[parity pencil](lem-parity-pencil.md). For $0<\eta<1$ the map
has full degree, by the preceding even bound if there is an
improvement and by [L-PENCIL-CANCEL](lem-pencil-cancellation.md)
in a tie. Thus throughout this open interval there is a common
run list by [L-SUPERLEVEL](lem-superlevel-tree.md). Use colors
$H,K,L$ for labels $1,0,\infty$, respectively. In **increasing**
$t$ order the first run is $L$ and the last $K$.

## The two ends

By [T-ODD-STRUCTURE](thm-odd-structure.md) exactly one polynomial
vanishes at zero and one loses degree, both to odd orders.
A zero at the origin gives a mark at $-1$ in the even row of
the pencil, the limit $\eta\uparrow1$. The first run forces it
to be in $L$. Indeed if a different list had a mark there then
$L$ must have one too by the limiting order, whereas only one
polynomial vanishes at zero. The same argument using the odd
row at $\eta\downarrow0$ shows that the degree loss is in $K$,
at $1$. This argument uses the unreduced rows at the two ends.

Write

$$
x=D_x(u)X(s),\qquad y=D_y(u)Y(s),\qquad
z=sD_z(u)Z(s),\qquad u=s^2,
$$

with the $D_i$ monic and the strict factors $X,Y,Z$ positive
at zero. Only $D_z$ may have roots at zero. The strict degrees
are odd, even, even respectively. Write them provisionally
as $2p+1,2q-2,2r-2$. They sum to $n$ by the sharp odd count,
so $p+q+r=d$.

## The moving roots

At $s=i\omega$ with $\omega>0$ define continuous arguments
starting at zero for strictly stable factors. Put
$\theta=\arg a_\delta(-i\omega)$ and

$$
\psi_x=\arg X,\qquad
\psi_y=\theta+\arg Y,\qquad
\psi_z=\pi/2+\theta+\arg Z.
$$

The variable $t=(\omega^2-1)/(\omega^2+1)$ increases from
$-1$ to $1$. The phases are strictly increasing by the
[parity argument](lem-odd-part.md#a-parity-fact). They start
at $0,0,\pi/2$ and end at $(p+1/2)\pi,q\pi,(r+1/2)\pi$.
After removing $D_i$, the equation for a moving root is

$$
\psi_i(\omega)+\arctan\frac{\eta\omega}{1-\eta}=j\pi.
$$

This follows by taking the odd part after multiplication by
$(1-\eta)+\eta s$. The integers are $1\le j\le p,q,r$,
respectively. Each root is simple in the remaining factor
and moves strictly to the left as $\eta$ increases. Its range
in phase is $((j-1/2)\pi,j\pi)$. All other marks are fixed
by the factors $D_i$ or the missing degrees at $1$. Indeed
the only possible changes in the end orders of a projected
entry occur at $\eta=0,1$, since the two rows have nonnegative
coefficients.

## Counting the signs in a run

Choose an interior parameter where no moving root meets a fixed
one, excluding only finitely many parameters by strict motion.
Let $N$ be the number of distinct real marks. There are exactly
$d$ moving marks and $N-d$ distinct fixed ones. Put

$$
V=\frac{\partial_\eta f_\eta}{f_\eta'} .
$$

At a mark $a$ this quotient extends with value $-a'(\eta)$.
Use a local value coordinate vanishing at the mark and
differentiate its factorization by $(t-a)^{j_a}$ to see this.
Thus $V$ vanishes on fixed marks and is positive on moving marks.
It vanishes also at $\pm i\alpha$ and grows at most linearly
at infinity. By [the remaining critical count](lem-superlevel-tree.md#every-remaining-critical-point-is-real)
its possible finite poles are the $N-d+1$ simple critical points
outside the fibers. Let $C$ be their monic product. Then

$$
V(t)=\frac{(t^2+\alpha^2)W(t)}{C(t)},\qquad
\deg W\le N-d.
$$

Since $V$ is nonzero, the roots of $W$ are precisely the fixed
marks, each simple. If two consecutive moving marks in a run
had $k$ fixed marks between them, $W$ would change sign $k$
times and $C$ exactly $k+1$ times. This contradicts positivity
at both moving marks. Thus each of the $d$ runs has one moving
root. The counts $p,q,r$ are therefore the numbers of runs
of the respective colors.

The indices of the moving roots within their own color keep
their order. At a collision with a fixed root in the same run
the count with multiplicity still leaves exactly one moving
entry there. Passage between runs would require a cancellation.
In particular a run of total multiplicity $j_v$ has exactly
$j_v-1$ fixed entries, counted with repetition.
