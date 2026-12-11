
FROM python:3.13-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set working directory
WORKDIR /app

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install project dependencies, including pytest
RUN uv sync --frozen

# Copy the complete project
COPY . .

# Use the project's virtual environment
ENV PATH="/app/.venv/bin:$PATH"

# Run the ETL pipeline by default
CMD ["uv", "run", "python", "main.py"]
