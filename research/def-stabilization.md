---
id: D-STABILIZATION
status: proved
statement: "For 0<δ<1 let aδ=s²−2δs+1 and b=s²−1. F_n consists of δ with nonzero real x,y, deg y≤deg x≤n, such that x,y,z=aδx+by are strictly Hurwitz. Write δ_n*=sup F_n for n≥1 and δ*=sup_n δ_n*. Quasi-stability allows roots on the imaginary axis."
requires: []
---

# Polynomial conventions

[Research map](../main.md) · [Blondel](../docs/REFERENCES.md#blondel) · [Charles and Boston](../docs/REFERENCES.md#cb)

Use the polynomial formulation of the generalized Belgian chocolate problem. The plant is $b/a_\delta$ and the controller is $y/x$ under negative feedback. The sign of $b$ fixes the sign in

$$
z(s)=(s^2-2\delta s+1)x(s)+(s^2-1)y(s).
$$

A strictly Hurwitz polynomial has every root in the open left half-plane. A nonzero constant qualifies. For a quasi-stable polynomial the closed left half-plane suffices. Quasi-admissibility uses the same degree constraint with all three polynomials quasi-stable. A passage to strict feasibility needs an argument preserving the degree cap.

## Scope of the degree bound

- The integer $n\ge1$ caps the denominator degree. Properness allows equality of the numerator and denominator degrees. Strict properness imposes an extra restriction.
- Record actual degrees before and after any cancellation or limiting operation. The polynomial condition alone does not impose $\deg z=\deg x+2$. State any separate well-posedness assumption.
- Multiplying $x,y,z$ by one nonzero real scalar preserves the identity and every root. One may normalize $x(1)=1$. Then $z(1)=2(1-\delta)>0$. The sign of $y(1)$ still requires attention.
- A result for one numerator degree, including degree zero, applies to that subclass. A universal upper bound must cover all admissible pairs of degrees or give a reduction.

Since $F_n\subseteq F_{n+1}$, the sequence $\delta_n^*$ is nondecreasing and converges to $\delta^*$. The supremum alone does not imply feasibility at the endpoint.
