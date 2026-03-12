"""
Schémas Pydantic pour les données des capteurs IoT.
Température, humidité du sol, etc.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class SensorData(BaseModel):
    """Données brutes d'un capteur à un instant T."""

    temperature: float = Field(
        ...,
        description="Température en degrés Celsius",
        ge=-50,
        le=100,
    )
    soil_humidity: float = Field(
        ...,
        description="Humidité du sol en pourcentage (0-100)",
        ge=0,
        le=100,
    )
    recorded_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Date et heure de l'enregistrement",
    )


class SensorStatusResponse(BaseModel):
    """
    Réponse pour GET /status.
    Retourne les dernières données des capteurs.
    """

    temperature: float = Field(..., description="Dernière température en °C")
    soil_humidity: float = Field(..., description="Dernière humidité du sol en %")
    recorded_at: datetime = Field(..., description="Date/heure de la mesure")
    plant_id: Optional[str] = Field(None, description="ID de la plante associée")
