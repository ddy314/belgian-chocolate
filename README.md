# The Belgian chocolate problem

How much instability can a stable, minimum-phase controller handle
when its order is capped at $n$? For the plant

$$
P_\delta(s)=\frac{s^2-1}{s^2-2\delta s+1},\qquad 0<\delta<1,
$$

we study the supremum $\delta_n^*$ of feasible parameters over proper
real rational controllers of order at most $n$.

**[Research map](main.md)** · [Problem and conventions](research/def-stabilization.md) · [Thresholds and witnesses](research/index-thresholds.md) · [Annotated bibliography](docs/REFERENCES.md)

## Charles–Boston configurations

The [even-cap theorem](research/conj-configuration.md) proves that
the Charles–Boston factor family attains the supremum in the
quasi-stable class for every even cap. The proof also
[classifies all limiting triples](research/thm-lift-equality.md)
up to scaling and reversal. Start with the
[proof guide](research/main-structure.md).

The §5 root restriction [fails at odd caps including three, five
and seven](research/fail-odd-display.md). The [all-caps correction](research/thm-all-caps.md)
allows at most $n$ strictly left-half-plane roots in total.
Whenever an odd cap improves on the previous even one, **every**
optimum has [exactly $n$ such roots](research/thm-odd-structure.md).
A determinant and its partial derivatives specify the candidates.
There is also a [linear test](research/thm-odd-lift.md) for
recovering an odd-cap triple from a segment map.

## Quantitative results

- [Order six](research/conj-six.md) has threshold
  $d\approx0.962973955961027$, the largest real root of
  $16d^6-16d^4+1=0$. Three coefficient inequalities and a quadratic
  discriminant give the upper bound.
- [Finite trees](research/thm-tree.md) encode all even-order optima.
  A [polygon rule](research/thm-tree-factors.md) reads off the ordered
  factors and resolves a [discrepancy at order twenty](research/fail-twenty-row.md).
- [New witnesses](research/con-improvements.md) improve the reported
  bounds at twelve and twenty. The separate
  [computer-assisted comparison](research/thm-even-twenty.md)
  identifies the unique maximizing tree at each even cap through
  twenty, giving $0.9808727246213234<\delta_{20}^*<0.9808727246213235$.
- At any fixed even cap, every tree gives a
  [strict local maximum](research/thm-linear-stability.md).
  For $x(1)=1$ the coefficient distance to the set of global
  extremizers is bounded above and below by positive constants
  times $\delta_n^*-\delta$.
- [Order versus accuracy](research/goal-rate.md) gives
  $\delta^*-\delta_n^*=\Theta(1/n)$, where the
  [unrestricted threshold](research/thm-global.md) is about $0.987237027$.

See [AGENTS.md](AGENTS.md) for the workflow and
[the running guide](docs/RUNNING.md) for the scope of the checks.
The general classification and the rate proof are independent
of the finite computations for particular winning trees.

~~~sh
python3 run.py check
~~~
