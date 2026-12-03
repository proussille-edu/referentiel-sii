# Référentiel Technologie cycle 4

Site de consultation du programme de technologie du cycle 4 (BO n° 9 du 29 février 2024), publié avec GitHub Pages.
https://proussille-edu.github.io/referentiel-technologie/

## Contenu

| Fichier | Rôle |
|---|---|
| `_data/referentiel.yml` | **Source unique** : thèmes, compétences, sous-thèmes T1-T22, 114 repères (libellés exacts du BO), connaissances, liens CRCN et disciplinaires. |
| `5e.html`, `4e.html`, `3e.html` | Repères d'un niveau, avec clé `Niveau-Code` et filtre. |
| `programme.html` | Les 22 sous-thèmes, 3 niveaux côte à côte, connaissances. |
| `preambule.md` | Préambule officiel. |
| `referentiel.json` | Export JSON des données (généré). |
| `sources/programme_technologie_cycle4_BO2024.md` | Texte intégral de l'annexe, avec statut réglementaire et méthode d'extraction. |

## Conventions

- Codes OST / SFC / CCRI et numéros de repères : convention de l'académie de Bordeaux, vérifiée le 3 décembre 2026 sur ses pages « Exemples d'évaluations de compétences » 5e, 4e et 3e.
- Clé de liaison : `Niveau-Code` (ex. `5e-OST11`). Le code seul est ambigu d'un niveau à l'autre.
- T1 à T22 : numérotation de lecture, absente du BO.
- Rien n'est reformulé dans `referentiel.yml` : toute addition (exemples, critères, séquences) doit aller dans un champ ou un fichier distinct.

## Publication

Settings → Pages → Source : « Deploy from a branch », branche `main`, dossier `/ (root)`. Le site est alors servi à `https://proussille-edu.github.io/referentiel-technologie/`.

## Aperçu local

```sh
gem install jekyll
jekyll serve
```
