"""
Base class for all tools.
"""

from abc import ABC, abstractmethod


class BaseTool(ABC):
    """Abstract base class every tool must extend."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Unique snake_case identifier."""

    @property
    @abstractmethod
    def description(self) -> str:
        """Explain what the tool does so the LLM can choose it."""

    @property
    @abstractmethod
    def input_schema(self) -> dict:
        """JSON schema for the tool parameters."""

    @abstractmethod
    def run(self, **kwargs) -> str:
        """Execute the tool and return a string result."""

    def to_openai_schema(self) -> dict:
        """Return the OpenAI tool schema for this tool."""
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.input_schema,
            },
        }

    def safe_run(self, **kwargs) -> str:
        """Execute the tool without crashing the whole agent on failure."""
        try:
            return self.run(**kwargs)
        except Exception as exc:
            return f"Error executing tool '{self.name}': {exc}"
