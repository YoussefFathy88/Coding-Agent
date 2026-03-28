# ── Stage 1: Builder ──────────────────────────────────────────────────────────
# Install dependencies in a separate stage so the final image stays small.
FROM python:3.11-slim AS builder

WORKDIR /app

# Copy only the dependency file first — this layer is cached until it changes.
COPY requirements.txt .

# Install dependencies into a local directory we can copy later.
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


# ── Stage 2: Runtime ──────────────────────────────────────────────────────────
FROM python:3.11-slim

WORKDIR /app

# Copy installed packages from the builder stage.
COPY --from=builder /install /usr/local

# Copy the agent source code.
COPY . .

# The codebase you want the agent to work on is mounted here at runtime.
# See the `docker run` example in README — it uses -v to mount your project.
RUN mkdir -p /workspace

# Pass your OpenAI API key via -e at runtime (never bake it into the image).
ENV OPENAI_API_KEY=""

# Point the agent at the mounted workspace by default.
ENV AGENT_WORKING_DIR="/workspace"

# Default command: interactive mode.
# Override by passing a task string: docker run ... "Fix the bug in app.py"
ENTRYPOINT ["python", "main.py"]
