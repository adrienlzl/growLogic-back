-- =============================================================================
-- GrowLogic - RLS pour la table plants (schéma growLogic)
-- =============================================================================

ALTER TABLE "growLogic".plants ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own plants"
    ON "growLogic".plants FOR SELECT
    USING (auth.uid() = "userId");

CREATE POLICY "Users can insert own plants"
    ON "growLogic".plants FOR INSERT
    WITH CHECK (auth.uid() = "userId");
