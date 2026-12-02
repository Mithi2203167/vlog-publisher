# Image for the Vlog & Article Publisher (Flask + SQLite)
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DATABASE_PATH=/data/publisher.db

WORKDIR /srv

# Install dependencies first so Docker can cache this layer when only the code changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app
COPY wsgi.py .

# The SQLite file lives in /data, which docker-compose mounts as a volume so data survives restarts
RUN mkdir -p /data && useradd --create-home appuser && chown appuser /data
USER appuser

EXPOSE 5000

# One worker because all requests share one SQLite connection; threads handle concurrency
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "1", "--threads", "4", "wsgi:app"]
