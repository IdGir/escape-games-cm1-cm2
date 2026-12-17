# -*- coding: utf-8 -*-
"""Leçons imprimables — Le Traité perdu de Rome (la construction européenne, jeu n°22, version immersive seule).
Compétences : histoire, cycle 3, la construction européenne (programme 2026, BO n° 22 du 28 mai 2026),
d'après le tableau « Compétences du programme » du README du jeu.
Visuels : schémas du jeu (lecons.json : carte des six pays fondateurs, frises de la construction et des élargissements,
institutions, symboles), tableaux et frises dessinés par script. Aucun visuel généré par IA. La page est écrite dans
europe/ (données sources du jeu)."""
from graphiques import tableau, etapes

JEU = {
    "titre": "Le Traité perdu de Rome",
    "matiere": "Histoire",
    "theme": "La construction européenne : la CECA après la guerre et pour la reconstruction, la CEE, l'UE (monnaie unique, institutions)",
    "couleur": "#1f4e79", "accent": "#c9a227",
    "couleur_pale": "#e7ebf1", "accent_pale": "#f6eeda",
}
BLEU, OR = "#1f4e79", "#c9a227"

CONSTRUCTION = etapes([("1945", "fin de la Seconde Guerre mondiale, l'Europe est en ruines"),
                       ("1948", "le plan Marshall aide l'Europe à se reconstruire"),
                       ("9 mai 1950", "la déclaration de Robert Schuman"),
                       ("18 avril 1951", "le traité de Paris crée la CECA"),
                       ("25 mars 1957", "les traités de Rome créent la CEE")],
                      sens="v", couleur=BLEU, label="Frise de la construction européenne (1945-1957)")

SIX_PAYS = tableau(["Pays fondateur", "Repère"], [
    ["la France", "à l'ouest"],
    ["l'Allemagne de l'Ouest", "au centre"],
    ["l'Italie", "au sud"],
    ["la Belgique", "au nord"],
    ["les Pays-Bas", "au nord"],
    ["le Luxembourg", "petit pays du centre"]],
    couleur=BLEU, largeurs=[1.6, 1], label="Tableau : les six pays fondateurs de la CECA")

ELARGISSEMENTS = etapes([("1957", "les 6 pays fondateurs"),
                         ("1973", "le Royaume-Uni, l'Irlande et le Danemark entrent"),
                         ("1981", "la Grèce entre"),
                         ("1986", "l'Espagne et le Portugal entrent"),
                         ("1993", "le traité de Maastricht crée l'Union européenne"),
                         ("2004", "dix nouveaux pays entrent"),
                         ("2020", "le Royaume-Uni sort : le Brexit")],
                        sens="v", couleur=BLEU, label="Frise des élargissements (1957-2020)")

INSTITUTIONS = tableau(["Institution", "Son rôle"], [
    ["le Parlement européen", "les députés élus par les citoyens votent les lois"],
    ["la Commission européenne", "propose les lois et veille au respect des traités"],
    ["le Conseil de l'UE", "réunit les ministres des États membres"],
    ["la Cour de justice", "veille au respect du droit européen"]],
    couleur=BLEU, largeurs=[1.2, 1.6], label="Tableau : les institutions de l'Union européenne")

SYMBOLES = tableau(["Symbole", "Ce que c'est"], [
    ["le drapeau", "douze étoiles d'or sur fond bleu"],
    ["l'hymne", "l'« Ode à la joie » de Beethoven"],
    ["le 9 mai", "la Journée de l'Europe"],
    ["la devise", "« Unie dans la diversité »"]],
    couleur=BLEU, largeurs=[1, 1.6], label="Tableau : les symboles de l'Union européenne")

LECONS = {
    "reconstruction": {
        "competence": "Comprendre la construction européenne : la Seconde Guerre mondiale et la reconstruction ; la réconciliation franco-allemande ; la déclaration de Robert Schuman (9 mai 1950) et la Journée de l'Europe.",
        "visuels": [
            {"type": "schema", "titre": "La construction européenne (1945-1957)"},
            {"type": "svg", "etiquette": "Frise", "titre": "De la guerre à la CEE", "svg": CONSTRUCTION,
             "legende": "Source : Conseil de l'UE (déclaration Schuman) ; France Diplomatie (CECA)."},
        ],
    },
    "ceca": {
        "competence": "Comprendre la construction européenne : la CECA, mettre en commun le charbon et l'acier après la guerre pour la reconstruction ; les six pays fondateurs (traité de Paris, 1951).",
        "visuels": [
            {"type": "schema", "titre": "Les six pays fondateurs de la CECA"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Six pays, un projet", "svg": SIX_PAYS,
             "legende": "Source : France Diplomatie ; BnF, « Passerelles »."},
        ],
    },
    "cee": {
        "competence": "Comprendre la construction européenne : la CEE et le marché commun (traités de Rome, 1957) ; les élargissements successifs jusqu'à l'Union européenne ; le Brexit.",
        "visuels": [
            {"type": "schema", "titre": "Les élargissements de l'Europe (1957-2020)"},
            {"type": "svg", "etiquette": "Frise", "titre": "L'Europe s'agrandit", "svg": ELARGISSEMENTS,
             "legende": "Source : Commission européenne, « Ensemble dans l'Union » ; Eurostat."},
        ],
    },
    "institutions": {
        "competence": "Comprendre la construction européenne : la monnaie unique (l'euro) et les institutions (Parlement européen, Commission, Conseil de l'UE, Cour de justice) ; élire ses députés européens.",
        "visuels": [
            {"type": "schema", "titre": "Les institutions de l'Union européenne"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Qui fait quoi ?", "svg": INSTITUTIONS,
             "legende": "Source : Parlement européen ; vie-publique.fr. Le Parlement est élu au suffrage universel direct depuis 1979."},
        ],
    },
    "citoyen": {
        "competence": "Comprendre la construction européenne : les symboles (drapeau, hymne, 9 mai, devise), la libre circulation, Erasmus+ et eTwinning ; ce que l'UE change pour les enfants.",
        "visuels": [
            {"type": "schema", "titre": "Les symboles de l'Union européenne"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Les symboles de l'Europe", "svg": SYMBOLES,
             "legende": "Source : Europa.eu, « L'UE pour les enfants »."},
        ],
    },
}
