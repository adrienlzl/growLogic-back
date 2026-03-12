-- =============================================================================
-- GrowLogic - RLS pour la table sensors (schéma growLogic)
-- =============================================================================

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
