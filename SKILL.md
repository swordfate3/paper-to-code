---
name: paper-to-code
description: Read PDF research papers and turn them into verified code implementations. Use when the user asks to implement, reproduce, port, prototype, or analyze code from a paper; when given a PDF and asked to code the method; or for requests like "read this paper and code it", "reproduce this method", "implement the algorithm from this PDF", or "turn this paper into code".
---

# Paper To Code

Use this skill to turn a research paper PDF into a traceable, tested code implementation in the current repository.

## Core Workflow

1. Locate the paper PDF and the target codebase. If either is ambiguous, ask for the missing path.
2. Inspect the repository before designing changes. Identify language, framework, tests, entry points, and coding conventions.
3. Extract paper text with the strongest available PDF workflow. Prefer an installed `pdf` skill, `pdf-extract`, or `pdftotext` for robust text/layout extraction; use `scripts/extract_pdf_text.py` only as a local fallback for simple text PDFs. If extraction fails because the PDF is scanned or image-only, report the blocker and use an OCR/PDF workflow if one is available.
4. Read for implementation, not summary. Capture the task, method, formulas, algorithm boxes, assumptions, inputs, outputs, metrics, and experimental setup.
5. Create a paper-to-code map before editing: paper concept -> module/function/data structure/test/check.
6. Implement the smallest coherent version that can be verified. Keep changes aligned with the existing repository.
7. Add focused tests, examples, or sanity checks from paper-derived behavior.
8. Run verification, debug failures, and iterate until the implemented scope is supported by evidence.
9. Report what was implemented, what was verified, assumptions made, and which paper claims remain unreproduced.

## Use The Bundled Resources

- Prefer external PDF extraction capabilities when available:
  - Use a dedicated `pdf` skill for scanned PDFs, OCR, table extraction, image extraction, forms, or any layout-sensitive paper.
  - Use `pdf-extract "<paper.pdf>"` or `pdftotext -layout "<paper.pdf>" "<paper.txt>"` when those commands are installed and plain text is enough.
  - Use `scripts/extract_pdf_text.py <paper.pdf> -o <paper.md>` as the bundled fallback when no stronger extractor is available.
- Read `references/reproduction-workflow.md` when planning how to convert paper content into an implementation map.
- Read `references/implementation-checklist.md` before editing code, especially when choosing module boundaries or translating formulas.
- Read `references/validation-strategy.md` before deciding which tests, examples, or smoke runs prove the implementation.

Load only the reference files needed for the current paper and task.

## PDF Extraction Strategy

For research papers, extraction quality affects implementation quality. Choose the extraction path in this order:

1. If another PDF skill is installed and the PDF may contain scans, complex tables, figures, equations, or layout-sensitive pseudo-code, invoke that PDF skill first.
2. If `pdf-extract` is available, use it for LLM-ready text extraction.
3. If Poppler is available, use `pdftotext -layout` to preserve rough reading order.
4. If none of the above is available, run the bundled fallback script.

Keep the extracted text as an intermediate artifact when it helps trace paper sections back to code decisions. If formulas, tables, or algorithm boxes look corrupted, revisit the PDF with a stronger extractor before implementing from damaged text.

## Implementation Rules

- Prefer the target repository's existing stack, architecture, naming, and test style.
- If the paper and repository do not constrain the language or framework, choose a simple common stack and state the choice.
- Separate required method implementation from optional experiment reproduction.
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
