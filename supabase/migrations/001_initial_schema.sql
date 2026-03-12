-- =============================================================================
-- Migration 001 - Schéma initial GrowLogic
-- Exécuter dans l'éditeur SQL Supabase (Dashboard > SQL Editor)
-- =============================================================================

-- --- TABLES ---

CREATE TABLE IF NOT EXISTS sensor_readings (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    plant_id UUID,
    temperature DECIMAL(5, 2) NOT NULL,
    soil_humidity DECIMAL(5, 2) NOT NULL,
    recorded_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_sensor_readings_user_id ON sensor_readings(user_id);
CREATE INDEX IF NOT EXISTS idx_sensor_readings_plant_id ON sensor_readings(plant_id);
CREATE INDEX IF NOT EXISTS idx_sensor_readings_recorded_at ON sensor_readings(recorded_at DESC);

-- --- RLS sensor_readings ---

ALTER TABLE sensor_readings ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own sensor data"
    ON sensor_readings FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own sensor data"
    ON sensor_readings FOR INSERT
    WITH CHECK (auth.uid() = user_id);
