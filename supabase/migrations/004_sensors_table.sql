-- =============================================================================
-- Migration 004 - Table sensors (schéma growLogic)
-- Exécuter dans l'éditeur SQL Supabase (Dashboard > SQL Editor)
-- =============================================================================

CREATE TABLE IF NOT EXISTS "growLogic".sensors (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    "createdAt" TIMESTAMPTZ DEFAULT NOW(),
    "sensorId" VARCHAR(255) NOT NULL,
    "sensorType" VARCHAR(255),
    "userId" UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    "plantsId" JSONB DEFAULT '[]'::jsonb
);

CREATE INDEX IF NOT EXISTS idx_sensors_user_id ON "growLogic".sensors("userId");
CREATE UNIQUE INDEX IF NOT EXISTS idx_sensors_sensor_id_user ON "growLogic".sensors("sensorId", "userId");

-- RLS (Row Level Security)
ALTER TABLE "growLogic".sensors ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own sensors"
    ON "growLogic".sensors FOR SELECT
    USING (auth.uid() = "userId");

CREATE POLICY "Users can insert own sensors"
    ON "growLogic".sensors FOR INSERT
    WITH CHECK (auth.uid() = "userId");

CREATE POLICY "Users can update own sensors"
    ON "growLogic".sensors FOR UPDATE
    USING (auth.uid() = "userId");

CREATE POLICY "Users can delete own sensors"
    ON "growLogic".sensors FOR DELETE
    USING (auth.uid() = "userId");
