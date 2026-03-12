-- =============================================================================
-- GrowLogic - Table plants (optionnelle)
-- Plantes associées aux utilisateurs pour le filtrage des capteurs
-- =============================================================================

CREATE TABLE IF NOT EXISTS plants (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    species VARCHAR(255),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Lien optionnel : sensor_readings.plant_id -> plants.id
-- À exécuter après sensor_readings si la table existe déjà
-- ALTER TABLE sensor_readings ADD CONSTRAINT fk_plant
--     FOREIGN KEY (plant_id) REFERENCES plants(id) ON DELETE SET NULL;
