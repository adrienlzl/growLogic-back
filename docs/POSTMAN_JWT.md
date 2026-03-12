# Tester les routes avec Postman et le JWT Supabase

## 1. Récupérer ton token JWT Supabase

### Option A : Depuis le Dashboard Supabase (le plus simple)

1. Va sur [Supabase Dashboard](https://supabase.com/dashboard)
2. Ouvre ton projet **GrowLogic**
3. Menu **Authentication** > **Users**
4. Si tu n’as pas encore d’utilisateur : **Add user** > **Create new user** (email + mot de passe)
5. Clique sur l’utilisateur
6. Onglet **Tokens** : tu peux générer un token de test (si disponible)

### Option B : Via l’API Supabase Auth (recommandé)

1. **Requête POST** pour te connecter :

   ```
   POST https://<TON_PROJECT_REF>.supabase.co/auth/v1/token?grant_type=password
   ```

   **Headers :**
   - `Content-Type: application/json`
   - `apikey: <SUPABASE_ANON_KEY>`

   **Body (raw JSON) :**
   ```json
   {
     "email": "ton-email@exemple.com",
     "password": "ton-mot-de-passe"
   }
   ```

2. Dans la réponse, récupère le champ **`access_token`** : c’est ton JWT.

### Option C : Depuis ton front Angular

1. Connecte-toi dans l’app Angular
2. Ouvre les DevTools (F12) > **Application** > **Local Storage**
3. Cherche la clé `sb-<project-ref>-auth-token`
4. La valeur est un JSON : parse-le et récupère `access_token`

---

## 2. Configurer Postman

### Header commun à toutes les routes protégées

| Clé              | Valeur                    |
|------------------|---------------------------|
| `Authorization`  | `Bearer <ton_access_token>` |
| `Content-Type`   | `application/json`        |

### Exemple

- **Authorization** : `Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`

---

## 3. Routes à tester

Base URL : `http://localhost:8000/api/v1` (ou l’URL de ton API)

| # | Méthode | Route | Description |
|---|---------|-------|-------------|
| 1 | GET | `/plants` | Liste des plantes (id + name) |
| 2 | GET | `/plants/detail` | Détails d’une plante (header `X-Plant-Id`) |
| 3 | GET | `/sensors` | Liste des capteurs |
| 4 | GET | `/sensors/detail` | Détails d’un capteur (header `X-Sensor-Id`) |
| 5 | POST | `/sensors` | Ajouter un capteur |
| 6 | POST | `/plants` | Ajouter une plante |
| 7 | GET | `/sensor-data` | Données des capteurs |

---

## 4. Exemples de requêtes Postman

### Route 1 – Liste des plantes
```
GET http://localhost:8000/api/v1/plants
Authorization: Bearer <ton_jwt>
```

### Route 2 – Détails d’une plante
```
GET http://localhost:8000/api/v1/plants/detail
Authorization: Bearer <ton_jwt>
X-Plant-Id: <uuid-de-la-plante>
```

### Route 3 – Liste des capteurs
```
GET http://localhost:8000/api/v1/sensors
Authorization: Bearer <ton_jwt>
```

### Route 4 – Détails d’un capteur
```
GET http://localhost:8000/api/v1/sensors/detail
Authorization: Bearer <ton_jwt>
X-Sensor-Id: <uuid-du-capteur>
```

### Route 5 – Ajouter un capteur
```
POST http://localhost:8000/api/v1/sensors
Authorization: Bearer <ton_jwt>
Content-Type: application/json

{
  "sensorId": "arduino-001",
  "sensorType": "temperature",
  "plantsId": []
}
```

### Route 6 – Ajouter une plante
```
POST http://localhost:8000/api/v1/plants
Authorization: Bearer <ton_jwt>
Content-Type: application/json

{
  "name": "Mon Monstera",
  "plantSpecies": "Monstera deliciosa",
  "plantName": {
    "normalName": "Monstère",
    "latinName": "Monstera deliciosa"
  }
}
```

### Route 7 – Données des capteurs
```
GET http://localhost:8000/api/v1/sensor-data?limit=50
Authorization: Bearer <ton_jwt>
```

---

## 5. Erreurs possibles

| Code | Signification |
|------|---------------|
| 401 | Token manquant, expiré ou invalide |
| 404 | Plante ou capteur non trouvé |
| 400 | Header manquant (X-Plant-Id ou X-Sensor-Id) |

---

## 6. Durée de vie du token

Le JWT Supabase expire généralement après **1 heure**.  
Si tu reçois un 401, reconnecte-toi pour obtenir un nouveau token.
