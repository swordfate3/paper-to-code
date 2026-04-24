---
name: paper-to-code
description: "Use when turning academic or research PDF papers into code: implementing, reproducing, porting, prototyping, or analyzing methods from a paper; when the user provides a PDF and asks to code, reproduce, implement an algorithm, or convert the paper to code."
---

# Paper To Code

Use this skill to turn a research paper PDF into a traceable, tested code implementation in the current repository.

## Core Workflow

1. Locate the paper PDF and the target codebase. If either is ambiguous, ask for the missing path.
2. Inspect the repository before designing changes. Identify language, framework, tests, entry points, and coding conventions.
3. Extract paper content before interpreting the method. Read `references/pdf-extraction-routing.md` and choose the best available PDF/OCR path for this paper; use `scripts/extract_pdf_text.py` only as the final fallback for simple text PDFs.
4. Read for implementation, not summary. Capture the task, method, formulas, algorithm boxes, assumptions, inputs, outputs, metrics, experimental setup, and any supplementary code or data links.
5. Create a paper-to-code map before editing: paper concept -> module/function/data structure/test/check.
6. Implement the smallest coherent version that can be verified. Keep changes aligned with the existing repository.
7. Add focused tests, examples, or sanity checks from paper-derived behavior.
8. Run verification, debug failures, and iterate until the implemented scope is supported by evidence.
9. Report what was implemented, what was verified, assumptions made, and which paper claims remain unreproduced.

## Use The Bundled Resources

- Read `references/pdf-extraction-routing.md` before extracting or OCRing the paper.
- Read `references/reproduction-workflow.md` when planning how to convert paper content into an implementation map.
- Read `references/implementation-checklist.md` before editing code, especially when choosing module boundaries or translating formulas.
- Read `references/validation-strategy.md` before deciding which tests, examples, or smoke runs prove the implementation.
- Use `scripts/extract_pdf_text.py <paper.pdf> -o <paper.md>` only when no stronger installed PDF/OCR workflow is available.

Load only the reference files needed for the current paper and task.

## PDF Extraction Strategy

Extraction quality affects implementation quality. Do not implement from damaged text, corrupted formulas, broken tables, or missing algorithm boxes. Re-extract with a stronger path before coding when the method depends on those elements.

## Implementation Rules

- Prefer the target repository's existing stack, architecture, naming, and test style.
- If the paper and repository do not constrain the language or framework, choose a simple common stack and state the choice.
- Separate required method implementation from optional experiment reproduction.
- If the paper provides supplementary code or data, use it to clarify interfaces, constants, validation vectors, and expected outputs; do not blindly copy it unless the user asks for a port.
- Keep formulas close to their tests. Include shape, unit, indexing, and numerical convention checks where relevant.
- Track assumptions for missing datasets, omitted hyperparameters, ambiguous notation, unavailable checkpoints, and proprietary dependencies.
- Avoid creating a standalone project when the user asked to modify an existing repository.

## Verification Rules

- Start with paper-derived unit tests for formulas, helper functions, invariants, or toy examples.
- Use golden values, tables, pseudo-code examples, ablations, or stated edge cases from the paper when available.
- For ML or experiment-heavy papers, prefer a minimal smoke run over an expensive full reproduction unless the user asks for the full run.
- When full benchmark reproduction is impossible, verify the implemented algorithm and clearly report the missing data, compute, or environment.
- Do not claim a paper result is reproduced unless the same metric, dataset, and evaluation protocol were run.

## Completion Report

End with:

- Implemented scope mapped back to the paper.
- Verification commands and outcomes.
- Assumptions and deviations from the paper.
- Remaining work needed for full reproduction.
