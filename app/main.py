"""
Point d'entrée de l'API GrowLogic.
Application FastAPI pour le suivi de plantes connectées (IoT).
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import get_settings

app = FastAPI(
    title=get_settings().app_name,
    description="API de suivi de plantes connectées avec assistant IA",
    version="0.1.0",
)

# Configuration CORS pour le frontend Angular
app.add_middleware(
    CORSMiddleware,
    allow_origins=get_settings().cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montage des routes API v1
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root() -> dict:
    """Route de santé pour vérifier que l'API répond."""
    return {"message": "GrowLogic API", "status": "ok"}


@app.get("/health")
async def health() -> dict:
    """Route de health check pour le déploiement."""
    return {"status": "healthy"}
