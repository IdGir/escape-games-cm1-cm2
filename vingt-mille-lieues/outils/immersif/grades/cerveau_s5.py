"""Salle 5 « La salle des souvenirs » : grades mousse, lieutenant, second (fiche : Mémoriser : des stratégies pour retenir)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "cerveau", "tests", "donnees"))
from fiches import *

FICHE = "« Mémoriser : des stratégies pour retenir »"


def donnees(svg, bloc=None):
    d = {}
    d["e5-1"] = {
        "mousse": ordre("Remets dans l'ordre la méthode de Tom pour apprendre une leçon.",
                        [("je fais attention", "1"), ("je me récite la leçon sans regarder", "2"), ("je la révise un autre jour", "3")],
                        ["Ouvre la fiche " + FICHE + ".", "D'abord, faire attention.", "Réviser un autre jour, c'est la fin."]),
        "lieutenant": ordre("Remets les étapes dans l'ordre, puis choisis la phrase de la fiche qui dit ce qu'il faut faire en premier pour mémoriser.",
                            [("je fais attention à la leçon, sans écran à côté", "en classe"), ("je regroupe et j'associe les idées", "en classe"), ("je me teste en cachant la leçon", "le soir"),
                             ("je dors : mon cerveau consolide", "la nuit"), ("je me teste de nouveau quelques jours plus tard", "plus tard")],
                            ["L'attention vient d'abord.", "La nuit, le cerveau consolide.", "Pour la justification : cherche « d'abord faire attention »."],
                            J("Quelle phrase de la fiche dit ce qu'il faut faire en premier pour mémoriser ?", M_ATTENTION, [M_TESTER, M_ESPACER, M_SOMMEIL], pos=1)),
        "second": ordre("Remets dans l'ordre le planning de révision de Tom pour une évaluation dans une semaine, puis choisis la phrase de la fiche qui justifie d'espacer les révisions.",
                        [("lundi : j'écoute la leçon en classe avec attention", "jour 1"), ("lundi soir : je me teste une première fois", "jour 1"), ("mercredi : je me teste de nouveau", "jour 3"),
                         ("samedi : je me teste encore, sans regarder", "jour 6"), ("lundi suivant : l'évaluation", "jour 8")],
                        ["La leçon vient d'abord.", "Les tests sont espacés de quelques jours.", "Pour la justification : cherche « espaçant »."],
                        J("Quelle phrase de la fiche justifie d'espacer les révisions ?", M_ESPACER, [M_TESTER, M_REGROUPER, M_OUBLI], pos=2)),
    }
    d["e5-2"] = {
        "mousse": assoc("Relie chaque astuce à son exemple.",
                        [("faire des paquets", "06 12 34 au lieu de 0 6 1 2 3 4"), ("relier à une image", "le mot « crâne » et un casque"), ("se tester", "réciter sans regarder")],
                        ["Ouvre la fiche " + FICHE + ".", "Des paquets de deux chiffres.", "Se tester : cacher la leçon."]),
        "lieutenant": assoc("Relie chaque stratégie à son exemple, puis choisis la phrase de la fiche qui dit pourquoi se tester.",
                            [("regrouper", "retenir un numéro en paquets de deux chiffres"), ("associer", "inventer une petite histoire avec les mots"), ("se tester", "cacher la leçon et la retrouver"),
                             ("espacer", "réviser lundi, mercredi, puis la semaine suivante"), ("dormir", "laisser le cerveau consolider la nuit")],
                            ["Espacer : plusieurs jours différents.", "Associer : une histoire, une image.", "Pour la justification : cherche « plus efficace que relire »."],
                            J("Quelle phrase de la fiche dit pourquoi se tester ?", M_TESTER, [M_ASSOCIER, M_REGROUPER, M_ATTENTION], pos=0)),
        "second": assoc("Relie chaque situation à la mémoire qu'elle utilise ou à la stratégie qu'elle montre, puis choisis la phrase de la fiche qui définit la mémoire à court terme.",
                        [("retenir un code le temps de le taper", "la mémoire à court terme"), ("se souvenir de ses vacances de l'an dernier", "la mémoire à long terme"),
                         ("apprendre l'ordre des planètes avec une phrase drôle", "associer"), ("bien dormir la veille d'une évaluation", "consolider")],
                        ["Court terme : quelques instants.", "Long terme : des années.", "Pour la justification : cherche « quelques instants »."],
                        J("Quelle phrase de la fiche définit la mémoire à court terme ?", M_COURT, [M_LONG, M_ATTENTION, M_OUBLI], pos=3)),
    }
    d["e5-3"] = {
        "mousse": code("Écris la première lettre des mots-clés des salles 1, 2 et 3, dans l'ordre. Ouvre ton carnet si ta mémoire hésite.",
                       [("Premières lettres", "OSI", 3)],
                       ["Ouvre la fiche " + FICHE + ".", "Salle 1 : ORGANE.", "Salle 2 : SENS ; salle 3 : ILLUSION."]),
        "lieutenant": code("Écris, de mémoire, la première lettre des cinq mots-clés gagnés, dans l'ordre des salles, puis choisis la phrase de la fiche qui dit que regrouper aide à retenir.",
                           [("Premières lettres", "OSIAM", 5)],
                           ["Essaie d'abord sans regarder ton carnet.", "ORGANE, SENS, ILLUSION…", "Pour la justification : cherche « regrouper »."],
                           J("Quelle phrase de la fiche dit que regrouper aide à retenir ?", M_REGROUPER, [M_ASSOCIER, M_TESTER, M_COURT], pos=1)),
        "second": code("Écris, de mémoire, les premières lettres puis les dernières lettres des cinq mots-clés, dans l'ordre des salles (sans accent), puis choisis la phrase de la fiche sur l'oubli.",
                       [("Premières lettres", "OSIAM", 5), ("Dernières lettres", "ESNNE", 5)],
                       ["ORGANE, SENS, ILLUSION, ATTENTION, MÉMOIRE.", "Dernières lettres : E, S, N…", "Pour la justification : cherche « oublier est normal »."],
                       J("Quelle phrase de la fiche parle de l'oubli ?", M_OUBLI, [M_LONG, M_SOMMEIL, M_ESPACER], pos=2)),
    }
    d["e5-4"] = {
        "lieutenant": qcm("Réponds aux dernières questions de Tom, puis choisis la phrase de la fiche sur le rôle du sommeil.",
                          [("Quelle mémoire garde un numéro le temps de le composer ?", ["la mémoire à court terme", "la mémoire à long terme", "aucune", "le cervelet"], 0, "Quelques instants."),
                           ("Quelle méthode est la plus efficace ?", ["relire dix fois de suite", "se tester sans regarder, plusieurs jours", "lire une fois très vite", "recopier sans réfléchir"], 1, "Se tester et espacer."),
                           ("Que fait le cerveau pendant le sommeil ?", ["il s'arrête", "il consolide ce que l'on a appris", "il efface tout", "il grandit"], 1, "Bien dormir aide à apprendre."),
                           ("Que penser de l'oubli ?", ["c'est grave", "c'est normal : on revient sur l'information", "il faut tout réapprendre", "c'est la faute des yeux"], 1, "Revenir sur l'information.")],
                          ["Court terme : quelques instants.", "La nuit consolide.", "Pour la justification : cherche « sommeil »."],
                          J("Quelle phrase de la fiche parle du rôle du sommeil ?", M_SOMMEIL, [M_LONG, M_OUBLI, M_ESPACER], pos=0)),
        "second": qcm("Tom pose des questions de réflexion. Réponds, puis choisis la phrase de la fiche qui définit la mémoire à long terme.",
                      [("Sami relit sa leçon dix fois la veille au soir, puis se couche très tard. Quel conseil lui donner ?", ["relire encore plus", "se tester plusieurs jours avant et bien dormir", "ne plus réviser", "réviser pendant l'évaluation"], 1, "Se tester, espacer, dormir."),
                       ("Pourquoi les mots-clés du jeu se retiennent-ils bien ?", ["parce qu'ils sont associés à des salles et des expériences", "parce qu'ils sont en majuscules", "parce qu'ils sont courts", "par hasard"], 0, "Associer aide à retenir."),
                       ("Retenir 0 6 1 2 3 4 est plus facile en…", ["six chiffres séparés", "trois paquets de deux : 06 12 34", "un seul nombre lu à l'envers", "lettres"], 1, "Regrouper."),
                       ("Pourquoi faut-il d'abord faire attention ?", ["sans attention, l'information n'entre pas en mémoire", "pour faire plaisir à l'enseignant", "pour aller plus vite", "ce n'est pas utile"], 0, "Attention puis mémoire.")],
                      ["Se tester et dormir.", "Associer à des expériences.", "Pour la justification : cherche « pendant des années »."],
                      J("Quelle phrase de la fiche définit la mémoire à long terme ?", M_LONG, [M_COURT, M_SOMMEIL, M_ASSOCIER], pos=1)),
    }
    return d
