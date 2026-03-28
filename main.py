"""
AI Code Agent — Entry Point

Usage:
  # Fix a specific bug
  python main.py "Fix the division by zero error in utils.py"

  # Add a feature
  python main.py "Add input validation to the login function in auth.py"

  # Interactive mode (start a session and type tasks one by one)
  python main.py

  # Point at a different codebase
  python main.py --dir /path/to/project "Explain the main module"
"""

import argparse
import os
import sys


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="code-agent",
        description="AI coding agent that reads and fixes your code using OpenAI.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py "Fix the bug in app.py"
  python main.py --dir ~/my-project "Add error handling to the API calls"
  python main.py                        # interactive mode
        """,
    )

    parser.add_argument(
        "task",
        nargs="?",
        help="Task for the agent to perform. Omit to enter interactive mode.",
    )

    parser.add_argument(
        "--dir",
        metavar="PATH",
        default=None,
        help="Working directory (the codebase to operate on). Defaults to current directory.",
    )

    parser.add_argument(
        "--model",
        metavar="MODEL",
        default=None,
        help="OpenAI model to use (default: gpt-4.1-mini).",
    )

    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Suppress tool call output. Only show the final response.",
    )

    return parser.parse_args()


def apply_cli_overrides(args: argparse.Namespace) -> None:
    """Apply CLI flags to config before importing the agent."""
    import config

    if args.dir:
        expanded = os.path.expanduser(args.dir)
        if not os.path.isdir(expanded):
            print(f"Error: --dir path does not exist: {expanded}")
            sys.exit(1)
        config.WORKING_DIR = os.path.abspath(expanded)

    if args.model:
        config.MODEL = args.model


def run_single_task(task: str, verbose: bool) -> None:
    """Run one task and exit."""
    from agent import Agent

    agent = Agent(verbose=verbose)
    response = agent.run(task)
    print(response)


def run_interactive(verbose: bool) -> None:
    """Keep asking for tasks until the user types 'exit' or hits Ctrl+C."""
    from agent import Agent

    print("AI Code Agent — Interactive Mode")
    print("Type your task and press Enter. Type 'exit' or press Ctrl+C to quit.\n")

    agent = Agent(verbose=verbose)

    while True:
        try:
            task = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not task:
            continue

        if task.lower() in {"exit", "quit", "q"}:
            print("Goodbye!")
            break

        response = agent.run(task)
        print(f"\nAgent: {response}\n")


def main() -> None:
    args = parse_args()
    apply_cli_overrides(args)

    verbose = not args.quiet

    if args.task:
        run_single_task(args.task, verbose=verbose)
    else:
        run_interactive(verbose=verbose)


if __name__ == "__main__":
    main()
