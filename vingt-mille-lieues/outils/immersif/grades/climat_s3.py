"""Salle 3 « Le laboratoire de l'atmosphère » : grades mousse, lieutenant, second (fiche : L'effet de serre et le changement climatique).
Les mécanismes ne sont qu'approchés : le programme les renvoie au cycle 4."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "climat", "tests", "donnees"))
from fiches import *
from schemas import serre, ELEMENTS

FICHE = "« L'effet de serre et le changement climatique »"


def _cases(n):
    return [{"libelle": f"Repère {i + 1}", "reponse": r} for i, r in enumerate(ELEMENTS[:n])]


def donnees(svg, bloc=None):
    d = {}
    d["e3-1"] = {
        "mousse": {"type": "plan", "titre": "L'effet de serre", "colonnes": 2, "cases": _cases(3), "etiquettes": ELEMENTS[:3],
                   "consigne": "Place chaque nom sur son repère : le Soleil, les gaz de l'atmosphère, le sol et les océans." + serre(3),
                   "indices": ["Ouvre la fiche " + FICHE + ".", "Le Soleil est le disque jaune.", "Le sol et les océans sont en bas."]},
        "lieutenant": {"type": "plan", "titre": "L'effet de serre", "colonnes": 2, "cases": _cases(5), "etiquettes": ELEMENTS + ["la Lune", "le trou de la couche d'ozone"],
                       "consigne": "Place chaque nom sur son repère (deux sont en trop), puis choisis la phrase de la fiche qui explique le nom « effet de serre »." + serre(5),
                       "indices": ["Traits pleins : la lumière ; tirets : la chaleur.", "L'ozone et la Lune ne jouent aucun rôle ici.", "Pour la justification : cherche « vitre »."],
                       "justification": J("Quelle phrase de la fiche explique le nom « effet de serre » ?", S_GAZ, [S_SOLEIL, S_NATUREL, S_RENFORCE], pos=1)},
        "second": {"type": "plan", "titre": "L'effet de serre", "colonnes": 2, "cases": _cases(5), "etiquettes": ELEMENTS + ["la Lune", "le trou de la couche d'ozone", "un volcan"],
                   "consigne": "Place chaque nom sur son repère (trois sont en trop), puis choisis la phrase de la fiche qui décrit le trajet de l'énergie entre le Soleil et la Terre." + serre(5),
                   "indices": ["Une partie de la chaleur part vers l'espace, l'autre redescend.", "Trois étiquettes n'ont rien à voir avec l'effet de serre.", "Pour la justification : cherche « renvoie »."],
                   "justification": J("Quelle phrase de la fiche décrit le trajet de l'énergie entre le Soleil et la Terre ?", S_SOLEIL, [S_GAZ, S_COMBUSTION, S_GIEC], pos=2)},
    }
    d["e3-2"] = {
        "mousse": vf("Pour chaque phrase, choisis vrai ou faux.",
                     [("Le Soleil chauffe la Terre.", True, "Sa lumière arrive jusqu'au sol."), ("L'effet de serre est naturel.", True, "Il existait avant les humains."),
                      ("Sans effet de serre, la Terre serait plus chaude.", False, "Elle serait glacée.")],
                     ["Ouvre la fiche " + FICHE + ".", "L'effet de serre garde un peu de chaleur.", "Sans lui, il ferait très froid."]),
        "lieutenant": vf("Pour chaque phrase, choisis vrai ou faux, puis choisis la phrase de la fiche qui montre que l'effet de serre est utile.",
                         [("Sans effet de serre, la température moyenne de la Terre serait d'environ −18 °C.", True, "Au lieu d'environ 14 °C."),
                          ("Le méthane est un gaz à effet de serre.", True, "Comme le dioxyde de carbone."),
                          ("L'effet de serre n'existe que depuis l'invention des voitures.", False, "Il est naturel."),
                          ("La déforestation rejette du dioxyde de carbone.", True, "Ministère de la Transition écologique."),
                          ("Le GIEC rassemble des scientifiques du monde entier qui font le point sur le climat.", True, "Ses rapports s'appuient sur des milliers d'études.")],
                         ["−18 °C : sans effet de serre.", "Naturel veut dire : sans les humains.", "Pour la justification : cherche « utile »."],
                         J("Quelle phrase de la fiche montre que l'effet de serre est utile ?", S_NATUREL, [S_GAZ, S_LISTE, S_GIEC], pos=0)),
        "second": vf("Pour chaque phrase, choisis vrai ou faux, puis choisis la phrase de la fiche qui donne la conclusion des scientifiques.",
                     [("Le trou de la couche d'ozone est la cause du réchauffement.", False, "Ce sont deux phénomènes différents."),
                      ("La vapeur d'eau est un gaz à effet de serre.", True, "Le principal de l'effet de serre naturel."),
                      ("Les engrais azotés produisent du protoxyde d'azote.", True, "Un gaz à effet de serre."),
                      ("Plus il y a de gaz à effet de serre, plus la Terre garde de chaleur.", True, "L'effet de serre est renforcé."),
                      ("Le GIEC conclut que le réchauffement actuel est surtout naturel.", False, "Il conclut que les activités humaines l'ont causé.")],
                     ["L'ozone et l'effet de serre : deux sujets différents.", "Relis la liste des gaz.", "Pour la justification : cherche « sans équivoque »."],
                     J("Quelle phrase de la fiche donne la conclusion des scientifiques ?", S_GIEC, [S_RENFORCE, S_NATUREL, S_AUTRES], pos=3)),
    }
    d["e3-3"] = {
        "mousse": trous("Complète la note de Samir.", "Le [[Soleil]] chauffe la Terre. Des [[gaz]] gardent un peu de chaleur autour de la Terre.",
                        ["Soleil", "gaz", "Lune", "neige"],
                        ["Ouvre la fiche " + FICHE + ".", "Qui chauffe la Terre le jour ?", "L'air contient des gaz."]),
        "lieutenant": trous("Complète la note de Samir, puis choisis la phrase de la fiche qui cite les principaux gaz à effet de serre.",
                            "Sans effet de serre, la température moyenne de la Terre serait d'environ [[−18]] °C. Les principaux gaz à effet de serre sont la vapeur d'eau, le [[dioxyde de carbone]], le [[méthane]] et le protoxyde d'azote. En brûlant du [[charbon]], du pétrole et du gaz, les humains rejettent beaucoup de dioxyde de carbone.",
                            ["−18", "dioxyde de carbone", "méthane", "charbon", "+40", "oxygène", "sable"],
                            ["Sans effet de serre, il ferait très froid.", "L'oxygène n'est pas un gaz à effet de serre.", "Pour la justification : cherche « principaux gaz »."],
                            J("Quelle phrase de la fiche cite les principaux gaz à effet de serre ?", S_LISTE, [S_AUTRES, S_COMBUSTION, S_GAZ], pos=2)),
        "second": trous("Complète la note de Samir, puis choisis la phrase de la fiche qui cite les autres sources de gaz.",
                        "La [[déforestation]] rejette du dioxyde de carbone, l'[[élevage]] des vaches produit du méthane et les [[engrais]] produisent du protoxyde d'azote. Ces gaz [[renforcent]] l'effet de serre : la Terre garde plus de [[chaleur]].",
                        ["déforestation", "élevage", "engrais", "renforcent", "chaleur", "reboisement", "affaiblissent", "lumière"],
                        ["Couper les forêts : la déforestation.", "Plus de gaz : un effet plus fort.", "Pour la justification : cherche « élevage »."],
                        J("Quelle phrase de la fiche cite les autres sources de gaz à effet de serre ?", S_AUTRES, [S_COMBUSTION, S_LISTE, S_RENFORCE], pos=1)),
    }
    d["e3-4"] = {
        "lieutenant": assoc("Relie chaque gaz à effet de serre à sa source principale, puis choisis la phrase de la fiche qui parle de la combustion.",
                            [("le dioxyde de carbone", "la combustion du pétrole, du gaz et du charbon"), ("le méthane", "l'élevage des vaches et les rizières"),
                             ("le protoxyde d'azote", "les engrais azotés"), ("la vapeur d'eau", "l'évaporation de l'eau des océans")],
                            ["Brûler : du dioxyde de carbone.", "Les vaches : le méthane.", "Pour la justification : cherche « en brûlant »."],
                            J("Quelle phrase de la fiche parle de la combustion du charbon, du pétrole et du gaz ?", S_COMBUSTION, [S_AUTRES, S_SOLEIL, S_GIEC], pos=0)),
        "second": assoc("Samir veut économiser l'énergie. Relie chaque activité à un moyen de rejeter moins de gaz à effet de serre, puis choisis la phrase de la fiche qui explique ce que font ces gaz en trop.",
                        [("se déplacer en voiture", "marcher, pédaler ou prendre le bus"), ("chauffer une maison mal isolée", "isoler les murs et le toit"),
                         ("jeter de la nourriture", "ne pas gaspiller"), ("racheter un objet cassé", "le réparer")],
                        ["Chaque geste évite de brûler du carburant ou de fabriquer un objet.", "Isoler garde la chaleur dans la maison.", "Pour la justification : cherche « se réchauffe »."],
                        J("Quelle phrase de la fiche explique ce que font les gaz à effet de serre en trop ?", S_RENFORCE, [S_COMBUSTION, S_NATUREL, S_GAZ], pos=2)),
    }
    return d
