"""
Configuration du routeur API v1.
Aggrège tous les endpoints.
"""

from fastapi import APIRouter

from app.api.v1.endpoints import (
    auth,
    chat,
    plant_add,
    plant_detail,
    plants_list,
    sensor_add,
    sensor_data_list,
    sensor_detail,
    sensors_list,
    sensors as sensors_status,
)

api_router = APIRouter()

# Auth
api_router.include_router(auth.router)

# Plantes (routes 1, 2, 6)
api_router.include_router(plants_list.router)
api_router.include_router(plant_detail.router)
api_router.include_router(plant_add.router)

# Capteurs (routes 3, 4, 5)
api_router.include_router(sensors_list.router)
api_router.include_router(sensor_detail.router)
api_router.include_router(sensor_add.router)

# Données capteurs (route 7)
api_router.include_router(sensor_data_list.router)

# Chat IA + ancienne route status
api_router.include_router(chat.router)
api_router.include_router(sensors_status.router)
