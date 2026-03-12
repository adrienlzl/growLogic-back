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

1. **migrations/001_initial_schema.sql** — Table `sensor_readings` + RLS
2. **migrations/002_plants_table.sql** — Table `plants` (optionnel)

## Utilisation

Copier-coller chaque fichier dans **Supabase Dashboard > SQL Editor** et exécuter.

Les dossiers `tables/` et `functions/` servent de documentation ; les migrations contiennent le SQL complet à exécuter.
