# paper-to-code Skill Design

Date: 2026-04-24
Status: Approved for planning

## Purpose

Create a standard Codex skill project named `paper-to-code` in this repository. The skill helps an agent read a PDF research paper, extract the implementation-relevant content, map the paper into code changes, implement those changes in the target repository, and verify the result.

The skill is a disciplined workflow for paper-driven implementation. It should not promise full one-command reproduction of every paper result. It should make assumptions explicit, produce the smallest verifiable implementation first, and iterate from tests or sanity checks.

## Selected Approach

Use a workflow skill with lightweight reusable resources:

```text
paper-to-code/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── scripts/
│   └── extract_pdf_text.py
└── references/
    ├── reproduction-workflow.md
    ├── implementation-checklist.md
    └── validation-strategy.md
```

This balances reliability and flexibility. The main `SKILL.md` stays concise and procedural, while references hold detailed checklists that Codex loads only when needed. The PDF extraction script handles repeatable text extraction without forcing every agent to rewrite parsing code.

## Skill Behavior

The skill should trigger when the user asks Codex to implement, reproduce, port, prototype, or analyze code from a PDF research paper. It should also trigger for requests such as "read this paper and code it", "reproduce this method", "implement the algorithm from this PDF", or "turn this paper into code".

The default code target is general-purpose. The agent should infer language, framework, and implementation style from the current repository and the paper. If the repository and paper do not constrain the choice, the agent may choose a simple, common stack and state the choice.

## Workflow

1. Locate the PDF paper and the target codebase.
2. Inspect the repository before designing code changes.
3. Extract PDF text with the bundled script when possible.
4. If extraction fails or the PDF is scanned, clearly report the limitation and ask for OCR/text or invoke an appropriate PDF/OCR workflow if available.
5. Identify the paper's task, contributions, assumptions, key formulas, algorithms, data requirements, metrics, and experiment setup.
6. Build a paper-to-code mapping: modules, functions, data structures, configs, tests, and validation checks.
7. Implement the smallest coherent version that can be verified.
8. Add focused tests, examples, or sanity checks based on the paper's claims and available data.
9. Run verification and iterate on failures.
10. Report implemented scope, evidence of correctness, assumptions, and remaining gaps.

## Components

### SKILL.md

The main skill file will include:

- YAML frontmatter with `name: paper-to-code` and a trigger-rich description.
- A short decision workflow.
- Instructions for when to use each reference file.
- Instructions for using the PDF extraction script.
- Guardrails for incomplete papers, missing datasets, scanned PDFs, and unverifiable claims.
- Completion criteria for paper-to-code work.

### agents/openai.yaml

The UI metadata file will include:

- `display_name`: `Paper to Code`
- `short_description`: concise user-facing description.
- `default_prompt`: a short prompt that explicitly mentions `$paper-to-code`.

No optional icons or external tool dependencies are required for the first version.

### scripts/extract_pdf_text.py

The script will extract text from one PDF into Markdown or plain text. It should:

- Accept an input PDF path.
- Accept an optional output path.
- Prefer `pypdf` if installed.
- Produce page markers so the agent can cite or revisit sections.
- Exit with useful error messages when dependencies are missing or the PDF cannot be read.

The script should not perform OCR in version one. OCR is a separate dependency-heavy concern and should be handled by another PDF/OCR skill or a future extension.

### references/reproduction-workflow.md

Detailed guidance for reading a paper as an implementation spec:

- Extract claims and scope.
- Separate required implementation from experimental extras.
- Convert formulas and algorithms into implementation steps.
- Track assumptions and unknowns.
- Keep a traceable paper-to-code mapping.

### references/implementation-checklist.md

Checklist for code implementation:

- Repository inspection.
- API and module boundary selection.
- Data shape and numerical convention checks.
- Algorithmic edge cases.
- Config and example script needs.
- Documentation updates when useful.

It should include general guidance plus short subsections for Python/ML and algorithm/cryptography-style papers, without making either the default.

### references/validation-strategy.md

Guidance for verification:

- Unit tests for formulas and helper functions.
- Golden examples from the paper when available.
- Shape, invariant, and property checks.
- Minimal smoke runs for training or experiments.
- How to report partial verification when full reproduction data is unavailable.

## Error Handling

The skill should require the agent to surface blockers early:

- Scanned or image-only PDFs.
- Missing datasets, model checkpoints, benchmarks, or proprietary dependencies.
- Ambiguous formulas or omitted implementation details.
- Mismatch between the paper's expected stack and the target repository.
- Runtime or dependency limitations in the local environment.

For each blocker, the agent should state the impact, make a conservative assumption if possible, and continue only when a useful partial implementation remains feasible.

## Testing And Validation

The project itself should be validated by:

- Running the skill creator `quick_validate.py` script against the generated skill folder.
- Running `scripts/extract_pdf_text.py --help`.
- Testing the extraction script on a small generated or available PDF if a fixture is practical.
- Checking that `SKILL.md` is concise, triggerable, and points to references without duplicating them.

The implemented skill should guide future agents to run repository-specific tests for the code they create.

## Non-Goals

- No full OCR pipeline in version one.
- No guarantee of reproducing paper benchmark numbers without the original data and environment.
- No heavy project generator that ignores the target repository.
- No broad README or auxiliary docs outside the standard skill files.

## Acceptance Criteria

- The repository contains a valid standard skill named `paper-to-code`.
- The skill has `SKILL.md`, `agents/openai.yaml`, `scripts/`, and `references/`.
- The skill validates with `quick_validate.py`.
- The PDF extraction helper has a working help command and clear dependency errors.
- The instructions support a complete agent workflow from PDF reading through implementation and verification.
- The skill keeps detailed reusable guidance in references instead of overloading `SKILL.md`.
