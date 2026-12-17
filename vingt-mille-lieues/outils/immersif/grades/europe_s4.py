"""Salle 4 « L'euro et les institutions » : grades mousse, lieutenant, second (fiche : L'euro et les institutions européennes)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "europe", "tests", "donnees"))
from fiches import *

FICHE = "« L'euro et les institutions européennes »"


def donnees(svg, bloc=None):
    d = {}
    d["e4-1"] = {
        "mousse": assoc(
            "Relie chaque institution à son rôle.",
            [("le Parlement européen", "les citoyens élisent leurs députés"), ("la Commission européenne", "propose les lois"),
             ("la Cour de justice", "veille au respect du droit")],
            ["Ouvre la fiche " + FICHE + ".", "Les députés sont élus.", "La Commission propose."]),
        "lieutenant": assoc(
            "Relie chaque institution à son rôle, puis choisis la phrase de la fiche qui présente le Parlement européen.",
            [("le Parlement européen", "élu au suffrage universel direct depuis 1979"), ("la Commission européenne", "propose les lois et veille au respect des traités"),
             ("le Conseil de l'Union européenne", "réunit les ministres des États membres"), ("la Cour de justice", "veille au respect du droit européen")],
            ["Le Parlement est élu depuis 1979.", "Le Conseil réunit les ministres.", "Pour la justification : cherche « suffrage universel »."],
            J("Quelle phrase de la fiche présente le Parlement européen ?", I_PARLEMENT, [I_COMMISSION, I_CONSEIL, I_COUR], pos=0)),
        "second": assoc(
            "Relie chaque institution à sa mission, puis choisis la phrase de la fiche sur le rôle de la Commission.",
            [("le Parlement européen", "voter les lois avec le Conseil"), ("la Commission européenne", "proposer les lois et veiller au respect des traités"),
             ("le Conseil de l'Union européenne", "réunir les ministres des États membres"), ("la Cour de justice", "veiller au respect du droit européen")],
            ["La Commission propose les lois.", "La Cour veille au droit.", "Pour la justification : cherche « propose les lois »."],
            J("Quelle phrase de la fiche donne le rôle de la Commission ?", I_COMMISSION, [I_PARLEMENT, I_CONSEIL, I_COUR], pos=1)),
    }
    d["e4-2"] = {
        "mousse": tri(
            "Range chaque institution : « de l'Union européenne » ou « de la France » ?",
            [("ue", "Institutions de l'Union européenne"), ("fr", "Institutions de la France")],
            [("le Parlement européen", "ue"), ("la Commission européenne", "ue"), ("le Parlement français", "fr")],
            ["Ouvre la fiche " + FICHE + ".", "Le Parlement européen est européen.", "Le Parlement français est français."]),
        "lieutenant": tri(
            "Range chaque institution, puis choisis la phrase de la fiche sur le rôle du Conseil de l'Union.",
            [("ue", "Institutions de l'Union européenne"), ("fr", "Institutions de la France")],
            [("le Parlement européen", "ue"), ("la Commission européenne", "ue"), ("le Conseil de l'Union européenne", "ue"),
             ("l'Assemblée nationale", "fr"), ("le Sénat", "fr")],
            ["Le Sénat est français.", "Le Conseil de l'UE est européen.", "Pour la justification : cherche « ministres »."],
            J("Quelle phrase de la fiche donne le rôle du Conseil de l'Union européenne ?", I_CONSEIL, [I_PARLEMENT, I_COMMISSION, I_COUR], pos=2)),
        "second": tri(
            "Classe chaque institution, puis choisis la phrase de la fiche sur la Cour de justice.",
            [("ue", "Institutions de l'Union européenne"), ("fr", "Institutions de la France")],
            [("le Parlement européen", "ue"), ("la Commission européenne", "ue"), ("le Conseil de l'Union européenne", "ue"), ("la Cour de justice de l'UE", "ue"),
             ("l'Assemblée nationale", "fr"), ("le Sénat", "fr")],
            ["La Cour de justice de l'UE est européenne.", "L'Assemblée nationale est française.", "Pour la justification : cherche « droit européen »."],
            J("Quelle phrase de la fiche présente la Cour de justice ?", I_COUR, [I_PARLEMENT, I_COMMISSION, I_CONSEIL], pos=3)),
    }
    d["e4-3"] = {
        "mousse": vf(
            "Pour chaque phrase, choisis vrai ou faux.",
            [("L'euro est la monnaie de plusieurs pays d'Europe.", True, "La monnaie unique."), ("Tous les pays de l'Union utilisent l'euro.", False, "Certains gardent leur monnaie."),
             ("Les citoyens élisent leurs députés européens.", True, "Au Parlement.")],
            ["Ouvre la fiche " + FICHE + ".", "L'euro n'est pas partout.", "Les députés sont élus."]),
        "lieutenant": vf(
            "Relis les panneaux sur l'euro, puis choisis la phrase de la fiche sur la mise en circulation des pièces et des billets.",
            [("L'euro devient la monnaie des banques le 1er janvier 1999.", True, "D'abord sans pièces ni billets."),
             ("Les pièces et les billets circulent depuis le 1er janvier 2002.", True, "Dans douze pays au départ."),
             ("Le Parlement européen est élu au suffrage universel depuis 1979.", True, "Par les citoyens."),
             ("La Commission réunit les ministres des États.", False, "C'est le rôle du Conseil.")],
            ["1999 : monnaie des banques.", "2002 : pièces et billets.", "Pour la justification : cherche « 1er janvier 2002 »."],
            J("Quelle phrase de la fiche date la mise en circulation des pièces et des billets ?", I_2002, [I_1999, I_EURO, I_ZONE], pos=1)),
        "second": vf(
            "Un visiteur vous raconte ce qu'il a lu dans un mauvais journal. Vérifie, puis choisis la phrase de la fiche sur le nombre de pays de la zone euro.",
            [("La zone euro compte vingt et un pays depuis 2026.", True, "Avec l'entrée de la Bulgarie."),
             ("Tous les pays de l'Union utilisent l'euro.", False, "Certains gardent leur monnaie."),
             ("Le Parlement européen est élu au suffrage universel depuis 2002.", False, "Depuis 1979."),
             ("L'euro devient la monnaie des banques en 2002.", False, "En 1999 ; les billets arrivent en 2002.")],
            ["Relis la fiche : 21 pays depuis 2026.", "Le Parlement est élu depuis 1979.", "Pour la justification : cherche « vingt et un »."],
            J("Quelle phrase de la fiche donne le nombre de pays de la zone euro ?", I_21, [I_EURO, I_ZONE, I_2002], pos=0)),
    }
    d["e4-4"] = {
        "lieutenant": code(
            "Ouvre le tiroir : l'année du traité de Paris (CECA), l'année des traités de Rome, puis l'année des billets en euros. Choisis ensuite la phrase de la fiche qui date l'euro des banques.",
            [("Année du traité de Paris (CECA)", "1951", 4, True), ("Année des traités de Rome", "1957", 4, True), ("Année des billets en euros", "2002", 4, True)],
            ["Le traité de Paris date de 1951.", "Les traités de Rome datent de 1957.", "Pour la justification : cherche « 1er janvier 1999 »."],
            J("Quelle phrase de la fiche date l'euro des banques ?", I_1999, [I_2002, I_EURO, I_ZONE], pos=1)),
        "second": code(
            "Le tiroir demande trois nombres : l'année du traité de Paris, l'année des traités de Rome, puis l'année des billets en euros. Choisis ensuite la phrase de la fiche qui explique ce qu'est la zone euro.",
            [("Année du traité de Paris (CECA)", "1951", 4, True), ("Année des traités de Rome", "1957", 4, True), ("Année des billets en euros", "2002", 4, True)],
            ["Le traité de Paris : 1951.", "Les billets : 2002.", "Pour la justification : cherche « zone euro »."],
            J("Quelle phrase de la fiche explique ce qu'est la zone euro ?", I_ZONE, [I_21, I_2002, I_EURO], pos=0)),
    }
    return d
