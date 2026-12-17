# Médias attendus — L'Exposition universelle

Le jeu fonctionne sans aucun média (décors dessinés, cinématiques en direct). Les images et vidéos sont produites par la fabrique de nuit du PC (`outils-medias/nuit/`), à partir de `../immersifs/age-industriel/medias.csv` (prompts complets, complétés par `tests/donnees/gen_medias.py`) ; prompts manuels : `../immersifs/age-industriel/PROMPTS-GOOGLE-FLOW.md`.

Règles : aucune personne réelle (jamais Gustave Eiffel, les Schneider ou Boucicaut en personne), aucun accident, aucun enfant en danger ; tout média raté (faux texte lisible, enseigne ou marque lisible, visage déformé) va dans `_a-supprimer/`.

- 5 décors : halle des forges du Creusot, carreau d'une mine de Montceau-les-Mines, salle d'une filature de laine, hall d'un grand magasin parisien, pavillon de l'Exposition universelle de 1900 (vers 1900). Reconstitutions : image IA créditée « généré par IA ». Lieux réels : de préférence une photo Wikimedia Commons (marteau-pilon du Creusot, chevalement du puits Saint-Claude à Blanzy, tour Eiffel).
- 5 portraits de personnages inventés (Émile, Joseph, Marie, Céleste, Augustin).
- 5 vidéos de transition (image vers vidéo, 8 s, mouvements lents).
- Documents réels possibles (Wikimedia Commons, domaine public) : « Point de vue du Gras » de Niépce, photographies de l'Exposition de 1889 et de 1900, gravures du Bon Marché. Ne jamais les générer par IA.
- Machine à vapeur, coupe de la mine, plan de la ville et frises : dessinés en SVG par script (`tests/donnees/schemas.py`) ; ne jamais les remplacer par des images IA.
