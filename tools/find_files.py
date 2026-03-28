"""
Tool: find_files
Finds files by name pattern (glob) across the project.
Like running `find . -name "*.py"` from the terminal.
"""

import os
import fnmatch
from .base import BaseTool
from config import WORKING_DIR


SKIP_DIRS = {
    ".git", "__pycache__", "node_modules", ".venv", "venv",
    "env", "dist", "build", ".next", ".cache",
}


class FindFilesTool(BaseTool):

    @property
    def name(self) -> str:
        return "find_files"

    @property
    def description(self) -> str:
        return (
            "Find files by name pattern across the entire project. "
            "Supports glob wildcards: '*.py' finds all Python files, "
            "'test_*.py' finds all test files, 'config.*' finds any config file. "
            "Use this when you know the filename but not the directory."
        )

    @property
    def input_schema(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "pattern": {
                    "type": "string",
                    "description": "Filename glob pattern, e.g. '*.py', 'test_*.js', 'README.*'",
                },
                "search_path": {
                    "type": "string",
                    "description": "Directory to search in (relative). Defaults to '.' (entire project).",
                },
            },
            "required": ["pattern"],
        }

    def run(self, pattern: str, search_path: str = ".") -> str:
        root = os.path.join(WORKING_DIR, search_path)

        if not os.path.exists(root):
            return f"Search path not found: {search_path}"

        found: list[str] = []

        for dirpath, dirnames, filenames in os.walk(root):
            # Prune directories we should skip
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]

            for filename in filenames:
                if fnmatch.fnmatch(filename, pattern):
                    full_path = os.path.join(dirpath, filename)
                    relative = os.path.relpath(full_path, WORKING_DIR)
                    found.append(relative)

        if not found:
            return f"No files matching '{pattern}' found in {search_path}."

        found.sort()
        result = "\n".join(found)
        return f"Found {len(found)} file(s) matching '{pattern}':\n\n{result}"
