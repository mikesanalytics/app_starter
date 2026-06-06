import os
import pytest
from tools.document import document_path_to_markdown


class TestDocumentPathToMarkdown:
    FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
    DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
    PDF_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.pdf")

    # --- Happy path ---

    def test_converts_docx_to_markdown(self) -> None:
        result = document_path_to_markdown(self.DOCX_FIXTURE)
        assert isinstance(result, str)
        assert len(result) > 0

    def test_converts_pdf_to_markdown(self) -> None:
        result = document_path_to_markdown(self.PDF_FIXTURE)
        assert isinstance(result, str)
        assert len(result) > 0

    def test_docx_result_contains_markdown_formatting(self) -> None:
        result = document_path_to_markdown(self.DOCX_FIXTURE)
        assert "#" in result or "-" in result or "*" in result

    def test_pdf_result_contains_markdown_formatting(self) -> None:
        result = document_path_to_markdown(self.PDF_FIXTURE)
        assert "#" in result or "-" in result or "*" in result

    # --- Error cases ---

    def test_raises_for_missing_file(self) -> None:
        with pytest.raises(FileNotFoundError):
            document_path_to_markdown(os.path.join(self.FIXTURES_DIR, "nonexistent.pdf"))

    def test_raises_for_unsupported_extension(self) -> None:
        unsupported = os.path.join(self.FIXTURES_DIR, "mcp_docs.docx").replace(".docx", ".txt")
        # Create a temporary file with unsupported extension
        with open(unsupported, "w") as f:
            f.write("some content")
        try:
            with pytest.raises(ValueError):
                document_path_to_markdown(unsupported)
        finally:
            os.remove(unsupported)

    def test_raises_for_directory_path(self) -> None:
        with pytest.raises((IsADirectoryError, ValueError)):
            document_path_to_markdown(self.FIXTURES_DIR)

    def test_raises_for_empty_file(self) -> None:
        empty_file = os.path.join(self.FIXTURES_DIR, "empty.pdf")
        open(empty_file, "w").close()
        try:
            with pytest.raises((ValueError, Exception)):
                document_path_to_markdown(empty_file)
        finally:
            os.remove(empty_file)
