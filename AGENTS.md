# Research workflow

This repository studies fixed-order stabilization in the Belgian chocolate problem. Work on one precise mathematical target at a time. Write repository prose, mathematics, headings, code comments, docstrings, program messages, manuscripts and PR descriptions in English. Preserve proper names, source titles and notation.

## Read the smallest sufficient context

1. Start at [main.md](main.md) and select one `research/main-*.md`. Read **Current Result** and **Next Steps** first.
2. Inspect the four-field headers of the nodes you need. Match the degree cap, numerator class, sign conventions, root domain, quantifiers and endpoint conditions to the current instance.
3. Use established statements directly under their hypotheses. Read a full proof when revising it, resolving a concrete contradiction, following a changed premise or conducting a dedicated review.
4. Identify the first missing implication and how a proposed result would change the original target. Cite the owning node by ID and link. Consult [the bibliography](docs/REFERENCES.md) when source scope matters. Check recent literature before claiming novelty.
5. After a partial result, state exactly which parameter range or structural case it removes and what remains. Record a failed implication when its counterexample will prevent repeated work.

## Files and links

- Keep independently reusable statements flat in `research/`. Use short semantic names such as `def-stabilization.md`, `con-order-six.md`, `lem-*.md`, `thm-*.md`, `calc-*.md` and `fail-*.md`. A statement has one owner and may serve several topics. Keep IDs and filenames stable across routes.
- Split at mathematical boundaries. Keep the hypotheses, proof, scope and provenance of each result together. Put links to direct prerequisites near the top. Link to applications, alternate routes and corrections in the body. Use relative Markdown links.
- The root map separates targets. Each topic map contains **Target**, **Current Result**, **Proof Routes**, **Obstructions**, **Next Steps**, in that order. End with the next missing mathematical step. Collect long tables and directories in `index-*.md`.
- Maintain references in [docs/REFERENCES.md](docs/REFERENCES.md) with a persistent link, source version, theorem or section, and the exact scope used. Keep manuscripts under `papers/` and formal developments under `formal/` when those artifacts exist.

## Four-field interface

Every formal node begins at byte zero with these four YAML fields in order. Example from [Q-SIX](research/conj-six.md).

```yaml
---
id: Q-SIX
status: conjectured
statement: "Under D-STABILIZATION, δ₆* equals the largest real root d of 16d⁶−16d⁴+1=0. Equivalently, given C-SIX, every δ in F₆ satisfies δ≤d."
requires: [D-STABILIZATION, C-SIX]
---
```

Use a permanent unique ID. Quote the statement as one JSON-compatible YAML string on a single line. Define symbols in the statement or link the definition as a direct prerequisite. Use an inline list of prerequisite IDs, or `[]`. Keep dependencies acyclic. Topic maps, indexes, guides and drafts are outside this schema.

| Status | Use |
|---|---|
| `proved` | Use under the stated hypotheses. Includes definitions, sourced theorems with precise attribution and proved conditional implications. Verify the antecedent of a conditional result. |
| `computer-assisted` | Use within the proved mathematical reduction and certified computational domain. Preserve this status downstream if the calculation is essential. |
| `conjectured` | Explicit unproved assertion. Mark every use as conditional. |
| `blocked` | An unresolved implication with a named obstruction. Record the strongest established partial result. |
| `refuted` | The literal statement is false. Give the witness and its scope. |
| `draft` | Tentative reasoning or incomplete checks. |

Assign status to the literal claim. A proved counterexample can live in a `fail-*` node with status `proved`. An independent replay of an analytic argument leaves its analytic status intact. If a gap appears, isolate the affected statement and update its dependents and maps. Retain valid special cases.

## Mathematical scope

- Use [D-STABILIZATION](research/def-stabilization.md). Distinguish an order cap from an exact degree and a constant numerator from an arbitrary proper numerator. Track both signs of the gain, degree loss, cancellations, vanishing coefficients and roots at infinity under substitutions.
- Strict stability, quasi-stability, existence of a limiting sequence and attainment are separate assertions. Supply a degree-preserving perturbation when using a boundary triple for a lower bound. For an upper bound, cover the entire stated class.
- Record whether a configuration is prescribed, numerically observed, algebraically certified or proved optimal. Check the parity of the factorization. A universal argument needs a justification for restricting the admissible root patterns.
- Distinguish a published theorem, a preprint result and a new local inference. Record exact algebraic numbers by a polynomial and an isolating interval or equivalent unique selector. Use rational enclosures for strict comparisons.

## Research PRs

Use [drafts/](drafts/README.md) for one independent working file per active research PR, `pr-<number>.md` or `pr-<short-topic>.md` until numbered. Include partial arguments, experiments, failed steps and proposed node changes. Keep drafts out of trusted dependencies.

At integration compare the current main branch with overlapping PRs. Check quantifiers and counterexamples, consolidate duplicates and preserve useful variants. Update existing nodes where possible. Integrate validated statements and maps, then retire the integrated draft so Git retains its history. Preserve other contributors' changes.

## Evidence and review

Keep verification programs in `scripts/`, the launcher in [run.py](run.py) and generated artifacts under ignored `build/`. Research nodes link to programs. Programs can support multiple nodes. Document the command, input domain, expected output, verification type and implication in the node or [running guide](docs/RUNNING.md).

Prefer analytical reductions. Distinguish exact certificates, exhaustive checks, sampled searches and interrupted attempts. State the reduction, parameter boxes, symmetries, excluded boundaries and how every remaining case is covered. A failed numerical search leaves the untested domain open.

Before submission, check the mathematical change, hypotheses, statuses, dependency direction, links, English text and commands. Run `python3 run.py check` and relevant new checks. Review the staged diff and run `git diff --cached --check`.
