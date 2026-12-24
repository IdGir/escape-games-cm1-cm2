"""Salle 2 « La ferme de Margot » : grades mousse, lieutenant, second (fiche : Le climat de chez nous).
Données : fiches climatologiques Météo-France, statistiques 1991-2020 (Dijon-Longvic, Marignane, Brest-Guipavas)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "climat", "tests", "donnees"))
from fiches import *
from schemas import climatogramme, DIJON, MARIGNANE, BREST

FICHE = "« Le climat de chez nous »"
T_MOUSSE = tableau("Normales 1991-2020 (Météo-France)", ["", "Dijon", "Marignane (près de Marseille)"],
                   [["janvier", "2,7 °C", "7,7 °C"], ["juillet", "20,8 °C", "25,2 °C"], ["pluie de l'année", "743 mm", "532 mm"]])
T_LIEUT = tableau("Normales 1991-2020 (Météo-France)", ["", "Dijon", "Brest"],
                  [["janvier", "2,7 °C ; 56,8 mm", "7,1 °C ; 142,6 mm"], ["juillet", "20,8 °C ; 64,9 mm", "17,0 °C ; 70,7 mm"],
                   ["décembre", "3,4 °C ; 61,6 mm", "7,7 °C ; 154,6 mm"], ["année", "11,4 °C ; 743 mm", "11,7 °C ; 1 230 mm"]])
T_SECOND = tableau("Normales 1991-2020 (Météo-France)", ["", "Dijon", "Marignane", "Brest"],
                   [["janvier", "2,7 °C ; 56,8 mm", "7,7 °C ; 47,1 mm", "7,1 °C ; 142,6 mm"], ["juillet", "20,8 °C ; 64,9 mm", "25,2 °C ; 10,8 mm", "17,0 °C ; 70,7 mm"],
                    ["année", "11,4 °C ; 743 mm", "15,9 °C ; 532 mm", "11,7 °C ; 1 230 mm"]])


def donnees(svg, bloc=None):
    d = {}
    d["e2-1"] = {
        "mousse": qcm("Lis le climatogramme de Dijon, puis réponds." + climatogramme(DIJON),
                      [("Quel est le mois le plus chaud ?", ["janvier", "juillet", "octobre"], 1, "Le point carré le plus haut."),
                       ("Quel est le mois le plus froid ?", ["janvier", "juin", "août"], 0, "Le point carré le plus bas."),
                       ("Pleut-il en été à Dijon ?", ["oui", "non"], 0, "Juin, juillet et août ont des barres.")],
                      ["Ouvre la fiche " + FICHE + ".", "La courbe montre la température.", "Les barres montrent la pluie."]),
        "lieutenant": qcm("Margot compare avec sa cousine de Marignane, près de Marseille. Lis ce climatogramme, réponds, puis choisis la phrase de la fiche qui décrit ce climat." + climatogramme(MARIGNANE),
                          [("Quel est le mois le plus chaud à Marignane ?", ["juin", "juillet", "août", "septembre"], 1, "25,2 °C, juste devant août (24,9 °C)."),
                           ("Quel est le mois le plus sec ?", ["janvier", "mars", "juillet", "novembre"], 2, "10,8 mm."),
                           ("Quel est le mois le plus pluvieux ?", ["janvier", "avril", "septembre", "décembre"], 2, "82,0 mm."),
                           ("Quel est l'écart de température entre juillet et janvier ?", ["7,7 °C", "15,9 °C", "17,5 °C", "25,2 °C"], 2, "25,2 − 7,7 = 17,5.")],
                          ["Juillet et août sont très proches : lis les valeurs.", "Le plus sec : la barre la plus basse.", "Pour la justification : cherche « Marignane »."],
                          J("Quelle phrase de la fiche décrit le climat de Marignane ?", C_MARIGNANE, [C_BREST, C_DIJON, C_PLUIE], pos=2)),
        "second": qcm("Margot reçoit le climatogramme de Brest. Lis-le, réponds, puis choisis la phrase de la fiche qui décrit ce climat." + climatogramme(BREST),
                      [("Quelles saisons sont les plus pluvieuses à Brest ?", ["l'été", "l'automne et l'hiver", "le printemps", "aucune"], 1, "D'octobre à février."),
                       ("Quel est l'écart de température entre juillet et janvier ?", ["9,9 °C", "17,0 °C", "7,1 °C", "18,1 °C"], 0, "17,0 − 7,1 = 9,9."),
                       ("Combien de mois dépassent 100 mm de précipitations ?", ["2", "3", "5", "8"], 2, "Janvier, février, octobre, novembre, décembre."),
                       ("Par rapport à Dijon (743 mm par an), Brest reçoit…", ["environ 50 mm de moins", "autant", "environ 500 mm de plus", "environ 5 000 mm de plus"], 2, "1 230 − 743 = 487 mm.")],
                      ["Repère les barres qui dépassent la graduation 100.", "Soustrais janvier à juillet.", "Pour la justification : cherche « au bord de l'océan »."],
                      J("Quelle phrase de la fiche décrit le climat de Brest ?", C_BREST, [C_MARIGNANE, C_COMPARER, C_SAISONS], pos=1)),
    }
    d["e2-2"] = {
        "mousse": tri("Range chaque carte sous le bon lieu, à l'aide du tableau." + T_MOUSSE,
                      [("dijon", "Dijon"), ("marignane", "Marignane")],
                      [("l'hiver le plus froid", "dijon"), ("l'été le plus chaud", "marignane"), ("le plus de pluie dans l'année", "dijon")],
                      ["Ouvre la fiche " + FICHE + ".", "Compare janvier : le plus petit nombre est le plus froid.", "Compare la pluie de l'année."]),
        "lieutenant": tri("Range chaque carte sous le bon lieu, à l'aide du tableau, puis choisis la phrase de la fiche qui décrit les saisons à Dijon." + T_LIEUT,
                          [("dijon", "Dijon"), ("brest", "Brest")],
                          [("le mois de janvier le plus froid : 2,7 °C", "dijon"), ("le mois de juillet le plus chaud : 20,8 °C", "dijon"), ("le plus grand écart entre janvier et juillet", "dijon"),
                           ("le plus de pluie dans l'année : 1 230 mm", "brest"), ("un hiver doux : 7,1 °C en janvier", "brest"), ("un mois de décembre très pluvieux : 154,6 mm", "brest")],
                          ["Calcule juillet − janvier pour chaque lieu.", "Brest est au bord de l'océan.", "Pour la justification : cherche « l'hiver est frais »."],
                          J("Quelle phrase de la fiche décrit les saisons à Dijon ?", C_SAISONS, [C_DIJON, C_PLUIE, C_BREST], pos=0)),
        "second": tri("Range chaque description sous le bon lieu, à l'aide du tableau, puis choisis la phrase de la fiche qui dit comment comparer deux climats." + T_SECOND,
                      [("dijon", "Dijon"), ("marignane", "Marignane"), ("brest", "Brest")],
                      [("hiver frais, été chaud et de la pluie tous les mois", "dijon"), ("une moyenne de l'année proche de celle de Brest, mais un été bien plus chaud", "dijon"),
                       ("un été chaud et très sec", "marignane"), ("la plus haute température moyenne de l'année", "marignane"),
                       ("le plus de pluie, surtout en automne et en hiver", "brest"), ("le plus petit écart entre janvier et juillet", "brest")],
                      ["11,4 °C et 11,7 °C : deux moyennes proches.", "Calcule juillet − janvier pour les trois lieux.", "Pour la justification : cherche « même période »."],
                      J("Quelle phrase de la fiche dit comment comparer deux climats ?", C_COMPARER, [C_CLIMATOGRAMME, C_DIJON, C_MARIGNANE], pos=3)),
    }
    d["e2-3"] = {
        "mousse": code("À Dijon, juillet a environ 21 °C de moyenne et janvier environ 3 °C. Calcule l'écart en degrés.",
                       [("Écart (en °C)", "18", 2)],
                       ["Ouvre la fiche " + FICHE + ".", "Pose 21 − 3.", "Le résultat est entre 15 et 20."]),
        "lieutenant": code("Margot additionne la pluie des trois mois d'été (juin, juillet, août), valeurs arrondies au millimètre. Calcule pour Dijon et pour Marignane, puis choisis la phrase de la fiche qui parle de la pluie à Dijon." +
                           carnet("Pluie moyenne (mm, arrondie) :", "Dijon : juin 66, juillet 65, août 62. Marignane : juin 28, juillet 11, août 26."),
                           [("Été à Dijon (mm)", "193", 3), ("Été à Marignane (mm)", "65", 2)],
                           ["66 + 65 + 62.", "28 + 11 + 26.", "Pour la justification : cherche « tous les mois »."],
                           J("Quelle phrase de la fiche parle de la pluie à Dijon ?", C_PLUIE, [C_SAISONS, C_DIJON, C_COMPARER], pos=1)),
        "second": code("Margot compare les moyennes de l'année. Calcule, puis choisis la phrase de la fiche qui donne la température et la pluie de l'année à Dijon." +
                       carnet("Moyennes de l'année (Météo-France, 1991-2020) :", "Dijon : 11,4 °C et 743 mm. Marignane : 15,9 °C et 532 mm. Brest : 11,7 °C et 1 230 mm."),
                       [("Écart de température Marignane − Dijon, en dixièmes de degré", "45", 2), ("Pluie de Brest divisée par celle de Marignane, arrondie à l'unité", "2", 1)],
                       ["15,9 − 11,4 = 4,5 °C : combien de dixièmes ?", "1 230 ÷ 532 : entre 2 et 3, plus près de 2.", "Pour la justification : cherche « 11,4 »."],
                       J("Quelle phrase de la fiche donne la température et la pluie de l'année à Dijon ?", C_DIJON, [C_MARIGNANE, C_SAISONS, C_CLIMATOGRAMME], pos=0)),
    }
    d["e2-4"] = {
        "lieutenant": vf("Pour chaque phrase, choisis vrai ou faux, à l'aide du tableau, puis choisis la phrase de la fiche qui dit ce que montre un climatogramme." + T_SECOND,
                         [("À Marignane, juillet est le mois le plus sec.", True, "10,8 mm."), ("En janvier, il fait plus froid à Brest qu'à Dijon.", False, "7,1 °C à Brest, 2,7 °C à Dijon."),
                          ("Dijon et Brest ont presque la même température moyenne de l'année.", True, "11,4 °C et 11,7 °C."), ("Il pleut plus à Marignane qu'à Dijon.", False, "532 mm contre 743 mm."),
                          ("À Dijon, juillet est plus chaud qu'à Brest.", True, "20,8 °C contre 17,0 °C.")],
                         ["Compare les nombres ligne par ligne.", "Le plus petit nombre en °C : le plus froid.", "Pour la justification : cherche « une courbe et des barres »."],
                         J("Quelle phrase de la fiche dit ce que montre un climatogramme ?", C_CLIMATOGRAMME, [C_COMPARER, C_DIJON, C_PLUIE], pos=2)),
        "second": vf("Pour chaque phrase, choisis vrai ou faux, puis choisis la phrase de la fiche qui décrit les saisons à Dijon." + T_SECOND,
                     [("Comparer la normale de Dijon avec une mesure d'hier à Brest est une bonne méthode.", False, "Il faut comparer des moyennes de la même période."),
                      ("À Marignane, il tombe plus de pluie en septembre (82,0 mm) qu'en juillet.", True, "10,8 mm en juillet."),
                      ("À Brest, l'été est plus frais qu'à Dijon et l'hiver plus doux.", True, "17,0 °C contre 20,8 °C en juillet ; 7,1 °C contre 2,7 °C en janvier."),
                      ("Marignane a la plus petite différence entre janvier et juillet.", False, "C'est Brest : 9,9 °C."),
                      ("À Dijon, l'écart entre novembre (77,6 mm) et février (42,9 mm) est de 34,7 mm.", True, "77,6 − 42,9 = 34,7.")],
                     ["Météo d'un jour et moyenne : deux choses différentes.", "Calcule les écarts janvier-juillet.", "Pour la justification : cherche « 2,7 °C »."],
                     J("Quelle phrase de la fiche décrit les saisons à Dijon ?", C_SAISONS, [C_PLUIE, C_BREST, C_MARIGNANE], pos=3)),
    }
    return d
