"""Séance 15 « Besoin en eau » : grades mousse, lieutenant, second (fiche : Les usages de l'eau douce en France)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "mission-geo", "tests", "donnees"))
from fiches import *
import schemas as S

FICHE = "« Les usages de l'eau douce en France »"


def cases(idx):
    return [{"libelle": f"Repère {i + 1}", "reponse": S.PAYSAGE_EAU[k][0]} for i, k in enumerate(idx)]


def donnees(svg, bloc=None):
    d = {}
    d["e15-1"] = {
        "mousse": qcm(
            "Regarde le graphique de Lucas et réponds à ses deux questions." + S.usages_eau(),
            [("Quel usage consomme le plus d'eau douce en France ?", ["l'usage agricole (48 %)", "l'usage industriel (6 %)", "l'usage domestique (24 %)"], 0, "Près de la moitié de l'eau sert à arroser les cultures."),
             ("Combien de litres d'eau un Français consomme-t-il en moyenne chaque jour ?", ["150 litres", "15 litres", "1 500 litres"], 0, "En moyenne 150 L par jour.")],
            ["Ouvre la fiche " + FICHE + ".", "Cherche la plus longue barre sur le graphique.", "La consommation moyenne est de 150 L par jour."]),
        "lieutenant": code(
            "Lis le graphique de l'agence de l'eau, relève trois pourcentages clés, puis choisis la phrase de la fiche qui donne la répartition." + S.usages_eau(),
            [("Part de l'usage agricole (en %)", "48", 2), ("Part de l'usage domestique (en %)", "24", 2), ("Part de l'usage industriel (en %)", "6", 1)],
            ["Lis les nombres au bout des barres.", "L'usage domestique représente environ un quart (24 %).", "Pour la justification : cherche « sert surtout à l'agriculture »."],
            J("Quelle phrase de la fiche donne les parts des quatre usages ?", U_PART, [U_CONSO, U_TRAJET, U_EPUREE], pos=2)),
        "second": code(
            "À l'agence de l'eau, Lucas te demande trois chiffres clés (consommation quotidienne et pourcentages), puis la phrase de la fiche sur la consommation d'un Français." + S.usages_eau(),
            [("Consommation moyenne quotidienne d'un Français (en L)", "150", 3), ("Part cumulée agricole + domestique (en %)", "72", 2), ("Part de l'usage énergétique (en %)", "22", 2)],
            ["48 + 24 = 72 %.", "Un Français consomme 150 L par jour en moyenne.", "Pour la justification : cherche « 150 litres d'eau par jour »."],
            J("Quelle phrase de la fiche donne la consommation moyenne d'un Français ?", U_CONSO, [U_PART, U_TRAJET, U_EPUREE], pos=0)),
    }
    d["e15-2"] = {
        "mousse": ordre(
            "Remets ces quatre étapes du trajet de l'eau dans l'ordre.",
            ["On prélève l'eau dans la rivière", "On la rend potable", "On la distribue dans les maisons", "On la nettoie à la station d'épuration"],
            ["Ouvre la fiche " + FICHE + ".", "On commence par prendre l'eau dans la nature.", "La station d'épuration vient après l'utilisation à la maison."]),
        "lieutenant": ordre(
            "Remets les sept étapes du trajet de l'eau consommée dans l'ordre, puis choisis la phrase de la fiche qui le résume.",
            ["Prélèvement dans la rivière ou la nappe", "Potabilisation", "Stockage dans le château d'eau", "Distribution aux habitations",
             "Collecte des eaux usées", "Nettoyage en station d'épuration", "Rejet de l'eau épurée dans le milieu naturel"],
            ["On prélève, on rend potable, on stocke, on distribue.", "Ensuite on collecte les eaux usées et on les nettoie.", "Pour la justification : cherche « stockée dans un château d'eau »."],
            J("Quelle phrase de la fiche résume le trajet de l'eau consommée ?", U_TRAJET, [U_PART, U_CONSO, U_EPUREE], pos=1)),
        "second": ordre(
            "Reconstitue le cycle complet de l'eau domestique, du milieu naturel jusqu'au rejet, puis choisis la phrase de la fiche qui le décrit.",
            ["Prélèvement dans la rivière ou la nappe", "Traitement à l'usine d'eau potable", "Stockage dans le château d'eau",
             "Distribution jusqu'au robinet", "Collecte des eaux usées", "Traitement en station d'épuration", "Rejet en aval dans le milieu naturel"],
            ["Potabilisation avant distribution, épuration avant rejet.", "Le château d'eau stocke l'eau déjà potable.", "Pour la justification : cherche « avant le rejet »."],
            J("Quelle phrase de la fiche décrit le trajet de l'eau consommée ?", U_TRAJET, [U_EPUREE, U_PART, U_CONSO], pos=3)),
    }
    d["e15-3"] = {
        "mousse": vf(
            "Vrai ou faux sur l'eau que nous utilisons chaque jour ?",
            [("L'eau prélevée dans la rivière est déjà potable.", False, "Il faut d'abord la potabiliser."),
             ("Les eaux usées sont nettoyées avant d'être rejetées.", True, "C'est le rôle de la station d'épuration."),
             ("On peut boire directement l'eau qui sort de la station d'épuration.", False, "L'eau épurée n'est pas potable.")],
            ["Ouvre la fiche " + FICHE + ".", "L'eau de la rivière doit être traitée avant d'être bue.", "Épurée ne veut pas dire potable."]),
        "lieutenant": {"type": "plan", "titre": "Les usages de l'eau dans le paysage", "colonnes": 2, "cases": cases(range(5)),
                       "etiquettes": [S.PAYSAGE_EAU[i][0] for i in range(5)],
                       "consigne": "Place les cinq usages de l'eau sur le paysage, puis choisis la phrase de la fiche sur la consommation d'un Français." + S.paysage_eau(range(5)),
                       "indices": ["Le barrage correspond à l'usage énergétique.", "Les champs correspondent à l'usage agricole.", "Pour la justification : cherche « 150 litres »."],
                       "justification": J("Quelle phrase de la fiche précise la consommation quotidienne d'un Français ?", U_CONSO, [U_PART, U_TRAJET, U_EPUREE], pos=1)},
        "second": vf(
            "Vérifie ces cinq affirmations sur le cycle de l'eau consommée, puis choisis la phrase de la fiche sur l'eau épurée.",
            [("L'eau est rejetée en aval de l'endroit où elle a été prélevée.", True, "Pour ne pas polluer le point de prélèvement."),
             ("L'eau consommée par les habitants sert en majorité à la boisson.", False, "La boisson ne représente que 1,5 L sur 150 L."),
             ("L'eau épurée est propre pour la nature, mais impropre à la consommation.", True, "Elle n'est pas potable."),
             ("L'usage domestique représente plus de la moitié de l'eau douce utilisée en France.", False, "Il représente 24 %, soit environ un quart."),
             ("L'eau qui arrive à la station d'épuration est déjà potable.", False, "Ce sont les eaux usées.")],
            ["Relis la différence entre eau potable et eau épurée.", "1,5 L sur 150 L, c'est très peu.", "Pour la justification : cherche « propre pour la nature »."],
            J("Quelle phrase de la fiche précise le statut de l'eau épurée ?", U_EPUREE, [U_TRAJET, U_PART, U_CONSO], pos=2)),
    }
    d["e15-4"] = {
        "lieutenant": vf(
            "Vérifie ces affirmations sur l'eau potable et l'assainissement, puis choisis la phrase de la fiche sur l'eau épurée.",
            [("L'eau rejetée en aval par la station d'épuration est potable.", False, "Elle est propre pour la nature, mais pas potable."),
             ("La boisson ne représente qu'une toute petite part des 150 L quotidiens.", True, "Seulement 1,5 L par jour."),
             ("L'eau prélevée dans une rivière doit être potabilisée avant distribution.", True, "Elle n'est pas potable au départ."),
             ("L'agriculture est le premier consommateur d'eau douce en France.", True, "48 % de l'eau douce.")],
            ["Ne confonds pas eau épurée et eau potable.", "1,5 L sur 150 L : 1 % seulement.", "Pour la justification : cherche « n'est pas potable »."],
            J("Quelle phrase de la fiche parle de l'eau rejetée par la station d'épuration ?", U_EPUREE, [U_TRAJET, U_CONSO, U_PART], pos=3)),
        "second": {"type": "plan", "titre": "Les usages de l'eau dans le paysage", "colonnes": 2, "cases": cases(range(5)),
                   "etiquettes": [S.PAYSAGE_EAU[i][0] for i in range(5)] + ["Usage maritime"],
                   "consigne": "Place les cinq usages de l'eau sur le paysage (une étiquette est en trop), puis choisis la phrase de la fiche qui donne leur répartition." + S.paysage_eau(range(5)),
                   "indices": ["« Usage maritime » est l'intrus : on étudie l'eau douce.", "Le barrage est l'usage énergétique.", "Pour la justification : cherche « 48 % »."],
                   "justification": J("Quelle phrase de la fiche donne la répartition des usages de l'eau douce ?", U_PART, [U_CONSO, U_TRAJET, U_EPUREE], pos=1)},
    }
    return d
