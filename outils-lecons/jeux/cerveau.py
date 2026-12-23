# -*- coding: utf-8 -*-
"""Leçons imprimables — Le Labo des illusions (le cerveau, jeu n°25, version immersive seule).
Compétences : sciences et technologie, cycle 3, « Le cerveau : introduction à quelques grandes fonctions » (programme 2026,
BO n° 24 du 11 juin 2026, annexe 2), d'après le tableau « Compétences du programme » du README du jeu.
Visuels : schémas du jeu (lecons.json : tête de profil, chaîne de la perception, traits à mesurer, projecteur de l'attention,
chemin de la mémoire), tableaux et étapes dessinés par script. Aucun visuel généré par IA. La page est écrite dans cerveau/."""
from graphiques import tableau, etapes

JEU = {
    "titre": "Le Labo des illusions",
    "matiere": "Sciences",
    "theme": "Le cerveau : un organe et ses fonctions, quelques mécanismes perceptifs, des stratégies d'attention et de mémorisation",
    "couleur": "#4b3478", "accent": "#d9a441",
    "couleur_pale": "#ece6f3", "accent_pale": "#f8efdc",
}
VIOLET = "#4b3478"

FONCTIONS = tableau(["Fonction du cerveau", "Exemple"], [
    ["percevoir", "je vois un arc-en-ciel, j'entends la sonnerie"],
    ["commander les mouvements", "je lance un ballon"],
    ["parler", "je raconte une histoire"],
    ["apprendre et se souvenir", "je me rappelle mon anniversaire"],
    ["ressentir des émotions", "j'ai peur devant un film"],
    ["rêver", "je vois des images en dormant"]],
    couleur=VIOLET, largeurs=[1.2, 1.6], label="Tableau : les fonctions du cerveau")

SENS = tableau(["Sens", "Organe", "Ce que captent ses récepteurs"], [
    ["la vue", "l'œil", "la lumière"],
    ["l'ouïe", "l'oreille", "les sons"],
    ["le toucher", "la peau", "le contact, le chaud, le froid"],
    ["le goût", "la langue", "les saveurs"],
    ["l'odorat", "le nez", "les odeurs"]],
    couleur=VIOLET, largeurs=[0.9, 0.9, 1.6], label="Tableau : les cinq sens")

ILLUSIONS = tableau(["Ce que je perçois", "Ce que je mesure"], [
    ["le trait A paraît plus long que le trait B", "la règle indique la même longueur"],
    ["l'eau tiède paraît chaude à une main, froide à l'autre", "le thermomètre indique une seule température"],
    ["au cinéma, les personnages bougent", "le film est une suite d'images fixes"]],
    couleur=VIOLET, largeurs=[1.4, 1.4], label="Tableau : perception et mesure")

ATTENTION = etapes([("Avant", "je sais précisément ce que je dois faire"),
                    ("Avant", "je range mon bureau, j'éteins l'écran"),
                    ("Pendant", "je fais une seule tâche à la fois"),
                    ("Pendant", "si je suis distrait, je reviens à ma tâche")],
                   sens="v", couleur=VIOLET, label="Étapes : mes stratégies pour me concentrer")

MEMOIRE = etapes([("En classe", "je fais attention, je comprends"),
                  ("Le soir", "je me teste sans regarder"),
                  ("La nuit", "je dors : mon cerveau consolide"),
                  ("Plus tard", "je me teste de nouveau, quelques jours après")],
                 sens="v", couleur=VIOLET, label="Étapes : apprendre une leçon et la garder")

LECONS = {
    "organe": {
        "competence": "Localiser le cerveau et l'identifier comme un organe impliqué dans différentes fonctions (perception sensorielle, commande motrice, langage, apprentissage et mémorisation, émotions, rêves).",
        "visuels": [
            {"type": "schema", "titre": "La tête vue de profil"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Le cerveau sert à presque tout", "svg": FONCTIONS,
             "legende": "Source : programme de sciences et technologie du cycle 3 (2026) ; Institut du Cerveau."},
        ],
    },
    "sens": {
        "competence": "Comprendre quelques mécanismes perceptifs : les organes des sens captent, le message nerveux va au cerveau, le cerveau perçoit et commande une réponse.",
        "visuels": [
            {"type": "schema", "titre": "Du stimulus à la réponse"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Cinq sens, cinq organes", "svg": SENS,
             "legende": "Source : Institut du Cerveau, « À la découverte du cerveau »."},
        ],
    },
    "illusions": {
        "competence": "Comprendre quelques mécanismes perceptifs : la perception peut différer de la réalité physique ; vérifier par la mesure.",
        "visuels": [
            {"type": "schema", "titre": "Deux traits de même longueur"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Perception ou mesure ?", "svg": ILLUSIONS,
             "legende": "Source : Fondation La main à la pâte, « Les écrans, le cerveau… et l'enfant »."},
        ],
    },
    "attention": {
        "competence": "Déterminer des stratégies pour focaliser son attention sur une tâche identifiée.",
        "visuels": [
            {"type": "schema", "titre": "L'attention, comme un projecteur"},
            {"type": "svg", "etiquette": "Étapes", "titre": "Bien se concentrer", "svg": ATTENTION,
             "legende": "Source : Fondation La main à la pâte, « L'attention et ses limites »."},
        ],
    },
    "memoire": {
        "competence": "Déterminer des stratégies pour mémoriser une information (mémoire à court terme et à long terme).",
        "visuels": [
            {"type": "schema", "titre": "Le chemin d'une information dans la mémoire"},
            {"type": "svg", "etiquette": "Étapes", "titre": "Ma méthode pour retenir", "svg": MEMOIRE,
             "legende": "Source : S. Dehaene, Collège de France (les quatre piliers de l'apprentissage)."},
        ],
    },
}
