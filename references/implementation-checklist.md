# Implementation Checklist

Use this reference before editing code from a paper-derived implementation plan.

## Repository Fit

- Identify existing modules that match the paper's domain.
- Follow local naming, formatting, dependency, and testing patterns.
- Choose the smallest public API that can express the method.
- Keep paper-specific code near related tests or examples.
- Avoid unrelated refactors unless they remove a direct integration blocker.

## Algorithm Translation

- Translate formulas into named helper functions with clear input and output shapes.
- Preserve indexing conventions and document any conversion from paper notation to code.
- Check boundary conditions: empty input, one-element input, extreme values, invalid dimensions, and numerical stability.
- Prefer deterministic implementations before adding performance optimizations.
- Keep randomness explicit through seeds or injected generators.

## Data And Configuration

- Define expected input schema, tensor shape, file format, or config keys.
- Separate paper defaults from repository defaults.
- Add sample configs only when they are needed to run or test the method.
- Do not silently download large datasets or checkpoints.
- Surface missing data as a documented limitation.

## Python And ML Notes

- Match the repository's framework before adding PyTorch, JAX, TensorFlow, NumPy, or scikit-learn.
- Test tensor shapes, dtype expectations, masking rules, and device movement.
- Use tiny synthetic data for smoke tests.
- Avoid long training runs unless the user asks for full reproduction.
- Report when metrics are implementation sanity checks rather than paper benchmark reproduction.

## Algorithm And Cryptography Notes

- Convert pseudo-code into small deterministic functions.
- Add known-answer tests when the paper provides examples, vectors, tables, or intermediate states.
- Track bit numbering, byte order, modular arithmetic, finite-field definitions, and round indexing.
- Test invariants and edge cases even when no full vector is available.
- Avoid claiming security or complexity results beyond what was actually checked.
