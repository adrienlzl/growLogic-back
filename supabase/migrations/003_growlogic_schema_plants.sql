-- =============================================================================
-- Migration 003 - Schéma growLogic et table plants
-- Exécuter dans l'éditeur SQL Supabase (Dashboard > SQL Editor)
-- Prérequis : migration 000 (expose schema)
-- =============================================================================

-- Table plants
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

CREATE INDEX IF NOT EXISTS idx_plants_user_id ON "growLogic".plants("userId");

-- RLS (Row Level Security)
ALTER TABLE "growLogic".plants ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own plants"
    ON "growLogic".plants FOR SELECT
    USING (auth.uid() = "userId");

CREATE POLICY "Users can insert own plants"
    ON "growLogic".plants FOR INSERT
    WITH CHECK (auth.uid() = "userId");
