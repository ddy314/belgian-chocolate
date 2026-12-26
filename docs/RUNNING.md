# Verification guide

[Research map](../main.md) · [Workflow](../AGENTS.md)

Run from the repository root with Python 3.10 or later. All checks use the standard library and require no network access.

| Command | Coverage |
|---|---|
| `python3 run.py check` | Run both checks below. |
| `python3 run.py map` | Check the [map](../scripts/check_map.py), local Markdown links, simple heading anchors, topic sections, four-field headers, direct dependency links, unique IDs and acyclicity. |
| `python3 run.py six` | Check the [root brackets and polynomial identity](../scripts/check_six.py) from [C-SIX](../research/con-order-six.md). |

A successful run prints `PASS research map` with file counts and `PASS order six: root isolation and boundary identity`. A failed check exits with a nonzero status. The map checker covers the repository's inline relative link convention. It reads the metadata format specified in [AGENTS.md](../AGENTS.md).

## Scope of the arithmetic check

Exact rational comparisons enclose $d$ between 0.962973955961026 and 0.962973955961028. The script checks the derivative sign conditions used to select the roots. It verifies two symbolic identities using integer evaluations at $d=0,\ldots,6$ with $A=2d^2-1$. Each coefficient has degree at most three in $A$ and hence at most six in $d$. Seven exact evaluations determine each coefficient.

The strict perturbation is justified analytically in [C-SIX](../research/con-order-six.md). The arithmetic check covers the known lower-bound construction. The [upper bound](../research/conj-six.md) is a separate research question.

Keep generated files in `build/`. For a new check, document the command, exact input domain, expected output, exclusions and the statement it supports.
