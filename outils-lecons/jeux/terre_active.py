# -*- coding: utf-8 -*-
"""Leçons imprimables — L'Observatoire des volcans (la Terre, une planète active, jeu n°23, version immersive seule).
Compétences : sciences et technologie, cycle 3 (programme 2026, BO n° 24 du 11 juin 2026, annexe 2,
« La Terre, une planète active », CM2 « L'activité terrestre »), d'après le tableau « Compétences du
programme » du README du jeu. Visuels : schémas du jeu (lecons.json : enveloppes de la Terre, plaques,
volcan en coupe, séisme en coupe, carte des risques d'un village inventé), tableaux et frise dessinés
par script. Aucun visuel généré par IA. La page est écrite dans terre-active/ (données sources du jeu)."""
from graphiques import tableau, etapes

JEU = {
    "titre": "L'Observatoire des volcans",
    "matiere": "Sciences et technologie",
    "theme": "La Terre, une planète active : activité interne et externe, plaques, volcans, séismes, risque naturel et prévention",
    "couleur": "#1f4e79", "accent": "#e8873a",
    "couleur_pale": "#e4ecf5", "accent_pale": "#fbeadb",
}
BLEU, ORANGE = "#1f4e79", "#c0661f"

ACTIVITE = tableau(["Interne", "Externe"], [
    ["éruption volcanique", "tempête"],
    ["séisme", "inondation"],
    ["tsunami", "falaise rongée par la mer"]],
    couleur=BLEU, largeurs=[1, 1.2], label="Tableau : manifestations de l'activité interne et de l'activité externe de la Terre")

PROFONDEURS = tableau(["Enveloppe", "Profondeur"], [
    ["croûte", "environ 30 km"],
    ["manteau", "environ 2 900 km"],
    ["noyau (centre)", "environ 6 400 km"]],
    couleur=BLEU, largeurs=[1, 1], label="Tableau des profondeurs : croûte, manteau, noyau")

MAQUETTE = etapes([("Poser", "deux plaques de polystyrène sur une pâte molle"),
                   ("Pousser", "on les pousse doucement l'une vers l'autre"),
                   ("Observer", "la pâte se plisse, comme une montagne")],
                  sens="v", couleur=ORANGE, label="Étapes de la maquette des plaques")

VOLCANS = etapes([("au moins 8 000 ans", "la Chaîne des Puys s'endort"),
                  ("8 mai 1902", "montagne Pelée : nuée ardente sur Saint-Pierre"),
                  ("1976", "Soufrière : habitants évacués"),
                  ("2018", "Chaîne des Puys : patrimoine mondial")],
                 sens="v", couleur=ORANGE, label="Frise : repères sur les volcans français")

SEISME = tableau(["Mot", "Ce que c'est"], [
    ["foyer", "là où la roche casse"],
    ["épicentre", "surface, au-dessus du foyer"],
    ["ondes", "vibrations du sol"],
    ["magnitude", "énergie libérée"]],
    couleur=BLEU, largeurs=[0.8, 1.4], label="Tableau du vocabulaire du séisme : foyer, épicentre, ondes, magnitude")

REFLEXES = tableau(["Quand ?", "Le bon réflexe"], [
    ["avant", "fixer les meubles, repérer un abri"],
    ["pendant", "s'abriter, protéger sa tête"],
    ["après", "sortir par l'escalier"],
    ["au bord de la mer", "monter sur une hauteur"]],
    couleur=BLEU, largeurs=[0.8, 1.5], label="Tableau des bons réflexes avant, pendant et après un séisme")

LECONS = {
    "activite": {
        "competence": "Repérer des manifestations de l'activité interne ou externe de la Terre (CM2) ; modéliser l'intérieur du globe : croûte, manteau, noyau (approfondissement, cycle 4).",
        "visuels": [
            {"type": "schema", "titre": "Les enveloppes de la Terre"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Interne ou externe ?", "svg": ACTIVITE,
             "legende": "Interne : la cause est à l'intérieur de la Terre (un tsunami suit souvent un séisme sous la mer). Externe : l'air et l'eau."},
            {"type": "svg", "etiquette": "Tableau", "titre": "Sous nos pieds (CM2)", "svg": PROFONDEURS,
             "legende": "Croûte : en moyenne, sous les continents. Personne n'y est jamais allé : on étudie l'intérieur de la Terre grâce aux ondes des séismes. Source : Futura-Sciences."},
        ],
    },
    "plaques": {
        "competence": "Concevoir, mettre en œuvre et discuter une modélisation simple (maquette) d'un phénomène (CM2) ; les plaques et leurs frontières (approfondissement, cycle 4).",
        "visuels": [
            {"type": "schema", "titre": "Deux plaques qui se rapprochent"},
            {"type": "svg", "etiquette": "Expérience", "titre": "La maquette des plaques", "svg": MAQUETTE,
             "legende": "Une maquette est un modèle : elle aide à comprendre un phénomène trop lent pour être vu."},
        ],
    },
    "volcans": {
        "competence": "Repérer des manifestations de l'activité interne de la Terre : l'éruption volcanique, ses produits (lave, cendres, gaz), des exemples français, une étude de cas historique (CM2).",
        "visuels": [
            {"type": "schema", "titre": "Un volcan en coupe"},
            {"type": "svg", "etiquette": "Frise", "titre": "Des volcans en France", "svg": VOLCANS,
             "legende": "Sources : Espace des sciences ; IPGP ; ministère de la Culture (2018)."},
        ],
    },
    "seismes": {
        "competence": "Repérer des manifestations de l'activité interne de la Terre : le séisme (foyer, épicentre, ondes, sismographe, magnitude) ; savoir qu'on ne prévoit pas le jour d'un séisme (CM2).",
        "visuels": [
            {"type": "schema", "titre": "Un séisme en coupe"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Les mots du séisme", "svg": SEISME,
             "legende": "Le 11 novembre 2019, un séisme de magnitude 4,8 a endommagé la commune du Teil (Ardèche). Source : SDES."},
        ],
    },
    "prevention": {
        "competence": "Définir la notion de risque naturel et identifier les mesures de prévention et de protection associées, à partir d'un exemple (séisme, éruption volcanique) (CM2).",
        "visuels": [
            {"type": "schema", "titre": "Une carte des risques (village inventé)"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Les bons réflexes", "svg": REFLEXES,
             "legende": "Sources : préfectures du Puy-de-Dôme et de la Nièvre (consignes séisme). Comparer avec le plan de mise en sûreté de l'école."},
        ],
    },
}
