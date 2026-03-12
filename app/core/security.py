"""
Middleware et dépendances de sécurité pour la vérification JWT Supabase.
Valide les tokens envoyés par le frontend Angular (Supabase Auth).
"""

from typing import Annotated, Any

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.config import get_settings, Settings

# Schéma d'authentification Bearer pour extraire le token du header Authorization
security = HTTPBearer(auto_error=False)


async def verify_supabase_jwt(
    credentials: Annotated[
        HTTPAuthorizationCredentials | None,
        Depends(security),
    ],
    settings: Annotated[Settings, Depends(get_settings)],
) -> dict[str, Any]:
    """
    Vérifie le token JWT Supabase et retourne le payload décodé.

    Le token est attendu dans le header : Authorization: Bearer <token>

    Args:
        credentials: Credentials extraites par HTTPBearer
        settings: Configuration de l'application

    Returns:
        Payload du JWT décodé (contient email, sub, role, etc.)

    Raises:
        HTTPException 401: Si le token est absent ou invalide
    """
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token d'authentification manquant",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not settings.supabase_jwt_secret:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Configuration JWT manquante (SUPABASE_JWT_SECRET)",
        )

    try:
        payload = jwt.decode(
            credentials.credentials,
            settings.supabase_jwt_secret,
            audience="authenticated",
            algorithms=["HS256"],
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expiré",
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide",
        )


# Type alias pour injection dans les routes protégées
CurrentUser = Annotated[dict[str, Any], Depends(verify_supabase_jwt)]
