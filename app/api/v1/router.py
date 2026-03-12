"""
Configuration du routeur API v1.
Aggrège tous les endpoints.
"""

from fastapi import APIRouter

from app.api.v1.endpoints import auth, chat, sensors

api_router = APIRouter()


# Inclusion des endpoints (les préfixes sont définis dans chaque router)
api_router.include_router(auth.router)
api_router.include_router(sensors.router)
api_router.include_router(chat.router)
