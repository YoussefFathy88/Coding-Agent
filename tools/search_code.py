"""
Tool: search_code
Searches for a text pattern across all files in the working directory.
Like running `grep -rn` from the terminal.
"""

import os
import re
from .base import BaseTool
from config import WORKING_DIR


# File extensions to include in searches (keeps results focused on source code)
CODE_EXTENSIONS = {
    ".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".c", ".cpp", ".h",
    ".cs", ".go", ".rs", ".rb", ".php", ".swift", ".kt", ".scala",
    ".html", ".css", ".scss", ".json", ".yaml", ".yml", ".toml",
    ".sh", ".bash", ".md", ".txt", ".env", ".cfg", ".ini",
}

# Directories to always skip
SKIP_DIRS = {
    ".git", "__pycache__", "node_modules", ".venv", "venv",
    "env", "dist", "build", ".next", ".cache",
}


class SearchCodeTool(BaseTool):

    @property
    def name(self) -> str:
        return "search_code"

    @property
    def description(self) -> str:
        return (
            "Search for a text pattern across all source code files in the project. "
            "Returns each matching line with its file path and line number. "
            "Supports regular expressions. "
            "Use this to find where a function is defined, where a variable is used, "
            "or to locate a bug across multiple files."
        )

    @property
    def input_schema(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "pattern": {
                    "type": "string",
                    "description": "Text or regex pattern to search for.",
                },
                "file_glob": {
                    "type": "string",
                    "description": (
                        "Optional: limit search to files matching this extension, "
                        "e.g. '*.py' or '*.js'."
                    ),
                },
                "case_sensitive": {
                    "type": "boolean",
                    "description": "Whether the search is case-sensitive. Defaults to true.",
                },
            },
            "required": ["pattern"],
        }

    def run(
        self,
        pattern: str,
        file_glob: str = None,
        case_sensitive: bool = True,
    ) -> str:
        flags = 0 if case_sensitive else re.IGNORECASE

        try:
            regex = re.compile(pattern, flags)
        except re.error as e:
            return f"Invalid regex pattern: {e}"

        # Determine which extension to filter on (if any)
        ext_filter = None
        if file_glob and file_glob.startswith("*."):
            ext_filter = file_glob[1:]  # e.g. "*.py" → ".py"

        matches: list[str] = []

        for dirpath, dirnames, filenames in os.walk(WORKING_DIR):
            # Prune directories we should skip
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]

            for filename in filenames:
                _, ext = os.path.splitext(filename)

                if ext_filter and ext != ext_filter:
                    continue
                if not ext_filter and ext not in CODE_EXTENSIONS:
                    continue

                full_path = os.path.join(dirpath, filename)
                relative_path = os.path.relpath(full_path, WORKING_DIR)

                try:
                    with open(full_path, "r", encoding="utf-8", errors="replace") as f:
                        for line_number, line in enumerate(f, start=1):
                            if regex.search(line):
                                matches.append(
                                    f"{relative_path}:{line_number}: {line.rstrip()}"
                                )
                except OSError:
                    continue  # Skip files we can't read

        if not matches:
            return f"No matches found for pattern: {pattern}"

        result = "\n".join(matches)
        count = len(matches)
        return f"Found {count} match(es):\n\n{result}"
