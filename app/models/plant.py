"""
Schémas Pydantic pour les plantes (growLogic.plants).
"""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class PlantName(BaseModel):
    """Noms de la plante (normal et latin)."""

    normalName: str
    latinName: str


class PlantListItem(BaseModel):
    """Plante dans une liste (id + name uniquement)."""

    id: str
    name: str


class PlantDetail(BaseModel):
    """Détails complets d'une plante."""

    id: str
    createdAt: datetime
    name: str
    personality: str | None = None
    plantType: str | None = None
    userId: str
    plantFamily: str | None = None
    plantSpecies: str
    plantName: dict[str, Any]  # {"normalName": "...", "latinName": "..."}


class PlantCreate(BaseModel):
    """Données pour créer une plante."""

    name: str = Field(..., min_length=1, max_length=255)
    personality: str | None = Field(None, max_length=255)
    plantType: str | None = Field(None, max_length=255)
    plantFamily: str | None = Field(None, max_length=255)
    plantSpecies: str = Field(..., min_length=1, max_length=255)
    plantName: PlantName
