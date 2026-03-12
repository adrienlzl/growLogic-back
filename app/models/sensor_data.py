"""
Schémas Pydantic pour les données capteurs (growLogic.sensor_data).
"""

from datetime import date, datetime
from typing import Any

from pydantic import BaseModel


class SensorDataItem(BaseModel):
    """Une entrée de données capteur."""

    id: str
    createdAt: datetime
    sensorsSupabaseId: str
    data: dict[str, Any]
    collectedAt: date | None = None
