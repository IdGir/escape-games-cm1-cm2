# -*- coding: utf-8 -*-
"""Leçons imprimables — Mission Climat (le climat local et le changement climatique, jeu n°26, version immersive seule).
Compétences : sciences et technologie, cycle 3, CM2, « La Terre, une planète active » : « Le climat local » (programme 2026,
BO n° 24 du 11 juin 2026, annexe 2), d'après le tableau « Compétences du programme » du README du jeu.
Visuels : schémas du jeu (lecons.json : échelle de temps, climatogramme de Dijon, effet de serre, chaîne des conséquences,
atténuer / s'adapter), climatogramme de Brest, tableaux et étapes dessinés par script. Données : Météo-France (normales
1991-2020), SDES (Chiffres clés du climat 2026), ADEME. Aucun visuel généré par IA. La page est écrite dans climat/."""
from graphiques import tableau, etapes, climatogramme

JEU = {
    "titre": "Mission Climat",
    "matiere": "Sciences",
    "theme": "Le climat local : météo et climat, le climat de chez nous, l'effet de serre, quelques conséquences du changement climatique, atténuer ou s'adapter",
    "couleur": "#2f6b5a", "accent": "#2f6f9f",
    "couleur_pale": "#e8f0ec", "accent_pale": "#e1edf6",
}
VERT = "#2f6b5a"

METEO_CLIMAT = tableau(["", "La météo", "Le climat"], [
    ["Durée", "quelques heures ou quelques jours", "au moins trente ans"],
    ["Exemple", "demain, il pleuvra à Dijon", "à Dijon, juillet est en moyenne le mois le plus chaud"],
    ["Mesures", "thermomètre, pluviomètre, anémomètre", "moyennes des mesures (normales 1991-2020)"]],
    couleur=VERT, largeurs=[0.7, 1.4, 1.6], label="Tableau : météo ou climat")

# Brest-Guipavas, normales 1991-2020 (Météo-France, fiche éditée le 06/06/2025)
BREST = climatogramme([7.1, 7.1, 8.6, 10.1, 12.8, 15.3, 17.0, 17.1, 15.4, 12.8, 9.8, 7.7],
                      [142.6, 118.7, 82.2, 91.8, 74.6, 64.6, 70.7, 75.3, 78.6, 129.4, 146.7, 154.6],
                      label="Climatogramme de Brest-Guipavas")

GAZ = tableau(["Activité humaine", "Gaz rejeté"], [
    ["brûler du charbon, du pétrole, du gaz", "dioxyde de carbone"],
    ["couper les forêts", "dioxyde de carbone"],
    ["élever des vaches", "méthane"],
    ["épandre des engrais azotés", "protoxyde d'azote"]],
    couleur=VERT, largeurs=[1.6, 1.1], label="Tableau : d'où viennent les gaz")

CHIFFRES = tableau(["Observation", "Valeur", "Source"], [
    ["réchauffement mondial (2016-2025)", "+1,26 °C", "SDES, 2026"],
    ["réchauffement en France (2016-2025)", "+2,2 °C", "SDES, 2026"],
    ["niveau moyen des mers (1901-2018)", "+20 cm environ", "GIEC, 2021"],
    ["vendanges de Beaune (1988-2018)", "13 jours plus tôt", "Labbé et al., 2019"]],
    couleur=VERT, largeurs=[1.6, 0.9, 0.9], label="Tableau : quelques valeurs mesurées")

PLAN = etapes([("Atténuer", "venir à pied ou à vélo"),
               ("Atténuer", "ne pas gaspiller, réparer"),
               ("S'adapter", "planter des arbres pour l'ombre"),
               ("S'adapter", "récupérer l'eau de pluie")],
              sens="v", couleur=VERT, label="Étapes : le plan d'action de la classe")

LECONS = {
    "meteo": {
        "competence": "Définir le climat local comme l'ensemble des conditions météorologiques pendant plusieurs années dans une région ; distinguer climat et météorologie.",
        "visuels": [
            {"type": "schema", "titre": "Une question de durée"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Météo ou climat ?", "svg": METEO_CLIMAT,
             "legende": "Source : programme de sciences et technologie du cycle 3 (2026) ; Météo-France, normales 1991-2020."},
        ],
    },
    "cheznous": {
        "competence": "Exploiter des données moyennes de pluviométrie et de température sur plusieurs décennies pour décrire le climat local et le comparer avec un autre lieu.",
        "visuels": [
            {"type": "schema", "titre": "Le climatogramme de Dijon"},
            {"type": "svg", "etiquette": "Graphique", "titre": "Pour comparer : le climat de Brest", "svg": BREST,
             "legende": "Source : Météo-France, fiche climatologique de Brest-Guipavas, statistiques 1991-2020."},
        ],
    },
    "serre": {
        "competence": "Relier, par des arguments scientifiques accessibles, météorologie et climat aux enjeux du changement climatique (première approche de l'effet de serre).",
        "visuels": [
            {"type": "schema", "titre": "L'effet de serre"},
            {"type": "svg", "etiquette": "Tableau", "titre": "D'où viennent les gaz ?", "svg": GAZ,
             "legende": "Source : ministère de la Transition écologique ; SDES, Chiffres clés du climat 2026."},
        ],
    },
    "consequences": {
        "competence": "Décrire quelques conséquences du changement climatique récent sur son environnement proche.",
        "visuels": [
            {"type": "schema", "titre": "Du réchauffement à la hausse du niveau de la mer"},
            {"type": "svg", "etiquette": "Tableau", "titre": "Des faits mesurés et datés", "svg": CHIFFRES,
             "legende": "Sources : SDES, Chiffres clés du climat 2026 ; GIEC, AR6 (2021) ; Labbé et al., Climate of the Past (2019)."},
        ],
    },
    "agir": {
        "competence": "Citer des stratégies d'atténuation ou d'adaptation au changement climatique, en privilégiant les exemples locaux.",
        "visuels": [
            {"type": "schema", "titre": "Deux façons d'agir"},
            {"type": "svg", "etiquette": "Étapes", "titre": "Le plan d'action de la classe", "svg": PLAN,
             "legende": "Source : ADEME ; ministère de la Transition écologique (TRACC, PNACC-3)."},
        ],
    },
}
