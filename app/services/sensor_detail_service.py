"""
Service : détails complets d'un capteur par son ID.
"""

import asyncio
from typing import Optional

from app.core.config import get_settings, Settings
from app.core.supabase_client import grow_logic_table
from app.models.sensor import SensorDetail


def _fetch_sensor_detail_sync(
    sensor_id: str, user_id: str, settings: Settings
) -> SensorDetail | None:
    """Version synchrone."""
    response = (
        grow_logic_table("sensors")
        .select("*")
        .eq("id", sensor_id)
        .eq("userId", user_id)
        .execute()
    )
    if not response.data or len(response.data) == 0:
        return None
    row = response.data[0]
    plants_id = row.get("plantsId") or []
    if isinstance(plants_id, str):
        plants_id = []
    return SensorDetail(
        id=str(row["id"]),
        createdAt=row["createdAt"],
        sensorId=row["sensorId"],
        name=row.get("name"),
        sensorType=row.get("sensorType"),
        userId=str(row["userId"]),
        plantsId=plants_id,
    )


async def get_sensor_detail(
    sensor_id: str, user_id: str, settings: Optional[Settings] = None
) -> SensorDetail | None:
    """Récupère les détails d'un capteur (vérifie que l'utilisateur en est propriétaire)."""
    config = settings or get_settings()
    return await asyncio.to_thread(
        _fetch_sensor_detail_sync, sensor_id, user_id, config
    )
