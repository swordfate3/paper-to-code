from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "extract_pdf_text.py"


def load_module():
    spec = importlib.util.spec_from_file_location("extract_pdf_text", SCRIPT_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load module from {SCRIPT_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ExtractPdfTextTests(unittest.TestCase):
    def test_missing_pdf_reports_missing_file_before_dependency_check(self) -> None:
        module = load_module()

        with self.assertRaises(FileNotFoundError) as context:
            module.extract_pdf_text(Path("missing.pdf"))

        self.assertEqual(str(context.exception), "PDF not found: missing.pdf")

    def test_rejects_non_pdf_input_before_dependency_check(self) -> None:
        module = load_module()
        text_path = Path(__file__)

        with self.assertRaises(ValueError) as context:
            module.extract_pdf_text(text_path)

        self.assertIn("Expected a .pdf file", str(context.exception))


if __name__ == "__main__":
    unittest.main()
