"""
Configuration for the AI Code Agent.
All settings are loaded from environment variables with sensible defaults.
"""

import os

from dotenv import load_dotenv


load_dotenv()


# LLM settings
OPENAI_API_KEY: str = os.environ.get("OPENAI_API_KEY", "")
OPENAI_BASE_URL: str | None = os.environ.get("OPENAI_BASE_URL") or None
MODEL: str = os.environ.get("AGENT_MODEL", "gpt-4.1-mini")
MAX_TOKENS: int = int(os.environ.get("AGENT_MAX_TOKENS", "8096"))


# Agent settings
MAX_ITERATIONS: int = int(os.environ.get("AGENT_MAX_ITERATIONS", "50"))
WORKING_DIR: str = os.environ.get("AGENT_WORKING_DIR", os.getcwd())


# Safety settings
BLOCKED_COMMANDS: list[str] = [
    "rm -rf",
    "rmdir /s",
    "format",
    "mkfs",
    "dd if=",
    ":(){:|:&};:",  # fork bomb
]
