-- =============================================================================
-- Migration 005 - Table sensor_data (schéma growLogic)
-- Exécuter dans l'éditeur SQL Supabase (Dashboard > SQL Editor)
-- =============================================================================

CREATE TABLE IF NOT EXISTS "growLogic".sensor_data (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    "createdAt" TIMESTAMPTZ DEFAULT NOW(),
    "sensorsSupabaseId" UUID NOT NULL REFERENCES "growLogic".sensors(id) ON DELETE CASCADE,
    data JSONB NOT NULL,
    "collectedAt" DATE
);

CREATE INDEX IF NOT EXISTS idx_sensor_data_sensor_id ON "growLogic".sensor_data("sensorsSupabaseId");
CREATE INDEX IF NOT EXISTS idx_sensor_data_collected_at ON "growLogic".sensor_data("collectedAt" DESC);

-- RLS : l'utilisateur ne voit que les données des capteurs qu'il possède
ALTER TABLE "growLogic".sensor_data ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own sensor data"
    ON "growLogic".sensor_data FOR SELECT
    USING (
        "sensorsSupabaseId" IN (
            SELECT id FROM "growLogic".sensors WHERE "userId" = auth.uid()
        )
    );
