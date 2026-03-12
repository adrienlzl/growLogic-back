-- =============================================================================
-- Migration 002 - Table plants (optionnelle)
-- Exécuter si vous souhaitez gérer des plantes distinctes
-- =============================================================================

CREATE TABLE IF NOT EXISTS plants (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    species VARCHAR(255),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_plants_user_id ON plants(user_id);

ALTER TABLE plants ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own plants"
    ON plants FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own plants"
    ON plants FOR INSERT
    WITH CHECK (auth.uid() = user_id);
