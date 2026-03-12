"""
Routes pour le chat avec l'IA.
POST /chat : route de streaming pour discuter avec l'assistant jardinage.
"""

from typing import Optional

from fastapi import APIRouter, Depends

from app.core.security import CurrentUser
from app.models.chat import ChatRequest
from app.services.ollama_service import (
    build_context_from_sensor_data,
    create_streaming_response,
)
from app.services.sensor_service import get_latest_sensor_data

router = APIRouter(prefix="/chat", tags=["Chat IA"])


@router.post(
    "",
    summary="Chat avec l'assistant IA",
    description="Envoie un message et reçoit une réponse en streaming. "
    "L'IA utilise les données des capteurs pour personnaliser ses conseils.",
)
async def chat_stream(
    request: ChatRequest,
    current_user: CurrentUser,
    plant_id: Optional[str] = None,  # Query param optionnel
):
    """
    Réponse en streaming (Server-Sent Events).
    Format : data: {"content": "..."}
    """
    user_id = current_user.get("sub", "")

    # Injection de contexte : récupérer les données capteurs avant l'appel au LLM
    sensor_data = await get_latest_sensor_data(
        user_id=user_id,
        plant_id=plant_id,
    )
    context = build_context_from_sensor_data(sensor_data)

    return create_streaming_response(
        message=request.message,
        context=context,
    )
