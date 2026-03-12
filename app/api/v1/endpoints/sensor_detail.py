"""
Route 4 : Détails complets d'un capteur par ID.
GET /sensors/detail
Header: X-Sensor-Id (UUID du capteur)
"""

from fastapi import APIRouter, Depends, Header, HTTPException, status

from app.core.security import CurrentUser
from app.models.sensor import SensorDetail
from app.services.sensor_detail_service import get_sensor_detail

router = APIRouter(prefix="/sensors", tags=["Capteurs"])


@router.get(
    "/detail",
    response_model=SensorDetail,
    summary="Détails d'un capteur",
    description="Récupère toutes les infos d'un capteur. Passer l'ID dans le header X-Sensor-Id.",
)
async def get_sensor(
    current_user: CurrentUser,
    x_sensor_id: str | None = Header(None, alias="X-Sensor-Id"),
) -> SensorDetail:
    """Retourne les détails d'un capteur (ID passé dans le header X-Sensor-Id)."""
    if not x_sensor_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Header X-Sensor-Id requis",
        )
    user_id = current_user.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiant utilisateur manquant",
        )
    sensor = await get_sensor_detail(sensor_id=x_sensor_id, user_id=user_id)
    if sensor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Capteur non trouvé",
        )
    return sensor
