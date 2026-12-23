# -*- coding: utf-8 -*-
"""Génère README.md et GUIDE-PEDAGOGIQUE.md de cerveau/ depuis assets/data (solutions et compétences toujours à jour).
Lancer depuis cerveau/ : python tests/donnees/gen_docs.py"""
import json, re

E = json.load(open("assets/data/enigmes.json", encoding="utf-8"))
D = json.load(open("assets/data/dialogues.json", encoding="utf-8"))
COMP = {1: "Localiser le cerveau et l'identifier comme un organe impliqué dans différentes fonctions (perception sensorielle, commande motrice, langage, apprentissage et mémorisation, émotions, rêves)",
        2: "Comprendre quelques mécanismes perceptifs : les organes des sens captent, le message nerveux va au cerveau, le cerveau perçoit et commande une réponse",
        3: "Comprendre quelques mécanismes perceptifs : la perception peut différer de la réalité physique (illusions sensorielles, comparer ses perceptions, vérifier par la mesure)",
        4: "Déterminer des stratégies pour focaliser son attention sur une tâche identifiée",
        5: "Déterminer des stratégies pour mémoriser une information (mémoire à court terme et à long terme ; tester les conditions qui facilitent la restitution)"}
txt = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()
pers = D["personnages"]
NUANCE = ("**Aucun contenu sur les troubles, les maladies ou les diagnostics.** On ne « teste » pas les élèves : chacun fait des expériences sur sa propre perception, "
          "son attention et sa mémoire, sans comparer ni classer. Les **neuromythes** sont présentés comme faux (« on n'utilise que 10 % de son cerveau ») ou écartés "
          "(cerveau « gauche » ou « droit », « styles d'apprentissage », « intelligences multiples »). Les stratégies d'attention et de mémorisation s'appuient sur des sources "
          "sérieuses (La main à la pâte, Institut du Cerveau, S. Dehaene au Collège de France). Personnages inventés.")

r = ["# Le Labo des illusions — escape game de sciences (cycle 3, jeu n°25)", "",
     "Sciences et technologie, programme 2026 (BO n° 24 du 11 juin 2026, annexe 2, « Le cerveau : introduction à quelques grandes fonctions ») ; progression de l'enseignant : année B, périodes 4 et 5 :",
     "*Le cerveau : localiser le cerveau et l'identifier comme un organe impliqué dans différentes fonctions. Comprendre quelques mécanismes perceptifs. Déterminer des stratégies pour focaliser son attention sur une tâche identifiée et mémoriser une information.*", "",
     "**Jouer** : version immersive `../immersifs/cerveau/` (5 grades : Curieux du labo ≈ CE2, Apprenti neuroscientifique ≈ CM1, Assistant de recherche ≈ CM2, Chercheur ≈ 6ᵉ, Directeur de recherche ≈ 5ᵉ).",
     "Ce dossier contient les **données sources** (format des jeux classiques) d'où la variante immersive est générée ; la version classique (pages `index.html`, `prof.html`) n'est pas écrite.", "",
     "## Points de vigilance", "", NUANCE, "",
     "## Fil narratif", "",
     "Le Labo des illusions, un laboratoire de sciences du cerveau ouvert au public, ferme ses portes ce soir. Inès, chercheuse en neurosciences, confie aux élèves, apprentis neuroscientifiques, cinq expériences à mener sur leur propre cerveau. Dans chaque salle, un membre de l'équipe leur confie un mot-clé :",
     "> " + D["metadata"]["phrase_bilan"], "",
     "| Salle | Lieu | Personnage (inventé) | Mot |", "|---|---|---|---|"]
for s in D["salles"]:
    p = s["dialogue_intro"]["perso"]
    r.append(f"| {s['num']} | {s['lieu']} | {pers[p]['nom']}, {pers[p]['role'][0].lower() + pers[p]['role'][1:]} | {s['motCle']} |")
r += ["", "## 🎯 Compétences du programme (vue d'ensemble)", "", "| Salle | Compétence du programme |", "|---|---|"]
r += [f"| {n} | {c} |" for n, c in COMP.items()]
r += ["", "CM1 : 3 énigmes par salle (15) ; CM2 : 4 énigmes par salle (20). Repères simples en CM1 ; vocabulaire précis en CM2 (récepteurs, message nerveux, nerf optique, tache aveugle, mémoire à court et à long terme, consolidation). Code final (salle 5) : OSIAM (premières lettres des mots-clés), et ESNNE en CM2 (dernières lettres).", "",
      "## Solutions (générées depuis `assets/data/enigmes.json`)", ""]
for s, d in zip(E["salles"], D["salles"]):
    r.append(f"### {s['titre']} (mot : **{d['motCle']}**)")
    r.append("")
    for e in s["enigmes"]:
        r.append(f"<details><summary><b>{e['id']} {e['titre']}</b> ({e['type']}{', CM2' if e.get('niveaux') == ['CM2'] else ''})</summary>\n\n{txt(e['correction'])}\n\n</details>\n")
    r.append("")
r += ["## Sources", ""] + [f"- {x.strip()}" for x in E["metadata"]["sources"].split(" ; ")] + [
      "", "## Fichiers", "",
      "- `assets/data/` : `enigmes.json`, `lecons.json`, `dialogues.json`, générés par `tests/donnees/gen_enigmes.py`, `gen_lecons.py`, `gen_dialogues.py` ; phrases des fiches dans `tests/donnees/fiches.py` (reprises mot pour mot par les justifications des grades) ; schéma de la tête, chaîne de la perception, traits à mesurer, projecteur de l'attention et chemin de la mémoire en SVG dans `tests/donnees/schemas.py`.",
      "- Variante immersive : `python vingt-mille-lieues/outils/immersif/migrer-jeu.py cerveau --theme cerveau/tests/donnees/theme-immersif.json --force`, puis `appliquer-narration.py cerveau` et `finir-jeu.py cerveau`.",
      "- Prompts des médias : `python cerveau/tests/donnees/gen_medias.py` après chaque migration (le migrateur réécrit `medias.csv`), puis `prompts-flow.py cerveau`.",
      "- Grades : `vingt-mille-lieues/outils/immersif/grades/cerveau_s1..s5.py` et `cerveau_theme.py` ; narration : `vingt-mille-lieues/outils/immersif/narration/cerveau.json`.", ""]
open("README.md", "w", encoding="utf-8").write("\n".join(r))

g = ["# Guide pédagogique — Le Labo des illusions (jeu n°25)", "", "## Points de vigilance", "", NUANCE, "",
     "## 1. Place dans les programmes", "",
     "Sciences et technologie, cycle 3 (arrêté du 5 juin 2026, BO n° 24 du 11 juin 2026, annexe 2). Le thème « Le cerveau : introduction à quelques grandes fonctions » figure au **CM1** dans le programme 2026 ; la progression de l'enseignant le place en année B, périodes 4 et 5. Le jeu couvre :",
     "- **le cerveau, un organe** : sa place dans le crâne, sa protection, ses liens avec le corps (moelle épinière, nerfs), ses fonctions (percevoir, bouger, parler, apprendre, se souvenir, émotions, rêves) ;",
     "- **percevoir** : les cinq sens et leurs organes, les récepteurs, le message nerveux, le cerveau qui perçoit et commande une réponse ;",
     "- **illusions et perception** : le cerveau interprète ; la perception peut différer de la réalité mesurée (traits de Müller-Lyer, cinéma, eau tiède, figure ambiguë, tache aveugle) ;",
     "- **l'attention** : choisir une information, ses limites (gorille invisible, effet Stroop avec des nombres), ce qui distrait, des stratégies pour se concentrer ;",
     "- **mémoriser** : mémoire à court et à long terme, regrouper, associer, se tester, espacer les révisions, dormir.", "",
     "## 🎯 Compétences du programme, énigme par énigme", "", "| Salle | Énigme | Type | Compétence du programme |", "|---|---|---|---|"]
for s in E["salles"]:
    for e in s["enigmes"]:
        g.append(f"| {s['num']} | {e['id']} {e['titre']} ({'CM2' if e.get('niveaux') == ['CM2'] else 'CM1-CM2'}) | {e['type']} | {COMP[s['num']]} |")
g += ["", "## 2. Prérequis", "",
      "- Savoir mesurer un segment avec une règle graduée (salle 3).",
      "- Utile : les jeux « Le Grand Repas du chef » (le corps humain), « Le Phare de l'île Lumière » (la lumière et l'œil) et « La Nurserie du zoo » (fonctions du vivant).", "",
      "## 3. Déroulés possibles", "",
      "- **Une séance de 60 à 75 min** : équipes de 3 ou 4 ; tableau de bord enseignant `immersifs/cerveau/prof.html`.",
      "- **Cinq séances de 25 min** : une salle par séance, la fiche lue en fin de séance (bouton « Leçons A4 » des réglages). Chaque séance peut commencer par l'expérience réelle correspondante (voir 5).",
      "- **Avec un projet** : un « carnet de stratégies » de la classe (attention, mémoire), réutilisé toute l'année ; une exposition d'illusions pour les autres classes.", "",
      "## 4. Différenciation (grades)", "",
      "- **Curieux du labo (≈ CE2)** : 15 énigmes courtes, vocabulaire simple, premier indice offert.",
      "- **Apprenti neuroscientifique (≈ CM1)** et **Assistant de recherche (≈ CM2)** : les énigmes des niveaux CM1 et CM2 ci-dessus.",
      "- **Chercheur (≈ 6ᵉ)** et **Directeur de recherche (≈ 5ᵉ)** : 20 énigmes avec justification par une phrase de la fiche ; mesures et protocoles en plusieurs étapes.", "",
      "## 5. Expériences réelles à faire en classe (avant ou après le jeu)", "",
      "- **Salle 2** : reconnaître des objets les yeux bandés au toucher ; goûter un aliment en se pinçant le nez.",
      "- **Salle 3** : mesurer les traits de Müller-Lyer à la règle ; trois bassines (froide, tiède, chaude) ; chercher sa tache aveugle avec une croix et un point sur une feuille ; fabriquer un folioscope (La main à la pâte).",
      "- **Salle 4** : visionner une expérience d'attention sélective (gorille invisible) en comptant des passes ; compter les mots d'une liste de noms de nombres. Comparer ses perceptions **sans classer** les élèves.",
      "- **Salle 5** : retenir une liste de mots avec et sans regroupement ; se tester le lendemain et la semaine suivante (programme : « tester les conditions qui facilitent la restitution d'une information »).", "",
      "## 6. Gestion de classe et pistes de discussion", "",
      "- « Voit-on avec ses yeux ou avec son cerveau ? » : l'œil capte, le cerveau perçoit et interprète.",
      "- « Pourquoi tout le monde se fait-il avoir par une illusion ? » : ce n'est pas un défaut, c'est la façon dont le cerveau travaille.",
      "- « Qu'est-ce qui m'aide à me concentrer en classe ? À la maison ? » : construire ensemble une affiche de stratégies.",
      "- « Comment j'apprends ma leçon ? » : comparer relire et se tester ; parler du sommeil.", "",
      "## 7. Lexique", "",
      "organe, crâne, neurone, nerf, moelle épinière, cervelet, fonction, sens, récepteur, message nerveux, stimulus, percevoir, illusion, interpréter, tache aveugle, nerf optique, figure ambiguë, attention, se concentrer, distraction, automatique, stratégie, mémoire à court terme, mémoire à long terme, consolider, réviser, associer, regrouper.", "",
      "## 8. Évaluation", "",
      "- Fin de jeu : la phrase des cinq mots à expliquer à l'oral ; retrouver le code de souvenirs.",
      "- Trace écrite : le schéma de la tête légendé ; le chemin d'un message (stimulus, organe, nerf, cerveau, réponse) ; une illusion vérifiée par la mesure ; « mes trois stratégies » pour l'attention et pour la mémoire.",
      "- Évaluations imprimables (QCM, vrai/faux, schéma à légender) : `cerveau/evaluations-imprimables.html` si présent, sinon depuis `prof.html`.", "",
      "## 9. Points de vigilance notionnels", "",
      "- Le cerveau pèse environ 1,3 kg chez l'adulte (Institut du Cerveau) ; on évite les chiffres de neurones (« des milliards »), dont les estimations varient selon les sources.",
      "- « On n'utilise que 10 % de son cerveau » est un neuromythe ; on ne parle pas de cerveau « gauche » ou « droit » ni de « styles d'apprentissage ».",
      "- Dans la salle 2, la moelle épinière intervient aussi dans les réflexes (main retirée d'un objet chaud) : le jeu dit « le cerveau et la moelle épinière traitent le message » au grade le plus haut seulement.",
      "- L'effet Stroop classique utilise des couleurs ; le jeu utilise une version avec des noms de nombres à compter, pour qu'aucune information ne soit portée par la seule couleur.",
      "- La consolidation pendant le sommeil et l'efficacité de se tester et d'espacer sont présentées comme des résultats de recherche (Dehaene, Collège de France), sans promesse de résultat individuel.", "",
      "## 10. Sources", ""] + [f"- {x.strip()}" for x in E["metadata"]["sources"].split(" ; ")] + [""]
open("GUIDE-PEDAGOGIQUE.md", "w", encoding="utf-8").write("\n".join(g))
print("README.md et GUIDE-PEDAGOGIQUE.md écrits")
