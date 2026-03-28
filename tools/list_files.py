"""
Tool: list_files
Lists files and directories in a given path.
The agent uses this to understand the project structure before diving into code.
"""

import os
from .base import BaseTool
from config import WORKING_DIR


SKIP_DIRS = {
    ".git", "__pycache__", "node_modules", ".venv", "venv",
    "env", "dist", "build", ".next", ".cache",
}


class ListFilesTool(BaseTool):

    @property
    def name(self) -> str:
        return "list_files"

    @property
    def description(self) -> str:
        return (
            "List the files and folders inside a directory. "
            "Use '.' for the project root. "
            "Pass recursive=true to see the full tree structure. "
            "Use this to understand the project layout before reading or editing files."
        )

    @property
    def input_schema(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Directory path relative to working directory. Use '.' for root.",
                },
                "recursive": {
                    "type": "boolean",
                    "description": "If true, show the full directory tree. Defaults to false.",
                },
            },
            "required": ["path"],
        }

    def run(self, path: str, recursive: bool = False) -> str:
        full_path = os.path.join(WORKING_DIR, path)

        if not os.path.exists(full_path):
            return f"Path not found: {path}"

        if not os.path.isdir(full_path):
            return f"Path is a file, not a directory: {path}"

        if recursive:
            return self._tree(full_path, path)
        else:
            return self._flat(full_path, path)

    def _flat(self, full_path: str, display_path: str) -> str:
        """Non-recursive listing — just immediate children."""
        entries = sorted(os.scandir(full_path), key=lambda e: (not e.is_dir(), e.name))
        lines = [f"Contents of {display_path}/"]
        for entry in entries:
            if entry.name in SKIP_DIRS:
                continue
            icon = "📁" if entry.is_dir() else "📄"
            lines.append(f"  {icon} {entry.name}")
        return "\n".join(lines)

    def _tree(self, root: str, display_root: str, prefix: str = "") -> str:
        """Recursive tree listing."""
        lines = [f"{display_root}/"] if prefix == "" else []

        try:
            entries = sorted(os.scandir(root), key=lambda e: (not e.is_dir(), e.name))
        except PermissionError:
            return f"{prefix}  [permission denied]"

        entries = [e for e in entries if e.name not in SKIP_DIRS]

        for i, entry in enumerate(entries):
            is_last = i == len(entries) - 1
            connector = "└── " if is_last else "├── "
            lines.append(f"{prefix}{connector}{entry.name}")

            if entry.is_dir():
                extension = "    " if is_last else "│   "
                subtree = self._tree(entry.path, entry.name, prefix + extension)
                lines.append(subtree)

        return "\n".join(lines)
