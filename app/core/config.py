"""
Configuration de l'application via variables d'environnement.
Centralise toutes les constantes et paramètres configurables.
"""

from functools import lru_cache
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Paramètres de l'application chargés depuis les variables d'environnement.
    Utilise un fichier .env à la racine du projet si présent.
    """

    # === Supabase ===
    supabase_url: str = Field(
        default="",
        description="URL du projet Supabase (ex: https://xxx.supabase.co)",
    )
    supabase_anon_key: str = Field(
        default="",
        description="Clé anonyme Supabase pour les requêtes client",
    )
    supabase_jwt_secret: str = Field(
        default="",
        description="JWT Secret pour vérifier les tokens Supabase Auth",
    )
    supabase_service_role_key: str = Field(
        default="",
        description="Clé service Supabase (bypass RLS) pour les opérations backend",
    )

    # === Ollama ===
    ollama_base_url: str = Field(
        default="http://localhost:11434",
        description="URL de base du serveur Ollama",
    )
    ollama_model: str = Field(
        default="llama3.2",
        description="Modèle Ollama à utiliser pour le chat",
    )

    # === Application ===
    app_name: str = Field(default="GrowLogic API", description="Nom de l'API")
    debug: bool = Field(default=False, description="Mode debug")
    cors_origins: str = Field(
        default="http://localhost:4200",
        description="Origines CORS autorisées (séparées par des virgules)",
    )

    @property
    def cors_origins_list(self) -> list[str]:
        """Retourne la liste des origines CORS."""
        return [origin.strip() for origin in self.cors_origins.split(",")]

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": False,
    }


@lru_cache
def get_settings() -> Settings:
    """
    Retourne une instance singleton des paramètres.
    Utilise le cache pour éviter de recharger le fichier .env à chaque appel.
    """
    return Settings()
