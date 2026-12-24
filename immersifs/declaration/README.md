# Le Secret de la Déclaration — variante immersive (5 grades)

Histoire, CM1-CM2, programme 2026 (arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026, annexe 4) : *1789, une année révolutionnaire en France*.

**Jouer** : ouvrir `index.html` de ce dossier (ou `lancer.bat`). Le jeu classique `declaration/` reste disponible et n'est pas modifié (« Version classique » sur l'accueil).

## Fil narratif

Paris, 7 octobre 1789. Colette, apprentie imprimeuse, accueille les élèves dans l'imprimerie de sa mère, Jeanne. Dans un coffre à cinq serrures attend la forme d'imprimerie de la Déclaration des droits de l'homme et du citoyen, prête à être tirée en affiches. Cinq témoins de l'année 1789 confient chacun un mot :

| Salle | Lieu | Témoin (inventé) | Mot |
|---|---|---|---|
| 1 | La salle commune d'un village d'Île-de-France (cahiers de doléances) | Margot, fille de paysans | PEUPLE |
| 2 | La salle du Jeu de paume, à Versailles (Lumières, États généraux) | Étienne, secrétaire d'un député du tiers état | NATION |
| 3 | Un atelier du faubourg Saint-Antoine, face à la Bastille (14 juillet) | Rose, fille de menuisier | LIBERTÉ |
| 4 | La salle de l'Assemblée, à Versailles (nuit du 4 août) | Basile, vieil huissier | ÉGALITÉ |
| 5 | L'imprimerie de Jeanne, rue Saint-Jacques (Déclaration, marche des femmes) | Jeanne, maîtresse imprimeuse | DROITS |

Personnages inventés ; les personnes réelles (Louis XVI, Montesquieu, Rousseau, Voltaire, Olympe de Gouges…) ne parlent jamais. La violence de 1789 est évoquée sans détail. Le coffre et la forme d'imprimerie sont une invention du jeu.

## Grades

| Grade | Équivalent | Énigmes |
|---|---|---|
| Petit colporteur | ≈ CE2 | 15 (3 par salle), énoncés courts, premier indice offert |
| Apprenti imprimeur | ≈ CM1 | 15 (3 par salle), repères (saisons, mois) |
| Compagnon imprimeur | ≈ CM2 | 20 (4 par salle), dates exactes |
| Journaliste | ≈ 6ᵉ | 20, justification par une phrase de la fiche |
| Député | ≈ 5ᵉ | 20, raisonnement, pièges, justification |

Chaque énigme : consigne, 3 indices, correction, source, leçon (fiche de l'almanach). Types : tri, trous, plan (pyramide de la société dessinée en SVG), qcm, association, ordre, vraifaux, code, intrus.

## Fabrication

Tout est généré par scripts (jamais à la main dans les JSON) :

```
python vingt-mille-lieues/outils/immersif/sources/declaration/construire.py
node immersifs/declaration/tests/test-immersif.js
```

- Données sources : `vingt-mille-lieues/outils/immersif/sources/declaration/donnees/` (`fiches.py` = phrases des leçons, `gen_enigmes.py`, `gen_dialogues.py`, `gen_lecons.py`, `schemas.py`, `gen_medias.py`).
- Grades : `vingt-mille-lieues/outils/immersif/grades/declaration_s1.py` … `_s5.py`, `declaration_theme.py`.
- Narration (objets, enjeux, réactions du décor) : `vingt-mille-lieues/outils/immersif/narration/declaration.json`.

## Médias

Aucun média n'est produit : le jeu fonctionne avec des décors dessinés. `medias.csv` contient les prompts (5 décors, 5 vidéos de transition, 6 portraits) ; leur production se fait **uniquement avec l'accord de l'enseignant** (voir `vingt-mille-lieues/GUIDE-MEDIAS.md`). Les schémas (pyramide, frise) ne sont jamais générés par IA.

Faits vérifiés : voir `A-VERIFIER.md`.
