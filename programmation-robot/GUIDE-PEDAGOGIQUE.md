# Guide pédagogique — Le Robot de l'atelier (jeu n°18)

## Points de vigilance

**Un seul petit langage, le même partout** : « avancer » (une case tout droit), « tourner à droite », « tourner à gauche » (un quart de tour sur place), « ramasser », « déposer », « répéter N fois [ … ] », « si … alors … sinon … ». « Avancer de 3 cases » est une écriture courte de « avancer, avancer, avancer ». Quadrillage : colonnes A, B, C… de gauche à droite, lignes 1, 2, 3… de haut en bas. Toutes les arrivées du robot sont calculées par un simulateur (`tests/donnees/robot.py`, vérifications dans `scenes.py`).

## 1. Place dans les programmes

Sciences et technologie, cycle 3, programme 2026, domaine « Les objets techniques au cœur de la société », sous-partie « Programmation d'objets techniques — Algorithmes et programmation ». La progression de l'enseignant place ce thème en année B, période 4. Le programme répartit les attendus ainsi :
- **CM1** : traduire un programme simple en langage naturel ; utiliser un programme pour agir sur le comportement d'un objet technique ; associer chaque bloc ou instruction à son effet observable ; programmes permettant à un robot de parcourir un trajet comportant des obstacles ;
- **CM2** : comprendre un algorithme agissant sur le comportement d'un objet technique ; repérer les boucles et les conditions ; modifier, tester et valider un programme ; tester et améliorer un programme par essai-erreur.
Le jeu couvre donc tout le CM1 (salles 1 et 2, grades Apprenti et Opérateur) et prépare ou couvre le CM2 (salles 3 à 5, grade Programmeur et au-delà). En CM1, les boucles et les conditions sont seulement rencontrées et lues.

## 🎯 Compétences du programme, énigme par énigme

| Salle | Énigme | Type | Compétence du programme |
|---|---|---|---|
| 1 | 1-1 Les étiquettes du tableau (CM1-CM2) | association | Traduire un programme simple en langage naturel ; associer chaque bloc ou instruction à son effet observable sur le comportement d'un objet technique ; utiliser un programme pour agir sur le comportement d'un objet technique |
| 1 | 1-2 Le message à traduire (CM1-CM2) | ordre | Traduire un programme simple en langage naturel ; associer chaque bloc ou instruction à son effet observable sur le comportement d'un objet technique ; utiliser un programme pour agir sur le comportement d'un objet technique |
| 1 | 1-3 Ce que croit l'apprenti (CM1-CM2) | vraifaux | Traduire un programme simple en langage naturel ; associer chaque bloc ou instruction à son effet observable sur le comportement d'un objet technique ; utiliser un programme pour agir sur le comportement d'un objet technique |
| 1 | 1-4 Le quiz de la roboticienne (CM2) | qcm | Traduire un programme simple en langage naturel ; associer chaque bloc ou instruction à son effet observable sur le comportement d'un objet technique ; utiliser un programme pour agir sur le comportement d'un objet technique |
| 2 | 2-1 Les arrivées des programmes (CM1-CM2) | plan | Utiliser un programme pour agir sur le comportement d'un objet technique : programmes permettant à un robot de parcourir un trajet comportant des obstacles (exécution d'une séquence sur un quadrillage) |
| 2 | 2-2 L'étoile entre les caisses (CM1-CM2) | qcm | Utiliser un programme pour agir sur le comportement d'un objet technique : programmes permettant à un robot de parcourir un trajet comportant des obstacles (exécution d'une séquence sur un quadrillage) |
| 2 | 2-3 Le programme à compléter (CM1-CM2) | trous | Utiliser un programme pour agir sur le comportement d'un objet technique : programmes permettant à un robot de parcourir un trajet comportant des obstacles (exécution d'une séquence sur un quadrillage) |
| 2 | 2-4 Le cadenas du chariot (CM2) | code | Utiliser un programme pour agir sur le comportement d'un objet technique : programmes permettant à un robot de parcourir un trajet comportant des obstacles (exécution d'une séquence sur un quadrillage) |
| 3 | 3-1 Le programme trop long (CM1-CM2) | trous | Comprendre un algorithme agissant sur le comportement d'un objet technique ; repérer les boucles (CM2) — premières boucles « répéter » en CM1 |
| 3 | 3-2 La méthode de Lou (CM1-CM2) | ordre | Comprendre un algorithme agissant sur le comportement d'un objet technique ; repérer les boucles (CM2) — premières boucles « répéter » en CM1 |
| 3 | 3-3 Les paires de programmes (CM1-CM2) | association | Comprendre un algorithme agissant sur le comportement d'un objet technique ; repérer les boucles (CM2) — premières boucles « répéter » en CM1 |
| 3 | 3-4 Le carré raté (CM2) | intrus | Comprendre un algorithme agissant sur le comportement d'un objet technique ; repérer les boucles (CM2) — premières boucles « répéter » en CM1 |
| 4 | 4-1 Les objets qui réagissent (CM1-CM2) | association | Repérer les conditions (CM2) ; objets techniques qui réagissent à une information donnée par un capteur (lien avec la météorologie et l'électricité) |
| 4 | 4-2 La règle de Boulon (CM1-CM2) | tri | Repérer les conditions (CM2) ; objets techniques qui réagissent à une information donnée par un capteur (lien avec la météorologie et l'électricité) |
| 4 | 4-3 L'intrus du hall (CM1-CM2) | intrus | Repérer les conditions (CM2) ; objets techniques qui réagissent à une information donnée par un capteur (lien avec la météorologie et l'électricité) |
| 4 | 4-4 Les affirmations de Samuel (CM2) | vraifaux | Repérer les conditions (CM2) ; objets techniques qui réagissent à une information donnée par un capteur (lien avec la météorologie et l'électricité) |
| 5 | 5-1 Le trajet raté (CM1-CM2) | qcm | Modifier, tester et valider un programme au regard du comportement de l'objet programmé ; tester et améliorer un programme par essai-erreur (CM2) |
| 5 | 5-2 Le carnet de débogage (CM1-CM2) | ordre | Modifier, tester et valider un programme au regard du comportement de l'objet programmé ; tester et améliorer un programme par essai-erreur (CM2) |
| 5 | 5-3 Les programmes de sortie (CM1-CM2) | tri | Modifier, tester et valider un programme au regard du comportement de l'objet programmé ; tester et améliorer un programme par essai-erreur (CM2) |
| 5 | 5-4 Le code de la porte (CM2) | code | Modifier, tester et valider un programme au regard du comportement de l'objet programmé ; tester et améliorer un programme par essai-erreur (CM2) |

## 2. Prérequis

- Se repérer sur un quadrillage (une lettre, un nombre) ; distinguer sa droite et sa gauche.
- Avoir étudié un objet technique (jeu n°04 « La Panne de l'usine ») ; pour la salle 4, un circuit électrique simple (jeu n°14).

## 3. Déroulés possibles

- **Une séance de 60 à 75 min** : équipes de 3 ou 4 ; tableau de bord enseignant `immersifs/programmation-robot/prof.html`.
- **Cinq séances de 25 min** : une salle par séance, la fiche lue en fin de séance (bouton « Leçons A4 » des réglages). Commencer chaque séance par 5 minutes de version débranchée (ci-dessous).
- **Version débranchée** : un quadrillage 6 × 5 tracé au sol à la craie ou sur une feuille ; des cartes-instructions (avancer, tourner à droite, tourner à gauche, ramasser, déposer, répéter N fois) ; un élève « robot » exécute le programme d'un autre sans parler. Idées reprises de La main à la pâte (« Jouons au robot »).
- **Passerelle vers Scratch ou un robot de classe** : reprendre le programme de sortie de la salle 5 dans Scratch (lutin sur une grille dessinée) ou sur un robot de sol de l'école ; comparer les blocs « avancer de … pas », « tourner de 90 degrés », « répéter … fois », « si … alors … sinon ».

## 4. Différenciation (grades)

- **Apprenti de l'atelier (≈ CE2)** : 15 énigmes courtes, programmes de 2 à 4 instructions, premier indice offert.
- **Opérateur (≈ CM1)** et **Programmeur (≈ CM2)** : les énigmes des niveaux CM1 et CM2 ci-dessus.
- **Ingénieur (≈ 6ᵉ)** et **Expert en robotique (≈ 5ᵉ)** : 20 énigmes avec justification par une phrase de la fiche ; programmes plus longs, boucles imbriquées dans des séquences, conditions avec « sinon ».

## 5. Gestion de classe et pistes de discussion

- « Pourquoi le robot ne comprend-il pas « va par là » ? » : la précision des instructions (salle 1).
- « Le même trajet, plusieurs programmes ? » : comparer les programmes justes et choisir le plus court (salles 2 et 5).
- « Qui décide : le capteur ou le programme ? » : le capteur informe, le programme décide (salle 4).
- « Se tromper, est-ce grave ? » : en programmation, l'erreur fait partie de la démarche (essai et erreur, salle 5).

## 6. Lexique

programme, instruction, exécuter, langage naturel, algorithme, quadrillage, case, séquence, direction, obstacle, boucle, répéter, motif, capteur, condition, si … alors … sinon, bug, tester, déboguer, essai et erreur, valider.

## 7. Évaluation

- Fin de jeu : la phrase des cinq mots à expliquer à l'oral.
- Trace écrite : un programme de 5 instructions traduit en langage naturel ; un programme raccourci avec une boucle ; une règle « si … alors … sinon » d'un objet de la maison.
- Évaluations imprimables (QCM, vrai/faux, études de documents) : à produire avec les leçons A4.

## 8. Points de vigilance notionnels

- « Tourner » ne fait pas changer de case : beaucoup d'élèves comptent un quart de tour comme un déplacement.
- La droite du robot n'est pas forcément la droite de l'élève : faire tourner la feuille ou se mettre à la place du robot.
- Dans une boucle, seules les instructions placées à l'intérieur sont répétées.
- Un capteur ne « décide » rien : c'est le programme qui choisit l'action.
- Les capteurs ne figurent pas, dans le programme 2026, dans la partie « programmation » : la salle 4 s'appuie sur les conditions (CM2) et sur des objets de la vie courante (cf. `A-VERIFIER.md`).

## 9. Sources

- Programme de sciences et technologie du cycle 3 (2026), « Les objets techniques au cœur de la société », « Programmation d'objets techniques — Algorithmes et programmation »
- progression de l'enseignant : année B, période 4
- Fondation La main à la pâte, projet « 1, 2, 3… codez ! » (séquences « Jouons au robot » et « Programmer avec Scratch », cycle 3)
- Eduscol, ressources d'accompagnement du programme de sciences et technologie au cycle 3 (algorithmique et programmation)
- Programme de mathématiques du cycle 3 : se repérer et se déplacer sur un quadrillage (à confirmer, cf. A-VERIFIER.md)
- Class'Code (Inria et partenaires), ressources d'initiation à la pensée informatique. Détail : README.md, section Sources.
