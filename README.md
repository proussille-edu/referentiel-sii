# Référentiel SII

Programmes officiels de technologie (collège) et de sciences de l'ingénieur (lycée), publiés avec GitHub Pages :
https://proussille-edu.github.io/referentiel-sii/

| Partie | Statut | Adresse |
|---|---|---|
| Collège, technologie cycle 4 (5e, 4e, 3e) | En ligne | `/college/` |
| Lycée, STI2D | À venir | `/lycee/` (réservé) |

## Organisation du dépôt

Chaque partie a ses propres dossiers, pour que collège et lycée puissent évoluer séparément.

| Dossier ou fichier | Rôle |
|---|---|
| `index.html` | Accueil commun (choix collège / lycée). |
| `_layouts/`, `_includes/`, `assets/` | Mise en page, styles et recherche communs. Les gabarits propres à une partie sont préfixés (`college_niveau.html`). |
| `college/` | Pages du collège : `5e/`, `4e/`, `3e/`, `programme/`, `preambule/`, `referentiel.json`. |
| `_data/college/cycle4.yml` | **Source unique** du collège : thèmes, compétences, sous-thèmes T1-T22, 114 repères (libellés exacts du BO), connaissances, liens CRCN et disciplinaires. |
| `_data/college/niveaux.yml` | Ordre des niveaux (5e, 4e, 3e). |
| `sources/college/` | Texte intégral de l'annexe du BO, avec statut réglementaire. |
| `lycee/`, `_data/lycee/`, `sources/lycee/` | Réservés au référentiel STI2D, sur le même modèle. |

## Conventions (collège)

- Source : arrêté du 9 février 2024, BO n° 9 du 29 février 2024 (en vigueur en 5e, 4e et 3e en 2026-2027).
- Codes OST / SFC / CCRI et numéros de repères : convention de l'académie de Bordeaux, vérifiée le 3 décembre 2026 sur ses pages « Exemples d'évaluations de compétences » 5e, 4e et 3e.
- Clé de liaison : `Niveau-Code` (ex. `5e-OST11`). Le code seul est ambigu d'un niveau à l'autre.
- T1 à T22 : numérotation de lecture, absente du BO.
- Rien n'est reformulé dans les données : toute addition (exemples, critères, séquences) va dans un champ ou un fichier distinct.

## Publication

Settings → Pages → « Deploy from a branch », branche `main`, dossier `/ (root)`. Le `baseurl` de `_config.yml` doit correspondre au nom du dépôt (`/referentiel-sii`).

## Aperçu local

```sh
gem install jekyll
jekyll serve
```
