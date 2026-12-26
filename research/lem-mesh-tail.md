---
id: L-MESH-TAIL
status: proved
statement: "For ρ,t>0 with ρ/t≥2 a Farey partition with at most 7ρ/t leaves can be chosen so that in every refinement the sum of squared lengths of intervals longer than Lt is at most 12t/(ρ²L), for every L>0."
requires: [D-BALANCE, L-FAREY-MESH]
---

# Controlling exceptional long leaves

[Order and accuracy](main-asymptotic.md) · [D-BALANCE](def-balance.md) · [L-FAREY-MESH](lem-farey-mesh.md)

Use the [unweighted construction](lem-farey-mesh.md#quadratic-cost-without-weights)
with $A=\rho/t\ge2$. Split a node of denominators $q,r$ if

$$
qr(q+r)^2\le A^2 .
$$

For $q\le r$ the number of splits with $r\le\sqrt A$ is at most
$A$. Above that range sum the upper bounds $A^2/r^3$ for $q$.
Their sum is at most $A^2/(2\lfloor\sqrt A\rfloor^2)\le2A$.
Thus there are at most $6A$ splits and $7A$ leaves.

Fix $q$. Among the leaves with $r>q$ there are at most $q$ choices
of $r$, since for each residue modulo $q$ the pairs obtained by
increasing $r$ by $q$ form an ancestor chain. The root has split.
A leaf with $r>q$ satisfies $4qr^3>A^2$. If it has length
$1/(qr)>Lt$, then

$$
r>(A^2/(4q))^{1/3},\qquad
q<\frac{2\sqrt A}{(\rho L)^{3/2}} .
$$

Summing the squares over both orders of the denominators gives
at most

$$
\frac{2\cdot4^{2/3}}{A^{4/3}}
\sum_{q<2\sqrt A/(\rho L)^{3/2}}q^{-1/3}
\le\frac{12}{A\rho L}=\frac{12t}{\rho^2 L}.
$$

The estimate survives refinement because descendants have no
greater length and the sum of their squares cannot increase.
In particular the total squared length is at most
$(L+12/(\rho^2 L))t$. The partition requires no control of the
largest leaf by a fixed multiple of $t$.
