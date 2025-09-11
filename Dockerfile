# Dockerfile (à mettre dans api-clients, api-orders, api-products)
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
EXPOSE 8000

# L’app écoute sur 8000 dans le conteneur, on fera le mapping côté compose
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
