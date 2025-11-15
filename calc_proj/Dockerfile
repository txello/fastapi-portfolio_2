FROM python:3.11-slim

ARG REQUIREMENTS_FILE=requirements/linux.txt

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONPATH=/app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
 && rm -rf /var/lib/apt/lists/*

COPY requirements/ ./requirements/
RUN pip install --no-cache-dir -r "$REQUIREMENTS_FILE"

COPY alembic.ini ./alembic.ini
COPY alembic ./alembic
COPY src ./src

CMD ["sh", "-c", "alembic upgrade head && cd src && python main.py"]
