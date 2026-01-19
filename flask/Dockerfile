# Base
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Dependências
COPY flask/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código Flask
COPY flask /app

# Shared
COPY shared /app/shared

EXPOSE 5000

CMD ["python", "app.py"]
