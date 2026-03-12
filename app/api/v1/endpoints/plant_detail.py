"""
Route 2 : Détails complets d'une plante par ID.
GET /plants/detail
Header: X-Plant-Id (UUID de la plante)
"""

from fastapi import APIRouter, Depends, Header, HTTPException, status

from app.core.security import CurrentUser
from app.models.plant import PlantDetail
from app.services.plant_detail_service import get_plant_detail

router = APIRouter(prefix="/plants", tags=["Plantes"])


@router.get(
    "/detail",
    response_model=PlantDetail,
    summary="Détails d'une plante",
    description="Récupère toutes les infos d'une plante. Passer l'ID dans le header X-Plant-Id.",
)
async def get_plant(
    current_user: CurrentUser,
    x_plant_id: str | None = Header(None, alias="X-Plant-Id"),
) -> PlantDetail:
    """Retourne les détails d'une plante (ID passé dans le header X-Plant-Id)."""
    if not x_plant_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Header X-Plant-Id requis",
        )
    user_id = current_user.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiant utilisateur manquant",
        )
    plant = await get_plant_detail(plant_id=x_plant_id, user_id=user_id)
    if plant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plante non trouvée",
        )
    return plant
