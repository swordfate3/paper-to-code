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
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")
    if not pdf_path.is_file():
        raise ValueError(f"PDF path is not a file: {pdf_path}")
    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError(f"Expected a .pdf file, got: {pdf_path}")

    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError(
            "Missing dependency 'pypdf'. Install it with: python -m pip install pypdf"
        ) from exc

    reader = PdfReader(str(pdf_path))
    sections: list[str] = []
    has_text = False

    for index, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        cleaned = text.strip()
        if cleaned:
            has_text = True
        sections.append(f"## Page {index}\n\n{cleaned}\n")

    if not sections:
        raise RuntimeError(f"No pages found in PDF: {pdf_path}")
    if not has_text:
        raise RuntimeError(
            "No extractable text found. The PDF may be scanned or image-only; use OCR."
        )

    return "\n".join(sections).strip() + "\n"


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
