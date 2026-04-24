# PDF Extraction Routing

Use this reference before reading a PDF paper for implementation.

## Local PDF Skills Found

These PDF-adjacent skills are available in this environment:

| Skill | Best Use | Notes |
| --- | --- | --- |
| `mineru-doc-to-md` | Research paper PDF or scanned document -> Markdown | Best default for paper-to-code intake when Docker/MinerU is usable. Produces Markdown and structured artifacts. |
| `pdf-ocr-layout` | Complex tables, figures, charts, layouts, and visual reasoning | Uses GLM-OCR plus GLM text/vision understanding. Requires `ZHIPU_API_KEY`; current skill notes say multi-page PDFs default to first page unless extended. |
| `pdf` | General PDF operations | Broad toolkit: text/table extraction, OCR, merge/split, forms, images, encryption, validation scripts. Use for general PDF work or when MinerU is unnecessary. |
| `pdf-extract` | Fast plain-text extraction for LLM processing | Thin wrapper around `pdftotext`; good for born-digital papers with simple reading order. |
| `research-workflow` | Multi-paper research workspace processing | Useful when papers live under a research workspace and should become cards, memories, collisions, or directions. Not the main coding workflow. |
| `paper-expert` | Human-readable paper analysis report | Useful for a separate academic analysis report. Do not substitute it for paper-to-code implementation mapping. |

Re-check availability at runtime if a command or environment variable matters.

## Runtime Capability Check

Before extraction, quickly check tools that affect routing:

```bash
command -v pdftotext pdftoppm pdfimages docker tesseract
test -x /home/fate/.agents/skills/mineru-doc-to-md/scripts/mineru_to_md.sh
test -n "$ZHIPU_API_KEY"
```

Current observed environment had `pdftotext`, `pdftoppm`, `pdfimages`, `docker`, `tesseract`, an executable MinerU wrapper, and `ZHIPU_API_KEY` set. `qpdf`, `pdftk`, and `MISTRAL_API_KEY` were not present.

## Routing Order

Choose the first route that fits the paper and task:

1. **MinerU first for paper-to-code intake.** Use `mineru-doc-to-md` when the user provides a local research paper PDF and the goal is to understand methods, formulas, tables, or structure for implementation.
2. **GLM layout OCR for hard visual content.** Use `pdf-ocr-layout` when charts, diagrams, table semantics, or visual layout are central to implementing the method. Confirm multi-page handling before relying on full-paper output.
3. **General PDF skill for broad document operations.** Use `pdf` for PDF manipulation, form handling, image extraction, validation renderings, or quick text/table extraction when full MinerU conversion is unnecessary.
4. **Plain text path for simple born-digital PDFs.** Use `pdf-extract` or `pdftotext -layout` when text selection works and the paper has simple layout.
5. **Bundled fallback.** Use `scripts/extract_pdf_text.py` only if stronger routes are unavailable and the paper is a simple text PDF.

## Quality Gate

After extraction, inspect the implementation-critical sections:

- Algorithm boxes and pseudo-code are readable.
- Equations, symbols, subscripts, superscripts, and indexing survived extraction.
- Tables used for architecture, parameters, or results are not mangled.
- Figures needed for system design or data flow are described or separately extracted.
- Page or section markers exist so code decisions can be traced back to the paper.

If any item fails, switch to a stronger extraction route before creating the paper-to-code map.
