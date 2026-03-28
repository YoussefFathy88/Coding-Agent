"""
Tool: read_file
Reads the contents of a file and returns them as a string.
Supports reading a specific line range to avoid loading huge files entirely.
"""

import os
from .base import BaseTool
from config import WORKING_DIR


class ReadFileTool(BaseTool):

    @property
    def name(self) -> str:
        return "read_file"

    @property
    def description(self) -> str:
        return (
            "Read the contents of a file. "
            "Optionally specify start_line and end_line to read only a portion. "
            "Use this to inspect source code before making changes."
        )

    @property
    def input_schema(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path to the file, relative to the working directory.",
                },
                "start_line": {
                    "type": "integer",
                    "description": "First line to read (1-based, inclusive). Defaults to 1.",
                },
                "end_line": {
                    "type": "integer",
                    "description": "Last line to read (1-based, inclusive). Defaults to end of file.",
                },
            },
            "required": ["path"],
        }

    def run(self, path: str, start_line: int = 1, end_line: int = None) -> str:
        full_path = os.path.join(WORKING_DIR, path)

        if not os.path.exists(full_path):
            return f"File not found: {path}"

        if not os.path.isfile(full_path):
            return f"Path is a directory, not a file: {path}"

        with open(full_path, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()

        # Apply line range (convert from 1-based to 0-based indexing)
        start = max(0, start_line - 1)
        end = end_line if end_line is not None else len(lines)
        selected = lines[start:end]

        if not selected:
            return f"No content in the requested line range ({start_line}-{end_line})."

        # Prefix each line with its line number (like `cat -n`) for easy reference
        numbered = "".join(
            f"{start + i + 1:4d} | {line}" for i, line in enumerate(selected)
        )
        return f"File: {path}\n{numbered}"
