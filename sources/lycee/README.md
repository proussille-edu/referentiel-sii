# Sources lycée (STI2D)

## Statut réglementaire (vérifié le 3 décembre 2026)

| Élément | Valeur |
|---|---|
| Texte | Arrêté du 17 janvier 2019 fixant le programme des enseignements de spécialité des classes de première et terminale de la série STI2D |
| NOR | MENE1901591A |
| Publication | JO du 20 janvier 2019 ; **BO spécial n° 1 du 22 janvier 2019** |
| Entrée en vigueur (art. 2) | Première à la rentrée 2019, terminale à la rentrée 2020 |
| Situation en 2026-2027 | La page éduscol « Programmes et ressources en série STI2D » (mise à jour décembre 2025) le liste dans les « Programmes en vigueur ». Seules les épreuves changent à la session 2026 (note de service du 10 juin 2025 : épreuve pratique), pas le programme. |

- Arrêté : https://www.education.gouv.fr/bo/19/Special1/MENE1901591A.htm
- Annexe 1 (PDF, 53 pages) : https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/61/0/spe591_annexe1_1063610.pdf
- Programmes et ressources : https://eduscol.education.gouv.fr/5856/programmes-et-ressources-en-serie-sti2d

## Fichiers

- `annexe1_STI2D_BO2019.txt` : texte de l'annexe extrait du PDF officiel (mise en page conservée, extraction automatique). Les tableaux y sont lisibles mais la référence reste le PDF.

## Méthode

Les données de `_data/lycee/sti2d.yml` ont été extraites du PDF officiel (tableaux lus colonne par colonne), puis recoupées avec le classeur « Progression pédagogique STI2D » de l'académie de Dijon (2019) : niveaux IT / I2D identiques pour les 110 connaissances de première ; en terminale, niveaux identiques une fois les cellules fusionnées développées, sauf « Impacts environnementaux… » (1.5.3) où le classeur ajoute SIN, absent du BO ; intensités X / XX et références de connaissances identiques pour les compétences communes (pour les déclinaisons CO5.8 EE2, ITEC1, le classeur diffère : le BO fait foi). Les libellés retenus sont ceux du BO ; le classeur avait plusieurs écarts (ponctuation, « ou des constituants » manquant dans O1, regroupements de lignes).
