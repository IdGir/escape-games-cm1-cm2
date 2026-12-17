"""Salle 3 « La filature » : grades mousse, lieutenant, second (fiche : L'usine et l'atelier)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "age-industriel", "tests", "donnees"))
from fiches import *

FICHE = "« L'usine et l'atelier »"


def donnees(svg, bloc=None):
    d = {}
    d["e3-1"] = {
        "mousse": tri(
            "Range chaque carte : à l'usine ou à l'atelier ?",
            [("usine", "À l'usine"), ("atelier", "À l'atelier")],
            [("de grandes machines", "usine"), ("des centaines d'ouvriers", "usine"), ("quelques artisans", "atelier")],
            ["Ouvre la fiche " + FICHE + ".", "L'usine est très grande.", "L'atelier est petit."]),
        "lieutenant": tri(
            "Range chaque carte, puis choisis la phrase de la fiche qui explique la division du travail.",
            [("usine", "À l'usine"), ("atelier", "À l'atelier")],
            [("des machines actionnées par la vapeur", "usine"), ("chaque ouvrier répète le même geste", "usine"), ("une production en grande quantité", "usine"),
             ("des objets faits à la main", "atelier"), ("de petites machines", "atelier")],
            ["La vapeur fait tourner les grosses machines.", "L'atelier est plus petit.", "Pour la justification : cherche « divisé »."],
            J("Quelle phrase de la fiche explique la division du travail ?", U_DIVISION, [U_USINE, U_ATELIER, U_FILATURE], pos=2)),
        "second": tri(
            "Marie compare le travail d'avant et celui d'aujourd'hui, en 1900. Range chaque carte : « L'artisan à l'atelier » ou « L'ouvrier à l'usine », puis choisis la phrase de la fiche qui décrit la filature.",
            [("atelier", "L'artisan à l'atelier"), ("usine", "L'ouvrier à l'usine")],
            [("il fabrique l'objet du début à la fin", "atelier"), ("il travaille avec quelques compagnons", "atelier"), ("il utilise des outils à main", "atelier"),
             ("il surveille une machine qui file la laine", "usine"), ("il répète le même geste toute la journée", "usine"), ("il obéit à la sirène et au règlement", "usine")],
            ["L'artisan connaît tout son métier.", "La sirène annonce l'embauche à l'usine.", "Pour la justification : cherche « coton ou la laine »."],
            J("Quelle phrase de la fiche décrit le travail d'une filature ?", U_FILATURE, [U_DIVISION, U_USINE, U_ATELIER], pos=0)),
    }
    d["e3-2"] = {
        "mousse": assoc(
            "Relie chaque loi à ce qu'elle dit.",
            [("1841", "pas d'enfant de moins de 8 ans dans les grandes usines"), ("1874", "pas d'enfant de moins de 12 ans"), ("1892", "en général pas avant 13 ans")],
            ["Ouvre la fiche " + FICHE + ".", "La plus ancienne loi a le plus petit âge.", "8, puis 12, puis 13 ans."]),
        "lieutenant": assoc(
            "Relie chaque date à ce qu'elle a changé, puis choisis la phrase de la fiche qui parle de l'enquête de 1840.",
            [("1840", "Villermé décrit la misère des ouvriers du textile"), ("22 mars 1841", "pas d'enfant de moins de 8 ans dans les grandes usines"),
             ("19 mai 1874", "âge minimum de 12 ans et quinze inspecteurs"), ("2 novembre 1892", "pas plus de 10 heures par jour avant 16 ans")],
            ["Villermé est un médecin.", "Les inspecteurs arrivent en 1874.", "Pour la justification : cherche « Villermé »."],
            J("Quelle phrase de la fiche parle de l'enquête du médecin Villermé ?", U_VILLERME, [U_LOI1841, U_HORAIRES, U_ECOLE], pos=1)),
        "second": assoc(
            "Relie chaque loi à la raison pour laquelle on en a eu besoin, puis choisis la phrase de la fiche qui rend l'école obligatoire.",
            [("la loi de 1841", "des enfants très jeunes travaillent des journées épuisantes"), ("la loi de 1874", "la loi de 1841 est mal appliquée, faute de contrôle"),
             ("la loi de 1882", "beaucoup d'enfants travaillent au lieu d'aller à l'école"), ("la loi de 1892", "il faut une inspection du travail organisée dans tout le pays")],
            ["Une loi répond à un problème.", "Sans contrôle, une loi est peu respectée.", "Pour la justification : cherche « 6 à 13 ans »."],
            J("Quelle phrase de la fiche rend l'école obligatoire ?", U_ECOLE, [U_LOI1892, U_LOI1874, U_VILLERME], pos=2)),
    }
    d["e3-3"] = {
        "mousse": vf(
            "Pour chaque phrase, choisis vrai ou faux.",
            [("Une sirène annonce l'embauche.", True, "Il faut être à l'heure."), ("On travaille seulement 2 heures par jour.", False, "Les journées sont très longues."),
             ("Les femmes sont moins payées que les hommes.", True, "Les enfants aussi.")],
            ["Ouvre la fiche " + FICHE + ".", "La journée dure plus de douze heures.", "Les salaires ne sont pas égaux."]),
        "lieutenant": vf(
            "Vérifie le règlement de la filature, puis choisis la phrase de la fiche qui parle des salaires.",
            [("Certains ouvriers sont payés à la pièce.", True, "Selon ce qu'ils produisent."), ("Le règlement peut fixer des amendes.", True, "Un retard coûte de l'argent."),
             ("Les enfants reçoivent le même salaire que les hommes.", False, "Ils sont moins payés."), ("On travaille à l'usine un jour sur deux.", False, "Souvent six jours sur sept.")],
            ["Payé à la pièce : selon ce qu'on produit.", "Une amende est une punition en argent.", "Pour la justification : cherche « salaire »."],
            J("Quelle phrase de la fiche parle des salaires des ouvriers ?", U_SALAIRE, [U_REGLEMENT, U_HORAIRES, U_USINE], pos=3)),
        "second": vf(
            "Un patron affirme des choses à votre journal. Vérifie-les, puis choisis la phrase de la fiche qui décrit la durée du travail au milieu du siècle.",
            [("Vers 1850, une journée à l'usine dure souvent plus de douze heures.", True, "Six jours sur sept."),
             ("La loi de 1841 s'applique à tous les petits ateliers.", False, "Elle vise les grandes usines."),
             ("Depuis 1892, un garçon de 15 ans ne doit pas travailler plus de 10 heures par jour.", True, "La limite vaut avant 16 ans."),
             ("Les inspecteurs du travail existent depuis la loi de 1874.", True, "Quinze inspecteurs sont créés.")],
            ["Plus de douze heures.", "1841 : les grandes usines seulement.", "Pour la justification : cherche « douze heures »."],
            J("Quelle phrase de la fiche décrit la durée du travail au milieu du siècle ?", U_HORAIRES, [U_LOI1892, U_SALAIRE, U_REGLEMENT], pos=0)),
    }
    d["e3-4"] = {
        "lieutenant": intrus(
            "Trouve la carte qui ne vient pas de la loi de 1892, puis choisis la phrase de la fiche qui résume cette loi.",
            [("pas de travail en général avant 13 ans", False), ("pas plus de 10 heures par jour avant 16 ans", False),
             ("l'inspection du travail organisée", False), ("la journée de 8 heures pour tous les ouvriers", True)],
            ["La loi de 1892 protège les enfants.", "Une carte concerne tous les adultes.", "Pour la justification : cherche « 2 novembre 1892 »."],
            J("Quelle phrase de la fiche résume la loi de 1892 ?", U_LOI1892, [U_LOI1874, U_LOI1841, U_ECOLE], pos=1)),
        "second": intrus(
            "Une de ces cartes n'est pas une mesure de la loi du 19 mai 1874 : trouve-la, puis choisis la phrase de la fiche qui présente cette loi.",
            [("l'âge minimum porté à 12 ans", False), ("quinze inspecteurs pour contrôler", False), ("le fond de la mine interdit aux femmes", False),
             ("l'école obligatoire de 6 à 13 ans", True)],
            ["L'école obligatoire vient d'une autre loi.", "1882 n'est pas 1874.", "Pour la justification : cherche « quinze inspecteurs »."],
            J("Quelle phrase de la fiche présente la loi de 1874 ?", U_LOI1874, [U_LOI1892, U_ECOLE, U_VILLERME], pos=3)),
    }
    return d
