# Médias attendus — Le Labo des illusions

Le jeu fonctionne sans aucun média (décors dessinés, cinématiques en direct). Les images et vidéos sont produites par la fabrique de nuit du PC (`outils-medias/nuit/`), à partir de `../immersifs/cerveau/medias.csv` (prompts complets, complétés par `tests/donnees/gen_medias.py`) ; prompts manuels : `../immersifs/cerveau/PROMPTS-GOOGLE-FLOW.md`.

Règles : aucune personne réelle, aucun vrai cerveau, aucun sang, aucune chirurgie, aucun hôpital, aucune image effrayante ; tout média raté (faux texte lisible, visage déformé) va dans `_a-supprimer/`.

- 5 décors : salle d'anatomie (modèle de tête en plastique), labo des sens, galerie des illusions, salle du projecteur, salle des souvenirs. Reconstitutions : image IA créditée « généré par IA ».
- 6 portraits de personnages inventés (Inès, Hugo, Nora, Malik, Jade, Tom).
- 5 vidéos de transition (image vers vidéo, 8 s, mouvements lents).
- Schéma de la tête, chaîne de la perception, traits à mesurer, lignes à compter : dessinés en SVG par script (`tests/donnees/schemas.py`) ; ne jamais les remplacer par des images IA (une illusion générée par IA ne serait plus mesurable).
