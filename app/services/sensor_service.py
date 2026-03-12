"""
Service de récupération des données capteurs depuis Supabase.
Récupère température et humidité du sol pour l'injection de contexte IA.
"""

import asyncio
from typing import Optional

from supabase import Client, create_client

from app.core.config import get_settings, Settings
from app.models.sensor import SensorStatusResponse


def _fetch_sensor_data_sync(
    config: Settings,
    user_id: str,
    plant_id: Optional[str],
) -> SensorStatusResponse | None:
    """Version synchrone de la récupération (Supabase client est sync)."""
    client: Client = create_client(
        config.supabase_url,
        config.supabase_anon_key,
    )
    query = (
        client.table("sensor_readings")
        .select("temperature, soil_humidity, recorded_at, plant_id")
        .eq("user_id", user_id)
        .order("recorded_at", desc=True)
        .limit(1)
    )
    if plant_id:
        query = query.eq("plant_id", plant_id)
    response = query.execute()
    if not response.data or len(response.data) == 0:
        return None
    row = response.data[0]
    return SensorStatusResponse(
        temperature=float(row["temperature"]),
        soil_humidity=float(row["soil_humidity"]),
        recorded_at=row["recorded_at"],
        plant_id=row.get("plant_id"),
    )


async def get_latest_sensor_data(
    user_id: str,
    plant_id: Optional[str] = None,
    settings: Optional[Settings] = None,
) -> SensorStatusResponse | None:
    """
    Récupère les dernières données de température et d'humidité du sol
    depuis Supabase pour un utilisateur donné.

    Args:
        user_id: ID de l'utilisateur (sub du JWT)
        plant_id: ID optionnel de la plante pour filtrer
        settings: Configuration (injectée pour les tests)

    Returns:
        SensorStatusResponse si des données existent, None sinon
    """
    config = settings or get_settings()

    if not config.supabase_url or not config.supabase_anon_key:
        return None

    # Exécution dans un thread pour ne pas bloquer l'event loop (client Supabase sync)
    return await asyncio.to_thread(
        _fetch_sensor_data_sync,
        config,
        user_id,
        plant_id,
    )
