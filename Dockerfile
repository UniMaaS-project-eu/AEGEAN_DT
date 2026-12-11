
# Shared base image
FROM python:3.11-slim AS base

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy shared application code
COPY dtmodel dtmodel
COPY UniMaaSDT UniMaaSDT
COPY aegean_dt.py .
COPY dt-api.py .
COPY dt-cli.py .
# -----------------------------------------
# API image
# -----------------------------------------
FROM base AS api

EXPOSE 8000

CMD ["uvicorn", "dt-api:app", "--host", "0.0.0.0", "--port", "8000"]


# -----------------------------------------
# CLI image
# -----------------------------------------
FROM base AS cli

ENTRYPOINT ["python", "dt-cli.py"]
