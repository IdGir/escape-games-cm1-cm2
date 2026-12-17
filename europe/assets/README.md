# Médias attendus — Le Traité perdu de Rome

Le jeu fonctionne sans aucun média (décors dessinés, cinématiques en direct). Les images et vidéos sont produites par la fabrique de nuit du PC (`outils-medias/nuit/`), à partir de `../immersifs/europe/medias.csv` (prompts complets, complétés par `tests/donnees/gen_medias.py`) ; prompts manuels : `../immersifs/europe/PROMPTS-GOOGLE-FLOW.md`.

Règles : aucune personne réelle (jamais Robert Schuman ni Jean Monnet en personne), aucun enfant en danger, aucun drapeau au nombre d'étoiles erroné ; tout média raté (faux texte lisible, enseigne ou marque lisible, visage déformé) va dans `_a-supprimer/`.

- 5 décors : salle des archives sur l'Europe de 1945, salle de la CECA, salle des traités (élargissements), hémicycle du Parlement européen, salle des symboles (Bruxelles, de nos jours). Reconstitutions : image IA créditée « généré par IA ». Lieux réels : de préférence une photo Wikimedia Commons (hémicycle du Parlement européen de Bruxelles).
- 6 portraits de personnages inventés (Léna, Paul, Théo, Camille, Marc, Sofia).
- 5 vidéos de transition (image vers vidéo, 8 s, mouvements lents).
- Documents réels possibles (Wikimedia Commons, domaine public) : photographie de la signature du traité de Rome (25 mars 1957), photographies d'archives de l'Europe de 1945. Ne jamais les générer par IA.
- Carte des six pays fondateurs et frises : dessinées en SVG par script (`tests/donnees/schemas.py`) ; ne jamais les remplacer par des images IA.
