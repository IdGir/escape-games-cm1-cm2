"""Salle 1 « Les forges du Creusot » : grades mousse, lieutenant, second (fiche : Énergies et machines)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "age-industriel", "tests", "donnees"))
from fiches import *

FICHE = "« Énergies et machines »"


def donnees(svg, bloc=None):
    d = {}
    d["e1-1"] = {
        "mousse": ordre(
            "Les cartons d'Émile sont mélangés. Remets-les dans l'ordre, du plus ancien au plus récent.",
            [("le moulin à vent", "depuis des siècles"), ("la machine à vapeur", "XVIIIe siècle"), ("la lampe électrique", "fin du XIXe siècle")],
            ["Ouvre la fiche " + FICHE + ".", "Les moulins sont très anciens.", "L'électricité arrive en dernier."]),
        "lieutenant": ordre(
            "Remets ces étapes dans l'ordre chronologique, puis choisis la phrase de la fiche qui date l'arrivée des Schneider au Creusot.",
            [("la machine à vapeur améliorée de James Watt", "1769"), ("la première ligne de chemin de fer française", "1827"),
             ("les frères Schneider rachètent les forges du Creusot", "1836"), ("le marteau-pilon de François Bourdon", "1840"),
             ("la lampe à incandescence d'Edison", "1879"), ("la première ligne du métro de Paris", "1900")],
            ["Watt d'abord.", "1836 avant 1840.", "Pour la justification : cherche « Schneider »."],
            J("Quelle phrase de la fiche date l'arrivée des Schneider au Creusot ?", E_CREUSOT, [E_PILON, E_WATT, E_REVOL], pos=2)),
        "second": ordre(
            "Remets dans l'ordre les étapes du passage des énergies anciennes aux énergies nouvelles, puis choisis la phrase de la fiche qui explique où commence la révolution industrielle.",
            [("on utilise la force des bras, des animaux, de l'eau et du vent", "avant le XIXe siècle"), ("Watt fait breveter sa machine à vapeur améliorée", "1769"),
             ("le marteau-pilon à vapeur forge le métal au Creusot", "1840"), ("Edison met au point sa lampe électrique", "1879"),
             ("le métro électrique de Paris transporte ses premiers voyageurs", "1900")],
            ["Les énergies naturelles sont les plus anciennes.", "La vapeur avant l'électricité.", "Pour la justification : cherche « Royaume-Uni »."],
            J("Quelle phrase de la fiche dit où et quand commence la révolution industrielle ?", E_REVOL, [E_CHARBON, E_WATT, E_AVANT], pos=1)),
    }
    d["e1-2"] = {
        "mousse": assoc(
            "Relie chaque machine à ce qui la fait marcher.",
            [("le moulin à vent", "le vent"), ("la locomotive", "la vapeur et le charbon"), ("la lampe électrique", "l'électricité")],
            ["Ouvre la fiche " + FICHE + ".", "Un moulin à vent a des ailes.", "La locomotive fume."]),
        "lieutenant": assoc(
            "Relie chaque machine à son rôle, puis choisis la phrase de la fiche qui présente le marteau-pilon.",
            [("la machine à vapeur", "pompe l'eau des mines et fait avancer les locomotives"), ("le marteau-pilon", "forge d'énormes pièces de métal"),
             ("la dynamo", "produit de l'électricité"), ("la lampe à incandescence", "éclaire longtemps grâce à l'électricité")],
            ["Le marteau-pilon frappe le métal.", "La dynamo fabrique du courant.", "Pour la justification : cherche « marteau-pilon »."],
            J("Quelle phrase de la fiche présente le marteau-pilon ?", E_PILON, [E_CREUSOT, E_USAGES, E_ELEC], pos=0)),
        "second": assoc(
            "Relie chaque énergie à l'époque où elle domine ou apparaît, puis choisis la phrase de la fiche sur les usages de la machine à vapeur.",
            [("la force de l'eau et du vent", "avant le XIXe siècle"), ("le charbon et la vapeur", "le XIXe siècle"),
             ("l'électricité des dynamos", "la fin du XIXe siècle"), ("le pétrole des automobiles", "la toute fin du XIXe siècle")],
            ["Le XIXe siècle est l'âge du charbon.", "Le pétrole sert d'abord à l'éclairage.", "Pour la justification : cherche « locomotives »."],
            J("Quelle phrase de la fiche dit à quoi sert la machine à vapeur ?", E_USAGES, [E_VAPEUR, E_CHARBON, E_PILON], pos=3)),
    }
    d["e1-3"] = {
        "mousse": trous(
            "Complète la notice de la machine à vapeur.",
            "On brûle du [[charbon]]. L'eau devient de la [[vapeur]].",
            ["charbon", "vapeur", "glace"],
            ["Ouvre la fiche " + FICHE + ".", "On met du charbon dans le feu.", "L'eau chauffée devient de la vapeur."]),
        "lieutenant": trous(
            "Complète la notice d'Émile, puis choisis la phrase de la fiche qui explique le fonctionnement de la machine.",
            "La machine à vapeur brûle du [[charbon]] pour chauffer de l'[[eau]]. La vapeur pousse un [[piston]] qui fait tourner une [[roue]]. En [[1769]], James Watt fait breveter une machine améliorée.",
            ["charbon", "eau", "piston", "roue", "1769", "pétrole", "voile", "1889"],
            ["La vapeur vient de l'eau chauffée.", "Le piston pousse la roue.", "Pour la justification : cherche « piston »."],
            J("Quelle phrase de la fiche explique comment marche une machine à vapeur ?", E_VAPEUR, [E_WATT, E_USAGES, E_CHARBON], pos=1)),
        "second": trous(
            "Complète l'article d'Émile pour le pavillon du Travail, puis choisis la phrase de la fiche qui nomme l'énergie principale du siècle.",
            "La révolution [[industrielle]] commence au [[Royaume-Uni]] au XVIIIe siècle. Au XIXe siècle, le [[charbon]] devient la principale source d'énergie. À la fin du siècle, les [[dynamos]] produisent de l'électricité, et le [[pétrole]] fait rouler les premières automobiles.",
            ["industrielle", "Royaume-Uni", "charbon", "dynamos", "pétrole", "française", "Japon", "bois", "moulins"],
            ["La révolution industrielle ne commence pas en France.", "Le XIXe siècle est l'âge du charbon.", "Pour la justification : cherche « principale source »."],
            J("Quelle phrase de la fiche nomme la principale source d'énergie du XIXe siècle ?", E_CHARBON, [E_REVOL, E_ELEC, E_PETROLE], pos=2)),
    }
    d["e1-4"] = {
        "lieutenant": qcm(
            "Réponds aux questions de l'examen d'Émile, puis choisis la phrase de la fiche sur la lampe d'Edison.",
            [("Quelle est la principale source d'énergie au XIXe siècle ?", ["le vent", "le charbon", "le soleil", "le bois"], 1, "L'âge du charbon et de la vapeur."),
             ("Dans quel département se trouve Le Creusot ?", ["le Nord", "la Saône-et-Loire", "la Bretagne", "la Corse"], 1, "En Bourgogne."),
             ("Que fabrique l'usine du Creusot ?", ["des locomotives, des rails et des machines", "des robes", "des parfums", "des livres"], 0, "Et des pièces forgées au marteau-pilon."),
             ("Qui met au point une lampe à incandescence en 1879 ?", ["Thomas Edison", "James Watt", "François Bourdon", "Gustave Eiffel"], 0, "Un Américain.")],
            ["Le charbon fait la vapeur.", "Le Creusot est près de Montceau.", "Pour la justification : cherche « 1879 »."],
            J("Quelle phrase de la fiche parle de la lampe d'Edison ?", E_LAMPE, [E_ELEC, E_PETROLE, E_PILON], pos=3)),
        "second": qcm(
            "Émile pose des questions de réflexion. Réponds, puis choisis la phrase de la fiche qui décrit les énergies d'autrefois.",
            [("Pourquoi Le Creusot devient-il une grande ville industrielle ?", ["parce qu'il y a du charbon et du fer tout près", "parce qu'il est au bord de la mer", "parce que le roi y habite", "parce qu'il y fait chaud"], 0, "Le charbon et le minerai de fer sont proches."),
             ("Combien d'années séparent le brevet de Watt (1769) et le marteau-pilon (1840) ?", ["31 ans", "71 ans", "61 ans", "101 ans"], 1, "1840 - 1769 = 71."),
             ("Quel avantage a la machine à vapeur sur le moulin à eau ?", ["elle peut marcher partout, même loin d'une rivière", "elle ne consomme rien", "elle ne fait pas de bruit", "elle ne pollue pas"], 0, "Il lui faut seulement du charbon et de l'eau."),
             ("Quelle énergie remplace peu à peu la vapeur pour éclairer à la fin du siècle ?", ["l'électricité", "le vent", "la force des chevaux", "la bougie"], 0, "Produite par des dynamos.")],
            ["Le charbon de Montceau est tout près.", "Calcule 1840 moins 1769.", "Pour la justification : cherche « la force des bras »."],
            J("Quelle phrase de la fiche décrit les énergies utilisées avant l'industrie ?", E_AVANT, [E_CHARBON, E_REVOL, E_USAGES], pos=0)),
    }
    return d
