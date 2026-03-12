"""
Service : détails complets d'une plante par son ID.
"""

import asyncio
from typing import Optional

from app.core.config import get_settings, Settings
from app.core.supabase_client import grow_logic_table
from app.models.plant import PlantDetail


def _fetch_plant_detail_sync(
    plant_id: str, user_id: str, settings: Settings
) -> PlantDetail | None:
    """Version synchrone."""
    response = (
        grow_logic_table("plants")
        .select("*")
        .eq("id", plant_id)
        .eq("userId", user_id)
        .execute()
    )
    if not response.data or len(response.data) == 0:
        return None
    row = response.data[0]
    return PlantDetail(
        id=str(row["id"]),
        createdAt=row["createdAt"],
        name=row["name"],
        personality=row.get("personality"),
        plantType=row.get("plantType"),
        userId=str(row["userId"]),
        plantFamily=row.get("plantFamily"),
        plantSpecies=row["plantSpecies"],
        plantName=row["plantName"],
    )


async def get_plant_detail(
    plant_id: str, user_id: str, settings: Optional[Settings] = None
) -> PlantDetail | None:
    """Récupère les détails d'une plante (vérifie que l'utilisateur en est propriétaire)."""
    config = settings or get_settings()
    return await asyncio.to_thread(
        _fetch_plant_detail_sync, plant_id, user_id, config
    )
