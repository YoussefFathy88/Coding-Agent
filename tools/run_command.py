"""
Tool: run_command
Executes a shell command inside the working directory and returns its output.
The agent uses this to run tests, linters, or build scripts to verify fixes.
"""

import os
import subprocess
from .base import BaseTool
from config import WORKING_DIR, BLOCKED_COMMANDS


class RunCommandTool(BaseTool):

    @property
    def name(self) -> str:
        return "run_command"

    @property
    def description(self) -> str:
        return (
            "Run a shell command in the project's working directory and return its output. "
            "Use this to run tests (e.g. 'pytest'), check syntax (e.g. 'python -m py_compile file.py'), "
            "or run linters (e.g. 'flake8'). "
            "Always run tests after fixing a bug to confirm the fix works."
        )

    @property
    def input_schema(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "command": {
                    "type": "string",
                    "description": "The shell command to execute, e.g. 'pytest tests/' or 'python main.py'",
                },
                "timeout": {
                    "type": "integer",
                    "description": "Max seconds to wait for the command to finish. Defaults to 30.",
                },
            },
            "required": ["command"],
        }

    def run(self, command: str, timeout: int = 30) -> str:
        # Safety check — block dangerous commands
        for blocked in BLOCKED_COMMANDS:
            if blocked in command:
                return (
                    f"Command blocked for safety: '{command}' contains '{blocked}'. "
                    "If you need this, ask the user to run it manually."
                )

        try:
            result = subprocess.run(
                command,
                shell=True,
                cwd=WORKING_DIR,
                capture_output=True,
                text=True,
                timeout=timeout,
            )

            stdout = result.stdout.strip()
            stderr = result.stderr.strip()
            exit_code = result.returncode

            # Build a clear output summary
            parts = [f"$ {command}", f"Exit code: {exit_code}"]

            if stdout:
                parts.append(f"\nSTDOUT:\n{stdout}")
            if stderr:
                parts.append(f"\nSTDERR:\n{stderr}")
            if not stdout and not stderr:
                parts.append("\n(no output)")

            return "\n".join(parts)

        except subprocess.TimeoutExpired:
            return f"Command timed out after {timeout} seconds: {command}"

        except Exception as exc:
            return f"Failed to run command '{command}': {exc}"
