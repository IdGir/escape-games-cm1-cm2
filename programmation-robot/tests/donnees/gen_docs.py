# -*- coding: utf-8 -*-
"""Génère README.md et GUIDE-PEDAGOGIQUE.md de programmation-robot/ depuis assets/data (solutions et compétences toujours à jour).
Lancer depuis programmation-robot/ : python tests/donnees/gen_docs.py"""
import json, re

E = json.load(open("assets/data/enigmes.json", encoding="utf-8"))
D = json.load(open("assets/data/dialogues.json", encoding="utf-8"))
CM1C = "Traduire un programme simple en langage naturel ; associer chaque bloc ou instruction à son effet observable sur le comportement d'un objet technique"
COMP = {1: CM1C + " ; utiliser un programme pour agir sur le comportement d'un objet technique",
        2: "Utiliser un programme pour agir sur le comportement d'un objet technique : programmes permettant à un robot de parcourir un trajet comportant des obstacles (exécution d'une séquence sur un quadrillage)",
        3: "Comprendre un algorithme agissant sur le comportement d'un objet technique ; repérer les boucles (CM2) — premières boucles « répéter » en CM1",
        4: "Repérer les conditions (CM2) ; objets techniques qui réagissent à une information donnée par un capteur (lien avec la météorologie et l'électricité)",
        5: "Modifier, tester et valider un programme au regard du comportement de l'objet programmé ; tester et améliorer un programme par essai-erreur (CM2)"}
txt = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()
pers = D["personnages"]
LANGAGE = ("**Un seul petit langage, le même partout** : « avancer » (une case tout droit), « tourner à droite », « tourner à gauche » "
           "(un quart de tour sur place), « ramasser », « déposer », « répéter N fois [ … ] », « si … alors … sinon … ». "
           "« Avancer de 3 cases » est une écriture courte de « avancer, avancer, avancer ». Quadrillage : colonnes A, B, C… de gauche à droite, "
           "lignes 1, 2, 3… de haut en bas. Toutes les arrivées du robot sont calculées par un simulateur (`tests/donnees/robot.py`, vérifications dans `scenes.py`).")

r = ["# Le Robot de l'atelier — escape game de sciences (cycle 3, jeu n°18)", "",
     "Sciences et technologie, programme 2026 du cycle 3, domaine « Les objets techniques au cœur de la société », « Programmation d'objets techniques — Algorithmes et programmation » ; progression de l'enseignant : année B, période 4 :",
     "*Les objets techniques. Traduire un langage simple en langage naturel. Utiliser un programme pour agir sur le comportement d'un objet technique.*",
     "Dans le programme 2026, ces deux compétences sont au CM1 ; le CM2 ajoute : comprendre un algorithme, repérer les boucles et les conditions, modifier, tester et valider un programme par essai-erreur. Le jeu fait suite à « La Panne de l'usine » (n°04) et au jeu sur l'électricité (n°14).", "",
     "**Jouer** : version immersive `../immersifs/programmation-robot/` (5 grades : Apprenti de l'atelier ≈ CE2, Opérateur ≈ CM1, Programmeur ≈ CM2, Ingénieur ≈ 6ᵉ, Expert en robotique ≈ 5ᵉ).",
     "Ce dossier contient les **données sources** (format des jeux classiques) d'où la variante immersive est générée ; la version classique (pages `index.html`, `prof.html`) n'est pas écrite.", "",
     "## Points de vigilance", "", LANGAGE, "",
     "Tout se fait dans le jeu, sans logiciel externe ni robot physique. Le guide pédagogique propose une version débranchée et une passerelle vers Scratch ou un robot de classe.", "",
     "## Fil narratif", "",
     "Une coupure de courant a mélangé la mémoire de Boulon, le robot de l'atelier : il ne sait plus sortir. Les élèves programmeurs apprennent, salle après salle, à lire un programme, à l'exécuter, à le raccourcir, à le faire réagir à un capteur et à le corriger. Les cinq mots-clés sont les cinq actions du programmeur :", "",
     "> " + D["metadata"]["phrase_bilan"], "",
     "| Salle | Lieu | Personnage (inventé) | Mot |", "|---|---|---|---|"]
for s in D["salles"]:
    p = s["dialogue_intro"]["perso"]
    r.append(f"| {s['num']} | {s['lieu']} | {pers[p]['nom']}, {pers[p]['role'][0].lower() + pers[p]['role'][1:]} | {s['motCle']} |")
r += ["", "## 🎯 Compétences du programme (vue d'ensemble)", "", "| Salle | Compétence du programme |", "|---|---|"]
r += [f"| {n} | {c} |" for n, c in COMP.items()]
r += ["", "CM1 : 3 énigmes par salle (15) : lire, traduire, exécuter, premières boucles et conditions simples. CM2 : 4 énigmes par salle (20) : programmes plus longs, boucles et conditions repérées, débogage par essai et erreur.", "",
      "## Solutions (générées depuis `assets/data/enigmes.json`)", ""]
for s, d in zip(E["salles"], D["salles"]):
    r.append(f"### {s['titre']} (mot : **{d['motCle']}**)")
    r.append("")
    for e in s["enigmes"]:
        r.append(f"<details><summary><b>{e['id']} {e['titre']}</b> ({e['type']}{', CM2' if e.get('niveaux') == ['CM2'] else ''})</summary>\n\n{txt(e['correction'])}\n\n</details>\n")
    r.append("")
r += ["## Sources", ""] + [f"- {x.strip()}" for x in E["metadata"]["sources"].split(" ; ")] + [
      "", "## Fichiers", "",
      "- `assets/data/` : `enigmes.json`, `lecons.json`, `dialogues.json`, générés par `tests/donnees/gen_enigmes.py`, `gen_lecons.py`, `gen_dialogues.py` ; phrases des fiches dans `tests/donnees/fiches.py` (reprises mot pour mot par les justifications des grades) ; quadrillages et schémas : `robot.py` ; scènes vérifiées : `scenes.py` (`python scenes.py`).",
      "- Variante immersive : `python vingt-mille-lieues/outils/immersif/migrer-jeu.py programmation-robot --theme programmation-robot/tests/donnees/theme-immersif.json --force`, puis `appliquer-narration.py programmation-robot` et `finir-jeu.py programmation-robot`.",
      "- Prompts des médias : `python programmation-robot/tests/donnees/gen_medias.py` après chaque migration (le migrateur réécrit `medias.csv`), puis `prompts-flow.py programmation-robot`.",
      "- Grades : `vingt-mille-lieues/outils/immersif/grades/programmation_robot_s1..s5.py` et `programmation_robot_theme.py` ; narration : `vingt-mille-lieues/outils/immersif/narration/programmation-robot.json`.", ""]
open("README.md", "w", encoding="utf-8").write("\n".join(r))

g = ["# Guide pédagogique — Le Robot de l'atelier (jeu n°18)", "", "## Points de vigilance", "", LANGAGE, "",
     "## 1. Place dans les programmes", "",
     "Sciences et technologie, cycle 3, programme 2026, domaine « Les objets techniques au cœur de la société », sous-partie « Programmation d'objets techniques — Algorithmes et programmation ». La progression de l'enseignant place ce thème en année B, période 4. Le programme répartit les attendus ainsi :",
     "- **CM1** : traduire un programme simple en langage naturel ; utiliser un programme pour agir sur le comportement d'un objet technique ; associer chaque bloc ou instruction à son effet observable ; programmes permettant à un robot de parcourir un trajet comportant des obstacles ;",
     "- **CM2** : comprendre un algorithme agissant sur le comportement d'un objet technique ; repérer les boucles et les conditions ; modifier, tester et valider un programme ; tester et améliorer un programme par essai-erreur.",
     "Le jeu couvre donc tout le CM1 (salles 1 et 2, grades Apprenti et Opérateur) et prépare ou couvre le CM2 (salles 3 à 5, grade Programmeur et au-delà). En CM1, les boucles et les conditions sont seulement rencontrées et lues.", "",
     "## 🎯 Compétences du programme, énigme par énigme", "", "| Salle | Énigme | Type | Compétence du programme |", "|---|---|---|---|"]
for s in E["salles"]:
    for e in s["enigmes"]:
        g.append(f"| {s['num']} | {e['id']} {e['titre']} ({'CM2' if e.get('niveaux') == ['CM2'] else 'CM1-CM2'}) | {e['type']} | {COMP[s['num']]} |")
g += ["", "## 2. Prérequis", "",
      "- Se repérer sur un quadrillage (une lettre, un nombre) ; distinguer sa droite et sa gauche.",
      "- Avoir étudié un objet technique (jeu n°04 « La Panne de l'usine ») ; pour la salle 4, un circuit électrique simple (jeu n°14).", "",
      "## 3. Déroulés possibles", "",
      "- **Une séance de 60 à 75 min** : équipes de 3 ou 4 ; tableau de bord enseignant `immersifs/programmation-robot/prof.html`.",
      "- **Cinq séances de 25 min** : une salle par séance, la fiche lue en fin de séance (bouton « Leçons A4 » des réglages). Commencer chaque séance par 5 minutes de version débranchée (ci-dessous).",
      "- **Version débranchée** : un quadrillage 6 × 5 tracé au sol à la craie ou sur une feuille ; des cartes-instructions (avancer, tourner à droite, tourner à gauche, ramasser, déposer, répéter N fois) ; un élève « robot » exécute le programme d'un autre sans parler. Idées reprises de La main à la pâte (« Jouons au robot »).",
      "- **Passerelle vers Scratch ou un robot de classe** : reprendre le programme de sortie de la salle 5 dans Scratch (lutin sur une grille dessinée) ou sur un robot de sol de l'école ; comparer les blocs « avancer de … pas », « tourner de 90 degrés », « répéter … fois », « si … alors … sinon ».", "",
      "## 4. Différenciation (grades)", "",
      "- **Apprenti de l'atelier (≈ CE2)** : 15 énigmes courtes, programmes de 2 à 4 instructions, premier indice offert.",
      "- **Opérateur (≈ CM1)** et **Programmeur (≈ CM2)** : les énigmes des niveaux CM1 et CM2 ci-dessus.",
      "- **Ingénieur (≈ 6ᵉ)** et **Expert en robotique (≈ 5ᵉ)** : 20 énigmes avec justification par une phrase de la fiche ; programmes plus longs, boucles imbriquées dans des séquences, conditions avec « sinon ».", "",
      "## 5. Gestion de classe et pistes de discussion", "",
      "- « Pourquoi le robot ne comprend-il pas « va par là » ? » : la précision des instructions (salle 1).",
      "- « Le même trajet, plusieurs programmes ? » : comparer les programmes justes et choisir le plus court (salles 2 et 5).",
      "- « Qui décide : le capteur ou le programme ? » : le capteur informe, le programme décide (salle 4).",
      "- « Se tromper, est-ce grave ? » : en programmation, l'erreur fait partie de la démarche (essai et erreur, salle 5).", "",
      "## 6. Lexique", "",
      "programme, instruction, exécuter, langage naturel, algorithme, quadrillage, case, séquence, direction, obstacle, boucle, répéter, motif, capteur, condition, si … alors … sinon, bug, tester, déboguer, essai et erreur, valider.", "",
      "## 7. Évaluation", "",
      "- Fin de jeu : la phrase des cinq mots à expliquer à l'oral.",
      "- Trace écrite : un programme de 5 instructions traduit en langage naturel ; un programme raccourci avec une boucle ; une règle « si … alors … sinon » d'un objet de la maison.",
      "- Évaluations imprimables (QCM, vrai/faux, études de documents) : à produire avec les leçons A4.", "",
      "## 8. Points de vigilance notionnels", "",
      "- « Tourner » ne fait pas changer de case : beaucoup d'élèves comptent un quart de tour comme un déplacement.",
      "- La droite du robot n'est pas forcément la droite de l'élève : faire tourner la feuille ou se mettre à la place du robot.",
      "- Dans une boucle, seules les instructions placées à l'intérieur sont répétées.",
      "- Un capteur ne « décide » rien : c'est le programme qui choisit l'action.",
      "- Les capteurs ne figurent pas, dans le programme 2026, dans la partie « programmation » : la salle 4 s'appuie sur les conditions (CM2) et sur des objets de la vie courante (cf. `A-VERIFIER.md`).", "",
      "## 9. Sources", ""] + [f"- {x.strip()}" for x in E["metadata"]["sources"].split(" ; ")] + [""]
open("GUIDE-PEDAGOGIQUE.md", "w", encoding="utf-8").write("\n".join(g))
print("README.md et GUIDE-PEDAGOGIQUE.md écrits")
