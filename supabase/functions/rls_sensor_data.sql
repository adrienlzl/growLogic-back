-- =============================================================================
-- GrowLogic - RLS pour la table sensor_data (schéma growLogic)
-- L'insert se fait via le backend (Arduino → API) avec la clé service
-- =============================================================================

ALTER TABLE "growLogic".sensor_data ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own sensor data"
    ON "growLogic".sensor_data FOR SELECT
    USING (
        "sensorsSupabaseId" IN (
            SELECT id FROM "growLogic".sensors WHERE "userId" = auth.uid()
        )
    );
