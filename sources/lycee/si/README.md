# Sources lycée : sciences de l’ingénieur (voie générale)

## Statut réglementaire (vérifié le 3 décembre 2026)

| Élément | Programme de SI (1re et terminale) | Complément de sciences physiques (terminale) |
|---|---|---|
| Texte | Arrêté du 17 janvier 2019 fixant le programme d’enseignement de spécialité de sciences de l’ingénieur des classes de première et terminale de la voie générale | Arrêté du 19 juillet 2019 fixant le programme de l’enseignement de sciences physiques, complément de l’enseignement de spécialité de sciences de l’ingénieur de la classe terminale de la voie générale |
| NOR | MENE1901640A | MENE1921269A |
| Publication | JO du 20 janvier 2019 ; **BO spécial n° 1 du 22 janvier 2019** | JO du 23 juillet 2019 ; **BO spécial n° 8 du 25 juillet 2019** |
| Entrée en vigueur | Première à la rentrée 2019, terminale à la rentrée 2020 (art. 2) | Rentrée 2020 (art. 2) |
| Arrêté | https://www.education.gouv.fr/bo/19/Special1/MENE1901640A.htm | https://www.education.gouv.fr/bo/19/Special8/MENE1921269A.htm |
| Annexe (PDF) | https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/43/6/spe640_annexe_1063436.pdf (13 pages) | https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/03/6/spe269_annexe_1159036.pdf (9 pages) |
| SHA-256 du PDF | `158d751dda6c5fb891a7b9292dd6406e34e890a303a0de9728ee8911eb290feb` | `1e42ebf9a204cebba79bb1707dd004110173ccd8ceaaf5a035be135ae565a07e` |

Le programme de SI de terminale n’a pas d’arrêté propre : il est dans l’annexe de janvier 2019, qui couvre les deux années. Le BO spécial n° 8 de juillet 2019 ne contient, pour la SI, que le complément de sciences physiques (deux heures en terminale, enseignées par un professeur de physique-chimie).

## Fichiers

- `annexe_SI_1re_Tle_BO2019.md` : texte intégral de l’annexe SI en Markdown (titres, listes, tableaux), sans reformulation, produit depuis le PDF officiel avec `outils/bo_en_markdown.py` et contrôlé par `outils/verifier_markdown_bo.py`. Chaque compétence et connaissance des tableaux est identique à `_data/lycee/si.yml`.
- `annexe_physique_complement_SI_Tle_BO2019.md` : texte intégral de l’annexe du complément de sciences physiques en Markdown (titres, listes, tableaux), sans reformulation, produit depuis le PDF officiel (même empreinte SHA-256 que ci-dessus) avec `outils/bo_en_markdown.py` et contrôlé par `outils/verifier_markdown_bo.py`. Seul ajout : la barre « / » du quotient de « Mesure et incertitudes », écrit en fraction dans le BO.

## Méthode

Les données de `_data/lycee/si.yml` ont été saisies depuis le PDF officiel, en lisant les tableaux sur les pages rendues (pour les limites de lignes et de cellules), puis vérifiées automatiquement : chacune des 279 chaînes reprises du BO (titres, présentations, attendus, compétences, connaissances, contextes, thématiques) est retrouvée telle quelle dans le texte extrait du PDF.

Une seule exception : le texte du PDF contient « leur maîitrise n’est pas exigée » (contexte de « Modéliser et résoudre ») alors que la page imprimée affiche « maîtrise ». La forme affichée a été retenue.

Particularités des tableaux du BO :

- Une ligne de tableau peut regrouper plusieurs compétences (cellule commune) ; chaque compétence a sa clé (`SI-ANA-2`, `SI-ANA-3`), la ligne a la sienne (`SI-ANA-L2`).
- Deux lignes ont une classe qui varie selon l’élément : « Associer un modèle à un système asservi » (Capteurs en 1e, Notion de système asservi en Tale) et « Conduire des essais… » (1e) / « Proposer et justifier un protocole expérimental » (Tale), qui partagent « Règle de raccordement des appareils de mesure et des capteurs ». La classe est alors portée par l’élément et la ligne n’a pas de classe propre (`classe: null`, `classes: [1e, Tale]`).
- Dans « Analyser » et « Expérimenter et simuler », deux compétences en cellules séparées partagent une même cellule de connaissances : elles sont regroupées sur une ligne.
- Les mises en italique du BO (design, brainstorming, cloud, FabLab) ne sont pas conservées.
