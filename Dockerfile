FROM python:3.11-slim

WORKDIR /app

COPY mcp-server/pyproject.toml mcp-server/README.md mcp-server/server.py /app/

RUN pip install --no-cache-dir .

CMD ["python", "/app/server.py"]
