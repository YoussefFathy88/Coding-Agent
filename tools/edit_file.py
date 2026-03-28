"""
Tool: edit_file
Performs a precise search-and-replace inside a file.

This is the primary tool for fixing bugs — the agent finds the exact block
of code that needs changing and replaces it with the corrected version.
The old_string must match exactly (including whitespace/indentation).
"""

import os
from .base import BaseTool
from config import WORKING_DIR


class EditFileTool(BaseTool):

    @property
    def name(self) -> str:
        return "edit_file"

    @property
    def description(self) -> str:
        return (
            "Edit a file by replacing an exact string with a new string. "
            "old_string must match the file content exactly, including whitespace and indentation. "
            "Use read_file first to get the exact text. "
            "The replacement is applied only once — if old_string appears multiple times "
            "you must include enough surrounding context to make it unique."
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
                "old_string": {
                    "type": "string",
                    "description": "The exact text to find and replace. Must be unique in the file.",
                },
                "new_string": {
                    "type": "string",
                    "description": "The text to replace old_string with.",
                },
            },
            "required": ["path", "old_string", "new_string"],
        }

    def run(self, path: str, old_string: str, new_string: str) -> str:
        full_path = os.path.join(WORKING_DIR, path)

        if not os.path.exists(full_path):
            return f"File not found: {path}"

        with open(full_path, "r", encoding="utf-8") as f:
            original = f.read()

        # Count occurrences to catch ambiguous replacements early
        occurrences = original.count(old_string)

        if occurrences == 0:
            return (
                f"old_string not found in {path}.\n"
                "Tip: use read_file to get the exact text, then retry."
            )

        if occurrences > 1:
            return (
                f"old_string appears {occurrences} times in {path}. "
                "Add more surrounding context to make it unique."
            )

        updated = original.replace(old_string, new_string, 1)

        with open(full_path, "w", encoding="utf-8") as f:
            f.write(updated)

        return f"Successfully edited {path}."
