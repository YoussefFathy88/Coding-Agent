"""
setup.py — makes the agent installable as a CLI command.

After running `pip install -e .` you can use:
  code-agent "Fix the bug in app.py"
"""

from setuptools import setup, find_packages

setup(
    name="code-agent",
    version="1.0.0",
    description="Terminal-based AI coding agent powered by OpenAI",
    packages=find_packages(),
    python_requires=">=3.11",
    install_requires=[
        "openai>=1.68.2",
        "python-dotenv>=1.0.1",
    ],
    entry_points={
        "console_scripts": [
            # This creates the `code-agent` terminal command
            "code-agent=main:main",
        ],
    },
)
