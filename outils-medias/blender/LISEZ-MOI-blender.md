# Blender pour les escape games : apports et script de rendu en lot

Conversation du 12/12/2026 (projet Escape games CM1/CM2). Ce fichier garde le contexte pour reprendre dans une autre session ou une autre IA.

## Question posée
Que pourrait apporter Blender (ou une appli du même genre) au projet ?

## Contexte du projet relevé
- Médias actuels : images par Google Flow (Nano Banana Pro) et Agnes (API) ; vidéos à la main dans Flow (Google AI Plus : 50 crédits/jour + 200/mois, Veo 3.1 Lite 8 s = 10 crédits, soit 5 clips/jour, pas d'API). Environ 135 vidéos à venir.
- Règle : aucune invention, sources officielles (IGN, SANDRE, SHOM), bâtiments et lieux conformes à la réalité.
- Matériel : HP Z400 (Xeon, 12 Go, petite carte graphique), Dell OptiPlex 5070. Élèves sur Chromebooks en réseau d'école : ils reçoivent des PNG/MP4/glTF, pas Blender.
- Chaîne actuelle : fabrique de nuit sur le PC, import par `outils\medias\importer-image.py`, 4 zones objet par scène.

## Apports de Blender (classés)
| Besoin | Apport | Gain |
|---|---|---|
| Vidéos : 5 clips/jour | Animations rendues en local par script, sans quota ni crédits, en lot la nuit | Fort |
| Objets des énigmes | Coffre, cadenas, mécanismes en PNG transparent, identiques d'un jeu à l'autre | Fort |
| Cartes et reliefs | Relief de la France depuis les données IGN (extension BlenderGIS), exact | Fort |
| Schémas animés sciences | Électricité, lumière, états de la matière, précis | Moyen |
| Objet 3D manipulable | Export glTF affiché dans la page HTML | Moyen |
| Scènes historiques réalistes | Trop long à modéliser, garder Flow | Faible |

## Outils du même genre
- Three.js / model-viewer : 3D dans le HTML du jeu, rien à installer.
- Manim : animations maths/sciences en Python.
- Remotion : vidéos générées depuis HTML/JSON.
- Spline : 3D dans le navigateur, gratuit limité.
- Marble : mondes 3D par IA, déjà en veille.

## Limites
- Z400 : bon pour des rendus simples, lent en réaliste (utiliser `--moteur cycles` sans GPU, ou réduire `--samples`).
- Première prise en main de Blender : quelques heures.

## Pas à pas : lancer le script
Outil à démarrer : l'**Invite de commandes Windows** (ou double-clic sur le lanceur).

1. Installer Blender (gratuit) : blender.org, version 4.2 ou plus récente, installation par défaut.
2. Ouvrir l'Explorateur et aller dans `E:\IDRISS\PROJET ESCAPE GAMES\outils-medias\blender`.
3. Double-cliquer sur `rendre-objets.bat`. (Si Blender est installé ailleurs, ouvrir le .bat dans le Bloc-notes et corriger la ligne `set BLENDER=`.)
4. Attendre la fin (quelques secondes à quelques minutes par objet). La fenêtre affiche `[1/5] OK ...` pour chaque objet.
5. Récupérer les PNG dans `outils-medias\blender\sortie-objets\` (fichiers `objet-<id>.png`, fond transparent).
6. Copier ceux voulus dans `immersifs\<jeu>\assets\medias-a-importer\`, puis lancer l'importeur habituel (`python outils\medias\importer-image.py --dossier ...`). Vérifier d'abord que l'importeur accepte le préfixe `objet-` (sinon renommer en `decor-<id>`).

Ligne de commande équivalente (Invite de commandes) :
`"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe" -b -P rendre-objets.py -- --liste objets-exemple.json --sortie sortie-objets`

## Ajouter ses propres objets
Éditer `objets-exemple.json` : un bloc par objet `{"id": "...", "type": "coffre|cadenas|livre|cle|boite|parchemin", "couleur": [r,g,b], "echelle": 1.0}`.

## Suites possibles
1. Valider le rendu des 5 objets d'exemple.
2. Ajouter un export glTF pour les afficher en 3D dans les pages HTML.
3. Tester Three.js / model-viewer, sans installation.
4. Relief de la France depuis les données IGN avec BlenderGIS.

## Autres astuces du même genre (ajout du 13/12/2026)
Principe : faire en local, par script, ce qui coûte du quota Flow ou du temps manuel.

| Astuce | Ce que ça règle | Effort |
|---|---|---|
| Ken Burns avec ffmpeg | Image fixe transformée en clip (zoom, travelling lent, brume ou poussière en surimpression) : peut remplacer une partie des ~135 vidéos de transition, sans crédit Flow | Faible |
| Détourage avec rembg | Personnage ou objet d'une vraie photo Wikimedia en PNG transparent, pour les 4 zones objet, sans rien inventer | Faible |
| Filtres Pillow ou ImageMagick | Même traitement (sépia, grain, cadrage) sur toutes les photos libres d'un jeu : identité visuelle cohérente | Faible |
| Boucle aller-retour des clips | Clip Flow de 8 s porté à 16 s ou plus (lecture avant puis arrière), sans nouveau crédit | Faible |
| Agrandissement avec Real-ESRGAN | Améliore les vidéos Flow en 720p et les petites images Commons ; lent sur le Z400, à lancer la nuit | Moyen |
| Cartes SVG par script | Cartes générées depuis les données IGN ou Natural Earth, avec la projection calibrée exigée, au lieu d'un tracé à la main | Moyen |
| Captures automatiques avec Playwright | Contrôle visuel des jeux sur le PC, sans dépendre de la session de l'app de bureau (blocage récurrent `session_stale_relogin`) | Moyen |

Idée plus ambitieuse : faire piloter Google Flow par le navigateur intégré de Claude pour supprimer les 10 à 15 minutes de clics quotidiens (Flow n'a pas d'API). À faire seulement après lecture de ses conditions d'usage (lot 4 bis).

Priorité proposée : le Ken Burns avec ffmpeg (le plus rentable), à écrire dans `outils-medias` avec son lanceur `.bat`.
