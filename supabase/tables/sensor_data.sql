-- =============================================================================
-- GrowLogic - Table sensor_data (schéma growLogic)
-- Données envoyées par les capteurs (température, humidité, etc.)
-- =============================================================================

CREATE TABLE IF NOT EXISTS "growLogic".sensor_data (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    "createdAt" TIMESTAMPTZ DEFAULT NOW(),
    "sensorsSupabaseId" UUID NOT NULL REFERENCES "growLogic".sensors(id) ON DELETE CASCADE,
    data JSONB NOT NULL,
    "collectedAt" DATE
);

-- Index pour les requêtes par capteur et par date
CREATE INDEX IF NOT EXISTS idx_sensor_data_sensor_id ON "growLogic".sensor_data("sensorsSupabaseId");
CREATE INDEX IF NOT EXISTS idx_sensor_data_collected_at ON "growLogic".sensor_data("collectedAt" DESC);
