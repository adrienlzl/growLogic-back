-- =============================================================================
-- GrowLogic - Table sensors (schéma growLogic)
-- Capteurs IoT : un capteur peut être associé à plusieurs plantes
-- =============================================================================

CREATE TABLE IF NOT EXISTS "growLogic".sensors (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    "createdAt" TIMESTAMPTZ DEFAULT NOW(),
    "sensorId" VARCHAR(255) NOT NULL,
    "name" VARCHAR(255),
    "sensorType" VARCHAR(255),
    "userId" UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    "plantsId" JSONB DEFAULT '[]'::jsonb
);

-- Index pour les requêtes par utilisateur et par sensorId (Arduino)
CREATE INDEX IF NOT EXISTS idx_sensors_user_id ON "growLogic".sensors("userId");
CREATE UNIQUE INDEX IF NOT EXISTS idx_sensors_sensor_id_user ON "growLogic".sensors("sensorId", "userId");
