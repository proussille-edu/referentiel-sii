# Référentiel SII

Programmes officiels de technologie (collège) et de sciences de l'ingénieur (lycée), publiés avec GitHub Pages :
https://proussille-edu.github.io/referentiel-sii/

| Partie | Statut | Adresse |
|---|---|---|
| Collège, technologie cycle 4 (5e, 4e, 3e) | En ligne | `/college/` |
| Lycée, STI2D 1re (IT, I2D) et terminale (2I2D : AC, EE, ITEC, SIN) | En ligne | `/lycee/` |
| Lycée, sciences de l’ingénieur 1re et terminale (voie générale) | En ligne | `/lycee/si/` |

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
| `lycee/` | Pages du lycée : `it/`, `i2d/`, `2i2d/`, `ac/`, `ee/`, `itec/`, `sin/`, `programme/`, `referentiel.json`. |
| `_data/lycee/sti2d.yml` | **Source unique** STI2D : objectifs O1-O7, compétences (intensité X / XX en IT, I2D, 2I2D, connaissances associées), déclinaisons par enseignement spécifique, connaissances (niveau taxonomique en IT, I2D, commun 2I2D, AC, ITEC, EE, SIN ; commentaires, liens sciences), taxonomie. |
| `sources/lycee/` | Statut réglementaire et texte extrait de l'annexe du BO. |
| `lycee/si/` | Pages de sciences de l’ingénieur (voie générale) : `1re/`, `terminale/`, `programme/`, `referentiel.json`. |
| `_data/lycee/si.yml` | **Source unique** SI : 5 parties (présentation, attendus de fin de cycle, tableau, contexte), 62 compétences et leurs connaissances, classe 1e / Tale, thématiques. |
| `sources/lycee/si/` | Statut réglementaire et texte extrait des annexes SI et du complément de sciences physiques. |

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
- Terminale : une cellule fusionnée sur AC, ITEC, EE, SIN dans le BO (niveau commun) est notée `2I2D` dans `niveaux`. Les déclinaisons de CO5.8, CO6.5 et CO7.6 sont dans `declinaisons` (clé `STI2D-CO5.8-AC1`).

## Conventions (sciences de l’ingénieur)

- Source : arrêté du 17 janvier 2019 (NOR MENE1901640A), BO spécial n° 1 du 22 janvier 2019, annexe (1re et terminale). Complément de sciences physiques de terminale : BO spécial n° 8 du 25 juillet 2019 (texte dans `sources/lycee/si/`, pas encore structuré).
- Le BO indique la classe par ligne de tableau : « 1e » (acquis et évalué en fin de première) ou « Tale » (développé sur le cycle, acquis en fin de cycle). La page 1re reprend les lignes « 1e », la page terminale les lignes « Tale ».
- Clés : `SI-<partie>-<rang>` pour une compétence (`SI-ANA-3`), `SI-<partie>-L<rang>` pour une ligne de tableau. Parties : INN (innover), ANA (analyser), MOD (modéliser et résoudre), EXP (expérimenter et simuler), COM (communiquer). Ces clés n’existent pas dans le BO.

## Vérification contre les BO (lycée)

`outils/verifier_libelles_bo.py` cherche chaque chaîne des données dans le PDF officiel ; `outils/verifier_couverture_bo.py` vérifie en sens inverse que chaque cellule des tableaux du PDF est reprise. Les PDF ne sont pas dans le dépôt (liens dans `sources/lycee/`). Écarts admis, tous documentés : champs ajoutés (`note`, `source`), flèches du BO (police Symbol) rendues par ↔ et →, « Dimension socio-culturelle » (coupure de ligne dans une cellule pivotée), « maîtrise » en SI (coquille du texte du PDF).

## Publication

Settings → Pages → « Deploy from a branch », branche `main`, dossier `/ (root)`. Le `baseurl` de `_config.yml` doit correspondre au nom du dépôt (`/referentiel-sii`).

## Aperçu local

```sh
gem install jekyll
jekyll serve
```

## Licence

Le code du site (gabarits, styles, recherche, scripts de `outils/`) est sous [licence MIT](LICENSE).

Cette licence **ne concerne pas le contenu des programmes** : les textes et libellés repris dans `_data/`, `sources/` et `college/preambule.md`, ainsi que dans les pages et fichiers JSON qui en sont générés, viennent du Bulletin officiel de l'Éducation nationale. Les références exactes sont indiquées dans les conventions ci-dessus.
