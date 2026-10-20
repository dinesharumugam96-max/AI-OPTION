FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    MCP_HOST=0.0.0.0 \
    MCP_PORT=8000 \
    AI_OPTION_REPOSITORY_ROOT=/app

WORKDIR /app

# Copy the repository so the approved knowledge corpus, manifests, and runtime
# configuration are available to the MCP tools.
COPY . /app

RUN python -m pip install --upgrade pip \
    && python -m pip install -e /app/runtime \
    && python -m pip install -r /app/mcp_server/requirements.txt

EXPOSE 8000

CMD ["python", "-m", "mcp_server.server"]
