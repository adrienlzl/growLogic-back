"""
Service : ajout d'une nouvelle plante.
"""

import asyncio
from typing import Optional

from app.core.config import get_settings, Settings
from app.core.supabase_client import grow_logic_table
from app.models.plant import PlantCreate, PlantDetail


def _insert_plant_sync(
    user_id: str, data: PlantCreate, settings: Settings
) -> PlantDetail:
    """Version synchrone."""
    payload = {
        "name": data.name,
        "userId": user_id,
        "plantSpecies": data.plantSpecies,
        "plantName": data.plantName.model_dump(),
    }
    if data.personality is not None:
        payload["personality"] = data.personality
    if data.plantType is not None:
        payload["plantType"] = data.plantType
    if data.plantFamily is not None:
        payload["plantFamily"] = data.plantFamily

    response = grow_logic_table("plants").insert(payload).execute()
    if not response.data or len(response.data) == 0:
        raise ValueError("Insertion échouée")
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


async def add_plant(
    user_id: str, data: PlantCreate, settings: Optional[Settings] = None
) -> PlantDetail:
    """Ajoute une plante pour un utilisateur."""
    config = settings or get_settings()
    return await asyncio.to_thread(_insert_plant_sync, user_id, data, config)
