"""
Service : liste des plantes d'un utilisateur (id + name uniquement).
"""

import asyncio
from typing import Optional

from app.core.config import get_settings, Settings
from app.core.supabase_client import grow_logic_table
from app.models.plant import PlantListItem


def _fetch_plants_list_sync(user_id: str, settings: Settings) -> list[PlantListItem]:
    """Version synchrone."""
    response = (
        grow_logic_table("plants")
        .select("id, name")
        .eq("userId", user_id)
        .execute()
    )
    if not response.data:
        return []
    return [PlantListItem(id=row["id"], name=row["name"]) for row in response.data]


async def get_plants_list(user_id: str, settings: Optional[Settings] = None) -> list[PlantListItem]:
    """Récupère la liste des plantes (id + name) pour un utilisateur."""
    config = settings or get_settings()
    return await asyncio.to_thread(_fetch_plants_list_sync, user_id, config)
