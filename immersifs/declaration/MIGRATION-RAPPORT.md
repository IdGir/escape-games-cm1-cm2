# Rapport de construction — Le Secret de la Déclaration (variante immersive)

Jeu d'origine : `declaration/` (**non lu, non modifié** : ses énigmes sont écrites en dur dans `js/enigmes.js`, `migrer-jeu.py` ne le prend pas). Variante écrite en **mode B** : données sources au format « salles » générées par script, puis migrées.

- 5 salles, 20 énigmes ; 5 grades : Petit colporteur (≈ CE2, 15 énigmes), Apprenti imprimeur (≈ CM1, 15), Compagnon imprimeur (≈ CM2, 20), Journaliste (≈ 6ᵉ, 20), Député (≈ 5ᵉ, 20).
- Narration complète : objets, enjeux, situations, réactions du décor et phrases des personnages pour les 20 énigmes (`narration/declaration.json`) ; aucun brouillon restant.
- Faits vérifiés : `A-VERIFIER.md` (16 points clos, sources datées du 24/12/2026).

## Reconstruire

```
python vingt-mille-lieues/outils/immersif/sources/declaration/construire.py
node immersifs/declaration/tests/test-immersif.js
```

## Reste à faire (sur décision de l'enseignant)

1. **Médias** : `medias.csv` contient les prompts (5 décors, 5 vidéos, 6 portraits). Aucune génération n'a été lancée. Le jeu fonctionne sans média (décors dessinés).
2. **Zones des décors** : à caler avec `outils/caler-effets.html` une fois les images déposées.
3. **Voix** : `python outils/voix/generer-voix.py` (Edge TTS) sur le PC de l'enseignant, si souhaité.
