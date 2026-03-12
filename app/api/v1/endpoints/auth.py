"""
Routes pour l'authentification.
Endpoints pour vérifier le token et obtenir les infos utilisateur.
"""

from fastapi import APIRouter, Depends

from app.core.security import CurrentUser

router = APIRouter(prefix="/auth", tags=["Authentification"])


@router.get(
    "/me",
    summary="Utilisateur connecté",
    description="Retourne les informations de l'utilisateur authentifié.",
)
async def get_current_user(current_user: CurrentUser) -> dict:
    """
    Retourne le payload du JWT décodé (email, sub, etc.).
    Utile pour vérifier que l'authentification fonctionne.
    """
    return {
        "sub": current_user.get("sub"),
        "email": current_user.get("email"),
        "role": current_user.get("role"),
    }
