# The Belgian chocolate problem

How much instability can a stable, minimum-phase controller handle when its order is capped at $n$? For the plant

$$
P_\delta(s)=\frac{s^2-1}{s^2-2\delta s+1},\qquad 0<\delta<1,
$$

we study the supremum $\delta_n^*$ of feasible parameters over proper real rational controllers of order at most $n$.

**[Research map](main.md)** · [Problem and conventions](research/def-stabilization.md) · [Annotated bibliography](docs/REFERENCES.md)

## First question

Is $\delta_6^*$ the largest real root $d\approx0.962973955961027$ of $16d^6-16d^4+1=0$?

The [published construction](research/con-order-six.md) gives $\delta_6^*\ge d$. The [matching upper bound](research/main-six.md) must cover every allowed numerator and denominator. The [unrestricted threshold](research/main-asymptotic.md) is about $0.987237027$ and answers a different question.

## Research directions

- [Algebraic configurations](research/main-structure.md) · Which root patterns can realize a fixed-order supremum in the closure?
- [Order six](research/main-six.md) · Can a different root pattern improve on the known construction?
- [Order versus accuracy](research/main-asymptotic.md) · How fast does $\delta_n^*$ approach the unrestricted threshold?

See [AGENTS.md](AGENTS.md) for the research workflow and [the running guide](docs/RUNNING.md) for reproducible checks.

```sh
python3 run.py check
```
