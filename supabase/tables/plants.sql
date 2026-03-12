-- =============================================================================
-- GrowLogic - Table plants (schéma growLogic)
-- Plantes avec nom, type, famille, espèce et noms (normal/latin)
-- =============================================================================

CREATE TABLE IF NOT EXISTS "growLogic".plants (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    "createdAt" TIMESTAMPTZ DEFAULT NOW(),
    name VARCHAR(255) NOT NULL,
    personality VARCHAR(255),
    "plantType" VARCHAR(255),
    "userId" UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    "plantFamily" VARCHAR(255),
    "plantSpecies" VARCHAR(255) NOT NULL,
    "plantName" JSONB NOT NULL CHECK (
        "plantName" ? 'normalName' AND "plantName" ? 'latinName'
    )
);

-- Index pour les requêtes par utilisateur
CREATE INDEX IF NOT EXISTS idx_plants_user_id ON "growLogic".plants("userId");
