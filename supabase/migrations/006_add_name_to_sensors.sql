-- Migration 006 : Ajout de la colonne "name" à la table sensors
ALTER TABLE "growLogic".sensors
ADD COLUMN IF NOT EXISTS "name" VARCHAR(255);
