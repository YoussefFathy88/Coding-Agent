# AI Code Agent

A simple terminal-based coding agent powered by OpenAI.

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Add your settings to `.env`

Edit `.env`:

```env
OPENAI_API_KEY=your-openai-api-key-here
AGENT_MODEL=gpt-4.1-mini
AGENT_MAX_TOKENS=8096
AGENT_MAX_ITERATIONS=50
WORKSPACE_DIR=./example_app
```

You can use `.env.example` as a reference.

### 3. Run locally

Run one task:

```bash
python main.py "Fix the bug in app.py"
```

Start interactive mode:

```bash
python main.py
```

Run against another folder:

```bash
python main.py --dir /path/to/project "Fix failing tests"
```

## Docker

`.env` is loaded automatically through `docker-compose.yml`, so you do not need to pass `--env-file`.

Build:

```bash
docker compose build
```

Run:

```bash
docker compose run --rm code-agent
```

Run with a task:

```bash
docker compose run --rm code-agent "Fix the bug in app.py"
```

By default, Docker mounts `WORKSPACE_DIR` from `.env` into `/workspace`.

## Example App

An example project is included in [example_app](c:/Users/youss/My%20Public%20Project/Coding%20Agent/example_app/README.md) so you can test the coding agent immediately.

Try:

```bash
python example_app/tests.py
docker compose run --rm code-agent "Fix the failing tests in the example app"
```

The example app intentionally has a couple of small issues so the agent has something real to fix.

## Optional CLI Install

```bash
pip install -e .
```

Then run:

```bash
code-agent "Explain this project"
```

## Environment Variables

All config is expected to come from `.env`.

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | required | Your OpenAI API key |
| `AGENT_MODEL` | `gpt-4.1-mini` | Model name |
| `AGENT_MAX_TOKENS` | `8096` | Max tokens per response |
| `AGENT_MAX_ITERATIONS` | `50` | Max tool loop iterations |
| `WORKSPACE_DIR` | `./example_app` | Folder mounted by Docker Compose |
| `AGENT_WORKING_DIR` | current directory | Working directory override for local runs |
| `OPENAI_BASE_URL` | empty | Optional OpenAI-compatible API base URL |
