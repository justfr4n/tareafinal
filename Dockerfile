# syntax=docker/dockerfile:1
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

# Puerto por defecto
EXPOSE 5000

# Usar un usuario no-root por seguridad
RUN useradd -m appuser
USER appuser

ENV FLASK_APP=app/app.py
CMD ["python", "-m", "flask", "run", "--host=0.0.0.0", "--port=5000"]
