"""Salle 3 « La galerie des illusions » : grades mousse, lieutenant, second (fiche : Illusions : le cerveau interprète)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "cerveau", "tests", "donnees"))
from fiches import *
from schemas import muller

FICHE = "« Illusions : le cerveau interprète »"


def donnees(svg, bloc=None):
    d = {}
    d["e3-1"] = {
        "mousse": code("Mesure le trait A avec la règle dessinée dessous et écris sa longueur en centimètres." + muller(4, 4),
                       [("Trait A (en cm)", "4", 1)],
                       ["Ouvre la fiche " + FICHE + ".", "Commence au zéro de la règle.", "Ne compte pas les petites flèches."]),
        "lieutenant": code("Mesure les deux traits, écris leurs longueurs en centimètres, puis choisis la phrase de la fiche qui dit comment vérifier une illusion." + muller(7, 7),
                           [("Trait A (en cm)", "7", 1), ("Trait B (en cm)", "7", 1)],
                           ["Mesure du début à la fin du trait.", "Les deux commencent au même endroit.", "Pour la justification : cherche « avec une règle »."],
                           J("Quelle phrase de la fiche dit comment vérifier une illusion ?", I_MESURE, [I_ILLUSION, I_TOUS, I_INTERPRETE], pos=1)),
        "second": code("Cette fois, Malik a peut-être triché ! Mesure les deux traits, écris leurs longueurs, puis la différence en centimètres. Choisis ensuite la phrase de la fiche qui définit une illusion." + muller(5, 6),
                       [("Trait A (en cm)", "5", 1), ("Trait B (en cm)", "6", 1), ("Différence (en cm)", "1", 1)],
                       ["Le trait A paraît long, mais mesure-le vraiment.", "Différence : le plus long moins le plus court.", "Pour la justification : cherche « réalité que l'on peut mesurer »."],
                       J("Quelle phrase de la fiche définit une illusion ?", I_ILLUSION, [I_MESURE, I_INTERPRETE, I_AMBIGUE], pos=2)),
    }
    d["e3-2"] = {
        "mousse": tri("Range chaque carte : est-ce une illusion, ou une mesure ?", [("illusion", "Une illusion"), ("mesure", "Une mesure")],
                      [("deux traits égaux paraissent inégaux", "illusion"), ("la règle indique 4 cm", "mesure"), ("au cinéma, des images fixes semblent bouger", "illusion")],
                      ["Ouvre la fiche " + FICHE + ".", "La règle mesure.", "Au cinéma, les images sont fixes."]),
        "lieutenant": tri("Range chaque carte, puis choisis la phrase de la fiche qui explique l'illusion du cinéma.",
                          [("illusion", "Une illusion (le cerveau est trompé)"), ("mesure", "Une mesure (la réalité)")],
                          [("deux traits égaux paraissent inégaux", "illusion"), ("des images fixes semblent bouger au cinéma", "illusion"), ("l'eau tiède paraît chaude à une main et froide à l'autre", "illusion"),
                           ("la règle indique 7 cm", "mesure"), ("le thermomètre indique 25 degrés", "mesure")],
                          ["Les instruments mesurent.", "L'eau tiède trompe le toucher.", "Pour la justification : cherche « défilent vite »."],
                          J("Quelle phrase de la fiche explique l'illusion du cinéma ?", I_CINEMA, [I_ILLUSION, I_TIEDE, I_AMBIGUE], pos=0)),
        "second": tri("Range chaque carte selon le sens trompé, puis choisis la phrase de la fiche qui décrit l'expérience de l'eau tiède.",
                      [("vue", "La vue est trompée"), ("toucher", "Le toucher est trompé")],
                      [("deux traits égaux paraissent inégaux", "vue"), ("une figure ambiguë montre tantôt un vase, tantôt deux visages", "vue"), ("des images fixes semblent bouger", "vue"),
                       ("l'eau tiède paraît chaude à une main", "toucher"), ("l'eau tiède paraît froide à l'autre main", "toucher")],
                      ["Les images trompent la vue.", "L'eau se sent avec la peau.", "Pour la justification : cherche « eau tiède »."],
                      J("Quelle phrase de la fiche décrit l'expérience de l'eau tiède ?", I_TIEDE, [I_CINEMA, I_TOUS, I_INTERPRETE], pos=3)),
    }
    d["e3-3"] = {
        "mousse": intrus("Une carte est fausse. Trouve l'intrus.",
                         [("Le cerveau interprète ce que voient les yeux.", False), ("Une règle permet de vérifier.", False), ("Les illusions ne trompent personne.", True)],
                         ["Ouvre la fiche " + FICHE + ".", "Tout le monde se fait avoir.", "Cherche la carte qui dit le contraire."]),
        "lieutenant": intrus("Trouve la carte fausse, puis choisis la phrase de la fiche qui explique pourquoi on ne remarque pas la tache aveugle.",
                             [("Chaque œil a une tache aveugle, sans récepteurs.", False), ("La tache aveugle se trouve là où le nerf optique quitte l'œil.", False),
                              ("Le cerveau complète l'image avec ce qui l'entoure.", False), ("À cause de la tache aveugle, on voit toujours un trou noir.", True)],
                             ["La tache aveugle n'a pas de récepteurs.", "On ne la remarque pas.", "Pour la justification : cherche « complète l'image »."],
                             J("Quelle phrase de la fiche explique pourquoi on ne remarque pas la tache aveugle ?", I_COMPLETE, [I_TACHE, I_INTERPRETE, I_AMBIGUE], pos=1)),
        "second": intrus("Trouve la carte fausse, puis choisis la phrase de la fiche qui dit que les illusions ne viennent pas d'un défaut des yeux.",
                         [("Une figure ambiguë peut être vue de deux façons.", False), ("Le cerveau voit une seule interprétation à la fois.", False),
                          ("Les illusions trompent aussi les personnes qui voient très bien.", False), ("Le cerveau interprète les messages que les yeux lui envoient.", False),
                          ("Les illusions prouvent que nos yeux sont abîmés.", True)],
                         ["Toutes les cartes sauf une parlent du cerveau.", "Tout le monde est trompé.", "Pour la justification : cherche « défaut des yeux »."],
                         J("Quelle phrase de la fiche dit que les illusions ne viennent pas d'un défaut des yeux ?", I_TOUS, [I_INTERPRETE, I_ILLUSION, I_AMBIGUE], pos=2)),
    }
    d["e3-4"] = {
        "lieutenant": qcm("Réponds aux questions de Malik, puis choisis la phrase de la fiche qui dit que le cerveau interprète.",
                          [("Qu'est-ce qu'une illusion ?", ["une perception différente de la réalité mesurée", "une maladie des yeux", "un tour truqué", "un rêve"], 0, "Elle trompe tout le monde."),
                           ("Qui « fabrique » ce que l'on perçoit ?", ["l'œil tout seul", "le cerveau, qui interprète", "la lumière", "la règle"], 1, "L'œil capte, le cerveau interprète."),
                           ("Pourquoi ne voit-on pas sa tache aveugle ?", ["elle est minuscule", "le cerveau complète l'image", "on ferme les yeux", "elle n'existe pas"], 1, "Avec ce qui l'entoure."),
                           ("Comment vérifier si deux traits ont la même longueur ?", ["les regarder longtemps", "les mesurer avec une règle", "demander à un ami", "fermer un œil"], 1, "La mesure dit la réalité.")],
                          ["L'illusion vient du cerveau.", "La règle donne la réalité.", "Pour la justification : cherche « ne se contente pas »."],
                          J("Quelle phrase de la fiche dit que le cerveau interprète ?", I_INTERPRETE, [I_ILLUSION, I_TOUS, I_MESURE], pos=0)),
        "second": qcm("Malik pose des questions de réflexion. Réponds, puis choisis la phrase de la fiche qui situe la tache aveugle.",
                      [("Malik mesure 5 cm et 6 cm, alors que les traits paraissaient égaux. Que conclure ?", ["la règle est fausse", "la perception peut tromper : seule la mesure est fiable", "les traits ont changé", "il faut mesurer avec les doigts"], 1, "On vérifie par la mesure."),
                       ("Pourquoi deux élèves peuvent-ils voir la même figure ambiguë de deux façons ?", ["parce que chaque cerveau interprète", "parce que l'un a de mauvais yeux", "parce que la figure bouge", "parce qu'il fait noir"], 0, "Une seule interprétation à la fois."),
                       ("Où se trouve la tache aveugle ?", ["au centre de l'iris", "là où le nerf optique quitte l'œil", "sur la paupière", "dans le cerveau"], 1, "Il n'y a pas de récepteurs à cet endroit."),
                       ("Après l'eau chaude et l'eau froide, l'eau tiède paraît différente à chaque main. Quel sens est trompé ?", ["la vue", "l'ouïe", "le toucher", "le goût"], 2, "Les illusions touchent tous les sens.")],
                      ["La mesure est fiable.", "Chaque cerveau interprète.", "Pour la justification : cherche « nerf optique »."],
                      J("Quelle phrase de la fiche situe la tache aveugle ?", I_TACHE, [I_COMPLETE, I_AMBIGUE, I_TOUS], pos=3)),
    }
    return d
