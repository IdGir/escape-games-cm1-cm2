# -*- coding: utf-8 -*-
"""Génère README.md et GUIDE-PEDAGOGIQUE.md de climat/ depuis assets/data (solutions et compétences toujours à jour).
Lancer depuis climat/ : python tests/donnees/gen_docs.py"""
import json, re

E = json.load(open("assets/data/enigmes.json", encoding="utf-8"))
D = json.load(open("assets/data/dialogues.json", encoding="utf-8"))
COMP = {1: "Définir le climat local comme l'ensemble des conditions météorologiques pendant plusieurs années dans une région (distinguer climat et météorologie)",
        2: "Définir le climat local : exploiter des données moyennes de pluviométrie et de température sur plusieurs décennies (climatogramme, comparaison avec un autre lieu)",
        3: "Relier, par des arguments scientifiques accessibles, météorologie et climat aux enjeux du changement climatique (effet de serre en première approche ; mécanismes expliqués au cycle 4)",
        4: "Décrire quelques conséquences du changement climatique récent sur son environnement proche (fonte et recul des glaciers, décalage du cycle de vie de certaines espèces)",
        5: "Citer des stratégies d'atténuation ou d'adaptation au changement climatique, en privilégiant les exemples locaux"}
txt = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()
pers = D["personnages"]
NUANCE = ("**Ton constructif, sans catastrophisme ni culpabilisation.** Des faits mesurés, datés et sourcés (Météo-France, GIEC, SDES, ministère de la Transition écologique, ADEME), "
          "les marges d'incertitude dites simplement, et des pistes d'action à la portée de la classe. **Météo, climat et changement climatique** sont toujours distingués. "
          "Les gestes individuels sont présentés avec les ordres de grandeur de l'ADEME, à côté des choix collectifs (école, commune, pays). Neutralité sur les débats politiques. Personnages inventés.")
BO = "BO n° 24 du 11 juin 2026, annexe 2"

r = ["# Mission Climat — escape game de sciences (cycle 3, jeu n°26)", "",
     f"Sciences et technologie, programme 2026 (arrêté du 5 juin 2026, {BO}), CM2, « La Terre, une planète active » : « Le climat local » ; progression de l'enseignant : année B, période 5 :",
     "*La Terre, une planète active. Définir le climat local. Décrire quelques conséquences du changement climatique et citer des stratégies d'atténuation ou d'adaptation.*", "",
     "**Jouer** : version immersive `../immersifs/climat/` (5 grades : Apprenti observateur ≈ CE2, Jeune climatologue ≈ CM1, Climatologue de terrain ≈ CM2, Chercheur du climat ≈ 6ᵉ, Responsable du rapport ≈ 5ᵉ).",
     "Ce dossier contient les **données sources** (format des jeux classiques) d'où la variante immersive est générée ; comme pour les jeux n°22 à n°25, la version classique (pages `index.html`, `prof.html`) n'est pas écrite : le tableau de bord enseignant est `../immersifs/climat/prof.html`.", "",
     "## Points de vigilance", "", NUANCE, "",
     "## Fil narratif", "",
     "Le Centre Climat, un centre de recherche imaginaire près de Dijon, doit remettre ce soir aux élèves de l'école un rapport : comment est le climat chez nous, comment il change, et comment y répondre. "
     "Amina, climatologue et directrice du centre, nomme les élèves jeunes climatologues. Dans chaque salle, un membre de l'équipe leur confie une page du rapport et un mot-clé ; les cinq mots sont les cinq engagements du plan d'action de la classe :",
     "> " + D["metadata"]["phrase_bilan"], "",
     "| Salle | Lieu | Personnage (inventé) | Mot |", "|---|---|---|---|"]
for s in D["salles"]:
    p = s["dialogue_intro"]["perso"]
    r.append(f"| {s['num']} | {s['lieu']} | {pers[p]['nom']}, {pers[p]['role'][0].lower() + pers[p]['role'][1:]} | {s['motCle']} |")
r += ["", "## 🎯 Compétences du programme (vue d'ensemble)", "", "| Salle | Compétence du programme |", "|---|---|"]
r += [f"| {n} | {c} |" for n, c in COMP.items()]
r += ["", "CM1 : 3 énigmes par salle (15) ; CM2 : 4 énigmes par salle (20). Repères en CM1 (mois le plus chaud et le plus froid, deux lieux comparés, gestes du quotidien) ; valeurs et dates exactes en CM2 "
      "(normales 1991-2020, trois lieux, gaz à effet de serre nommés, 1901-2018, 1988-2018, postes de l'empreinte carbone, trajectoire de référence TRACC). "
      "Code final (salle 5) : OMEPP (premières lettres des mots-clés), et 40 lettres au total en CM2.", "",
      "## Salles et solutions (générées depuis `assets/data/enigmes.json`)", ""]
for s, d in zip(E["salles"], D["salles"]):
    r.append(f"### {s['titre']} (mot : **{d['motCle']}**)")
    r.append("")
    for e in s["enigmes"]:
        r.append(f"<details><summary><b>{e['id']} {e['titre']}</b> ({e['type']}{', CM2' if e.get('niveaux') == ['CM2'] else ''})</summary>\n\n{txt(e['correction'])}\n\n</details>\n")
    r.append("")
r += ["## Sources", "", "Chaque valeur est vérifiée en ligne, avec la date de vérification et le lien, dans `A-VERIFIER.md`.", ""] + [f"- {x.strip()}" for x in E["metadata"]["sources"].split(" ; ")] + [
      "", "## Fichiers", "",
      "- `assets/data/` : `enigmes.json`, `lecons.json`, `dialogues.json`, générés par `tests/donnees/gen_enigmes.py`, `gen_lecons.py`, `gen_dialogues.py` (lancer `python <script> ../../assets/data` depuis `tests/donnees/`) ; phrases des fiches dans `tests/donnees/fiches.py` (reprises mot pour mot par les justifications des grades) ; climatogrammes (données Météo-France), schéma de l'effet de serre, échelle de temps, chaîne des conséquences et schéma « atténuer / s'adapter » en SVG dans `tests/donnees/schemas.py`.",
      "- `assets/data/lecons-a4.json` : leçons imprimables, générées par `python outils-lecons/construire.py climat` depuis `outils-lecons/jeux/climat.py` ; page `lecons-imprimables.html`.",
      "- Variante immersive : `python vingt-mille-lieues/outils/immersif/migrer-jeu.py climat --theme climat/tests/donnees/theme-immersif.json --force`, puis `appliquer-narration.py climat` et `finir-jeu.py climat`.",
      "- Prompts des médias : `python climat/tests/donnees/gen_medias.py` après chaque migration (le migrateur réécrit `medias.csv`), puis `prompts-flow.py climat`. Aucun média n'est produit sans l'accord de l'enseignant.",
      "- Grades : `vingt-mille-lieues/outils/immersif/grades/climat_s1..s5.py` et `climat_theme.py` ; narration : `vingt-mille-lieues/outils/immersif/narration/climat.json`.",
      "- Documents : ce README et `GUIDE-PEDAGOGIQUE.md` sont générés par `python tests/donnees/gen_docs.py` (depuis `climat/`).", ""]
open("README.md", "w", encoding="utf-8").write("\n".join(r))

g = ["# Guide pédagogique — Mission Climat (jeu n°26)", "", "## Points de vigilance", "", NUANCE, "",
     "## 1. Place dans les programmes", "",
     f"Sciences et technologie, cycle 3 (arrêté du 5 juin 2026, {BO}). Le thème « La Terre, une planète active » comprend au **CM2** « Le climat local » : définir le climat local comme l'ensemble des conditions météorologiques pendant plusieurs années dans une région ; décrire quelques conséquences du changement climatique récent sur son environnement proche ; citer des stratégies d'atténuation ou d'adaptation, en privilégiant les exemples locaux. "
     "Le programme précise qu'au cycle 3, seule une **première approche** du climat est introduite, via un exemple de climat local ; les mécanismes du changement climatique sont expliqués au cycle 4. La progression de l'enseignant place ce thème en année B, période 5. Le jeu couvre :",
     "- **météo ou climat** : le temps qu'il fait et les moyennes sur trente ans (normales 1991-2020), les instruments de mesure ;",
     "- **le climat de chez nous** : le climatogramme de Dijon (Météo-France), comparé à ceux de Marignane (près de Marseille) et de Brest ;",
     "- **l'effet de serre** : un phénomène naturel et utile, renforcé par les activités humaines (première approche) ;",
     "- **quelques conséquences** : hausse des températures, record de chaleur de Dijon, glaciers qui fondent, niveau des mers, vendanges de Beaune plus précoces, calendrier du vivant ;",
     "- **atténuer ou s'adapter** : réduire les émissions (transports, alimentation, logement, objets) et se préparer à un climat plus chaud (arbres, eau, cultures).", "",
     "## 🎯 Compétences du programme, énigme par énigme", "", "| Salle | Énigme | Type | Compétence du programme |", "|---|---|---|---|"]
for s in E["salles"]:
    for e in s["enigmes"]:
        g.append(f"| {s['num']} | {e['id']} {e['titre']} ({'CM2' if e.get('niveaux') == ['CM2'] else 'CM1-CM2'}) | {e['type']} | {COMP[s['num']]} |")
g += ["", "## 2. Prérequis", "",
      "- Savoir lire un tableau et un graphique simple ; poser une soustraction.",
      "- Utile : les jeux n°03 « La Station météo disparue » (mesures météorologiques), n°10 « La Fabrique des états » (les états de l'eau, la fusion de la glace), n°14 « La Centrale en panne » (l'énergie) et n°17 « L'Expédition biodiversité » (le vivant) ; n°23 « L'Observatoire des volcans » (même thème « La Terre, une planète active ») ; Mission géographique, séances 14 à 16 (l'eau).", "",
      "## 3. Déroulés possibles", "",
      "- **Une séance de 60 à 75 min** : équipes de 3 ou 4 ; tableau de bord enseignant `immersifs/climat/prof.html`.",
      "- **Cinq séances de 25 min** : une salle par séance, la fiche lue en fin de séance (bouton « Leçons A4 » des réglages). Chaque séance peut commencer par une activité réelle (voir 5).",
      "- **Avec un projet** : le plan d'action de la classe (les cinq engagements du coffre) devient un projet d'école : relevés météo quotidiens, affiche des gestes, coin d'ombre ou récupérateur d'eau, en lien avec l'éducation au développement durable.", "",
      "## 4. Différenciation (grades)", "",
      "- **Apprenti observateur (≈ CE2)** : 15 énigmes courtes, vocabulaire simple, premier indice offert.",
      "- **Jeune climatologue (≈ CM1)** et **Climatologue de terrain (≈ CM2)** : les énigmes des niveaux CM1 et CM2 ci-dessus.",
      "- **Chercheur du climat (≈ 6ᵉ)** et **Responsable du rapport (≈ 5ᵉ)** : 20 énigmes avec justification par une phrase de la fiche ; calculs en plusieurs étapes, repérage des fausses informations.", "",
      "## 5. Activités réelles à faire en classe (avant ou après le jeu)", "",
      "- **Salle 1** : relever chaque jour la température et la pluie avec le thermomètre et le pluviomètre de l'école ; comparer une semaine de relevés à la normale du mois (programme : « réaliser et exploiter des mesures météorologiques locales »).",
      "- **Salle 2** : chercher la fiche climatologique de la station Météo-France la plus proche de l'école et tracer son climatogramme ; le comparer avec celui de Dijon.",
      "- **Salle 3** : expérience des deux bocaux au soleil, l'un fermé par un film transparent, l'autre ouvert, avec un thermomètre dans chacun (modèle simple, à discuter : une serre n'est qu'une image de l'effet de serre).",
      "- **Salle 4** : comparer des photos anciennes et récentes d'un glacier (sources du ministère ou des parcs nationaux) ; observer et dater la floraison d'un arbre de la cour (sciences participatives).",
      "- **Salle 5** : trier les actions du plan d'action en « atténuer » et « s'adapter » ; choisir ensemble deux engagements tenables pour la classe.", "",
      "## 6. Gestion de classe et pistes de discussion", "",
      "- « Il a neigé cet hiver : le climat se réchauffe-t-il vraiment ? » : une saison, c'est la météo ; le climat se compare sur trente ans.",
      "- « L'effet de serre, c'est mauvais ? » : non, il est naturel et nécessaire ; c'est son renforcement qui pose problème.",
      "- « Que peut faire une classe ? » : des gestes à sa portée, et aussi des choix collectifs (école, commune) ; personne n'est seul responsable.",
      "- Si un élève exprime de l'inquiétude : revenir aux faits, aux marges d'incertitude et à tout ce qui est déjà fait (atténuation, adaptation).", "",
      "## 7. Lexique", "",
      "météo, climat, climat local, normale climatique, moyenne, précipitations, thermomètre, pluviomètre, anémomètre, girouette, baromètre, climatogramme, écart, atmosphère, effet de serre, gaz à effet de serre, dioxyde de carbone, méthane, protoxyde d'azote, vapeur d'eau, combustible fossile, déforestation, GIEC, canicule, sécheresse, glacier, se dilater, vendanges, incertitude, atténuer, s'adapter, émissions, empreinte carbone, végétaliser.", "",
      "## 8. Évaluation", "",
      "- Fin de jeu : la phrase des cinq mots (le plan d'action) à expliquer à l'oral ; retrouver le code de souvenirs.",
      "- Trace écrite : définition du climat local ; le climatogramme de la commune lu et commenté ; le schéma de l'effet de serre légendé ; deux conséquences observées près de chez nous ; un tableau « atténuer / s'adapter ».",
      "- Évaluations imprimables (QCM, vrai/faux, schéma à légender) depuis `immersifs/climat/prof.html` ; leçons A4 depuis les réglages.", "",
      "## 9. Points de vigilance notionnels", "",
      "- Les normales actuelles portent sur **1991-2020** et sont recalculées tous les dix ans (Météo-France) : la prochaine période sera 2001-2030.",
      "- **Température moyenne de la Terre** : environ 14 °C aujourd'hui (certaines sources disent 15 °C selon la période de référence), environ −18 °C sans effet de serre (ministère de la Transition écologique).",
      "- L'effet de serre n'est **pas** le trou de la couche d'ozone : deux phénomènes différents, souvent confondus.",
      "- Réchauffement : **+1,26 °C** dans le monde (2016-2025 par rapport à 1850-1900) et **+2,2 °C** en France métropolitaine (2016-2025 par rapport au début du XXe siècle), SDES, Chiffres clés du climat 2026 ; ne pas confondre avec l'anomalie d'une seule année.",
      "- Le niveau moyen des mers : **+0,20 m [0,15 à 0,25 m] entre 1901 et 2018** (GIEC, AR6) ; on dit « environ 20 cm » et on montre la marge.",
      "- Vendanges de Beaune : en moyenne à partir du 28 septembre de 1354 à 1987, et **13 jours plus tôt** de 1988 à 2018 (Labbé et al., 2019). C'est une série locale, citée comme un exemple.",
      "- Empreinte carbone : environ **8,2 t CO2e par personne et par an** en 2024 (SDES, repris par l'ADEME) ; la valeur change d'une année et d'une méthode à l'autre : on parle d'ordre de grandeur.",
      "- TRACC : trajectoire de référence pour **l'adaptation** (+2 °C en 2030, +2,7 °C en 2050, +4 °C en 2100 en France métropolitaine) ; ce n'est ni une prévision certaine ni un objectif.", "",
      "## 10. Sources", ""] + [f"- {x.strip()}" for x in E["metadata"]["sources"].split(" ; ")] + ["", "Liens et dates de vérification : `A-VERIFIER.md`.", ""]
open("GUIDE-PEDAGOGIQUE.md", "w", encoding="utf-8").write("\n".join(g))
print("README.md et GUIDE-PEDAGOGIQUE.md écrits")
