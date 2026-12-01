#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère les évaluations imprimables de « L'Observatoire des volcans » (jeu n°23, la Terre, une planète active).

    python terre-active/outils/generer-evaluations.py

Écrit terre-active/assets/data/evaluations.json (format commun des jeux) et
terre-active/assets/data/evaluations-embarquees.js (copie lue en double-clic, file://).
Page d'impression : terre-active/evaluations-imprimables.html.
Tous les faits viennent des leçons du jeu (assets/data/lecons.json). Les documents marqués
« inventé pour le jeu » sont des carnets de la station d'observation des Hauts et du village
de Bois-Clair (La Réunion), inventés. Ton rassurant : aucune question notée sur le nombre de
victimes d'une catastrophe.
"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
JEU = os.path.dirname(ICI)

def q(texte, options, bonne): return {"q": texte, "options": options, "bonne": bonne, "pts": 1}
def vf(texte, rep): return {"q": texte, "type": "vf", "bonne": rep, "pts": 1}
def court(texte, rep): return {"q": texte, "type": "court", "rep": rep, "pts": 1}

EVAL = {
 "metadata": {
  "sujet": "La Terre, une planète active : activité interne et externe, plaques, volcans, séismes, risque naturel et prévention",
  "niveaux": ["CM1", "CM2"],
  "programme": "Sciences et technologie, cycle 3 — « La Terre, une planète active », CM2 « L'activité terrestre » (programme 2026, BO n° 24 du 11 juin 2026, annexe 2). Progression de l'enseignant : année A, période 5. Repères en CM1, dates et chiffres en CM2.",
  "sources": "Leçons du jeu (assets/data/lecons.json) ; voir README.md et A-VERIFIER.md du jeu."
 },
 "quizz_final": {
  "CM1": [
   q("Les volcans et les séismes viennent...", ["de l'air", "de l'intérieur de la Terre", "de la pluie"], 1),
   q("La surface de la Terre est découpée en grandes...", ["plaques", "fenêtres", "rivières"], 0),
   q("Le magma sort du volcan par...", ["la chambre magmatique", "le noyau", "le cratère"], 2),
   q("L'appareil qui enregistre les vibrations du sol s'appelle...", ["un sismographe", "un thermomètre", "une boussole"], 0),
   q("Pendant les secousses, je...", ["prends l'ascenseur", "cours dehors tout de suite", "m'abrite sous une table solide"], 2)],
  "CM2": [
   q("Le centre de la Terre se trouve à environ...", ["30 km", "6 400 km", "2 900 km"], 1),
   q("Les plaques bougent de...", ["quelques centimètres par an", "plusieurs mètres par jour", "un kilomètre par an"], 0),
   q("Une lave fluide qui coule en longues coulées : l'éruption est...", ["explosive", "externe", "effusive"], 2),
   q("La magnitude mesure...", ["l'énergie libérée par un séisme", "la hauteur d'un volcan", "la vitesse d'une plaque"], 0),
   q("Tout ce que l'on fait avant pour limiter les dégâts s'appelle...", ["la protection", "la prévention", "l'évacuation"], 1)]
 },
 "fiches_preparatoires": [
  {"salle": 1, "titre": "La galerie de la station — Une planète active",
   "objectifs": ["Distinguer activité interne et activité externe", "Nommer les enveloppes de la Terre"],
   "vocabulaire": [{"mot": "activité interne", "def": "phénomènes dont la cause est à l'intérieur de la Terre : volcans, séismes"}, {"mot": "activité externe", "def": "phénomènes venus de l'air et de l'eau : tempêtes, inondations, érosion"}, {"mot": "croûte, manteau, noyau", "def": "les trois grandes enveloppes de la Terre, de la surface vers le centre"}],
   "contexte": "La surface de la Terre change. Les volcans et les séismes viennent de l'intérieur ; les tempêtes et les vagues qui rongent les falaises viennent de l'air et de l'eau."},
  {"salle": 2, "titre": "La salle des cartes — Les plaques",
   "objectifs": ["Savoir que la surface de la Terre est découpée en plaques qui bougent", "Comprendre à quoi sert une maquette"],
   "vocabulaire": [{"mot": "plaque", "def": "grand morceau de la surface de la Terre, qui bouge lentement"}, {"mot": "frontière de plaques", "def": "zone où deux plaques se touchent, s'écartent ou se rapprochent"}, {"mot": "maquette", "def": "modèle qui aide à comprendre un phénomène"}],
   "contexte": "Les plaques bougent trop lentement pour qu'on le sente. La plupart des volcans et des séismes sont près de leurs frontières, comme aux Antilles."},
  {"salle": 3, "titre": "Le sentier du cratère — Les volcans",
   "objectifs": ["Nommer les parties d'un volcan", "Citer des volcans français"],
   "vocabulaire": [{"mot": "magma", "def": "roche fondue très chaude sous le volcan"}, {"mot": "lave", "def": "magma sorti du volcan, qui coule puis durcit"}, {"mot": "cratère", "def": "ouverture au sommet du volcan"}],
   "contexte": "Le magma s'accumule dans la chambre magmatique, monte par la cheminée et sort par le cratère. Le Piton de la Fournaise, à La Réunion, entre souvent en éruption."},
  {"salle": 4, "titre": "La salle des sismographes — Les séismes",
   "objectifs": ["Expliquer ce qu'est un séisme", "Nommer le foyer et l'épicentre"],
   "vocabulaire": [{"mot": "séisme", "def": "secousse du sol causée par une cassure brusque des roches"}, {"mot": "foyer", "def": "endroit sous terre où la roche casse"}, {"mot": "épicentre", "def": "point de la surface situé juste au-dessus du foyer"}],
   "contexte": "Les roches cassent d'un coup le long d'une faille ; des ondes font vibrer le sol. On sait où les séismes sont probables, mais pas le jour où ils auront lieu."},
  {"salle": 5, "titre": "Le centre de secours — Prévenir et se protéger",
   "objectifs": ["Définir le risque naturel", "Connaître les bons réflexes avant, pendant et après un séisme"],
   "vocabulaire": [{"mot": "risque naturel", "def": "possibilité qu'un phénomène naturel touche des personnes ou des biens"}, {"mot": "prévention", "def": "ce que l'on fait avant pour limiter les dégâts"}, {"mot": "protection", "def": "ce qui met les personnes à l'abri pendant et après le phénomène"}],
   "contexte": "On surveille, on informe, on construit solidement et on s'entraîne. Pendant les secousses, on reste où l'on est, à l'abri, loin des fenêtres."}
 ],
 "qcm": {
  "CM1": [
   q("Une tempête est une manifestation de...", ["l'activité interne", "l'activité externe", "un volcan"], 1),
   q("L'enveloppe de la Terre où nous vivons s'appelle...", ["la croûte", "le noyau", "le manteau"], 0),
   q("La partie centrale de la Terre s'appelle...", ["la croûte", "le manteau", "le noyau"], 2),
   q("La plupart des volcans et des séismes se trouvent...", ["au milieu des plaques", "près des frontières entre les plaques", "dans les rivières"], 1),
   q("Pour voir le mouvement trop lent des plaques, on fabrique...", ["une maquette", "un sismographe", "un cratère"], 0),
   q("La roche fondue très chaude sous le volcan s'appelle...", ["la cendre", "la lave froide", "le magma"], 2),
   q("Le Piton de la Fournaise se trouve...", ["à La Réunion", "en Auvergne", "en Martinique"], 0),
   q("Le point de la surface juste au-dessus du foyer d'un séisme s'appelle...", ["le cratère", "l'épicentre", "la faille"], 1),
   q("Peut-on prévoir le jour d'un séisme ?", ["oui, toujours", "seulement en été", "non, personne ne sait le prévoir"], 2),
   q("Après les secousses, pour sortir du bâtiment, je prends...", ["l'escalier", "l'ascenseur", "la fenêtre"], 0)],
  "CM2": [
   q("Un tsunami est souvent provoqué par...", ["une tempête", "un séisme sous la mer", "une inondation"], 1),
   q("Sous les continents, la croûte mesure en moyenne environ...", ["30 km", "2 900 km", "6 400 km"], 0),
   q("Le manteau descend jusqu'à environ...", ["30 km", "6 400 km", "2 900 km"], 2),
   q("Il y a des volcans et des séismes aux Antilles parce que...", ["il y fait chaud", "elles sont à la frontière entre plusieurs plaques", "la mer est profonde"], 1),
   q("Une maquette est...", ["un modèle qui aide à comprendre un phénomène", "un appareil de mesure", "une carte des risques"], 0),
   q("Un magma épais et riche en gaz donne une éruption...", ["effusive", "externe", "explosive"], 2),
   q("La Chaîne des Puys, en Auvergne, compte...", ["80 volcans endormis", "un seul volcan actif", "5 volcans en éruption"], 0),
   q("Le tracé obtenu avec un sismographe s'appelle...", ["une magnitude", "un sismogramme", "une faille"], 1),
   q("Les secousses plus faibles qui suivent un séisme sont...", ["des répliques", "des nuées ardentes", "des coulées"], 0),
   q("Le 11 novembre 2019, un séisme de magnitude 4,8 a endommagé...", ["Saint-Pierre", "la Soufrière", "la commune du Teil, en Ardèche"], 2),
   q("Depuis 2011, la France est découpée en...", ["cinq zones de sismicité", "deux zones de volcans", "dix plaques"], 0),
   q("Une carte des risques aide les communes à...", ["prévoir le jour d'un séisme", "décider où construire", "arrêter une éruption"], 1)]
 },
 "questions_fermees": {
  "CM1": [
   vf("Les volcans et les séismes sont des manifestations de l'activité interne de la Terre.", "vrai"),
   vf("On sent les plaques bouger tous les jours.", "faux"),
   vf("Un volcan rejette de la lave, des cendres et des gaz.", "vrai"),
   vf("Les scientifiques savent prévoir le jour d'un séisme.", "faux"),
   vf("Pendant les secousses, il faut s'éloigner des fenêtres.", "vrai"),
   court("Cite les trois enveloppes de la Terre, de la surface vers le centre.", "la croûte, le manteau, le noyau"),
   court("Par où le magma sort-il du volcan ?", "par le cratère (après être monté par la cheminée)"),
   court("Cite deux actions de prévention.", "par exemple : surveiller, informer, construire solidement, s'entraîner")],
  "CM2": [
   vf("Une inondation est une manifestation de l'activité interne de la Terre.", "faux"),
   vf("La plupart des volcans et des séismes se trouvent près des frontières de plaques.", "vrai"),
   vf("L'éruption de la montagne Pelée en 1902 était effusive.", "faux"),
   vf("Après un séisme, d'autres secousses plus faibles peuvent se produire.", "vrai"),
   court("Quelle est la différence entre le foyer et l'épicentre ?", "le foyer est sous terre, là où la roche casse ; l'épicentre est le point de la surface juste au-dessus"),
   court("Pourquoi fabrique-t-on une maquette des plaques ?", "parce que leur mouvement est trop lent pour être observé directement"),
   court("Le sol tremble fort au bord de la mer : que faut-il faire ? Pourquoi ?", "s'éloigner de la côte et monter sur une hauteur, car un tsunami peut suivre"),
   court("Quelle est la différence entre prévention et protection ?", "la prévention se fait avant (surveiller, informer, construire solidement, s'entraîner) ; la protection met à l'abri pendant et après (abris, évacuation, secours)")]
 },
 "etudes_documents": {
  "CM1": [
   {"titre": "Le carnet de Maëva", "document": {"contenu": "Ce matin, au sentier du cratère, le volcan est calme. Hier soir, une coulée de lave est sortie par le cratère et a coulé lentement dans l'enclos. Un peu de gaz s'échappe encore. Les visiteurs restent derrière la barrière, comme le demandent les gardes.", "source": "Carnet inventé pour le jeu, d'après la leçon 3."},
    "questions": [court("Qu'est-ce qui est sorti du volcan hier soir ?", "une coulée de lave"),
                  court("Par où est-elle sortie ?", "par le cratère"),
                  court("Pourquoi les visiteurs restent-ils derrière la barrière ?", "pour se protéger : c'est une consigne de sécurité des gardes")]},
   {"titre": "L'affiche de l'école de Bois-Clair", "document": {"contenu": "En cas de séisme. Pendant : je reste où je suis, je m'abrite sous une table solide, je protège ma tête avec mes bras, je m'éloigne des fenêtres. Après : je sors calmement par l'escalier, sans ascenseur, et j'écoute les adultes.", "source": "Affiche inventée pour le jeu, d'après les consignes de la leçon 5."},
    "questions": [court("Où dois-je m'abriter pendant les secousses ?", "sous une table solide"),
                  court("Avec quoi est-ce que je protège ma tête ?", "avec mes bras"),
                  court("Par où est-ce que je sors après les secousses ?", "par l'escalier, calmement, sans prendre l'ascenseur")]}],
  "CM2": [
   {"titre": "Les repères des volcans français", "document": {"contenu": "Montagne Pelée (Martinique) : 8 mai 1902, la ville de Saint-Pierre est détruite par une nuée ardente. Soufrière (Guadeloupe) : 1976, des dizaines de milliers d'habitants évacués. Chaîne des Puys (Auvergne) : 80 volcans endormis depuis au moins 8 000 ans, patrimoine mondial de l'Unesco depuis 2018.", "source": "Document de la leçon 3 du jeu (Espace des sciences ; Futura-Sciences ; IPGP ; ministère de la Culture)."},
    "questions": [court("Range ces événements du plus ancien au plus récent : inscription à l'Unesco, éruption de la Soufrière, nuée ardente de la montagne Pelée.", "nuée ardente de la montagne Pelée (1902), éruption de la Soufrière (1976), inscription à l'Unesco (2018)"),
                  court("Combien d'années séparent l'éruption de la montagne Pelée de celle de la Soufrière ?", "1976 − 1902 = 74 ans"),
                  court("Relève une mesure de protection dans le document.", "l'évacuation des habitants lors de l'éruption de la Soufrière (1976)")]},
   {"titre": "Le carnet de Samuel", "document": {"contenu": "Salle des sismographes, 3 h 12 du matin. Les sismographes ont enregistré une secousse. Le foyer est à quelques kilomètres sous le volcan ; l'épicentre est sur le flanc est. Magnitude faible : les habitants l'ont à peine sentie. Deux petites répliques ont suivi. Message aux habitants : rien à craindre cette nuit, mais révisez les bons réflexes.", "source": "Carnet inventé pour le jeu, d'après la leçon 4."},
    "questions": [court("Quel appareil a enregistré la secousse ?", "le sismographe"),
                  court("Où se trouve l'épicentre par rapport au foyer ?", "à la surface, juste au-dessus du foyer (ici sur le flanc est du volcan)"),
                  court("Le message aux habitants relève-t-il de la prévention ou de la protection ? Justifie.", "de la prévention : on informe avant, pour se préparer")]}]
 }
}

with open(os.path.join(JEU, "assets", "data", "evaluations.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(EVAL, f, ensure_ascii=False, indent=1); f.write("\n")
with open(os.path.join(JEU, "assets", "data", "evaluations-embarquees.js"), "w", encoding="utf-8", newline="\n") as f:
    f.write("/* FICHIER GÉNÉRÉ par terre-active/outils/generer-evaluations.py — ne pas modifier à la main. */\n")
    f.write("window.EVAL_EMBARQUEES = "); json.dump(EVAL, f, ensure_ascii=False, separators=(",", ":")); f.write(";\n")
n = {k: {niv: len(v[niv]) for niv in v} for k, v in EVAL.items() if k in ("qcm", "questions_fermees", "etudes_documents")}
print("évaluations écrites :", n)
