"""
Route 7 : Données des capteurs (sensor_data) pour un utilisateur.
GET /sensor-data
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.core.security import CurrentUser
from app.models.sensor_data import SensorDataItem
from app.services.sensor_data_list_service import get_sensor_data_list

router = APIRouter(prefix="/sensor-data", tags=["Données capteurs"])


@router.get(
    "",
    response_model=list[SensorDataItem],
    summary="Données des capteurs",
    description="Récupère les données (sensor_data) des capteurs de l'utilisateur.",
)
async def list_sensor_data(
    current_user: CurrentUser,
    limit: int = Query(100, ge=1, le=500, description="Nombre max de résultats"),
) -> list[SensorDataItem]:
    """Retourne les données des capteurs de l'utilisateur."""
    user_id = current_user.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiant utilisateur manquant",
        )
    return await get_sensor_data_list(user_id=user_id, limit=limit)
