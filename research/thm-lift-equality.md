---
id: T-LIFT-EQUALITY
status: proved
statement: "Every relaxed maximum at even cap 2m is, after normalization and possibly reversal at that cap, exactly x=aδ(−s)H(s²), y=K(s²), z=L(s²) from a positive maximizing segment map, with H,L monic, deg H=m−1, deg K≤m−1, deg L=m+1, H(0)K(0)>0 and L(0)=0. In particular δ₂ₘ₋₁*<δ₂ₘ*."
requires: [D-STABILIZATION, L-CLOSURE, L-ODD-PART, D-FIBERS, T-SEGMENT-MAX]
---

# Recovering all the equality cases

[Structure](main-structure.md) · [D-STABILIZATION](def-stabilization.md) · [L-CLOSURE](lem-closure.md) · [L-ODD-PART](lem-odd-part.md) · [D-FIBERS](def-three-fibers.md) · [T-SEGMENT-MAX](thm-segment-max.md)

The odd-part projection alone produces one extremal triple of the
required form. To recover the **input** triple we must also control
its even parts.

## The discarded parts

Orient a relaxed maximum by [reversal](lem-closure.md#reversal) and
scaling so that $x,y,z$ have nonnegative coefficients. For
$u=s^2$ and $a^+=a_\delta(-s)$ write

$$
x=H_e+sH,\qquad a^+y=K_e+sK,\qquad a^+z=L_e+sL.
$$

The two rows satisfy

$$
L=QH+(u-1)K,\qquad L_e=QH_e+(u-1)K_e.
$$

The map $f=(u-1)K/L$ in $t=(u+1)/(u-1)$ is maximal. By
[T-SEGMENT-MAX](thm-segment-max.md) its degree is $m+1$.
Thus there was no cancellation in [D-FIBERS](def-three-fibers.md).
The endpoint conditions give

$$
\deg H=m-1,\qquad \deg K\le m-1,\qquad \deg L=m+1,\qquad
H(0)K(0)>0,\quad L(0)=0,
$$

and $H,L$ have equal leading coefficients.

Put $h=H_e/H$, $k=K_e/K$, $l=L_e/L$, as rational functions of $t$.
By the [parity fact](lem-odd-part.md#a-parity-fact) these ratios
have at most simple poles, including at $t=1$ (where $u=\infty$).
They are regular at $t=-1$ (where $u=0$) and at $t=\infty$
(where $u=1$). The two rows imply

$$
l=(1-f)h+fk.
$$

## A rational function with too many zeros

With derivative in $t$, consider

$$
V=\frac{f(k-l)}{f'}=\frac{(1-f)(l-h)}{f'}.
$$

- At every finite zero or pole of $f$, the ratio $f/f'$ has a
  simple zero. The first expression is regular there. At $t=-1$
  it even vanishes, since $k,l$ are regular.
- At each finite one-point, $(1-f)/f'$ has a simple zero. The
  second expression is regular there and vanishes at both
  $\pm i\alpha$ since $h,l$ have no nonreal poles.
- Away from those fibers the ratios have no poles. Indeed any
  finite root of $H,K,L$ gives a fiber point, and $t=1$ is already
  marked. The only possible remaining finite pole of $V$ is the
  simple critical point $c>1$ from [T-SEGMENT-MAX](thm-segment-max.md).
- At infinity $f/f'=O(t)$, so $V=O(t)$.

Consequently $(t-c)V$ is a polynomial of degree at most two with
three distinct zeros $-1,i\alpha,-i\alpha$. It vanishes identically.

## Reconstruction

It follows that $h=k=l$. In $u$ their common value is a polynomial
since $H,K,L$ have no common root. It is affine by the parity fact,
say $r(u)$. Thus

$$
(x,a^+y,a^+z)=(s+r(s^2))(H,K,L).
$$

The nonreal roots of $a^+$ are strictly in the left half-plane,
whereas $K(s^2)$ has only imaginary roots. Therefore $a^+$ divides
$s+r(s^2)$. Comparing degrees and the coefficient of $s$ gives
$s+r(s^2)=a^+/(2\delta)$. A common scaling now gives the claimed
triple, with $H,L$ monic.

The oriented denominator has both degree $2m$ and nonzero constant
term. These properties survive reversal at degree $2m$. If cap
$2m-1$ had the same threshold, its [relaxed maximum](lem-closure.md)
would violate the degree conclusion at cap $2m$. This proves the
strict inequality. In particular, by compactness, every normalized
extremizing sequence at the even cap has only the described triples
and their reversals as possible accumulation points.
