"""
Service d'interaction avec Ollama pour le chat IA.
Supporte le streaming pour une expérience utilisateur fluide.
"""

import json
from typing import Generator, Optional

import ollama
from fastapi.responses import StreamingResponse

from app.core.config import get_settings, Settings
from app.models.chat import ChatContext
from app.models.sensor import SensorStatusResponse


def _build_system_prompt(context: ChatContext) -> str:
    """
    Construit le prompt système injectant le contexte des capteurs.
    L'IA peut ainsi donner des conseils personnalisés selon les données.
    """
    if context.has_sensor_data:
        return f"""Tu es un assistant expert en jardinage et plantes d'intérieur pour l'application GrowLogic.
Tu aides l'utilisateur à prendre soin de ses plantes connectées.

Contexte actuel des capteurs de la plante :
- Température : {context.temperature}°C
- Humidité du sol : {context.soil_humidity}%

Utilise ces données pour donner des conseils personnalisés (arrosage, exposition, etc.).
Réponds de manière concise et utile en français."""
    else:
        return """Tu es un assistant expert en jardinage et plantes d'intérieur pour l'application GrowLogic.
Tu aides l'utilisateur à prendre soin de ses plantes.
Aucune donnée de capteur n'est disponible pour le moment. Réponds de manière générale.
Réponds de manière concise et utile en français."""


def stream_chat_response(
    message: str,
    context: ChatContext,
    settings: Optional[Settings] = None,
) -> Generator[str, None, None]:
    """
    Interroge Ollama en mode streaming et yield les chunks de réponse.

    Args:
        message: Message de l'utilisateur
        context: Contexte des capteurs (température, humidité)
        settings: Configuration (optionnel)

    Yields:
        Chunks de texte au format SSE (Server-Sent Events)
    """
    config = settings or get_settings()
    system_prompt = _build_system_prompt(context)

    try:
        stream = ollama.chat(
            model=config.ollama_model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message},
            ],
            stream=True,
            host=config.ollama_base_url,
        )
        for chunk in stream:
            if chunk.get("message", {}).get("content"):
                content = chunk["message"]["content"]
                yield f"data: {json.dumps({'content': content})}\n\n"
    except ollama.ResponseError as e:
        yield f"data: {json.dumps({'error': str(e)})}\n\n"


def create_streaming_response(
    message: str,
    context: ChatContext,
    settings: Optional[Settings] = None,
) -> StreamingResponse:
    """
    Crée une StreamingResponse FastAPI pour le chat.

    Args:
        message: Message de l'utilisateur
        context: Contexte des capteurs
        settings: Configuration optionnelle

    Returns:
        StreamingResponse avec content-type text/event-stream
    """
    return StreamingResponse(
        stream_chat_response(message, context, settings),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


def build_context_from_sensor_data(
    sensor_data: SensorStatusResponse | None,
) -> ChatContext:
    """
    Transforme les données capteurs en ChatContext pour l'injection.

    Args:
        sensor_data: Données des capteurs ou None

    Returns:
        ChatContext prêt pour le prompt
    """
    if sensor_data is None:
        return ChatContext(
            temperature=0.0,
            soil_humidity=0.0,
            has_sensor_data=False,
        )
    return ChatContext(
        temperature=sensor_data.temperature,
        soil_humidity=sensor_data.soil_humidity,
        has_sensor_data=True,
    )
