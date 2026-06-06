from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pathlib import Path
from pydantic import Field

SUPPORTED_EXTENSIONS = {".pdf", ".docx"}


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    file_path: str = Field(description="Absolute or relative path to a PDF or DOCX file"),
) -> str:
    """Convert a PDF or DOCX file to markdown-formatted text.

    Reads the file at the given path and converts its contents to markdown,
    preserving headings, lists, and other structural formatting where possible.

    When to use:
    - When you have a local file path and need its contents as markdown
    - For PDF or DOCX files only; use binary_document_to_markdown for raw bytes

    Examples:
    >>> document_path_to_markdown("/path/to/report.pdf")
    "# Report Title\\n\\n- Item one\\n- Item two\\n"
    >>> document_path_to_markdown("/path/to/doc.docx")
    "# Document Title\\n\\nSome paragraph text.\\n"
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.is_dir():
        raise IsADirectoryError(f"Path is a directory, not a file: {file_path}")

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type '{path.suffix}'. Supported types: {sorted(SUPPORTED_EXTENSIONS)}"
        )

    binary_data = path.read_bytes()

    if len(binary_data) == 0:
        raise ValueError(f"File is empty: {file_path}")

    return binary_document_to_markdown(binary_data, path.suffix.lstrip(".").lower())
