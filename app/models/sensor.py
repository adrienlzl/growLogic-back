"""
Schémas Pydantic pour les capteurs (growLogic.sensors).
"""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class SensorListItem(BaseModel):
    """Capteur dans une liste."""

    id: str
    sensorId: str
    name: str | None = None
    sensorType: str | None = None
    userId: str
    plantsId: list[str] = Field(default_factory=list)
    createdAt: datetime | None = None


class SensorDetail(BaseModel):
    """Détails complets d'un capteur."""

    id: str
    createdAt: datetime
    sensorId: str
    name: str | None = None
    sensorType: str | None = None
    userId: str
    plantsId: list[str] = Field(default_factory=list)


class SensorCreate(BaseModel):
    """Données pour créer un capteur."""

    sensorId: str = Field(..., min_length=1, max_length=255)
    name: str | None = Field(None, max_length=255)
    sensorType: str | None = Field(None, max_length=255)
    plantsId: list[str] = Field(default_factory=list, max_length=50)
