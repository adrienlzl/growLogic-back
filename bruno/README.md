# Bruno - Tester l'API GrowLogic

## Télécharger Bruno

1. Va sur **https://www.usebruno.com/downloads**
2. Télécharge la version pour ton OS (Windows, Mac, Linux)
3. Installe Bruno

---

## Importer la collection

1. Ouvre **Bruno**
2. Clique sur **Open Collection** (ou `Ctrl+O` / `Cmd+O`)
3. Navigue jusqu'au dossier **`bruno`** de ce projet
4. Sélectionne le dossier et valide
5. La collection "GrowLogic API" s'affiche avec toutes les routes

> Tu n'importes pas un fichier : tu ouvres directement le dossier `bruno` du projet. Bruno lit les fichiers `.bru` à l'intérieur.

---

## Configurer le token

1. En haut à droite : **Environments** > **local**
2. Clique sur **local** pour éditer
3. Remplis **token** avec ton JWT Supabase (voir `docs/POSTMAN_JWT.md`)

---

## Bruno et le code sont synchronisés

La collection Bruno est **dans le projet** (dossier `bruno/`). Les requêtes sont des fichiers `.bru` versionnés avec le code.

| Action | Résultat |
|--------|----------|
| **git pull** | Bruno détecte les nouveaux fichiers et met à jour la collection |
| **Nouvelle route dans l'API** | Ajoute un fichier `.bru` dans `bruno/`, commit → toute l'équipe a la route |
| **Modification d'une requête** | Le fichier `.bru` est modifié → commit pour partager |

Pas d'export/import manuel : Bruno lit directement les fichiers du projet.
