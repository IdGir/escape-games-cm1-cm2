"""Salle 3 « La CEE, le marché commun et les élargissements » : grades mousse, lieutenant, second (fiche : La CEE, le marché commun et les élargissements)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "europe", "tests", "donnees"))
from fiches import *

FICHE = "« La CEE, le marché commun et les élargissements »"


def donnees(svg, bloc=None):
    d = {}
    d["e3-1"] = {
        "mousse": ordre(
            "Remets les étapes dans l'ordre, de la plus ancienne à la plus récente.",
            [("les traités de Rome", "1957"), ("l'Espagne et le Portugal entrent", "1986"), ("dix pays entrent", "2004"), ("le Royaume-Uni sort", "2020")],
            ["Ouvre la fiche " + FICHE + ".", "Rome est le plus ancien.", "Le Brexit est le plus récent."]),
        "lieutenant": ordre(
            "Remets la frise des élargissements dans l'ordre, puis choisis la phrase de la fiche qui date la signature des traités de Rome.",
            [("les traités de Rome créent la CEE", "25 mars 1957"), ("le Royaume-Uni rejoint la CEE", "1973"), ("la Grèce entre", "1981"),
             ("l'Espagne et le Portugal entrent", "1986"), ("l'Union européenne remplace la CEE", "1993"), ("dix nouveaux pays rejoignent l'Union", "2004")],
            ["Rome en 1957, puis les adhésions.", "Le Royaume-Uni entre en 1973.", "Pour la justification : cherche « 25 mars 1957 »."],
            J("Quelle phrase de la fiche date la signature des traités de Rome ?", E_ROME, [E_MARCHE, E_1958, E_ELARGISSEMENT], pos=0)),
        "second": ordre(
            "Remets tout le chemin de l'Europe dans l'ordre, puis choisis la phrase de la fiche qui explique ce qu'est le marché commun.",
            [("les traités de Rome créent la CEE", "1957"), ("le Royaume-Uni rejoint la CEE", "1973"), ("la Grèce entre", "1981"),
             ("l'Union européenne remplace la CEE", "1993"), ("dix nouveaux pays rejoignent l'Union", "2004"), ("la Croatie entre", "2013"),
             ("le Royaume-Uni sort : le Brexit", "2020")],
            ["Rome d'abord, le Brexit en dernier.", "1993 : l'Union européenne.", "Pour la justification : cherche « circulent librement »."],
            J("Quelle phrase de la fiche explique ce qu'est le marché commun ?", E_MARCHE, [E_ROME, E_1958, E_MASTRICHT], pos=1)),
    }
    d["e3-2"] = {
        "mousse": assoc(
            "Relie chaque pays à l'année où il est entré dans l'Europe.",
            [("la Grèce", "1981"), ("l'Espagne et le Portugal", "1986"), ("dix nouveaux pays", "2004")],
            ["Ouvre la fiche " + FICHE + ".", "La Grèce entre en 1981.", "2004 : le grand élargissement."]),
        "lieutenant": assoc(
            "Relie chaque pays à son année d'entrée, puis choisis la phrase de la fiche sur l'entrée du Royaume-Uni.",
            [("le Royaume-Uni", "1973"), ("la Grèce", "1981"), ("l'Espagne et le Portugal", "1986"),
             ("l'Autriche, la Finlande et la Suède", "1995"), ("la Croatie", "2013")],
            ["Le Royaume-Uni entre en 1973.", "1995 : trois pays du nord.", "Pour la justification : cherche « 1973 »."],
            J("Quelle phrase de la fiche parle de l'entrée du Royaume-Uni ?", E_1973, [E_1981, E_1986, E_1995], pos=0)),
        "second": assoc(
            "Relie chaque événement à son année, puis choisis la phrase de la fiche qui date la transformation de la CEE en Union européenne.",
            [("le Royaume-Uni entre", "1973"), ("l'Espagne et le Portugal entrent", "1986"), ("l'Union européenne naît", "1993"),
             ("dix pays entrent", "2004"), ("la Croatie entre", "2013")],
            ["1986 : deux pays ibériques.", "L'Union européenne naît en 1993.", "Pour la justification : cherche « Maastricht »."],
            J("Quelle phrase de la fiche date la transformation de la CEE en Union européenne ?", E_MASTRICHT, [E_ROME, E_2004, E_2013], pos=3)),
    }
    d["e3-3"] = {
        "mousse": qcm(
            "Réponds aux questions sur le marché commun.",
            [("Qu'est-ce qu'un marché commun ?", ["des pays qui échangent librement", "un marché qui ne vend qu'un produit", "une armée commune", "une monnaie unique"], 0, "Les marchandises et les personnes circulent librement."),
             ("Quels traités créent la CEE ?", ["les traités de Rome", "le traité de Paris", "le traité de Maastricht", "le traité de Versailles"], 0, "Signés le 25 mars 1957."),
             ("Combien d'États l'Union compte-t-elle depuis 2020 ?", ["15", "21", "27", "28"], 2, "Depuis le départ du Royaume-Uni.")],
            ["Ouvre la fiche " + FICHE + ".", "Un marché commun échange librement.", "27 pays depuis 2020."]),
        "lieutenant": qcm(
            "Réponds aux questions de Camille, puis choisis la phrase de la fiche qui date le retrait du Royaume-Uni.",
            [("À quelle date les traités de Rome sont-ils signés ?", ["le 9 mai 1950", "le 18 avril 1951", "le 25 mars 1957", "le 1er janvier 1999"], 2, "Ils créent la CEE et Euratom."),
             ("Quand le Royaume-Uni quitte-t-il l'Union ?", ["le 31 janvier 2020", "le 23 juin 2016", "le 1er janvier 2021", "le 1er janvier 1993"], 0, "Le Brexit."),
             ("Quel traité transforme la CEE en Union européenne ?", ["le traité de Rome", "le traité de Paris", "le traité de Maastricht", "le traité de Lisbonne"], 2, "En 1993."),
             ("Combien de pays entrent en 2004 ?", ["deux", "cinq", "dix", "vingt"], 2, "Le plus grand élargissement.")],
            ["Rome : 1957.", "Le Brexit : 31 janvier 2020.", "Pour la justification : cherche « 31 janvier 2020 »."],
            J("Quelle phrase de la fiche date le retrait du Royaume-Uni ?", E_BREXIT, [E_27, E_ELARGISSEMENT, E_2013], pos=1)),
        "second": qcm(
            "Camille pose des questions de réflexion. Réponds, puis choisis la phrase de la fiche sur le nombre d'États membres aujourd'hui.",
            [("Pourquoi le Royaume-Uni a-t-il quitté l'Union en 2020 ?", ["ses citoyens ont voté pour la sortie", "il a été expulsé", "par accident", "pour agrandir son armée"], 0, "Le référendum de 2016, puis la sortie en 2020."),
             ("Combien d'années séparent les traités de Rome (1957) et le grand élargissement (2004) ?", ["37 ans", "47 ans", "57 ans", "67 ans"], 1, "2004 - 1957 = 47."),
             ("Quel est le plus grand élargissement de l'histoire de l'Union ?", ["celui de 2004, avec dix pays", "celui de 1973", "celui de 1981", "celui de 1995"], 0, "Dix pays d'un coup."),
             ("Que se passe-t-il quand un pays entre dans l'Union ?", ["il adopte les règles communes", "il perd sa langue", "il change de continent", "il disparaît"], 0, "C'est l'adhésion.")],
            ["Le Royaume-Uni a voté la sortie.", "Calcule 2004 moins 1957.", "Pour la justification : cherche « vingt-sept »."],
            J("Quelle phrase de la fiche donne le nombre d'États membres aujourd'hui ?", E_27, [E_BREXIT, E_2013, E_ELARGISSEMENT], pos=0)),
    }
    d["e3-4"] = {
        "lieutenant": tri(
            "Range chaque carte : « Un pays qui entre » ou « Un pays qui sort », puis choisis la phrase de la fiche sur l'entrée de la Croatie.",
            [("adhesion", "Un pays qui entre"), ("retrait", "Un pays qui sort")],
            [("la Grèce en 1981", "adhesion"), ("l'Espagne et le Portugal en 1986", "adhesion"), ("dix pays en 2004", "adhesion"),
             ("la Croatie en 2013", "adhesion"), ("le Royaume-Uni en 2020", "retrait")],
            ["Une adhésion : le pays rejoint l'Union.", "Le Brexit est un retrait.", "Pour la justification : cherche « 2013 »."],
            J("Quelle phrase de la fiche parle de l'entrée de la Croatie ?", E_2013, [E_2004, E_BREXIT, E_1995], pos=1)),
        "second": tri(
            "Classe chaque événement, puis choisis la phrase de la fiche qui définit l'élargissement.",
            [("adhesion", "Un pays qui entre"), ("retrait", "Un pays qui sort")],
            [("la Grèce en 1981", "adhesion"), ("l'Espagne et le Portugal en 1986", "adhesion"), ("dix pays en 2004", "adhesion"),
             ("la Croatie en 2013", "adhesion"), ("le Royaume-Uni en 2020", "retrait")],
            ["Le Brexit est le seul retrait.", "1981, 1986, 2004, 2013 : des adhésions.", "Pour la justification : cherche « l'élargissement »."],
            J("Quelle phrase de la fiche définit l'élargissement ?", E_ELARGISSEMENT, [E_1973, E_MASTRICHT, E_BREXIT], pos=2)),
    }
    return d
