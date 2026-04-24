# Paper to Code Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a valid standard Codex skill project named `paper-to-code` that guides agents from PDF research papers to verified code implementation.

**Architecture:** Use the skill creator initializer to create the standard skill skeleton in the repository root. Keep `SKILL.md` concise and workflow-oriented, move detailed reusable guidance into three focused reference files, and provide one deterministic PDF text extraction helper in `scripts/`.

**Tech Stack:** Markdown skill instructions, YAML UI metadata, Python 3 standard library plus optional `pypdf` for PDF text extraction, Codex skill creator validation scripts.

---

## File Structure

- Create: `SKILL.md` - concise triggerable skill instructions and workflow entry point.
- Create: `agents/openai.yaml` - UI metadata for the skill.
- Create: `scripts/extract_pdf_text.py` - CLI helper that extracts text from PDFs with page markers.
- Create: `references/reproduction-workflow.md` - paper reading and paper-to-code mapping workflow.
- Create: `references/implementation-checklist.md` - implementation checklist with general, Python/ML, and algorithm/cryptography guidance.
- Create: `references/validation-strategy.md` - verification strategy and reporting guidance.
- Create: `tests/test_extract_pdf_text.py` - unit tests for the PDF extraction helper.
- Create: `.gitignore` - ignore Python test cache files.
- Modify: `docs/superpowers/plans/2026-04-24-paper-to-code.md` - track task completion.

### Task 1: Initialize Standard Skill Skeleton

**Files:**
- Create: `SKILL.md`
- Create: `agents/openai.yaml`
- Create: `scripts/`
- Create: `references/`
- Modify: `docs/superpowers/plans/2026-04-24-paper-to-code.md`

- [x] **Step 1: Run the skill initializer**

Run:

```bash
python /home/fate/.codex/skills/.system/skill-creator/scripts/init_skill.py paper-to-code --path /home/fate/gitproject --resources scripts,references --interface display_name="Paper to Code" --interface short_description="Turn PDF research papers into verified code" --interface default_prompt="Use $paper-to-code to read this research paper PDF, implement the method in the current repository, and verify the result."
```

Expected: creates `/home/fate/gitproject/paper-to-code/SKILL.md`, `/home/fate/gitproject/paper-to-code/agents/openai.yaml`, `/home/fate/gitproject/paper-to-code/scripts/`, and `/home/fate/gitproject/paper-to-code/references/`.

Actual: the initializer refused to overwrite the existing repository directory, so it was run in `/tmp/paper-to-code-init` as a template reference and the standard files were created in the current repository.

- [x] **Step 2: Inspect generated files**

Run:

```bash
find . -maxdepth 3 -type f | sort
```

Expected: output includes the design doc, this plan, `SKILL.md`, `agents/openai.yaml`, and no unnecessary README or initializer sample files.

- [x] **Step 3: Commit initialized skeleton**

Run:

```bash
git add SKILL.md agents/openai.yaml scripts references docs/superpowers/plans/2026-04-24-paper-to-code.md
git commit -m "chore: initialize paper-to-code skill"
```

Expected: commit succeeds.

### Task 2: Add PDF Text Extraction Script

**Files:**
- Create: `scripts/extract_pdf_text.py`
- Modify: `docs/superpowers/plans/2026-04-24-paper-to-code.md`

- [x] **Step 1: Write the script**

Create `scripts/extract_pdf_text.py` with this content:

```python
#!/usr/bin/env python3
"""Extract text from a PDF with page markers for paper-to-code workflows."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract text from a PDF into Markdown-style page sections."
    )
    parser.add_argument("pdf", type=Path, help="Path to the input PDF file.")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Optional output file. Writes to stdout when omitted.",
    )
    return parser.parse_args()


def extract_pdf_text(pdf_path: Path) -> str:
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError(
            "Missing dependency 'pypdf'. Install it with: python -m pip install pypdf"
        ) from exc

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")
    if not pdf_path.is_file():
        raise ValueError(f"PDF path is not a file: {pdf_path}")
    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError(f"Expected a .pdf file, got: {pdf_path}")

    reader = PdfReader(str(pdf_path))
    sections: list[str] = []
    for index, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        cleaned = text.strip()
        sections.append(f"## Page {index}\n\n{cleaned}\n")

    if not sections:
        raise RuntimeError(f"No pages found in PDF: {pdf_path}")

    output = "\n".join(sections).strip() + "\n"
    if not output.replace("#", "").strip():
        raise RuntimeError(
            "No extractable text found. The PDF may be scanned or image-only; use OCR."
        )
    return output


def main() -> int:
    args = parse_args()
    try:
        text = extract_pdf_text(args.pdf)
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

- [x] **Step 2: Make the script executable**

Run:

```bash
chmod +x scripts/extract_pdf_text.py
```

Expected: `scripts/extract_pdf_text.py` has executable permissions.

- [x] **Step 3: Verify help output**

Run:

```bash
scripts/extract_pdf_text.py --help
```

Expected: exits 0 and shows `Extract text from a PDF into Markdown-style page sections.`

- [x] **Step 4: Verify missing file error**

Run:

```bash
scripts/extract_pdf_text.py missing.pdf
```

Expected: exits 1 and prints `error: PDF not found: missing.pdf`.

- [x] **Step 5: Commit the script**

Run:

```bash
git add scripts/extract_pdf_text.py docs/superpowers/plans/2026-04-24-paper-to-code.md
git commit -m "feat: add pdf text extraction helper"
```

Expected: commit succeeds.

### Task 3: Write Reference Guides

**Files:**
- Create: `references/reproduction-workflow.md`
- Create: `references/implementation-checklist.md`
- Create: `references/validation-strategy.md`
- Modify: `docs/superpowers/plans/2026-04-24-paper-to-code.md`

- [x] **Step 1: Write reproduction workflow reference**

Create `references/reproduction-workflow.md` with sections named `Reading Passes`, `Paper-To-Code Map`, `Assumption Ledger`, and `Scope Control`.

- [x] **Step 2: Write implementation checklist reference**

Create `references/implementation-checklist.md` with sections named `Repository Fit`, `Algorithm Translation`, `Data And Configuration`, `Python And ML Notes`, and `Algorithm And Cryptography Notes`.

- [x] **Step 3: Write validation strategy reference**

Create `references/validation-strategy.md` with sections named `Verification Ladder`, `Paper-Derived Checks`, `When Full Reproduction Is Impossible`, and `Final Report`.

- [x] **Step 4: Check references are concise**

Run:

```bash
wc -l references/*.md
```

Expected: each reference file is readable in one sitting and none exceeds 140 lines.

- [x] **Step 5: Commit references**

Run:

```bash
git add references docs/superpowers/plans/2026-04-24-paper-to-code.md
git commit -m "docs: add paper reproduction references"
```

Expected: commit succeeds.

### Task 4: Write Main Skill Instructions And Metadata

**Files:**
- Modify: `SKILL.md`
- Modify: `agents/openai.yaml`
- Modify: `docs/superpowers/plans/2026-04-24-paper-to-code.md`

- [x] **Step 1: Replace `SKILL.md` with final workflow instructions**

Write frontmatter with:

```yaml
---
name: paper-to-code
description: Read PDF research papers and turn them into verified code implementations. Use when the user asks to implement, reproduce, port, prototype, or analyze code from a paper; when given a PDF and asked to code the method; or for requests like "read this paper and code it", "reproduce this method", "implement the algorithm from this PDF", or "turn this paper into code".
---
```

The body must include sections for `Core Workflow`, `Use The Bundled Resources`, `Implementation Rules`, `Verification Rules`, and `Completion Report`.

- [x] **Step 2: Check `agents/openai.yaml` metadata**

Ensure it contains:

```yaml
interface:
  display_name: "Paper to Code"
  short_description: "Turn PDF research papers into verified code"
  default_prompt: "Use $paper-to-code to read this research paper PDF, implement the method in the current repository, and verify the result."
```

- [x] **Step 3: Scan for stale initializer text**

Run:

```bash
rg -n "TODO|TBD|FIXME|Replace this|Example Skill|example.py" SKILL.md agents references scripts
```

Expected: no stale initializer text. Legitimate prose examples are acceptable only if they are useful skill instructions.

- [x] **Step 4: Commit skill instructions**

Run:

```bash
git add SKILL.md agents/openai.yaml docs/superpowers/plans/2026-04-24-paper-to-code.md
git commit -m "feat: add paper-to-code skill workflow"
```

Expected: commit succeeds.

### Task 5: Validate Skill Project

**Files:**
- Modify: `docs/superpowers/plans/2026-04-24-paper-to-code.md`

- [x] **Step 1: Run skill validation**

Run:

```bash
python /home/fate/.codex/skills/.system/skill-creator/scripts/quick_validate.py /home/fate/gitproject/paper-to-code
```

Expected: validation passes.

- [x] **Step 2: Run script help again**

Run:

```bash
scripts/extract_pdf_text.py --help
```

Expected: exits 0.

- [x] **Step 3: Run dependency-aware script check**

Run:

```bash
scripts/extract_pdf_text.py missing.pdf
```

Expected: exits 1 with a clear missing file or missing `pypdf` dependency error. If `pypdf` is missing, the error must include `python -m pip install pypdf`.

- [x] **Step 4: Final marker and structure scan**

Run:

```bash
find . -maxdepth 3 -type f | sort
rg -n "TBD|TODO|FIXME|Replace this|Example Skill" SKILL.md references scripts agents
```

Expected: file list contains only planned project files and no unresolved markers.

- [x] **Step 5: Commit final plan status**

Run:

```bash
git add docs/superpowers/plans/2026-04-24-paper-to-code.md
git commit -m "docs: complete paper-to-code implementation plan"
```

Expected: commit succeeds if the plan file changed.

## Self-Review

- Spec coverage: Tasks cover the standard skill skeleton, `SKILL.md`, `agents/openai.yaml`, PDF extraction script, three references, validation, and concise resource separation.
- Marker scan: This plan contains no unresolved implementation directives.
- Type consistency: The planned script exposes `extract_pdf_text(pdf_path: Path) -> str`, `parse_args() -> argparse.Namespace`, and `main() -> int`; later steps reference only the CLI behavior.
