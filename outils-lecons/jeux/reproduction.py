# -*- coding: utf-8 -*-
"""Leçons imprimables — Le Jardin de la vie (la reproduction des êtres vivants, jeu n°24, version immersive seule).
Compétences : sciences et technologie, cycle 3 (programme 2026, BO n° 24 du 11 juin 2026, annexe 2,
« Les êtres vivants dans leur environnement » : CM1 « Reproduction, croissance et développement »,
« Unité et diversité du vivant » ; 6e pour la reproduction des plantes à fleurs ; rappel du CE2 pour
le cycle de vie), d'après le tableau « Compétences du programme » du README du jeu. Visuels : schémas
du jeu (lecons.json : fleur, de la fleur au fruit, cycle de vie, fécondation, œuf en coupe), tableaux
et étapes dessinés par script. Aucun visuel généré par IA. La page est écrite dans reproduction/
(données sources du jeu)."""
from graphiques import tableau, etapes

JEU = {
    "titre": "Le Jardin de la vie",
    "matiere": "Sciences et technologie",
    "theme": "La reproduction des êtres vivants : la fleur, la pollinisation, les graines, la fécondation chez les animaux, ovipares et vivipares",
    "couleur": "#2f5d2a", "accent": "#e0a526",
    "couleur_pale": "#e5efe2", "accent_pale": "#fbf0d6",
}
VERT, OCRE = "#2f5d2a", "#b07a12"

PIECES = tableau(["Pièce", "Son rôle"], [
    ["sépales", "protègent le bouton"],
    ["pétales", "attirent les insectes"],
    ["étamines (mâle)", "fabriquent le pollen"],
    ["pistil (femelle)", "contient les ovules"]],
    couleur=VERT, largeurs=[1, 1.3], label="Tableau : les pièces de la fleur et leur rôle")

DISSECTION = etapes([("Sépales", "on les détache en premier"),
                     ("Pétales, étamines", "on les détache ensuite"),
                     ("Pistil", "il reste au centre"),
                     ("Coller", "les pièces sur une feuille")],
                    sens="v", couleur=OCRE, label="Étapes de la dissection d'une fleur")

TRANSPORT = tableau(["Qui transporte le pollen ?", "Exemples"], [
    ["les insectes", "abeille, bourdon, papillon"],
    ["le vent", "maïs, graminées, noisetier"]],
    couleur=VERT, largeurs=[1.1, 1.2], label="Tableau : les transporteurs du pollen")

DISPERSION = tableau(["Transport", "Exemples de graines"], [
    ["le vent", "pissenlit (aigrettes), érable (ailes)"],
    ["les animaux", "bardane (poils), gland (geai)"],
    ["l'eau", "noix de coco"]],
    couleur=VERT, largeurs=[0.8, 1.6], label="Tableau : la dispersion des graines par le vent, les animaux et l'eau")

GERMINATION = tableau(["La graine a…", "Elle germe ?"], [
    ["eau, air, douceur", "oui"],
    ["pas d'eau", "non"],
    ["eau, air, douceur, dans le noir", "oui"]],
    couleur=OCRE, largeurs=[1.6, 0.8], label="Tableau : les besoins de la germination")

FECONDATION = tableau(["Animal", "Fécondation", "Où ?"], [
    ["poule", "interne", "dans le corps de la femelle"],
    ["vache", "interne", "dans le corps de la femelle"],
    ["grenouille", "externe", "dans l'eau"],
    ["truite", "externe", "dans l'eau"]],
    couleur=VERT, largeurs=[0.8, 0.8, 1.4], label="Tableau : fécondation interne ou externe selon l'animal")

NAISSANCE = tableau(["Animal", "Ovipare ou vivipare ?", "Durée (CM2)"], [
    ["poule", "ovipare", "environ 21 jours"],
    ["vache", "vivipare", "environ 9 mois"],
    ["brebis", "vivipare", "environ 5 mois"],
    ["grenouille", "ovipare", "têtard (larve)"]],
    couleur=VERT, largeurs=[0.8, 1.1, 1], label="Tableau : ovipares et vivipares, durées de développement")

LECONS = {
    "fleur": {
        "competence": "Identifier les organes reproducteurs de la fleur : étamines, pollen, pistil, ovaire, ovules (première approche de la reproduction des plantes à fleurs, programme de 6e).",
        "visuels": [
            {"type": "schema", "titre": "Les organes d'une fleur"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Les pièces de la fleur", "svg": PIECES,
             "legende": "Chez certaines plantes, comme le noisetier, les fleurs mâles et les fleurs femelles sont séparées."},
            {"type": "svg", "etiquette": "Expérience", "titre": "Disséquer une fleur", "svg": DISSECTION,
             "legende": "On détache les pièces de l'extérieur vers le centre."},
        ],
    },
    "pollen": {
        "competence": "Mettre en évidence le rôle de la pollinisation dans la transformation de la fleur en fruit et des ovules en graines ; illustrer la coopération par la pollinisation ; relier insecticides et pollinisateurs (programme de 6e, première approche).",
        "visuels": [
            {"type": "schema", "titre": "De la fleur au fruit"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Les transporteurs du pollen", "svg": TRANSPORT,
             "legende": "Les fleurs pollinisées par le vent sont discrètes et leur pollen est très abondant. Sources : MNHN et OFB (Spipoll)."},
        ],
    },
    "graines": {
        "competence": "Ordonner les étapes de la vie d'une plante à fleurs : germination, croissance, fleur, fruit, dispersion des graines (rappel du CE2) ; identifier les besoins de la germination par une démarche expérimentale.",
        "visuels": [
            {"type": "schema", "titre": "Le cycle de vie d'une plante à fleurs"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Le voyage des graines", "svg": DISPERSION,
             "legende": "La dispersion permet à l'espèce de s'installer dans de nouveaux lieux."},
            {"type": "svg", "etiquette": "Expérience", "titre": "De quoi la graine a-t-elle besoin pour germer ?", "svg": GERMINATION,
             "legende": "Après la germination, la jeune plante a besoin de lumière pour grandir. Source : La main à la pâte."},
        ],
    },
    "fecondation": {
        "competence": "Mettre en relation le type de fécondation (interne ou externe) avec le mode de reproduction des animaux (CM1).",
        "visuels": [
            {"type": "schema", "titre": "Deux façons de féconder"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Dedans ou dehors ?", "svg": FECONDATION,
             "legende": "La fécondation externe se fait dans l'eau : les cellules reproductrices ne survivraient pas à l'air libre."},
        ],
    },
    "naitre": {
        "competence": "Décrire les étapes du développement des animaux, de la fécondation à la naissance ; distinguer ovipares et vivipares ; définir une espèce comme un ensemble d'individus qui peuvent se reproduire entre eux (CM1) ; diversité des individus (6e).",
        "visuels": [
            {"type": "schema", "titre": "Un œuf de poule fécondé, en coupe"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Naître ou éclore", "svg": NAISSANCE,
             "legende": "Durées approximatives (voir A-VERIFIER.md du jeu). Le têtard est une larve : il deviendra grenouille."},
        ],
    },
}
