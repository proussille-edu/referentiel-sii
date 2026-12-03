# Référentiel SII

Programmes officiels de technologie (collège) et de sciences de l'ingénieur (lycée), publiés avec GitHub Pages :
https://proussille-edu.github.io/referentiel-sii/

| Partie | Statut | Adresse |
|---|---|---|
| Collège, technologie cycle 4 (5e, 4e, 3e) | En ligne | `/college/` |
| Lycée, STI2D 1re (IT, I2D) | En ligne | `/lycee/` |
| Lycée, STI2D terminale (2I2D, AC, EE, ITEC, SIN) | À venir | |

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
| `lycee/` | Pages du lycée : `it/`, `i2d/`, `programme/`, `referentiel.json`. |
| `_data/lycee/sti2d.yml` | **Source unique** STI2D : objectifs O1-O7, compétences (intensité X / XX en IT, I2D, 2I2D, connaissances associées), connaissances de 1re (niveau taxonomique en IT et I2D, commentaires, liens sciences), taxonomie. |
| `sources/lycee/` | Statut réglementaire et texte extrait de l'annexe du BO. |

## Conventions (collège)

- Source : arrêté du 9 février 2024, BO n° 9 du 29 février 2024 (en vigueur en 5e, 4e et 3e en 2026-2027).
- Codes OST / SFC / CCRI et numéros de repères : convention de l'académie de Bordeaux, vérifiée le 3 décembre 2026 sur ses pages « Exemples d'évaluations de compétences » 5e, 4e et 3e.
- Clé de liaison : `Niveau-Code` (ex. `5e-OST11`). Le code seul est ambigu d'un niveau à l'autre.
- T1 à T22 : numérotation de lecture, absente du BO.
- Rien n'est reformulé dans les données : toute addition (exemples, critères, séquences) va dans un champ ou un fichier distinct.

## Conventions (lycée)

- Source : arrêté du 17 janvier 2019 (NOR MENE1901591A), BO spécial n° 1 du 22 janvier 2019, annexe 1.
- Textes extraits de l'annexe (PDF officiel), vérifiés le 3 décembre 2026. Un élément du BO = une ligne de tableau : elle peut regrouper plusieurs puces (`elements`).
- Clés : `STI2D-COx.y` pour une compétence ; `rubrique-rang` pour une connaissance (ex. `2.4.3-2`). Le rang compte toutes les lignes de la rubrique dans le BO, terminale comprise, pour rester stable quand la terminale sera ajoutée. Il n'existe pas dans le BO.
- Références de connaissances des compétences : notation du BO (`1-3` = rubrique 1.3, `2` = partie 2 complète).
- O7 : le tableau du BO numérote CO7.4, CO7.5, CO7.6 (ses indications de lecture disent CO7.1, CO7.2) ; le code du tableau est gardé, l'autre est dans `alias`.
- Périmètre : première (IT et I2D) ; seules les connaissances ayant un niveau en IT ou en I2D sont reprises. Les compétences déclinées par enseignement spécifique (CO5.8, CO6.5, CO7.6) et la terminale ne sont pas encore reprises.

## Publication

Settings → Pages → « Deploy from a branch », branche `main`, dossier `/ (root)`. Le `baseurl` de `_config.yml` doit correspondre au nom du dépôt (`/referentiel-sii`).

## Aperçu local

```sh
gem install jekyll
jekyll serve
```
