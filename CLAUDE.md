# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Setup
uv venv && source .venv/bin/activate
uv pip install -e .

# Run MCP server
uv run main.py

# Run all tests
uv run pytest

# Run a single test
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_docx
```

## Architecture

This is a Python MCP (Model Context Protocol) server built with `FastMCP`. The server exposes Python functions as tools that AI assistants can call.

**Entry point:** `main.py` instantiates `FastMCP`, imports tool functions from `tools/`, and registers each one with `mcp.tool()(fn)`. The server runs via `mcp.run()`.

**`tools/` module:** Each file contains plain Python functions. Functions intended to be MCP tools are imported into `main.py` and registered there. Helper/utility functions (like `binary_document_to_markdown` in `tools/document.py`) can live in `tools/` without being registered directly — they support tool implementations.

## Code Conventions

- Always apply explicit type annotations to all function arguments and return values.

## Defining MCP Tools

Tools are plain Python functions registered in `main.py`. The docstring and `Field` descriptions are surfaced directly to the AI assistant, so they must be precise.

**Parameter descriptions** use `pydantic.Field`:
```python
from pydantic import Field

def my_tool(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does")
) -> ReturnType:
```

**Docstring structure** (all four sections required):
```python
def my_tool(...) -> str:
    """One-line summary.

    Detailed explanation of what the tool does.

    When to use:
    - Use case A
    - Do NOT use when X

    Examples:
    >>> my_tool("foo")
    "bar"
    """
```

**Registration in `main.py`:**
```python
from tools.my_module import my_tool
mcp.tool()(my_tool)
```

## Testing

Test fixtures (`.docx`, `.pdf`) live in `tests/fixtures/`. Tests import tool helper functions directly — they do not go through the MCP server layer.
