# GrowLogic Backend

API FastAPI pour le suivi de plantes connectées (IoT) avec assistant IA.

## Arborescence

```
app/
├── main.py                 # Point d'entrée
├── api/v1/
│   ├── router.py           # Agrégation des routes
│   └── endpoints/
│       ├── auth.py         # GET /auth/me
│       ├── chat.py         # POST /chat (streaming)
│       └── sensors.py      # GET /status
├── core/
│   ├── config.py           # Variables d'environnement
│   └── security.py         # Vérification JWT Supabase
├── models/
│   ├── chat.py             # ChatRequest, ChatContext
│   └── sensor.py           # SensorData, SensorStatusResponse
└── services/
    ├── ollama_service.py   # Appel Ollama + streaming
    └── sensor_service.py   # Récupération données Supabase
```

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

1. Copier `.env.example` en `.env`
2. Remplir les variables Supabase et Ollama
3. Exécuter les migrations dans `supabase/migrations/` (ordre 001, 002) dans l'éditeur SQL Supabase

## Lancement

```bash
uvicorn app.main:app --reload
```

## Routes API

| Méthode | Route | Description |
|---------|-------|-------------|
| GET | `/api/v1/status` | Dernières données capteurs (auth requise) |
| POST | `/api/v1/chat` | Chat streaming avec l'IA (auth requise) |
| GET | `/api/v1/auth/me` | Infos utilisateur connecté |

**Authentification** : Header `Authorization: Bearer <token_supabase>`

## Docker

```bash
docker build -t growlogic-api .
docker run -p 8000:8000 --env-file .env growlogic-api
```
