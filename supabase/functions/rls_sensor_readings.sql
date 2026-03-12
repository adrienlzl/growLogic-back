-- =============================================================================
-- GrowLogic - RLS (Row Level Security) pour sensor_readings
-- Règles PostgREST : chaque utilisateur n'accède qu'à ses propres données
-- =============================================================================

ALTER TABLE sensor_readings ENABLE ROW LEVEL SECURITY;

-- Lecture : uniquement ses propres relevés
CREATE POLICY "Users can read own sensor data"
    ON sensor_readings FOR SELECT
    USING (auth.uid() = user_id);

-- Insertion : uniquement pour son user_id
CREATE POLICY "Users can insert own sensor data"
    ON sensor_readings FOR INSERT
    WITH CHECK (auth.uid() = user_id);
