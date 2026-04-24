# Validation Strategy

Use this reference to decide how much evidence is enough for the implemented scope.

## Verification Ladder

Choose the lowest rung that proves the current implementation, then climb as needed:

1. Syntax or import check.
2. Unit tests for helpers, formulas, and data transforms.
3. Paper-derived golden examples or known-answer tests.
4. Integration test through the repository's public API.
5. Minimal smoke run for training, inference, or evaluation.
6. Full benchmark reproduction with matching dataset, metric, and protocol.

Do not skip lower rungs when they are cheap.

## Paper-Derived Checks

Look for verification material in:

- Algorithm boxes and worked examples.
- Official supplementary code, data, pretrained weights, or test vectors linked by the paper.
- Tables with intermediate values.
- Stated invariants, constraints, or conservation rules.
- Figures that imply shape or monotonic behavior.
- Ablation descriptions that isolate one component.
- Appendix details and supplemental pseudo-code.

Turn these into focused tests before relying on broad end-to-end runs.

## When Full Reproduction Is Impossible

Full reproduction may be blocked by missing data, compute, checkpoints, proprietary tools, or omitted details. In that case:

- Verify the implemented method on synthetic or toy inputs.
- State which paper claims were not tested.
- Explain which missing artifact would be needed to test them.
- Avoid benchmark language such as "reproduces the result" unless the benchmark was actually run.

## Final Report

Report:

- Commands run and whether they passed.
- Paper sections or claims covered by tests.
- Known deviations from the paper.
- Assumptions that affect correctness or comparability.
- Next experiments needed for stronger evidence.
