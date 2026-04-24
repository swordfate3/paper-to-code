# Reproduction Workflow

Use this reference when converting a paper into an implementation plan.

## Reading Passes

Before reading, extract the paper with the strongest available PDF path. Prefer a dedicated PDF skill for scanned documents, tables, figures, and layout-sensitive algorithm boxes. Use the bundled script only as a fallback for simple text PDFs.

Read the paper in passes:

1. Scope pass: identify the task, claimed contribution, inputs, outputs, and target domain.
2. Method pass: extract formulas, algorithm boxes, architecture diagrams, losses, constraints, and data flow.
3. Experiment pass: capture datasets, metrics, baselines, hyperparameters, preprocessing, and evaluation protocol.
4. Implementation pass: mark every detail that must become code, config, data, tests, or documentation.

Prefer implementation-relevant notes over broad summaries.

## Paper-To-Code Map

Create a map before editing code:

```text
Paper section | Concept | Code target | Test or check | Notes
```

Use it to separate:

- Core method required for a useful implementation.
- Support utilities such as preprocessing, scoring, or visualization.
- Experiment-only pieces such as large training loops or benchmark scripts.
- Unavailable pieces such as closed datasets or missing checkpoints.

Keep the map small enough to guide the next implementation step.

## Assumption Ledger

Record assumptions as soon as they appear:

- Ambiguous notation, indexing, units, or coordinate systems.
- Missing hyperparameters or training details.
- Data formats inferred from examples rather than specified.
- Numerical tolerances chosen for tests.
- Repository integration choices not dictated by the paper.

For each assumption, write the impact and the conservative choice made.

## Scope Control

Start with the smallest verifiable implementation of the paper's method. Add experiment reproduction only after the method can be tested.

Stop and report when:

- The PDF has no extractable text and OCR is unavailable.
- Required datasets, checkpoints, or proprietary dependencies are missing.
- The paper omits details that materially change the algorithm.
- The target repository conflicts with the paper's expected stack.
