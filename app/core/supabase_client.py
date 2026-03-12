"""
Client Supabase pour le schéma growLogic.
Utilise la clé service_role pour les opérations backend (bypass RLS).
"""

from functools import lru_cache

from supabase import Client, create_client
from supabase.lib.client_options import ClientOptions

from app.core.config import get_settings


@lru_cache
def get_growlogic_client() -> Client:
    """Retourne le client Supabase configuré pour le schéma growLogic."""
    settings = get_settings()
    key = settings.supabase_service_role_key or settings.supabase_anon_key
    options = ClientOptions(schema="growLogic")
    return create_client(settings.supabase_url, key, options=options)


def grow_logic_table(table_name: str):
    """Retourne le builder pour une table du schéma growLogic."""
    return get_growlogic_client().table(table_name)
