# -*- coding: utf-8 -*-
"""Génère README.md et GUIDE-PEDAGOGIQUE.md de europe/ depuis assets/data (solutions et compétences toujours à jour).
Lancer depuis europe/ : python tests/donnees/gen_docs.py"""
import json, re

E = json.load(open("assets/data/enigmes.json", encoding="utf-8"))
D = json.load(open("assets/data/dialogues.json", encoding="utf-8"))
COMP = {1: "La construction européenne : la Seconde Guerre mondiale et la reconstruction ; la réconciliation franco-allemande ; la déclaration de Robert Schuman (9 mai 1950) et la Journée de l'Europe",
        2: "La construction européenne : la CECA, mettre en commun le charbon et l'acier après la guerre pour la reconstruction ; les six pays fondateurs (traité de Paris, 1951)",
        3: "La construction européenne : la CEE et le marché commun (traités de Rome, 1957) ; les élargissements successifs jusqu'à l'Union européenne ; le Brexit",
        4: "La construction européenne : la monnaie unique (l'euro) et les institutions (Parlement européen, Commission, Conseil de l'UE, Cour de justice) ; élire ses députés européens",
        5: "La construction européenne : les symboles (drapeau, hymne, 9 mai, devise), la libre circulation, Erasmus+ et eTwinning ; ce que l'UE change pour les enfants"}
txt = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()
pers = D["personnages"]
NUANCE = ("**Europe (continent) et Union européenne (organisation) sont deux choses différentes**, déjà distinguées en géographie (Année A, période 5). "
          "Le jeu reste factuel et pluraliste : le Brexit est présenté comme un fait historique, sans prise de position ; les institutions et la devise sont décrites "
          "sans parti pris. Chiffres à jour à la date de production (17/12/2026) : 27 États membres, zone euro à 21 pays (Bulgarie depuis le 1er janvier 2026), "
          "Royaume-Uni sorti le 31 janvier 2020. Personnages inventés ; les personnes réelles (Schuman, Monnet) ne parlent jamais.")

r = ["# Le Traité perdu de Rome — escape game d'histoire (cycle 3, jeu n°22)", "",
     "Histoire, programme 2026 (arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026) ; progression de l'enseignant : thème 7, année B, période 5 :",
     "*La construction européenne : la CECA après la guerre et pour la reconstruction, la CEE, l'UE (monnaie unique, institutions).*", "",
     "**Jouer** : version immersive `../immersifs/europe/` (5 grades : Jeune stagiaire ≈ CE2, Stagiaire ≈ CM1, Rédacteur ≈ CM2, Fonctionnaire européen ≈ 6ᵉ, Commissaire ≈ 5ᵉ).",
     "Ce dossier contient les **données sources** (format des jeux classiques) d'où la variante immersive est générée ; la version classique (pages `index.html`, `prof.html`) n'est pas écrite.", "",
     "## Points de vigilance", "", NUANCE, "",
     "## Fil narratif", "",
     "Bruxelles, de nos jours. Le Traité de Rome, signé en 1957, a disparu des archives. Léna, traductrice au Parlement européen, confie aux élèves, jeunes stagiaires de l'Union, la mission de reconstituer l'histoire de l'Europe depuis 1945. Cinq témoins, un par salle, leur confient chacun un mot, un grand principe de l'Europe :",
     "> " + D["metadata"]["phrase_bilan"], "",
     "| Salle | Lieu | Personnage (inventé) | Mot |", "|---|---|---|---|"]
for s in D["salles"]:
    p = s["dialogue_intro"]["perso"]
    r.append(f"| {s['num']} | {s['lieu']} | {pers[p]['nom']}, {pers[p]['role'][0].lower() + pers[p]['role'][1:]} | {s['motCle']} |")
r += ["", "## 🎯 Compétences du programme (vue d'ensemble)", "", "| Salle | Compétence du programme |", "|---|---|"]
r += [f"| {n} | {c} |" for n, c in COMP.items()]
r += ["", "CM1 : 3 énigmes par salle (15) ; CM2 : 4 énigmes par salle (20). Repères en CM1 (grandes étapes, pays, institutions, symboles) ; dates exactes en CM2 (1945, 9 mai 1950, 18 avril 1951, 25 mars 1957, 1973, 1981, 1986, 1993, 1995, 2004, 2007, 2013, 1er janvier 1999, 1er janvier 2002, 31 janvier 2020). Code final CM2 : 1951, 1957, 2002.", "",
      "## Solutions (générées depuis `assets/data/enigmes.json`)", ""]
for s, d in zip(E["salles"], D["salles"]):
    r.append(f"### {s['titre']} (mot : **{d['motCle']}**)")
    r.append("")
    for e in s["enigmes"]:
        r.append(f"<details><summary><b>{e['id']} {e['titre']}</b> ({e['type']}{', CM2' if e.get('niveaux') == ['CM2'] else ''})</summary>\n\n{txt(e['correction'])}\n\n</details>\n")
    r.append("")
r += ["## Sources", ""] + [f"- {x.strip()}" for x in E["metadata"]["sources"].split(" ; ")] + [
      "", "## Fichiers", "",
      "- `assets/data/` : `enigmes.json`, `lecons.json`, `dialogues.json`, générés par `tests/donnees/gen_enigmes.py`, `gen_lecons.py`, `gen_dialogues.py` ; phrases des fiches dans `tests/donnees/fiches.py` (reprises mot pour mot par les justifications des grades) ; carte des six pays fondateurs et frises en SVG dans `tests/donnees/schemas.py`.",
      "- Variante immersive : `python vingt-mille-lieues/outils/immersif/migrer-jeu.py europe --theme europe/tests/donnees/theme-immersif.json --force`, puis `appliquer-narration.py europe` et `finir-jeu.py europe`.",
      "- Prompts des médias : `python europe/tests/donnees/gen_medias.py` après chaque migration (le migrateur réécrit `medias.csv`), puis `prompts-flow.py europe`.",
      "- Grades : `vingt-mille-lieues/outils/immersif/grades/europe_s1..s5.py` et `europe_theme.py` ; narration : `vingt-mille-lieues/outils/immersif/narration/europe.json`.", ""]
open("README.md", "w", encoding="utf-8").write("\n".join(r))

g = ["# Guide pédagogique — Le Traité perdu de Rome (jeu n°22)", "", "## Points de vigilance", "", NUANCE, "",
     "## 1. Place dans les programmes", "",
     "Histoire, cycle 3 (arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026). La progression de l'enseignant place ce thème en année B, période 5 (thème 7 « Construction de l'UE »). Le jeu couvre :",
     "- **1945 et la reconstruction** : l'Europe en ruines, la réconciliation franco-allemande, le plan Marshall, la déclaration de Robert Schuman (9 mai 1950) ;",
     "- **la CECA** : mettre en commun le charbon et l'acier, les six pays fondateurs, le traité de Paris (1951) ;",
     "- **la CEE et le marché commun** : traités de Rome (1957), les élargissements successifs jusqu'à l'Union européenne, le Brexit ;",
     "- **la monnaie unique et les institutions** : l'euro, Parlement européen, Commission, Conseil de l'UE, Cour de justice ; élire ses députés ;",
     "- **vivre en Europe** : symboles (drapeau, hymne, 9 mai, devise), libre circulation, Erasmus+, eTwinning, ce que l'UE change pour les enfants.", "",
     "## 🎯 Compétences du programme, énigme par énigme", "", "| Salle | Énigme | Type | Compétence du programme |", "|---|---|---|---|"]
for s in E["salles"]:
    for e in s["enigmes"]:
        g.append(f"| {s['num']} | {e['id']} {e['titre']} ({'CM2' if e.get('niveaux') == ['CM2'] else 'CM1-CM2'}) | {e['type']} | {COMP[s['num']]} |")
g += ["", "## 2. Prérequis", "",
      "- Situer le XXe siècle sur une frise ; savoir lire une carte et une frise chronologique.",
      "- Utile : les jeux « Radio Londres » (Seconde Guerre mondiale) et « L'Exposition universelle » (charbon et acier) ; la géographie « l'Union européenne » (Année A, période 5).", "",
      "## 3. Déroulés possibles", "",
      "- **Une séance de 60 à 75 min** : équipes de 3 ou 4 ; tableau de bord enseignant `immersifs/europe/prof.html`.",
      "- **Cinq séances de 25 min** : une salle par séance, la fiche lue en fin de séance (bouton « Leçons A4 » des réglages). La séance 5 se termine par un échange sur la devise « Unie dans la diversité ».",
      "- **Avec un projet** : inscrire la classe sur eTwinning, préparer un échange Erasmus+ ; écrire à un député européen ; comparer avec la carte de l'Europe d'aujourd'hui.", "",
      "## 4. Différenciation (grades)", "",
      "- **Jeune stagiaire (≈ CE2)** : 15 énigmes courtes, vocabulaire simple, premier indice offert.",
      "- **Stagiaire (≈ CM1)** et **Rédacteur (≈ CM2)** : les énigmes des niveaux CM1 et CM2 ci-dessus.",
      "- **Fonctionnaire européen (≈ 6ᵉ)** et **Commissaire (≈ 5ᵉ)** : 20 énigmes avec justification par une phrase de la fiche ; dates exactes, enchaînement des causes et des conséquences.", "",
      "## 5. Gestion de classe et pistes de discussion", "",
      "- « Europe ou Union européenne ? » : faire trouver que l'Europe est un continent, l'Union une organisation de 27 pays.",
      "- « Pourquoi mettre le charbon et l'acier en commun ? » : reprendre la salle 2 ; lien avec les jeux n°20 et n°21.",
      "- « Qu'est-ce que la devise “Unie dans la diversité” veut dire ? » : chercher des exemples de diversité (langues, monnaies, traditions) et d'unité (drapeau, euro, lois communes).",
      "- « À quoi sert le Parlement européen ? » : élire des députés, voter des lois ; comparer avec les élections françaises.", "",
      "## 6. Lexique", "",
      "guerre mondiale, ruines, réconciliation, déclaration, plan Marshall, CECA, charbon, acier, supranational, traité, CEE, marché commun, élargissement, traité de Maastricht, Brexit, État membre, euro, zone euro, institution, Parlement européen, Commission européenne, député européen, drapeau, hymne, devise, libre circulation, Erasmus+, eTwinning.", "",
      "## 7. Évaluation", "",
      "- Fin de jeu : la phrase des cinq mots à expliquer à l'oral ; retrouver la devise de l'Europe.",
      "- Trace écrite : la frise 1945-1957 ; la carte des six pays fondateurs légendée ; la frise des élargissements ; un tableau des institutions et de leurs rôles.",
      "- Évaluations imprimables (QCM, vrai/faux, études de documents) : à produire avec les leçons A4.", "",
      "## 8. Points de vigilance notionnels", "",
      "- La CECA est signée le 18 avril 1951 (traité de Paris) et entre en vigueur le 23 juillet 1952 : ne pas confondre signature et entrée en vigueur.",
      "- L'euro devient la monnaie scripturale (des banques) le 1er janvier 1999 ; les pièces et billets arrivent le 1er janvier 2002.",
      "- La zone euro compte 21 pays depuis le 1er janvier 2026 (Bulgarie) ; tous les pays de l'Union n'utilisent pas l'euro.",
      "- Le Royaume-Uni quitte l'Union le 31 janvier 2020, avec une période de transition jusqu'au 31 décembre 2020.",
      "- Le drapeau a douze étoiles, quel que soit le nombre de pays : le nombre douze symbolise la perfection et l'unité.",
      "- Le Parlement européen est élu au suffrage universel direct depuis 1979.", "",
      "## 9. Sources", ""] + [f"- {x.strip()}" for x in E["metadata"]["sources"].split(" ; ")] + [""]
open("GUIDE-PEDAGOGIQUE.md", "w", encoding="utf-8").write("\n".join(g))
print("README.md et GUIDE-PEDAGOGIQUE.md écrits")
