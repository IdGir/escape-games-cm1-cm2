# Prompt n°31 — La Mairie des jeunes citoyens (EMC, Année B, période 4)

> À coller tel quel dans une NOUVELLE conversation avec Opus 5, dossier de travail : `E:\IDRISS\PROJET ESCAPE GAMES`. Un jeu par conversation.

---

# MISSION

Créer l'escape game n°31 « La Mairie des jeunes citoyens » (EMC, CM1/CM2) dans le dépôt, en suivant les sections 1 à 9 ci-dessous.

## 1. Rôle et contexte

Tu travailles dans le dépôt local `E:\IDRISS\PROJET ESCAPE GAMES` (branche git `escape-games`, publiée par GitHub Pages sur https://idgir.github.io/escape-games-cm1-cm2/). Il contient une collection d'escape games pédagogiques HTML autonomes pour CM1/CM2 (élèves de 9 à 11 ans, classes à double niveau, académie de Dijon), conçus pour un enseignant de cycle 3.

Jeux déjà présents : `declaration/` (histoire, la Révolution de 1789), `tour-du-monde/` (géographie), `mission-geo/` (géographie, 16 séances), `constitution/` (EMC, le plus récent : c'est le modèle technique). Tu vas créer UN nouveau jeu, décrit à la section 9. Réponds en français.

## 2. À lire avant d'écrire quoi que ce soit (dans cet ordre)

1. `README.md` à la racine.
2. `constitution/README.md`, surtout « Modifier le contenu » et « Les dix types d'énigmes ».
3. `constitution/GUIDE-PEDAGOGIQUE.md` : modèle du guide enseignant.
4. `constitution/assets/data/enigmes.json` : structure d'une énigme (consigne cm1/cm2, indices, correction, source, blocs cm1 / cm2 / commun, champ `lecon`, bloc `media`).
5. `declaration/assets/data/lecons.json` : format des leçons rédigées en texte.
6. `git show --stat 91238f4` : liste exacte des fichiers d'intégration à toucher pour ajouter un jeu.
7. `programmation histoire-géo sciences 2026.pdf` (racine) : la progression annuelle de l'enseignant. L'extrait qui te concerne est recopié à la section 9.

## 3. Architecture à respecter

- Nouveau dossier `<slug>/` à la racine, créé en copiant le squelette de `constitution/` (index.html, prof.html, css/, js/), puis en remplaçant TOUT ce qui est propre à la Constitution : données, décors SVG, personnages SVG, dialogues, textes d'interface, mentions de source, module concours, fiches officielles PDF.
- Le moteur `js/enigmes.js` est générique (10 types d'énigmes pilotés par JSON) : ne pas le réécrire. Si un type d'énigme supplémentaire est vraiment utile au sujet, l'ajouter dans la copie du moteur de CE jeu seulement, piloté par JSON, avec un test. Ne modifier aucun autre jeu, hors intégration (section 5).
- Leçons : texte rédigé (comme `declaration/` et `tour-du-monde/`), pas de PDF. Une leçon par salle (3 à 4 minutes de lecture, contenu `cm1` et `cm2`, objectifs, lexique, schéma ou frise en SVG quand c'est utile), rattachée à l'énigme par le champ `lecon`, contrôlée automatiquement. Reprendre `js/lecons.js` de `declaration/` si celui de `constitution/` ne gère que des PDF.
- Médias : tout est facultatif. Le jeu doit être entièrement jouable avec des décors et des personnages SVG animés. Ne produis PAS de photos ni de vidéos dans cette session : documente seulement les emplacements attendus dans `assets/README.md`, avec les mêmes conventions de nommage que `constitution/assets/README.md`.
- Le jeu ne doit dépendre d'aucun réseau : pas de CDN, pas de bibliothèque externe, pas de police distante.

## 4. Cahier des charges commun

- 5 salles. 3 énigmes par salle en CM1 (15 au total), 4 en CM2 (20). Une salle = un lieu, une notion principale, un personnage, un mot-clé. Les 5 mots-clés composent la solution finale (formule, mot de passe ou mécanisme de sortie propre au jeu). Durée : 60 à 75 minutes. Barème du moteur v2 (voir la section « Règles du moteur v2 ») : score maximal 185 (CM1) / 235 (CM2), indice = moins 2 points, comme `constitution/`.
- Différenciation réelle CM1 / CM2, pas seulement plus ou moins d'énigmes : vocabulaire, nombre d'éléments, abstraction, précision des dates et des chiffres (repères en CM1, dates exactes en CM2).
- Variété : au moins 7 des 10 types d'énigmes dans le jeu, jamais deux énigmes consécutives du même type dans une salle, au moins une énigme par salle où l'élève manipule (ordonner, placer sur un schéma ou une carte, trier) plutôt que répondre à un QCM.
- Chaque énigme a : une consigne, trois indices progressifs, une correction pédagogique (jamais affichée après la réussite, utilisée dans les documents enseignant), une source, un lien vers la leçon.
- Rigueur factuelle : chaque date, chiffre, nom propre et définition est vérifié dans une source officielle ou de référence (voir section 9). Ne jamais inventer un chiffre. Si une date est discutée, écrire « vers » ou retirer l'information. Si la recherche web est disponible, l'utiliser systématiquement ; sinon consigner les points à contrôler dans `<slug>/A-VERIFIER.md`. Les sources sont citées dans le README du jeu et visibles dans l'interface (pied de leçon, correction).
- Conformité au programme : croiser avec le programme officiel de cycle 3 en vigueur (Eduscol) et avec l'extrait de la progression de l'enseignant (section 9). **Chaque énigme doit être visiblement reliée à une compétence du programme, dès l'ouverture du fichier** : dans `GUIDE-PEDAGOGIQUE.md`, une section « 🎯 Compétences du programme, énigme par énigme » juste après « 1. Place dans les programmes », avec un tableau à quatre colonnes (Salle | Énigme | Type | Compétence du programme) — une ligne par énigme, la compétence reprise mot pour mot ou très près de l'extrait de la progression ; dans `README.md`, une section « 🎯 Compétences du programme (vue d'ensemble) » juste avant la description des salles, avec un tableau condensé (Salle | Compétence du programme). Modèle exact à reproduire : `melanges/GUIDE-PEDAGOGIQUE.md` et `melanges/README.md`.
- Leçons imprimables A4 (obligatoire) : écrire `outils-lecons/jeux/<slug>.py` sur le modèle de `outils-lecons/jeux/melanges.py` (en-tête du jeu, compétence du programme de chaque leçon, cartes, graphiques, schémas et photos du jeu), lancer `python outils-lecons/construire.py <slug>`, ajouter le jeu à la liste `JEUX` de `outils-lecons/brancher_boutons.py` et de `outils-lecons/verifier.py`, puis lancer `python outils-lecons/brancher_boutons.py` : le bouton « 📖 Leçons à imprimer » apparaît dans ⚙️ Réglages. Chaque leçon doit tenir sur une page A4 (contrôle : `outils-lecons/verifier.py`). Mode d'emploi : `outils-lecons/README.md`.
- Contenu : pas d'emoji dans les énoncés, leçons, dialogues et corrections (les icônes d'interface déjà présentes dans le moteur restent). Phrases courtes, lexique de cycle 3, personnages filles et garçons, aucune violence ni peur gratuite.
- Accessibilité : garder les réglages du moteur (taille du texte, animations réduites), contrastes AA, aucune information portée par la seule couleur, jeu utilisable au TBI et sur tablette.
- Supports enseignant : `README.md` du jeu (salles, énigmes, solutions dans des `<details>`, comme `constitution/README.md`) ; `GUIDE-PEDAGOGIQUE.md` (place dans les programmes, prérequis, trois déroulés dont cinq séances de 25 minutes, différenciation, gestion de classe, lexique, évaluation, points de vigilance notionnels, sources) ; impressions A4 (fiches préparatoires, QCM, vrai/faux, étude de documents, avec corrigés) via `evaluations.json` ; tableau de bord enseignant `prof.html`.

## 5. Intégration au dépôt (reproduire le commit 91238f4)

- `index.html` : nouvelle carte de jeu, avec sa couleur.
- `verifier.html` : nouvel onglet dans `ONGLETS` et fonction de construction du jeu, avec test énigme par énigme (`?salle=N&niveau=X&enigme=K`).
- `serveur.py` : liste des jeux dans `/api/fichiers` et messages de démarrage.
- `README.md` racine : tableau des jeux et arborescence.
- `sync.js` et `prof.html` des jeux : identification du jeu par le champ `jeu`, comme dans le commit de référence.
- Vérifier ensuite que les jeux existants se chargent toujours.

## 6. Tests obligatoires (Node + jsdom, comme pour `constitution/`)

- JSON valides, sans clé dupliquée ; chaque énigme pointe une leçon existante ; chaque leçon est citée quelque part.
- Simulation d'une partie complète en CM1 et en CM2 : toutes les énigmes résolues, mots-clés, mécanisme final, coffre final, quizz, scores 185 et 235 (barème v2 : 10 points du premier coup, 3 après une erreur). Tests négatifs (une mauvaise réponse ne valide pas), indices (moins 2 points), mode vérification, réglages, impressions.
- Test de `verifier.html` pour le nouveau jeu.
- Relire les fichiers produits par script (erreurs silencieuses : clés JSON dupliquées, objets JavaScript mal fermés). Corriger par `str_replace` ciblé.

## 7. Git

- Vérifier la branche : `git branch --show-current` doit afficher `escape-games`.
- Ajouter les fichiers par chemins nommés. Jamais `git add .` ni `git add -A` : le dossier `Constitution 1958/` et les PDF sources ne doivent pas être embarqués.
- `git status` peut afficher des dizaines de fichiers « modifiés » qui ne le sont que par leurs fins de ligne (CRLF / LF) : ne PAS les commiter (`git diff --ignore-cr-at-eol --stat` le confirme). Le dossier `prompts-opus/` est un document de travail : ne pas l'ajouter non plus.
- Un commit en français, message clair. NE PAS pousser : `git push` est lancé par l'enseignant, car cet environnement n'a pas accès à ses identifiants GitHub.

## 8. Gestion de la session

- Avance par étapes : squelette, puis données salle par salle, leçons, guides, intégration, tests. Écris les gros fichiers en plusieurs blocs.
- Quand le contexte de la session atteint environ 80 %, arrête-toi proprement : commit de l'état cohérent, puis écris `RECAP-<slug>.md` à la racine du dépôt (à ne PAS commiter) : avancement, décisions prises, fichiers créés, reste à faire, pièges rencontrés, et ce qu'il faut dire pour reprendre. Ce fichier doit permettre de reprendre dans une nouvelle conversation, y compris dans une autre IA.
- Réponse finale courte : ce qui est fait, résultats des tests, ce qui reste, puis la procédure de publication pas à pas. Outil : Invite de commandes Windows. Démarrer : touches Windows + R, taper `cmd`, Entrée. Puis :
  1. `E:`
  2. `cd "\IDRISS\PROJET ESCAPE GAMES"`
  3. `git status` (vérifier qu'il ne reste rien d'inattendu)
  4. `git push origin escape-games`
  5. Une minute plus tard, ouvrir l'adresse du jeu (Ctrl + F5 si la page semble ancienne).

## 9. Le jeu à créer : n°31 — La Mairie des jeunes citoyens

- Dossier du jeu : `citoyennete/`
- Matière : Enseignement moral et civique. Progression de l'enseignant : pas de ligne EMC ; placement proposé en Année B, période 4, à côté de « Lieux, symboles et rites de la République. Lois protectrices des droits et des libertés » (histoire). Programme officiel : EMC, BO n° 24 du 13 juin 2024 (arrêté du 29 mai 2024, NOR MENE2413934A), CM2 « Vivre en République », rubriques « Citoyenneté et nationalité » et « Libertés et droits fondamentaux ».
- Le titre et le fil narratif sont des propositions : améliore-les si tu as mieux, sans t'éloigner du programme.

**Extrait de la progression de l'enseignant (à couvrir intégralement)**

> (Pas de ligne EMC dans la progression : extrait du programme officiel, CM2.) Citoyenneté et nationalité : connaître les conditions d'acquisition de la nationalité française et le lien entre citoyenneté et nationalité ; un citoyen bénéficie de droits civils, puis politiques à sa majorité, et tout individu bénéficie de droits civils ; connaître le rôle politique des citoyennes et des citoyens ; connaître les devoirs du citoyen : respecter les lois, contribuer à financer les dépenses publiques (DDHC, art. 3 et 13). Libertés et droits fondamentaux : faire connaître les droits et libertés fondamentaux institués par la DDHC (1789), la Déclaration universelle des droits de l'homme (1948) et la Charte des droits fondamentaux de l'Union européenne (2000) ; montrer que les droits fondamentaux s'exercent dans le cadre de la loi (exemple de la liberté d'expression) ; droits « de troisième génération » (Charte de l'environnement) ; accès à une information fiable, désinformation.

**Accroche proposée**

Le conseil municipal des jeunes doit voter son premier projet, mais le registre des délibérations a disparu. Pour le retrouver, les élèves traversent la mairie : le bureau de l'état civil, la salle des mariages, le bureau des impôts, la salle du conseil et la salle de presse.

**Les 5 salles (une notion principale par salle, un mot-clé par salle)**

Pour chaque salle, formule aussi la **compétence officielle correspondante** (BO, cf. l'extrait de la progression ci-dessus) : c'est elle qui alimentera le tableau de compétences décrit à la section 4.

1. Nationalité et citoyenneté : tout enfant a droit à une nationalité (article 7 de la Convention internationale des droits de l'enfant) ; comment on est ou devient Français (cas simples, sources officielles) ; le citoyen. Association, QCM.
2. Droits civils et droits politiques : liberté d'expression (art. 11), liberté d'opinion (art. 10), sûreté (art. 2) d'un côté ; droit de vote et d'éligibilité à la majorité de l'autre. Tri, vrai/faux.
3. Les devoirs du citoyen : respecter les lois, payer l'impôt (DDHC art. 13), « voter est un droit, c'est aussi un devoir civique » (carte électorale) ; l'éco-citoyenneté comme devoir moral. Association, intrus.
4. Le conseil municipal : maire, conseillers municipaux, durée du mandat, élection municipale ; le conseil municipal des jeunes ; de l'idée à la décision (proposition, débat, vote, réalisation). Ordre, plan de la mairie.
5. Des libertés garanties et encadrées : DDHC 1789, DUDH 1948, Charte des droits fondamentaux de l'UE 2000, Charte de l'environnement ; la liberté s'arrête où commence celle des autres (art. 4) ; la loi du 29 juillet 1881 sur la liberté de la presse ; vérifier une information avant de la partager. Frise, texte à trous, code final.

**Personnages suggérés** : La maire, un conseiller municipal des jeunes, une officière d'état civil, un journaliste de la presse locale, une juriste du Défenseur des droits.

**Mécanique finale suggérée** : La délibération : les 5 mots-clés complètent l'article unique du projet voté par le conseil des jeunes ; la classe vote (mécanisme de vote final) et le registre se rouvre.

**Sources de référence à consulter et à citer** : Programme d'EMC, BO n° 24 du 13 juin 2024 ; livret d'accompagnement EMC CM2 (Eduscol, 2026 : https://eduscol.education.gouv.fr/sites/default/files/document/2026livretaccompagnementemccm2-127538.pdf) ; Légifrance (DDHC, Constitution, Code civil pour la nationalité, loi du 29 juillet 1881) ; Conseil constitutionnel ; service-public.fr (nationalité, élections municipales) ; vie-publique.fr ; Nations unies et UNICEF (DUDH, CIDE) ; EUR-Lex (Charte des droits fondamentaux de l'UE) ; ANACEJ (conseils de jeunes) ; CLEMI.

**Points de vigilance** : Nationalité : règles simplifiées mais exactes (vérifiées sur service-public.fr), sans débat politique sur l'immigration, sans placer un élève en situation de dévoiler sa nationalité. Âges et durées (vote à 18 ans, mandat municipal) vérifiés. Neutralité politique totale : aucun parti, aucun élu réel cité en exemple. Citations des textes exactes ; versions adaptées signalées. Les fausses informations du jeu sont inventées et inoffensives.

**Liens avec les autres jeux** : `constitution/` (institutions, loi), `declaration/` (DDHC), n°16 (symboles de la République), n°22 et n°29 (Union européenne), n°30 (démocratie à l'école), n°28 (bien s'informer), n°33 (liberté de la presse, 1881).

**Rappel des livrables** : dossier `citoyennete/` complet et jouable en CM1 et CM2, `README.md` et `GUIDE-PEDAGOGIQUE.md` du jeu, `assets/README.md` (médias attendus), intégration au dépôt, tests jsdom passés, commit sur `escape-games` (sans push), et `A-VERIFIER.md` si des faits n'ont pas pu être vérifiés en ligne.
