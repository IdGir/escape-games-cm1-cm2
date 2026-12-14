# Médias attendus — Le Robot de l'atelier

Le jeu fonctionne sans aucun média (décors dessinés, cinématiques en direct). Les images et vidéos sont produites par la fabrique de nuit du PC (`outils-medias/nuit/`), à partir de `../immersifs/programmation-robot/medias.csv` (prompts complets, complétés par `tests/donnees/gen_medias.py`) ; prompts manuels : `../immersifs/programmation-robot/PROMPTS-GOOGLE-FLOW.md`.

Règles : aucune personne réelle, aucune marque ni logo, aucun texte lisible ; Boulon est un petit robot d'atelier sur roues, amical, jamais menaçant ; tout média raté (faux texte lisible, visage déformé, robot effrayant) va dans `_a-supprimer/`.

- 5 décors : l'atelier et son tableau des consignes, l'entrepôt au sol quadrillé, le coin du club de code, le hall des capteurs, la porte de l'atelier et son labyrinthe de caisses. Images IA créditées « généré par IA ».
- 5 portraits de personnages inventés (Maëlle, Karim, Lou, Samuel) et du robot Boulon.
- 5 vidéos de transition (image vers vidéo, 8 s, mouvements lents).
- Quadrillages, schéma des objets à capteurs et cycle d'essai et erreur : dessinés en SVG par script (`tests/donnees/robot.py`), toutes les arrivées étant calculées par le simulateur (`scenes.py`) ; ne jamais les remplacer par des images IA.
