# -*- coding: utf-8 -*-
"""Génère README.md et GUIDE-PEDAGOGIQUE.md de age-industriel/ depuis assets/data (solutions et compétences toujours à jour).
Lancer depuis age-industriel/ : python tests/donnees/gen_docs.py"""
import json, re

E = json.load(open("assets/data/enigmes.json", encoding="utf-8"))
D = json.load(open("assets/data/dialogues.json", encoding="utf-8"))
COMP = {1: "L'âge industriel en France : énergies et machines (le charbon, la machine à vapeur, la locomotive, puis l'électricité) ; la révolution industrielle et le progrès technique (Le Creusot)",
        2: "L'âge industriel en France : le travail à la mine (mineurs, enfants, dangers, cités minières ; bassin de Blanzy et Montceau-les-Mines)",
        3: "L'âge industriel en France : le travail à l'usine et à l'atelier (ouvriers, machines, horaires, salaires, division du travail ; lois de 1841, 1874 et 1892 sur le travail des enfants)",
        4: "L'âge industriel en France : les grands magasins ; la ville industrielle (exode rural, quartiers ouvriers et bourgeois, gares, transports, Paris d'Haussmann)",
        5: "L'âge industriel en France : la révolution industrielle et le progrès technique (chemin de fer, télégraphe, photographie, électricité, Exposition universelle de 1889 et tour Eiffel, métro de 1900) ; un bilan nuancé"}
txt = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()
pers = D["personnages"]
NUANCE = ("**Ni tout progrès, ni toute misère.** Le jeu montre les deux faces de l'âge industriel : machines, train, électricité, produits moins chers, "
          "mais aussi journées épuisantes, salaires faibles, travail des enfants, dangers de la mine, quartiers ouvriers serrés et fumée des usines "
          "(salle 5 : tri « ce que le progrès apporte / son revers »). Le travail des enfants est un fait historique, traité sans complaisance et sans scène dramatique. "
          "Personnages inventés ; les personnes réelles (Schneider, Bourdon, Boucicaut, Eiffel, Niépce) ne parlent jamais.")

r = ["# L'Exposition universelle — escape game d'histoire (cycle 3, jeu n°21)", "",
     "Histoire, programme 2026 (arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026 ; niveau exact à confirmer, cf. `A-VERIFIER.md`) ; progression de l'enseignant : thème 5, année B, période 5 :",
     "*L'âge industriel en France. Énergies et machines, travail à la mine, à l'usine, à l'atelier, grands magasins. La ville industrielle : la révolution industrielle et le progrès technique.*",
     "Ancrage local : Le Creusot et Montceau-les-Mines (Saône-et-Loire), Saint-Loup-de-Varennes (Nicéphore Niépce).", "",
     "**Jouer** : version immersive `../immersifs/age-industriel/` (5 grades : Petit crieur de journaux ≈ CE2, Apprenti reporter ≈ CM1, Reporter ≈ CM2, Grand reporter ≈ 6ᵉ, Rédacteur en chef ≈ 5ᵉ).",
     "Ce dossier contient les **données sources** (format des jeux classiques) d'où la variante immersive est générée ; la version classique (pages `index.html`, `prof.html`) n'est pas écrite.", "",
     "## Points de vigilance", "", NUANCE, "",
     "## Fil narratif", "",
     "Paris, 1900, pendant l'Exposition universelle. Augustin Delorme, inspecteur du travail, doit remplir le pavillon du Travail, mais ses vitrines sont vides et son coffret est fermé. Il envoie les élèves, apprentis reporters, recueillir cinq témoignages de l'âge industriel ; chaque témoin leur donne un mot :",
     "> " + D["metadata"]["phrase_bilan"], "",
     "| Salle | Lieu | Personnage (inventé) | Mot |", "|---|---|---|---|"]
for s in D["salles"]:
    p = s["dialogue_intro"]["perso"]
    r.append(f"| {s['num']} | {s['lieu']} | {pers[p]['nom']}, {pers[p]['role'][0].lower() + pers[p]['role'][1:]} | {s['motCle']} |")
r += ["", "## 🎯 Compétences du programme (vue d'ensemble)", "", "| Salle | Compétence du programme |", "|---|---|"]
r += [f"| {n} | {c} |" for n, c in COMP.items()]
r += ["", "CM1 : 3 énigmes par salle (15) ; CM2 : 4 énigmes par salle (20). Repères en CM1 (ordre des inventions, grandes lois, lieux) ; dates exactes en CM2 (1769, 1827, 1836, 1837, 1839, 1840, 1852, 1853-1870, 1865, 1879 ; lois du 22 mars 1841, du 19 mai 1874, du 28 mars 1882 et du 2 novembre 1892 ; 31 mars 1889 ; 19 juillet 1900). Code final CM2 : 1889, 300, 1900.", "",
      "## Solutions (générées depuis `assets/data/enigmes.json`)", ""]
for s, d in zip(E["salles"], D["salles"]):
    r.append(f"### {s['titre']} (mot : **{d['motCle']}**)")
    r.append("")
    for e in s["enigmes"]:
        r.append(f"<details><summary><b>{e['id']} {e['titre']}</b> ({e['type']}{', CM2' if e.get('niveaux') == ['CM2'] else ''})</summary>\n\n{txt(e['correction'])}\n\n</details>\n")
    r.append("")
r += ["## Sources", ""] + [f"- {x.strip()}" for x in E["metadata"]["sources"].split(" ; ")] + [
      "", "## Fichiers", "",
      "- `assets/data/` : `enigmes.json`, `lecons.json`, `dialogues.json`, générés par `tests/donnees/gen_enigmes.py`, `gen_lecons.py`, `gen_dialogues.py` ; phrases des fiches dans `tests/donnees/fiches.py` (reprises mot pour mot par les justifications des grades) ; machine à vapeur, coupe de la mine, plan de la ville et frises en SVG dans `tests/donnees/schemas.py`.",
      "- Variante immersive : `python vingt-mille-lieues/outils/immersif/migrer-jeu.py age-industriel --theme age-industriel/tests/donnees/theme-immersif.json --force`, puis `appliquer-narration.py age-industriel` et `finir-jeu.py age-industriel`.",
      "- Prompts des médias : `python age-industriel/tests/donnees/gen_medias.py` après chaque migration (le migrateur réécrit `medias.csv`), puis `prompts-flow.py age-industriel`.",
      "- Grades : `vingt-mille-lieues/outils/immersif/grades/age_industriel_s1..s5.py` et `age_industriel_theme.py` ; narration : `vingt-mille-lieues/outils/immersif/narration/age-industriel.json`.", ""]
open("README.md", "w", encoding="utf-8").write("\n".join(r))

g = ["# Guide pédagogique — L'Exposition universelle (jeu n°21)", "", "## Points de vigilance", "", NUANCE, "",
     "## 1. Place dans les programmes", "",
     "Histoire, cycle 3 (arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026 ; niveau à confirmer). La progression de l'enseignant place ce thème en année B, période 5 (thème 5 « L'âge industriel en France »). Le jeu couvre :",
     "- **énergies et machines** : force des bras, de l'eau et du vent, charbon et machine à vapeur, locomotive, électricité ; Le Creusot ;",
     "- **le travail à la mine** : puits, galeries, taille, mineurs, galibots, chevaux, dangers, cités minières ; Montceau-les-Mines ;",
     "- **le travail à l'usine et à l'atelier** : machines, division du travail, horaires, salaires, règlement ; lois de 1841, 1874 et 1892, école obligatoire (1882) ;",
     "- **les grands magasins et la ville industrielle** : Bon Marché, Printemps, prix fixes ; exode rural, quartiers ouvriers et bourgeois, gares, transports, Paris d'Haussmann ;",
     "- **le progrès technique** : chemin de fer, télégraphe, photographie (Niépce), électricité, Expositions universelles de 1889 (tour Eiffel) et de 1900 (métro) ; bilan nuancé.", "",
     "## 🎯 Compétences du programme, énigme par énigme", "", "| Salle | Énigme | Type | Compétence du programme |", "|---|---|---|---|"]
for s in E["salles"]:
    for e in s["enigmes"]:
        g.append(f"| {s['num']} | {e['id']} {e['titre']} ({'CM2' if e.get('niveaux') == ['CM2'] else 'CM1-CM2'}) | {e['type']} | {COMP[s['num']]} |")
g += ["", "## 2. Prérequis", "",
      "- Situer le XIXe siècle sur une frise ; savoir lire un schéma en coupe et un plan simple.",
      "- Utile : les jeux « L'Atelier de l'inventeur » (objets techniques) et « La Centrale en panne » (électricité).", "",
      "## 3. Déroulés possibles", "",
      "- **Une séance de 60 à 75 min** : équipes de 3 ou 4 ; tableau de bord enseignant `immersifs/age-industriel/prof.html`.",
      "- **Cinq séances de 25 min** : une salle par séance, la fiche lue en fin de séance (bouton « Leçons A4 » des réglages). La séance 5 se termine par un débat « le progrès profite-t-il à tous ? ».",
      "- **Avec une sortie** : Écomusée Creusot-Montceau (château de la Verrerie, Maison d'école de Montceau), Musée de la mine de Blanzy (puits Saint-Claude), marteau-pilon du Creusot ; Maison Nicéphore Niépce à Saint-Loup-de-Varennes.", "",
      "## 4. Différenciation (grades)", "",
      "- **Petit crieur de journaux (≈ CE2)** : 15 énigmes courtes, vocabulaire simple, premier indice offert.",
      "- **Apprenti reporter (≈ CM1)** et **Reporter (≈ CM2)** : les énigmes des niveaux CM1 et CM2 ci-dessus.",
      "- **Grand reporter (≈ 6ᵉ)** et **Rédacteur en chef (≈ 5ᵉ)** : 20 énigmes avec justification par une phrase de la fiche ; causes et conséquences, calculs de durées, bilan nuancé.", "",
      "## 5. Gestion de classe et pistes de discussion", "",
      "- « Le progrès profite-t-il à tous ? » : reprendre le tri de la salle 5 ; faire chercher un exemple pour chaque colonne dans les salles 1 à 4.",
      "- « Pourquoi des enfants travaillaient-ils ? » : salaires faibles des familles, absence d'école obligatoire avant 1882 ; les lois de 1841, 1874 et 1892 ; lien avec les droits de l'enfant aujourd'hui (sans comparaison hâtive).",
      "- « Qu'est-ce qui change dans la ville ? » : plan de la salle 4 ; comparer avec un plan actuel de la commune (gare, anciennes usines, cités).", "",
      "## 6. Lexique", "",
      "énergie, machine à vapeur, charbon (houille), révolution industrielle, marteau-pilon, dynamo, puits, chevalement, galerie, taille, berline, galibot, grisou, coron, usine, atelier, filature, ouvrier, salaire, règlement, inspecteur du travail, exode rural, quartier ouvrier, bourgeoisie, grand magasin, en série, omnibus, progrès technique, Exposition universelle, télégraphe, photographie, métro, centenaire.", "",
      "## 7. Évaluation", "",
      "- Fin de jeu : la phrase des cinq mots à expliquer à l'oral.", "- Trace écrite : la machine à vapeur en quatre étapes ; la coupe d'une mine légendée ; une frise 1827-1900 ; un tableau « progrès / revers ».",
      "- Évaluations imprimables (QCM, vrai/faux, études de documents) : à produire avec les leçons A4.", "",
      "## 8. Points de vigilance notionnels", "",
      "- La loi de 1841 ne vise que les grandes entreprises (plus de 20 ouvriers, ou à moteur mécanique ou à feu continu) et reste mal appliquée faute de contrôle : d'où les inspecteurs de 1874, puis l'inspection du travail de 1892.",
      "- La loi de 1892 fixe en général l'âge minimum à 13 ans (12 ans avec le certificat d'études) : la fiche dit « en général ».",
      "- La journée de 8 heures pour tous date de 1919 (énigme 3-4) : ne pas la confondre avec les lois du XIXe siècle.",
      "- La tour Eiffel mesure 300 mètres à sa construction (elle est plus haute aujourd'hui avec ses antennes).",
      "- « Coron » désigne les rangées de maisons minières du Nord ; à Montceau-les-Mines, on parle plutôt de cités minières.", "",
      "## 9. Sources", ""] + [f"- {x.strip()}" for x in E["metadata"]["sources"].split(" ; ")] + [""]
open("GUIDE-PEDAGOGIQUE.md", "w", encoding="utf-8").write("\n".join(g))
print("README.md et GUIDE-PEDAGOGIQUE.md écrits")
