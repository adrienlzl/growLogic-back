-- =============================================================================
-- GrowLogic - RLS pour la table plants (si utilisée)
-- =============================================================================

ALTER TABLE plants ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own plants"
    ON plants FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own plants"
    ON plants FOR INSERT
    WITH CHECK (auth.uid() = user_id);
