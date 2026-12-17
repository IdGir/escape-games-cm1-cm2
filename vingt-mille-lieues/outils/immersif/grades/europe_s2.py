"""Salle 2 « La CECA » : grades mousse, lieutenant, second (fiche : La CECA : mettre en commun le charbon et l'acier)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "europe", "tests", "donnees"))
from fiches import *
from schemas import carte_six, PAYS

FICHE = "« La CECA : mettre en commun le charbon et l'acier »"


def _cases(n):
    return [{"libelle": f"Repère {i + 1}", "reponse": r} for i, r in enumerate(PAYS[:n])]


def donnees(svg, bloc=None):
    d = {}
    d["e2-1"] = {
        "mousse": {"type": "plan", "titre": "La carte des pays fondateurs", "colonnes": 2, "cases": _cases(4), "etiquettes": PAYS[:4],
                   "consigne": "Place chaque nom sur son repère." + carte_six(4),
                   "indices": ["Ouvre la fiche " + FICHE + ".", "La France est le grand pays à l'ouest.", "L'Italie a la forme d'une botte."]},
        "lieutenant": {"type": "plan", "titre": "La carte des six pays fondateurs", "colonnes": 2, "cases": _cases(6), "etiquettes": PAYS + ["l'Espagne", "le Royaume-Uni"],
                       "consigne": "Place chaque nom sur son repère (deux sont en trop), puis choisis la phrase de la fiche qui nomme les six pays fondateurs." + carte_six(6),
                       "indices": ["Les Pays-Bas sont tout au nord.", "Le Luxembourg est un tout petit pays.", "Pour la justification : cherche « Six pays »."],
                       "justification": J("Quelle phrase de la fiche nomme les six pays fondateurs ?", C_SIX, [C_CECA, C_CHARBON, C_VIGUEUR], pos=1)},
        "second": {"type": "plan", "titre": "La carte des six pays fondateurs", "colonnes": 2, "cases": _cases(6), "etiquettes": PAYS + ["l'Espagne", "le Royaume-Uni", "la Grèce"],
                   "consigne": "Place chaque nom sur son repère (trois sont en trop), puis choisis la phrase de la fiche qui explique pourquoi on met en commun le charbon et l'acier." + carte_six(6),
                   "indices": ["Seuls les six fondateurs sont numérotés.", "L'Espagne n'entre qu'en 1986.", "Pour la justification : cherche « guerre en secret »."],
                   "justification": J("Quelle phrase de la fiche explique pourquoi on met en commun le charbon et l'acier ?", C_COMMUN, [C_CHARBON, C_SUPRA, C_HAUTE], pos=2)},
    }
    d["e2-2"] = {
        "mousse": vf(
            "Pour chaque phrase, choisis vrai ou faux.",
            [("La CECA met en commun le charbon et l'acier.", True, "C'est le cœur du projet."), ("Six pays fondent la CECA.", True, "Dont la France et l'Italie."),
             ("La CECA a été créée avant la guerre.", False, "En 1951, après la guerre.")],
            ["Ouvre la fiche " + FICHE + ".", "La CECA naît après la guerre.", "Six pays la fondent."]),
        "lieutenant": vf(
            "Trie les phrases de Théo, puis choisis la phrase de la fiche qui date la création de la CECA.",
            [("Le traité de Paris crée la CECA le 18 avril 1951.", True, "Par les six pays fondateurs."),
             ("La CECA entre en vigueur le 23 juillet 1952.", True, "Après ratification."),
             ("La CECA est dirigée par un roi.", False, "Par une Haute Autorité."),
             ("La CECA dure pour toujours.", False, "Cinquante ans, jusqu'en 2002.")],
            ["Le traité de Paris date de 1951.", "Une organisation supranationale décide pour les pays.", "Pour la justification : cherche « 18 avril 1951 »."],
            J("Quelle phrase de la fiche date la création de la CECA ?", C_CECA, [C_SIX, C_VIGUEUR, C_FIN], pos=0)),
        "second": vf(
            "Vérifie ces affirmations d'un journaliste pressé, puis choisis la phrase de la fiche sur la nature de la CECA.",
            [("La CECA est la première organisation européenne supranationale.", True, "Ses décisions s'imposent aux États."),
             ("La CECA est dirigée par la Haute Autorité, présidée d'abord par Jean Monnet.", True, "Un Français."),
             ("La CECA a été créée par le traité de Rome.", False, "Par le traité de Paris, en 1951."),
             ("La CECA disparaît en 2002.", True, "Le traité était prévu pour cinquante ans.")],
            ["Le traité de Rome est plus tardif.", "Monnet préside la Haute Autorité.", "Pour la justification : cherche « supranationale »."],
            J("Quelle phrase de la fiche dit ce qu'est la CECA ?", C_SUPRA, [C_CECA, C_HAUTE, C_FIN], pos=3)),
    }
    d["e2-3"] = {
        "mousse": tri(
            "Range chaque carte : « Mis en commun » ou « Reste à chaque pays » ?",
            [("commun", "Mis en commun"), ("national", "Reste à chaque pays")],
            [("le charbon", "commun"), ("l'acier", "commun"), ("l'armée de chaque pays", "national")],
            ["Ouvre la fiche " + FICHE + ".", "Le charbon se met en commun.", "Chaque pays garde son armée."]),
        "lieutenant": tri(
            "Range chaque carte, puis choisis la phrase de la fiche qui présente les deux matériaux mis en commun.",
            [("commun", "Mis en commun"), ("national", "Reste à chaque pays")],
            [("le charbon", "commun"), ("le fer et l'acier", "commun"), ("les décisions sur le charbon et l'acier", "commun"),
             ("l'armée de chaque pays", "national"), ("les impôts de chaque pays", "national")],
            ["Les décisions communes portent sur l'acier.", "Les impôts restent nationaux.", "Pour la justification : cherche « armes »."],
            J("Quelle phrase de la fiche présente les deux matériaux mis en commun ?", C_CHARBON, [C_CECA, C_COMMUN, C_SIX], pos=1)),
        "second": tri(
            "Théo veut un panneau juste. Range chaque carte, puis choisis la phrase de la fiche qui date l'entrée en vigueur de la CECA.",
            [("commun", "Mis en commun"), ("national", "Reste à chaque pays")],
            [("le charbon", "commun"), ("l'acier", "commun"), ("les décisions sur le charbon et l'acier", "commun"),
             ("l'armée de chaque pays", "national"), ("les impôts de chaque pays", "national"), ("les routes et les écoles de chaque pays", "national")],
            ["Les routes restent nationales.", "Les décisions sur l'acier sont communes.", "Pour la justification : cherche « 23 juillet 1952 »."],
            J("Quelle phrase de la fiche date l'entrée en vigueur de la CECA ?", C_VIGUEUR, [C_CECA, C_SUPRA, C_HAUTE], pos=2)),
    }
    d["e2-4"] = {
        "lieutenant": intrus(
            "Trouve l'intruse dans la liste des pays, puis choisis la phrase de la fiche qui présente les six fondateurs.",
            [("la France", False), ("l'Allemagne de l'Ouest", False), ("l'Italie", False), ("la Belgique", False),
             ("les Pays-Bas", False), ("le Luxembourg", False), ("l'Espagne", True)],
            ["L'Espagne n'entre qu'en 1986.", "Les six fondateurs sont tous en Europe de l'Ouest.", "Pour la justification : cherche « Six pays »."],
            J("Quelle phrase de la fiche présente les six pays fondateurs ?", C_SIX, [C_CECA, C_CHARBON, C_COMMUN], pos=0)),
        "second": intrus(
            "Une carte s'est glissée dans la liste des six fondateurs. Trouve-la, puis choisis la phrase de la fiche qui explique ce que servaient à fabriquer le charbon et l'acier.",
            [("la France", False), ("l'Allemagne de l'Ouest", False), ("l'Italie", False), ("la Belgique", False),
             ("les Pays-Bas", False), ("le Luxembourg", False), ("l'Espagne", True)],
            ["Relis la carte de la salle.", "L'Espagne est entrée en 1986, pas en 1951.", "Pour la justification : cherche « armes »."],
            J("Quelle phrase de la fiche explique ce que servaient à fabriquer le charbon et l'acier ?", C_CHARBON, [C_COMMUN, C_SIX, C_VIGUEUR], pos=3)),
    }
    return d
