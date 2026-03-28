"""
Agent core: the main ReAct loop.
"""

import json

from agent.llm import LLMClient
from config import MAX_ITERATIONS
from tools import ALL_TOOLS


class Agent:
    """Main agent class."""

    def __init__(self, verbose: bool = True):
        self.llm = LLMClient()
        self.tools = {tool.name: tool for tool in ALL_TOOLS}
        self.tool_schemas = [tool.to_openai_schema() for tool in ALL_TOOLS]
        self.verbose = verbose

    def run(self, task: str) -> str:
        """Run the agent on a task and return the final response."""
        messages = [{"role": "user", "content": task}]
        iterations = 0

        print(f"\nAgent starting task: {task}\n{'-' * 60}")

        while iterations < MAX_ITERATIONS:
            iterations += 1
            assistant_message = self.llm.send(messages, self.tool_schemas)
            messages.append(self._assistant_message_to_dict(assistant_message))

            if assistant_message.tool_calls:
                messages.extend(self._execute_tool_calls(assistant_message.tool_calls))
                continue

            final_text = self._extract_text(assistant_message)
            if final_text:
                print(f"\n{'-' * 60}\nDone\n")
                return final_text

            return "The model returned no text response."

        return (
            f"Reached the maximum iteration limit ({MAX_ITERATIONS}). "
            "The task may be too complex. Try breaking it into smaller steps."
        )

    def _execute_tool_calls(self, tool_calls: list) -> list[dict]:
        """Execute every requested tool call."""
        tool_results = []

        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            tool_input = json.loads(tool_call.function.arguments or "{}")
            tool_call_id = tool_call.id

            if self.verbose:
                print(f"\nTool call: {tool_name}")
                for key, value in tool_input.items():
                    display = str(value)
                    if len(display) > 100:
                        display = display[:100] + "..."
                    print(f"  {key}: {display}")

            result = self._call_tool(tool_name, tool_input)

            if self.verbose:
                preview = result[:300] + "..." if len(result) > 300 else result
                print(f"  -> {preview}")

            tool_results.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call_id,
                    "content": result,
                }
            )

        return tool_results

    def _call_tool(self, name: str, input_dict: dict) -> str:
        """Look up a tool by name and execute it."""
        tool = self.tools.get(name)

        if tool is None:
            return f"Unknown tool: '{name}'. Available tools: {list(self.tools.keys())}"

        return tool.safe_run(**input_dict)

    def _assistant_message_to_dict(self, assistant_message) -> dict:
        """Convert an assistant message into a plain conversation dict."""
        message_dict = {
            "role": "assistant",
            "content": assistant_message.content or "",
        }

        if assistant_message.tool_calls:
            message_dict["tool_calls"] = [
                {
                    "id": tool_call.id,
                    "type": tool_call.type,
                    "function": {
                        "name": tool_call.function.name,
                        "arguments": tool_call.function.arguments,
                    },
                }
                for tool_call in assistant_message.tool_calls
            ]

        return message_dict

    def _extract_text(self, assistant_message) -> str:
        """Extract the assistant text response."""
        return assistant_message.content or ""
