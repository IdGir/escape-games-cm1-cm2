"""Salle 1 « La station météo » : grades mousse, lieutenant, second (fiche : Météo ou climat ?)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "climat", "tests", "donnees"))
from fiches import *
from schemas import echelle

FICHE = "« Météo ou climat ? »"


def donnees(svg, bloc=None):
    d = {}
    d["e1-1"] = {
        "mousse": tri("Range chaque carte : parle-t-elle de la météo (le temps qu'il fait) ou du climat (en moyenne, sur de longues années) ?" + echelle(),
                      [("meteo", "La météo"), ("climat", "Le climat")],
                      [("Aujourd'hui, il fait beau.", "meteo"), ("Demain, il neigera.", "meteo"), ("En moyenne, juillet est le mois le plus chaud à Dijon.", "climat")],
                      ["Ouvre la fiche " + FICHE + ".", "Aujourd'hui, demain : c'est la météo.", "« En moyenne » : c'est le climat."]),
        "lieutenant": tri("Range chaque carte, puis choisis la phrase de la fiche qui définit le climat local." + echelle(),
                          [("meteo", "Météo : le temps qu'il fait ou qu'il a fait"), ("climat", "Climat : des moyennes sur de longues années")],
                          [("La semaine dernière, il a beaucoup plu.", "meteo"), ("Ce soir, le vent soufflera fort.", "meteo"), ("Ce printemps a été plus sec que d'habitude.", "meteo"),
                           ("Sur trente ans, il tombe en moyenne 743 mm de pluie par an à Dijon.", "climat"), ("En moyenne, il pleut beaucoup plus à Brest qu'à Dijon.", "climat"),
                           ("En moyenne, janvier est le mois le plus froid à Dijon.", "climat")],
                          ["Une semaine, une saison : c'est encore la météo.", "Cherche « en moyenne ».", "Pour la justification : cherche « nombreuses années »."],
                          J("Quelle phrase de la fiche définit le climat local ?", M_CLIMAT, [M_METEO, M_INSTRUMENTS, M_UNJOUR], pos=1)),
        "second": tri("Range chaque carte dans l'une des trois colonnes, puis choisis la phrase de la fiche qui explique comment savoir si le climat change." + echelle(),
                      [("meteo", "La météo"), ("climat", "Le climat"), ("changement", "Le changement climatique (des moyennes qui évoluent)")],
                      [("Hier, il a fait très chaud à Dijon.", "meteo"), ("L'hiver dernier a été très doux.", "meteo"),
                       ("Sur 1991-2020, juillet est en moyenne le mois le plus chaud à Dijon.", "climat"), ("En moyenne, l'été est très sec à Marignane.", "climat"),
                       ("La normale de température de la France 1991-2020 est plus chaude que celle de 1981-2010.", "changement"),
                       ("En France, la décennie 2016-2025 est plus chaude de 2,2 °C que le début du XXe siècle.", "changement")],
                      ["Un jour ou une saison : la météo.", "Une moyenne sur trente ans : le climat.", "Deux moyennes comparées dans le temps : le changement climatique."],
                      J("Quelle phrase de la fiche explique comment savoir si le climat change ?", M_UNJOUR, [M_TRENTE, M_MOYENNES, M_METEO], pos=2)),
    }
    d["e1-2"] = {
        "mousse": assoc("Relie chaque instrument à ce qu'il mesure.",
                        [("le thermomètre", "la température"), ("le pluviomètre", "la pluie"), ("l'anémomètre", "le vent")],
                        ["Ouvre la fiche " + FICHE + ".", "Thermo : la chaleur.", "Pluvio : la pluie."]),
        "lieutenant": assoc("Relie chaque instrument à ce qu'il mesure et à son unité, puis choisis la phrase de la fiche qui cite les instruments de la météo.",
                            [("le thermomètre", "la température, en degrés Celsius"), ("le pluviomètre", "les précipitations, en millimètres"), ("l'anémomètre", "la vitesse du vent, en km/h"),
                             ("la girouette", "la direction du vent"), ("le baromètre", "la pression de l'air")],
                            ["La girouette tourne avec le vent.", "Le baromètre : la pression.", "Pour la justification : cherche « instruments »."],
                            J("Quelle phrase de la fiche cite les instruments de la météo ?", M_INSTRUMENTS, [M_METEO, M_MOYENNES, M_CLIMAT], pos=0)),
        "second": assoc("Relie chaque mot du rapport à sa définition, puis choisis la phrase de la fiche qui dit comment on décrit un climat.",
                        [("la météo", "le temps qu'il fait pendant quelques heures ou quelques jours"), ("le climat local", "les conditions météorologiques d'une région pendant de nombreuses années"),
                         ("une normale climatique", "une moyenne calculée sur trente ans"), ("un climatogramme", "un graphique des températures et des précipitations moyennes de chaque mois"),
                         ("le changement climatique", "une évolution des moyennes sur plusieurs décennies")],
                        ["Normale : trente ans.", "Climatogramme : un graphique.", "Pour la justification : cherche « température moyenne et les précipitations moyennes »."],
                        J("Quelle phrase de la fiche dit comment on décrit un climat ?", M_MOYENNES, [M_PERIODE, M_INSTRUMENTS, M_METEO], pos=3)),
    }
    d["e1-3"] = {
        "mousse": code("Lis la note de Lucas, puis écris la première et la dernière année de la période." +
                       carnet("Note de Lucas :", "« Les normales d'aujourd'hui sont calculées de 1991 à 2020. »"),
                       [("Première année", "1991", 4), ("Dernière année", "2020", 4)],
                       ["Ouvre la fiche " + FICHE + ".", "Les deux années sont écrites dans la note.", "La première est la plus petite."]),
        "lieutenant": code("Lis la note de Lucas, calcule les deux nombres, puis choisis la phrase de la fiche qui dit sur combien d'années on décrit un climat." +
                           carnet("Note de Lucas :", "« Les normales d'aujourd'hui utilisent chaque année de 1991 à 2020. Les précédentes allaient de 1981 à 2010. »"),
                           [("Nombre d'années de 1991 à 2020", "30", 2), ("Décalage entre les deux périodes (en années)", "10", 2)],
                           ["2020 − 1991 + 1.", "Compare 1981 et 1991.", "Pour la justification : cherche « trente ans »."],
                           J("Quelle phrase de la fiche dit sur combien d'années on décrit un climat ?", M_TRENTE, [M_PERIODE, M_CLIMAT, M_UNJOUR], pos=1)),
        "second": code("Lis la note de Lucas, calcule, puis choisis la phrase de la fiche qui donne la période des normales actuelles." +
                       carnet("Note de Lucas :", "« Pour la France, la normale annuelle de température est passée de 12,55 °C (période 1981-2010) à 12,97 °C (période 1991-2020). »"),
                       [("Écart de température, en centièmes de degré", "42", 2), ("Nombre d'années communes aux deux périodes", "20", 2)],
                       ["12,97 − 12,55 = 0,42 °C : combien de centièmes ?", "Les deux périodes partagent les années de 1991 à 2010.", "Pour la justification : cherche « 1991 à 2020 »."],
                       J("Quelle phrase de la fiche donne la période des normales actuelles ?", M_PERIODE, [M_TRENTE, M_MOYENNES, M_INSTRUMENTS], pos=2)),
    }
    d["e1-4"] = {
        "lieutenant": qcm("Réponds au questionnaire de Lucas, puis choisis la phrase de la fiche qui définit la météo.",
                          [("Sur combien d'années calcule-t-on une normale climatique ?", ["1 an", "10 ans", "30 ans", "100 ans"], 2, "Règle suivie par Météo-France."),
                           ("Que mesure un anémomètre ?", ["la pluie", "la vitesse du vent", "la température", "la pression"], 1, "Ses coupelles tournent avec le vent."),
                           ("Quelle phrase parle du climat ?", ["il pleut ce matin", "il fait 3 °C dans la cour", "en moyenne, il pleut tous les mois à Dijon", "un orage arrive"], 2, "« En moyenne »."),
                           ("Quelle est la période des normales actuelles ?", ["1901-1930", "1961-1990", "1991-2020", "2021-2050"], 2, "Elles ont remplacé 1981-2010.")],
                          ["Trente ans.", "Anémo : le vent.", "Pour la justification : cherche « quelques heures ou quelques jours »."],
                          J("Quelle phrase de la fiche définit la météo ?", M_METEO, [M_CLIMAT, M_UNJOUR, M_PERIODE], pos=3)),
        "second": qcm("Lucas pose des questions de raisonnement. Réponds, puis choisis la phrase de la fiche qui dit qui calcule les normales et sur combien d'années.",
                      [("Un été très chaud prouve-t-il, à lui seul, le changement climatique ?", ["oui", "non : il faut comparer des moyennes sur des décennies", "oui, s'il bat un record", "non, car la chaleur ne se mesure pas"], 1, "Une saison, c'est la météo."),
                       ("Pourquoi Météo-France recalcule-t-il les normales tous les dix ans ?", ["parce que les instruments s'usent", "pour suivre un climat qui évolue", "pour changer d'unité", "parce que les villes changent de nom"], 1, "Les moyennes évoluent."),
                       ("Pour comparer le climat de deux villes, il faut…", ["des moyennes calculées sur la même période", "deux jours différents", "deux instruments différents", "une seule mesure"], 0, "Même période, mêmes mesures."),
                       ("Que montre un climatogramme ?", ["la météo de demain", "les températures et les précipitations moyennes de chaque mois", "la carte des nuages", "la vitesse du vent heure par heure"], 1, "Une courbe et des barres.")],
                      ["Une saison ne suffit pas.", "Le climat évolue : les moyennes aussi.", "Pour la justification : cherche « Météo-France »."],
                      J("Quelle phrase de la fiche dit qui calcule les normales et sur combien d'années ?", M_TRENTE, [M_PERIODE, M_MOYENNES, M_CLIMAT], pos=1)),
    }
    return d
