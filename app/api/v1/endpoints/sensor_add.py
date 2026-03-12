"""
Route 5 : Ajouter un capteur.
POST /sensors
"""

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import CurrentUser
from app.models.sensor import SensorCreate, SensorDetail
from app.services.sensor_add_service import add_sensor

router = APIRouter(prefix="/sensors", tags=["Capteurs"])


@router.post(
    "",
    response_model=SensorDetail,
    status_code=status.HTTP_201_CREATED,
    summary="Ajouter un capteur",
    description="Crée un nouveau capteur pour l'utilisateur connecté.",
)
async def create_sensor(
    data: SensorCreate,
    current_user: CurrentUser,
) -> SensorDetail:
    """Ajoute un capteur."""
    user_id = current_user.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiant utilisateur manquant",
        )
    try:
        return await add_sensor(user_id=user_id, data=data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e),
        )
