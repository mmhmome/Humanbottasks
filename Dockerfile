FROM python:3.12-slim

WORKDIR /app

COPY server.py store.py fulfill.py alarm.py pyproject.toml README.md LICENSE ./

RUN pip install --no-cache-dir "mcp<2"

CMD ["python", "server.py"]
