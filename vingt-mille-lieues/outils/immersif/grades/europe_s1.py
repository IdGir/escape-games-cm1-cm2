"""Salle 1 « 1945, l'Europe en ruines » : grades mousse, lieutenant, second (fiche : 1945, la paix et la réconciliation)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "europe", "tests", "donnees"))
from fiches import *

FICHE = "« 1945, la paix et la réconciliation »"


def donnees(svg, bloc=None):
    d = {}
    d["e1-1"] = {
        "mousse": ordre(
            "Les cartons de Paul sont mélangés. Remets-les dans l'ordre, du plus ancien au plus récent.",
            [("la fin de la guerre", "1945"), ("la déclaration Schuman", "9 mai 1950"), ("la CECA", "1951")],
            ["Ouvre la fiche " + FICHE + ".", "La guerre se termine d'abord.", "La CECA vient en dernier."]),
        "lieutenant": ordre(
            "Remets ces étapes dans l'ordre chronologique, puis choisis la phrase de la fiche qui présente la déclaration de Robert Schuman.",
            [("la fin de la Seconde Guerre mondiale", "1945"), ("le plan Marshall aide l'Europe", "1948"), ("la déclaration de Robert Schuman", "9 mai 1950"),
             ("le traité de Paris crée la CECA", "18 avril 1951"), ("les traités de Rome créent la CEE", "25 mars 1957")],
            ["La guerre se termine d'abord.", "Schuman en 1950, la CECA en 1951.", "Pour la justification : cherche « Robert Schuman »."],
            J("Quelle phrase de la fiche présente la déclaration de Robert Schuman ?", R_SCHUMAN, [R_GUERRE, R_MARSHALL, R_9MAI], pos=0)),
        "second": ordre(
            "Remets dans l'ordre le chemin qui va de la guerre à la construction européenne, puis choisis la phrase de la fiche qui dit quel est le but de ce travail commun.",
            [("l'Europe sort en ruines", "1945"), ("les États-Unis aident avec le plan Marshall", "1948"), ("Schuman propose de mettre en commun le charbon et l'acier", "9 mai 1950"),
             ("la CECA est créée", "1951"), ("les traités de Rome créent la CEE", "1957")],
            ["La guerre précède la reconstruction.", "Le plan Marshall aide à reconstruire.", "Pour la justification : cherche « paix dure »."],
            J("Quelle phrase de la fiche dit quel est le but du travail commun ?", R_PAIX, [R_RECONCILIER, R_MONNET, R_9MAI], pos=1)),
    }
    d["e1-2"] = {
        "mousse": assoc(
            "Relie chaque événement à ce qu'il signifie.",
            [("1945", "la guerre se termine"), ("le 9 mai 1950", "la déclaration de Robert Schuman"), ("la réconciliation", "la France et l'Allemagne redeviennent amies")],
            ["Ouvre la fiche " + FICHE + ".", "1945 : la guerre est finie.", "Le 9 mai 1950 : la déclaration Schuman."]),
        "lieutenant": assoc(
            "Relie chaque événement ou personne à son explication, puis choisis la phrase de la fiche sur le plan Marshall.",
            [("le plan Marshall", "les États-Unis aident l'Europe à se reconstruire, à partir de 1948"),
             ("la déclaration Schuman", "mettre en commun le charbon et l'acier, le 9 mai 1950"),
             ("Jean Monnet", "prépare en secret le projet de Robert Schuman"),
             ("la Journée de l'Europe", "le 9 mai")],
            ["Le plan Marshall vient des États-Unis.", "Monnet prépare le projet.", "Pour la justification : cherche « États-Unis »."],
            J("Quelle phrase de la fiche parle du plan Marshall ?", R_MARSHALL, [R_GUERRE, R_SCHUMAN, R_RECONCILIER], pos=2)),
        "second": assoc(
            "Relie chaque notion à son sens, puis choisis la phrase de la fiche qui explique pourquoi la France et l'Allemagne doivent se réconcilier.",
            [("les ruines", "ce qui reste des villes détruites"), ("la reconstruction", "rebâtir les maisons, les usines et les ponts"),
             ("la réconciliation", "redevenir amis après la guerre"), ("le plan Marshall", "l'aide des États-Unis à l'Europe")],
            ["Les ruines sont les traces de la guerre.", "Réconcilier : redevenir amis.", "Pour la justification : cherche « réconcilier »."],
            J("Quelle phrase de la fiche explique pourquoi la France et l'Allemagne doivent se réconcilier ?", R_RECONCILIER, [R_GUERRE, R_MARSHALL, R_PAIX], pos=0)),
    }
    d["e1-3"] = {
        "mousse": trous(
            "Complète la lettre de Paul.",
            "Après la [[guerre]], l'Europe est en [[ruines]]. Il faut reconstruire et se [[réconcilier]].",
            ["guerre", "ruines", "réconcilier", "1960"],
            ["Ouvre la fiche " + FICHE + ".", "La guerre est terminée.", "Il faut redevenir amis."]),
        "lieutenant": trous(
            "Complète la lettre de Paul, puis choisis la phrase de la fiche qui présente le projet de Schuman.",
            "Le 9 mai [[1950]], Robert [[Schuman]] propose de mettre en commun le [[charbon]] et l'[[acier]]. Son projet a été préparé par [[Jean Monnet]].",
            ["1950", "Schuman", "charbon", "acier", "Jean Monnet", "1914", "De Gaulle", "blé"],
            ["Le 9 mai 1950 : la déclaration.", "Le projet parle du charbon et de l'acier.", "Pour la justification : cherche « 9 mai 1950 »."],
            J("Quelle phrase de la fiche présente le projet de Robert Schuman ?", R_SCHUMAN, [R_GUERRE, R_MONNET, R_9MAI], pos=1)),
        "second": trous(
            "Complète la page d'histoire de Paul, puis choisis la phrase de la fiche qui date la Journée de l'Europe.",
            "Le 9 mai [[1950]], Robert Schuman propose de mettre en commun le [[charbon]] et l'[[acier]]. Ce projet a été préparé en secret par [[Jean Monnet]]. Mettre en commun ces matériaux rend la [[guerre]] entre la France et l'Allemagne impossible.",
            ["1950", "charbon", "acier", "Jean Monnet", "guerre", "1914", "pétrole"],
            ["La déclaration date de 1950.", "Monnet prépare le projet en secret.", "Pour la justification : cherche « Journée de l'Europe »."],
            J("Quelle phrase de la fiche date la Journée de l'Europe ?", R_9MAI, [R_SCHUMAN, R_MONNET, R_PAIX], pos=2)),
    }
    d["e1-4"] = {
        "lieutenant": qcm(
            "Réponds aux questions de l'examen des stagiaires, puis choisis la phrase de la fiche qui présente le projet de Schuman.",
            [("En quelle année la guerre se termine-t-elle ?", ["1918", "1945", "1950", "1962"], 1, "L'Europe sort détruite."),
             ("Qui propose, le 9 mai 1950, de mettre en commun le charbon et l'acier ?", ["Jean Monnet", "Charles de Gaulle", "Robert Schuman", "Konrad Adenauer"], 2, "Ministre français des Affaires étrangères."),
             ("Qui a préparé ce projet en secret ?", ["Jean Monnet", "Robert Schuman", "Gustave Eiffel", "Jules Ferry"], 0, "Il dirigeait le plan de modernisation de la France."),
             ("Quel jour est devenu la Journée de l'Europe ?", ["le 1er mai", "le 14 juillet", "le 9 mai", "le 25 mars"], 2, "En souvenir de Schuman.")],
            ["La guerre se termine en 1945.", "Schuman est ministre.", "Pour la justification : cherche « 9 mai 1950 »."],
            J("Quelle phrase de la fiche présente le projet de Robert Schuman ?", R_SCHUMAN, [R_GUERRE, R_MONNET, R_9MAI], pos=0)),
        "second": qcm(
            "Paul pose des questions de réflexion. Réponds, puis choisis la phrase de la fiche sur l'état de l'Europe en 1945.",
            [("Pourquoi faut-il reconstruire l'Europe après 1945 ?", ["parce que la guerre a tout détruit", "parce qu'il y a trop de touristes", "parce que le roi l'a ordonné", "parce qu'il fait trop froid"], 0, "Villes, usines et ponts sont à terre."),
             ("Combien d'années séparent la fin de la guerre (1945) de la déclaration Schuman (1950) ?", ["trois ans", "cinq ans", "dix ans", "vingt ans"], 1, "1950 - 1945 = 5."),
             ("Pourquoi mettre en commun le charbon et l'acier ?", ["pour rendre la guerre impossible", "pour construire plus de jouets", "pour vendre plus de voitures", "pour gagner un concours"], 0, "Ces matériaux servaient à faire la guerre."),
             ("Qui aide l'Europe à se reconstruire à partir de 1948 ?", ["les États-Unis, avec le plan Marshall", "la Chine", "l'Afrique", "personne"], 0, "Une aide financière à la reconstruction.")],
            ["La guerre a tout détruit.", "Calcule 1950 moins 1945.", "Pour la justification : cherche « ruines »."],
            J("Quelle phrase de la fiche décrit l'état de l'Europe en 1945 ?", R_GUERRE, [R_RECONCILIER, R_MARSHALL, R_PAIX], pos=3)),
    }
    return d
