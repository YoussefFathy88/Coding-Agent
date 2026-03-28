"""
Tools package — registers all available tools for the agent.

To add a new tool:
  1. Create a new file in this directory (e.g. tools/my_tool.py)
  2. Define a class that extends BaseTool
  3. Import and add it to ALL_TOOLS below

The agent will automatically pick it up on next run.
"""

from .read_file import ReadFileTool
from .write_file import WriteFileTool
from .edit_file import EditFileTool
from .search_code import SearchCodeTool
from .list_files import ListFilesTool
from .find_files import FindFilesTool
from .run_command import RunCommandTool

# ── Register all tools here ───────────────────────────────────────────────────
ALL_TOOLS = [
    ReadFileTool(),
    WriteFileTool(),
    EditFileTool(),
    SearchCodeTool(),
    ListFilesTool(),
    FindFilesTool(),
    RunCommandTool(),
]
