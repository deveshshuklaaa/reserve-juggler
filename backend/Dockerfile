FROM python:3.11-slim

WORKDIR /app

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ /app/backend/
COPY forecasting/ /app/forecasting/
COPY simulation/ /app/simulation/
COPY treasury_intelligence/ /app/treasury_intelligence/
COPY database/migrations/ /app/database/migrations/
COPY treasury_4tier_dataset.csv /app/

ENV PYTHONPATH=/app/backend:/app PYTHONUNBUFFERED=1

EXPOSE 8000

# Tables and sample data first, so a fresh database just works. Repeating it is safe.
CMD ["sh", "-c", "python -m app.setup_database && exec uvicorn app.main:app --host 0.0.0.0 --port 8000"]
