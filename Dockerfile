# GrowLogic Backend - Dockerfile
FROM python:3.12-slim

WORKDIR /app

# Copie des dépendances
COPY requirements.txt .

# Installation des paquets
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code source
COPY . .

# Exposition du port
EXPOSE 8000

# Commande de lancement
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
