# Médias attendus — Mission Climat

Le jeu fonctionne sans aucun média (décors dessinés, cinématiques en direct). Les images et vidéos sont produites par la fabrique de nuit du PC (`outils-medias/nuit/`), à partir de `../immersifs/climat/medias.csv` (prompts complets, complétés par `tests/donnees/gen_medias.py`) ; prompts manuels : `../immersifs/climat/PROMPTS-GOOGLE-FLOW.md`. Rien n'est produit sans l'accord de l'enseignant.

Règles : aucune personne réelle, aucune catastrophe spectaculaire (incendie, inondation, ville détruite), aucun animal en détresse, aucune image effrayante ; tout média raté (faux texte lisible, visage déformé) va dans `_a-supprimer/`.

- 5 décors : station météo, ferme près de Dijon, laboratoire de l'atmosphère, salle des observations, salle du plan d'action. Reconstitutions : image IA créditée « généré par IA ». Un glacier ou un vignoble réels = photo Wikimedia Commons avec crédits (`scripts/images.py`).
- 6 portraits de personnages inventés (Amina, Lucas, Margot, Samir, Chloé, Léna).
- 5 vidéos de transition (image vers vidéo, 8 s, mouvements lents).
- Climatogrammes (données Météo-France), schéma de l'effet de serre, échelle de temps, chaîne des conséquences : dessinés en SVG par script (`tests/donnees/schemas.py`) ; ne jamais les remplacer par des images IA (un graphique généré par IA ne serait plus exact).
