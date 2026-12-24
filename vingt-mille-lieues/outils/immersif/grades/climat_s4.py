"""Salle 4 « La salle des observations » : grades mousse, lieutenant, second (fiche : Quelques conséquences du changement climatique).
Toutes les valeurs sont sourcées et datées (A-VERIFIER.md) ; ton constructif, sans catastrophisme."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "climat", "tests", "donnees"))
from fiches import *

FICHE = "« Quelques conséquences du changement climatique »"


def donnees(svg, bloc=None):
    d = {}
    d["e4-1"] = {
        "mousse": intrus("Une seule fiche est fausse : trouve l'intrus.",
                         [("Il fait plus chaud qu'autrefois.", False), ("Les glaciers fondent.", False), ("Le niveau de la mer descend.", True)],
                         ["Ouvre la fiche " + FICHE + ".", "La glace fond quand il fait plus chaud.", "L'eau de la glace va vers la mer."]),
        "lieutenant": intrus("Une seule fiche est fausse : trouve l'intrus, puis choisis la phrase de la fiche qui compare la France et le monde.",
                             [("Dans le monde, 2016-2025 a été plus chaude de 1,26 °C que 1850-1900.", False), ("En France, le réchauffement est plus fort que la moyenne mondiale.", False),
                              ("Le niveau moyen des mers a monté d'environ 20 cm entre 1901 et 2018.", False), ("Le glacier d'Ossoue a perdu près de 50 m d'épaisseur entre 2001 et 2025.", False),
                              ("En France, il fait moins chaud qu'au début du XXe siècle.", True)],
                             ["2,2 °C en France, 1,26 °C dans le monde.", "Cherche la fiche qui dit le contraire des mesures.", "Pour la justification : cherche « France métropolitaine »."],
                             J("Quelle phrase de la fiche compare le réchauffement de la France à celui du monde ?", Q_FRANCE, [Q_MONDE, Q_CHALEUR, Q_MER], pos=1)),
        "second": intrus("Une seule fiche raisonne mal : trouve l'intrus, puis choisis la phrase de la fiche qui parle des marges d'incertitude.",
                         [("Une mesure scientifique est donnée avec une marge d'incertitude.", False), ("Toutes les mesures montrent le même réchauffement.", False),
                          ("Un été frais ne contredit pas le réchauffement mesuré sur des décennies.", False), ("L'eau de mer prend plus de place en se réchauffant.", False),
                          ("Une marge d'incertitude veut dire que les scientifiques ne savent rien.", True)],
                         ["Une marge d'incertitude dit de combien une mesure peut varier.", "Un été, c'est la météo.", "Pour la justification : cherche « marges »."],
                         J("Quelle phrase de la fiche parle des marges d'incertitude ?", Q_INCERTITUDE, [Q_MONDE, Q_VIVANT, Q_EAU], pos=2)),
    }
    d["e4-2"] = {
        "mousse": ordre("Remets les cartes dans l'ordre, de la cause à la conséquence.",
                        ["il fait plus chaud", "la glace fond", "la mer monte"],
                        ["Ouvre la fiche " + FICHE + ".", "Tout commence par la chaleur.", "La mer monte à la fin."]),
        "lieutenant": ordre("Remets la chaîne dans l'ordre, de la cause à la conséquence, puis choisis la phrase de la fiche qui parle des vendanges.",
                            ["les gaz à effet de serre augmentent dans l'air", "le climat se réchauffe", "le raisin mûrit plus tôt", "les vendanges commencent plus tôt"],
                            ["La cause : les gaz.", "Le raisin mûrit avant d'être récolté.", "Pour la justification : cherche « Beaune »."],
                            J("Quelle phrase de la fiche parle des vendanges ?", Q_VENDANGES, [Q_VIVANT, Q_CHALEUR, Q_EAU], pos=0)),
        "second": ordre("Range ces repères du plus ancien au plus récent, puis choisis la phrase de la fiche qui donne le record de chaleur de Dijon.",
                        ["1354 : début du registre des vendanges de Beaune", "1901 : début de la période de mesure du niveau des mers retenue par le GIEC",
                         "1988 : les vendanges de Beaune commencent à avancer nettement", "24 juillet 2019 : record de chaleur à Dijon, 39,5 °C",
                         "2025 : le glacier d'Ossoue a perdu près de 50 m d'épaisseur depuis 2001"],
                        ["Le Moyen Âge vient en premier.", "Compare 1988 et 2019.", "Pour la justification : cherche « 39,5 »."],
                        J("Quelle phrase de la fiche donne le record de chaleur de Dijon ?", Q_CHALEUR, [Q_GLACIERS, Q_MER, Q_FRANCE], pos=3)),
    }
    d["e4-3"] = {
        "mousse": code("Avant, les vendanges de Beaune commençaient en moyenne le 28 septembre. Depuis 1988, elles commencent en moyenne vers le 15 septembre. Combien de jours plus tôt ?",
                       [("Jours plus tôt", "13", 2)],
                       ["Ouvre la fiche " + FICHE + ".", "Pose 28 − 15.", "Le résultat est entre 10 et 15."]),
        "lieutenant": code("Lis la fiche d'observation, calcule, puis choisis la phrase de la fiche qui parle du niveau des mers." +
                           carnet("Fiche d'observation :", "« Le niveau moyen des mers a monté d'environ 20 centimètres entre 1901 et 2018 (GIEC, 2021). »"),
                           [("Nombre d'années de 1901 à 2018", "117", 3), ("Hausse en millimètres", "200", 3)],
                           ["2018 − 1901.", "1 cm = 10 mm.", "Pour la justification : cherche « 20 centimètres »."],
                           J("Quelle phrase de la fiche parle du niveau des mers ?", Q_MER, [Q_GLACIERS, Q_EAU, Q_MONDE], pos=2)),
        "second": code("Lis la fiche d'observation, calcule, puis choisis la phrase de la fiche qui parle des glaciers." +
                       carnet("Fiche d'observation :", "« Dans les Pyrénées, le glacier d'Ossoue a perdu près de 50 mètres d'épaisseur entre 2001 et 2025 (ministère de la Transition écologique). »"),
                       [("Nombre d'années de 2001 à 2025", "24", 2), ("Perte moyenne par an, en mètres, arrondie à l'unité", "2", 1)],
                       ["2025 − 2001.", "50 ÷ 24 : un peu plus de 2.", "Pour la justification : cherche « Ossoue »."],
                       J("Quelle phrase de la fiche parle des glaciers ?", Q_GLACIERS, [Q_MER, Q_INCERTITUDE, Q_VIVANT], pos=1)),
    }
    d["e4-4"] = {
        "lieutenant": tri("Range chaque observation dans la bonne colonne, puis choisis la phrase de la fiche qui parle des plantes et des animaux.",
                          [("chaleur", "Plus de chaleur"), ("eau", "L'eau et la glace"), ("vivant", "Le vivant")],
                          [("un record de 39,5 °C à Dijon en 2019", "chaleur"), ("des vagues de chaleur plus fréquentes", "chaleur"),
                           ("un glacier d'Ossoue beaucoup plus mince", "eau"), ("un niveau des mers en hausse", "eau"),
                           ("des vendanges plus précoces à Beaune", "vivant"), ("des plantes qui fleurissent plus tôt", "vivant")],
                          ["Le raisin et les fleurs sont vivants.", "La glace et la mer : l'eau.", "Pour la justification : cherche « migrent »."],
                          J("Quelle phrase de la fiche parle des plantes et des animaux ?", Q_VIVANT, [Q_VENDANGES, Q_EAU, Q_INCERTITUDE], pos=3)),
        "second": tri("Chloé apprend à repérer les fausses informations. Range chaque carte, puis choisis la phrase de la fiche qui explique pourquoi on peut faire confiance aux mesures.",
                      [("fait", "Un fait mesuré, daté et sourcé"), ("idee", "Une affirmation sans preuve")],
                      [("+1,26 °C dans le monde entre 1850-1900 et 2016-2025 (SDES, 2026)", "fait"), ("environ 20 cm de hausse du niveau des mers entre 1901 et 2018 (GIEC)", "fait"),
                       ("des vendanges 13 jours plus tôt depuis 1988 à Beaune (registre de Beaune)", "fait"), ("« Il a fait froid hier, donc le climat se refroidit. »", "idee"),
                       ("« Tous les glaciers vont disparaître la semaine prochaine. »", "idee"), ("« Le réchauffement est causé par la Lune. »", "idee")],
                      ["Un fait a une date et une source.", "Une journée ne dit rien du climat.", "Pour la justification : cherche « incertitude »."],
                      J("Quelle phrase de la fiche explique pourquoi on peut faire confiance aux mesures ?", Q_INCERTITUDE, [Q_MONDE, Q_MER, Q_FRANCE], pos=0)),
    }
    return d
