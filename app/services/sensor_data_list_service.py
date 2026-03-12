"""
Service : liste des données capteurs (sensor_data) pour un utilisateur.
Récupère les données des capteurs appartenant à l'utilisateur.
"""

import asyncio
from typing import Optional

from app.core.config import get_settings, Settings
from app.core.supabase_client import grow_logic_table
from app.models.sensor_data import SensorDataItem


def _fetch_sensor_data_list_sync(
    user_id: str, settings: Settings, limit: int = 100
) -> list[SensorDataItem]:
    """
    Récupère les sensor_data des capteurs de l'utilisateur.
    On récupère d'abord les IDs des capteurs, puis les données.
    """
    # 1. Récupérer les IDs des capteurs de l'utilisateur
    sensors_response = (
        grow_logic_table("sensors")
        .select("id")
        .eq("userId", user_id)
        .execute()
    )
    if not sensors_response.data:
        return []
    sensor_ids = [str(row["id"]) for row in sensors_response.data]

    # 2. Récupérer les sensor_data pour ces capteurs
    # PostgREST: .in_("sensorsSupabaseId", sensor_ids)
    response = (
        grow_logic_table("sensor_data")
        .select("*")
        .in_("sensorsSupabaseId", sensor_ids)
        .order("createdAt", desc=True)
        .limit(limit)
        .execute()
    )
    if not response.data:
        return []
    return [
        SensorDataItem(
            id=str(row["id"]),
            createdAt=row["createdAt"],
            sensorsSupabaseId=str(row["sensorsSupabaseId"]),
            data=row["data"],
            collectedAt=row.get("collectedAt"),
        )
        for row in response.data
    ]


async def get_sensor_data_list(
    user_id: str,
    settings: Optional[Settings] = None,
    limit: int = 100,
) -> list[SensorDataItem]:
    """Récupère les données des capteurs pour un utilisateur."""
    config = settings or get_settings()
    return await asyncio.to_thread(
        _fetch_sensor_data_list_sync, user_id, config, limit
    )
