"""
Route 6 : Ajouter une plante.
POST /plants
"""

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import CurrentUser
from app.models.plant import PlantCreate, PlantDetail
from app.services.plant_add_service import add_plant

router = APIRouter(prefix="/plants", tags=["Plantes"])


@router.post(
    "",
    response_model=PlantDetail,
    status_code=status.HTTP_201_CREATED,
    summary="Ajouter une plante",
    description="Crée une nouvelle plante pour l'utilisateur connecté.",
)
async def create_plant(
    data: PlantCreate,
    current_user: CurrentUser,
) -> PlantDetail:
    """Ajoute une plante."""
    user_id = current_user.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiant utilisateur manquant",
        )
    try:
        return await add_plant(user_id=user_id, data=data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e),
        )
