"""
Route 3 : Liste des capteurs d'un utilisateur.
GET /sensors
"""

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import CurrentUser
from app.models.sensor import SensorListItem
from app.services.sensors_list_service import get_sensors_list

router = APIRouter(prefix="/sensors", tags=["Capteurs"])


@router.get(
    "",
    response_model=list[SensorListItem],
    summary="Liste des capteurs",
    description="Récupère la liste des capteurs de l'utilisateur connecté.",
)
async def list_sensors(current_user: CurrentUser) -> list[SensorListItem]:
    """Retourne les capteurs de l'utilisateur."""
    user_id = current_user.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiant utilisateur manquant",
        )
    return await get_sensors_list(user_id)
