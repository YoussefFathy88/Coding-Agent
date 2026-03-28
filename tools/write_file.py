"""
Tool: write_file
Creates a new file or completely overwrites an existing one.
Use edit_file for targeted changes — this tool replaces the entire content.
"""

import os
from .base import BaseTool
from config import WORKING_DIR


class WriteFileTool(BaseTool):

    @property
    def name(self) -> str:
        return "write_file"

    @property
    def description(self) -> str:
        return (
            "Create a new file or completely overwrite an existing file with new content. "
            "Use this when creating files from scratch. "
            "For small targeted changes to existing files, prefer edit_file instead."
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
                "content": {
                    "type": "string",
                    "description": "The full content to write into the file.",
                },
            },
            "required": ["path", "content"],
        }

    def run(self, path: str, content: str) -> str:
        full_path = os.path.join(WORKING_DIR, path)

        # Create parent directories if they don't exist
        parent_dir = os.path.dirname(full_path)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)

        action = "Updated" if os.path.exists(full_path) else "Created"

        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)

        line_count = content.count("\n") + 1
        return f"{action} file: {path} ({line_count} lines)"
