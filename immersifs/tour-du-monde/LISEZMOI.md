# Le Tour du monde en 80 jours — version immersive

Escape game de **géographie**, cycle 3 (CM1-CM2), d'après le roman de Jules Verne. Variante immersive du jeu
`tour-du-monde/` (version classique, **non modifiée**, toujours jouable par le lien « version classique »).

- **Jouer** : `immersifs/tour-du-monde/` (ou `lancer.bat` dans ce dossier).
- **Tableau de bord** : `immersifs/tour-du-monde/prof.html`.
- **Faits vérifiés** : `A-VERIFIER.md` (tous les points clos, sources datées).

## Le voyage

| Escale | Lieu (1872) | Guide | Notion | Mot du coffre |
|---|---|---|---|---|
| 1 | Le Reform Club, Londres (2 octobre) | Phileas Fogg | le planisphère : continents, océans, équateur | CONTINENTS |
| 2 | Le port de Suez (9 octobre) | l'inspecteur Fix | itinéraire, points cardinaux, canaux et détroits | CANAL |
| 3 | Une forêt de l'Inde, route d'Allahabad (octobre) | Mrs Aouda | climats et paysages, latitude, altitude | CLIMATS |
| 4 | Le train qui traverse l'Amérique (décembre) | Jean Passepartout | lire une carte, échelle, transports de 1872 | ÉCHELLE |
| 5 | L'observatoire de Greenwich (21 décembre) | Mabel Thorne (inventée) | méridiens, fuseaux horaires, le jour gagné | FUSEAUX |

Cinq grades : Apprenti voyageur (≈ CE2) et Voyageur (CM1) jouent 3 énigmes par escale (15) ; Navigateur (CM2),
Explorateur (≈ 6ᵉ) et Grand voyageur (≈ 5ᵉ) en jouent 4 (20), avec justification par une phrase de la fiche pour les deux derniers.
Types variés (plan, ordre, tri, association, code, QCM, vrai-faux, trous, intrus), au moins une manipulation (plan, ordre ou tri)
par escale et par grade. Cartes et schémas : **SVG tracés par script** (`cartes.py`, fond du planisphère de `mission-geo/js/cartes.js`),
jamais par IA.

## Reconstruire

Tout se régénère par un seul script (ne rien modifier à la main dans `immersifs/tour-du-monde/`, sauf les médias déposés) :

```
python vingt-mille-lieues/outils/immersif/sources/tour-du-monde/construire.py
```

Fichiers sources : `vingt-mille-lieues/outils/immersif/sources/tour-du-monde/` (`gen_donnees.py` énigmes matelot/timonier,
dialogues et leçons ; `fiches.py` phrases des fiches ; `cartes.py` schémas SVG ; `theme-immersif.json` ; `docs/`),
`vingt-mille-lieues/outils/immersif/grades/tour_du_monde_*.py` (grades mousse, lieutenant, second ; identité du jeu),
`vingt-mille-lieues/outils/immersif/narration/tour-du-monde.json` (objets, enjeux, réactions, répliques, libertés).

## Médias (rien n'est généré sans votre accord)

Le jeu fonctionne sans aucun média (décors dessinés, portraits dessinés, cinématiques en direct). `medias.csv` liste ce qui reste :

1. **Décors** : 5 lieux réels → **photos Wikimedia Commons** (recherche indiquée dans `medias.csv`, licence à créditer). Le jeu
   classique `tour-du-monde/assets/images/decors/` contient déjà des photos Commons créditées (Reform Club, Suez, forêt de Kanha,
   Greenwich) qui peuvent servir de point de départ.
2. **Transitions** : zoom ffmpeg en boucle sur chaque photo de décor (gratuit, sans IA).
3. **Portraits** : personnages de roman ou inventés ; image IA seulement sur votre accord (prompts dans `medias.csv`).
4. **Voix** : `python outils/voix/generer-voix.py` dans `immersifs/tour-du-monde/` (voix Edge gratuites).
