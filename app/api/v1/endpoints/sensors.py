"""
Routes pour les données des capteurs IoT.
GET /status : récupère les dernières données température et humidité du sol.
"""

from typing import Annotated, Optional

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import CurrentUser
from app.models.sensor import SensorStatusResponse
from app.services.sensor_service import get_latest_sensor_data

router = APIRouter(prefix="/status", tags=["Capteurs"])


@router.get(
    "",
    response_model=SensorStatusResponse,
    summary="Dernières données capteurs",
    description="Récupère les dernières données de température et d'humidité du sol.",
)
async def get_sensor_status(
    current_user: CurrentUser,
    plant_id: Optional[str] = None,
) -> SensorStatusResponse:
    """
    Retourne les dernières données des capteurs pour l'utilisateur connecté.

    - **plant_id** : Optionnel. Filtre par ID de plante.
    """
    user_id = current_user.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiant utilisateur manquant",
        )

    sensor_data = await get_latest_sensor_data(user_id=user_id, plant_id=plant_id)

    if sensor_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Aucune donnée de capteur trouvée pour cet utilisateur",
        )

    return sensor_data
