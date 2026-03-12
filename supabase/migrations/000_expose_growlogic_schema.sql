-- =============================================================================
-- Migration 000 - Exposer le schéma growLogic à l'API Supabase
-- À exécuter AVANT les autres migrations growLogic
-- Permet au client Python (service_role) d'accéder aux tables
-- =============================================================================

CREATE SCHEMA IF NOT EXISTS "growLogic";

GRANT USAGE ON SCHEMA "growLogic" TO anon, authenticated, service_role;
GRANT ALL ON ALL TABLES IN SCHEMA "growLogic" TO anon, authenticated, service_role;
GRANT ALL ON ALL SEQUENCES IN SCHEMA "growLogic" TO anon, authenticated, service_role;
