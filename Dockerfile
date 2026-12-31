FROM python:3.11-slim

WORKDIR /app

COPY mcp-server/ /app/

RUN pip install --no-cache-dir .

CMD ["seedvideo-mcp"]
