"""
Route 1 : Liste des plantes d'un utilisateur (id + name uniquement).
GET /plants
"""

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import CurrentUser
from app.models.plant import PlantListItem
from app.services.plants_list_service import get_plants_list

router = APIRouter(prefix="/plants", tags=["Plantes"])


@router.get(
    "",
    response_model=list[PlantListItem],
    summary="Liste des plantes",
    description="Récupère la liste des plantes (id + name) de l'utilisateur connecté.",
)
async def list_plants(current_user: CurrentUser) -> list[PlantListItem]:
    """Retourne les plantes de l'utilisateur avec id et name."""
    user_id = current_user.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiant utilisateur manquant",
        )
    return await get_plants_list(user_id)
