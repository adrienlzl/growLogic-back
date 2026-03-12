"""
Service : ajout d'un nouveau capteur.
"""

import asyncio
from typing import Optional

from app.core.config import get_settings, Settings
from app.core.supabase_client import grow_logic_table
from app.models.sensor import SensorCreate, SensorDetail


def _insert_sensor_sync(
    user_id: str, data: SensorCreate, settings: Settings
) -> SensorDetail:
    """Version synchrone."""
    payload = {
        "sensorId": data.sensorId,
        "userId": user_id,
        "plantsId": data.plantsId,
    }
    if data.name is not None:
        payload["name"] = data.name
    if data.sensorType is not None:
        payload["sensorType"] = data.sensorType

    response = grow_logic_table("sensors").insert(payload).execute()
    if not response.data or len(response.data) == 0:
        raise ValueError("Insertion échouée")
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


async def add_sensor(
    user_id: str, data: SensorCreate, settings: Optional[Settings] = None
) -> SensorDetail:
    """Ajoute un capteur pour un utilisateur."""
    config = settings or get_settings()
    return await asyncio.to_thread(_insert_sensor_sync, user_id, data, config)
