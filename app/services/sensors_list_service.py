"""
Service : liste des capteurs d'un utilisateur.
"""

import asyncio
from typing import Optional

from app.core.config import get_settings, Settings
from app.core.supabase_client import grow_logic_table
from app.models.sensor import SensorListItem


def _fetch_sensors_list_sync(user_id: str, settings: Settings) -> list[SensorListItem]:
    """Version synchrone."""
    response = (
        grow_logic_table("sensors")
        .select("*")
        .eq("userId", user_id)
        .execute()
    )
    if not response.data:
        return []
    result = []
    for row in response.data:
        plants_id = row.get("plantsId") or []
        if isinstance(plants_id, str):
            plants_id = []
        result.append(
            SensorListItem(
                id=str(row["id"]),
                sensorId=row["sensorId"],
                name=row.get("name"),
                sensorType=row.get("sensorType"),
                userId=str(row["userId"]),
                plantsId=plants_id,
                createdAt=row.get("createdAt"),
            )
        )
    return result


async def get_sensors_list(
    user_id: str, settings: Optional[Settings] = None
) -> list[SensorListItem]:
    """Récupère la liste des capteurs pour un utilisateur."""
    config = settings or get_settings()
    return await asyncio.to_thread(_fetch_sensors_list_sync, user_id, config)
