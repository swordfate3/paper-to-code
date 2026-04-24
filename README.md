# Paper to Code

`paper-to-code` is a Codex skill for turning academic PDF papers into traceable, tested code implementations.

It guides an agent through the full loop:

1. Extract the paper with the best available PDF/OCR workflow.
2. Read the paper as an implementation spec.
3. Map paper concepts to modules, functions, data structures, tests, and checks.
4. Implement the smallest verifiable version in the target repository.
5. Report verified scope, assumptions, deviations, and remaining reproduction work.

## Install With npx

After this repository is pushed to GitHub or another supported skill source, install it with:

```bash
npx skills add <owner>/paper-to-code@paper-to-code
```

For example, if the repository is published as `yourname/paper-to-code`:

```bash
npx skills add yourname/paper-to-code@paper-to-code
```

Then invoke it with:

```text
Use $paper-to-code to read this research paper PDF, implement the method in the current repository, and verify the result.
```

## Local Development Install

When developing locally, use the repository directly as a skill folder or copy it into your Codex skills directory:

```bash
cp -R /home/fate/gitproject/paper-to-code "${CODEX_HOME:-$HOME/.codex}/skills/paper-to-code"
```

## PDF Extraction Strategy

The skill does not assume one extractor is always best. It routes PDF intake by task:

1. `mineru-doc-to-md` for research papers and scanned documents that should become Markdown.
2. `pdf-ocr-layout` for complex tables, charts, figures, and layout-sensitive reasoning.
3. `pdf` for general PDF operations and extraction.
4. `pdf-extract` or `pdftotext -layout` for simple born-digital PDFs.
5. `scripts/extract_pdf_text.py` as the bundled fallback.

See [references/pdf-extraction-routing.md](references/pdf-extraction-routing.md) for the full routing table.

## Project Layout

```text
paper-to-code/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── implementation-checklist.md
│   ├── pdf-extraction-routing.md
│   ├── reproduction-workflow.md
│   └── validation-strategy.md
├── scripts/
│   └── extract_pdf_text.py
└── tests/
    └── test_extract_pdf_text.py
```

## Validate

Run the skill validator:

```bash
python /home/fate/.codex/skills/.system/skill-creator/scripts/quick_validate.py /home/fate/gitproject/paper-to-code
```

Run the script tests:

```bash
python -m unittest tests.test_extract_pdf_text -v
```

Check the PDF fallback helper:

```bash
scripts/extract_pdf_text.py --help
```

## Notes

This skill is not a promise of one-command benchmark reproduction. It is a disciplined workflow for converting a paper into code with explicit assumptions and verification evidence.
