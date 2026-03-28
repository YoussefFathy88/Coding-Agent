"""
LLM client wrapper for the OpenAI Chat Completions API.
"""

from openai import OpenAI

from agent.prompts import SYSTEM_PROMPT
from config import MAX_TOKENS, MODEL, OPENAI_API_KEY, OPENAI_BASE_URL


class LLMClient:
    """Thin wrapper around OpenAI chat completions."""

    def __init__(self):
        if not OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY is not set.\n"
                "Add it to your .env file or export OPENAI_API_KEY='your-key-here'"
            )

        client_kwargs = {"api_key": OPENAI_API_KEY}
        if OPENAI_BASE_URL:
            client_kwargs["base_url"] = OPENAI_BASE_URL

        self.client = OpenAI(**client_kwargs)
        self.model = MODEL
        self.max_tokens = MAX_TOKENS

    def send(self, messages: list[dict], tool_schemas: list[dict]):
        """Send the conversation and return the assistant message."""
        response = self.client.chat.completions.create(
            model=self.model,
            max_tokens=self.max_tokens,
            messages=[{"role": "system", "content": SYSTEM_PROMPT}, *messages],
            tools=tool_schemas or None,
        )
        return response.choices[0].message
