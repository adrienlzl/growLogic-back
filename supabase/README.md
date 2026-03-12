# GrowLogic - Scripts Supabase

Documentation et trace des scripts SQL exécutés sur Supabase.

## Structure

```
supabase/
├── migrations/     # Scripts de migration (ordre d'exécution)
├── tables/         # Définitions des tables (référence)
└── functions/      # RLS et règles PostgREST (référence)
```

## Ordre d'exécution

0. **migrations/000_expose_growlogic_schema.sql** — Expose le schéma growLogic à l'API
1. **migrations/001_initial_schema.sql** — Table `sensor_readings` (schema public) + RLS
2. **migrations/002_plants_table.sql** — Ancienne table plants (optionnel, schema public)
3. **migrations/003_growlogic_schema_plants.sql** — Schéma `growLogic` + table `plants` + RLS
4. **migrations/004_sensors_table.sql** — Table `sensors` + RLS
5. **migrations/005_sensor_data_table.sql** — Table `sensor_data` + RLS

## Utilisation

Copier-coller chaque fichier dans **Supabase Dashboard > SQL Editor** et exécuter.

Les dossiers `tables/` et `functions/` servent de documentation ; les migrations contiennent le SQL complet à exécuter.
