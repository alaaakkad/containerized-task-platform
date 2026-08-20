# ==========================================
# Stage 1: Build and dependency compilation
# ==========================================
FROM python:3.11-slim AS builder

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Create a clean virtual environment in a generic, accessible path
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt .

# Install dependencies directly into the virtual environment
RUN pip install --no-cache-dir -r requirements.txt


# ==========================================
# Stage 2: Final secure runtime environment
# ==========================================
FROM python:3.11-slim AS runtime

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy the entire isolated virtual environment from the builder stage
COPY --from=builder /opt/venv /opt/venv
COPY . .

# Update the environment path to default to the virtual environment binaries
ENV PATH="/opt/venv/bin:$PATH"

# Create a restricted system group and user to avoid running as root
RUN groupadd -r appgroup && useradd -r -g appgroup appuser \
    && chown -R appuser:appgroup /app

# Switch context to the unprivileged user
USER appuser

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

