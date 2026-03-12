"""
Schémas Pydantic pour le chat avec l'IA.
"""

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Requête pour POST /chat."""

    message: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Message de l'utilisateur pour l'assistant IA",
    )


class ChatContext(BaseModel):
    """
    Contexte injecté dans le prompt avant l'appel au LLM.
    Données des capteurs pour enrichir les réponses de l'IA.
    """

    temperature: float = Field(..., description="Température actuelle en °C")
    soil_humidity: float = Field(..., description="Humidité du sol en %")
    has_sensor_data: bool = Field(
        default=True,
        description="True si des données capteurs sont disponibles",
    )
