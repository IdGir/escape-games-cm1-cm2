"""Séance 14 « Le trajet de l'eau, de la source à la mer » : grades mousse, lieutenant, second (fiche : Le trajet de l'eau, de la source à la mer)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "mission-geo", "tests", "donnees"))
from fiches import *
import schemas as S

FICHE = "« Le trajet de l'eau, de la source à la mer »"


def cases(idx):
    return [{"libelle": f"Repère {i + 1}", "reponse": S.COURS_EAU[k][0]} for i, k in enumerate(idx)]


def donnees(svg, bloc=None):
    d = {}
    d["e14-1"] = {
        "mousse": ordre(
            "Remets ces trois étapes de la Seine dans l'ordre, du début jusqu'à la mer.",
            ["La source, où l'eau sort du sol", "La Seine à Paris", "L'embouchure face à la mer"],
            ["Ouvre la fiche " + FICHE + ".", "La source est tout au début.", "La mer est tout à la fin."]),
        "lieutenant": ordre(
            "Claire a mélangé les étapes générales d'un cours d'eau. Remets-les de la source jusqu'à la mer, puis choisis la phrase de la fiche qui donne ce trajet.",
            ["La source", "Le torrent", "Le ruisseau", "La rivière", "Le fleuve", "L'estuaire et la mer"],
            ["L'eau sort d'abord du sol à la source.", "Le ruisseau devient rivière, puis fleuve.", "Pour la justification : cherche « source, torrent, ruisseau »."],
            J("Quelle phrase de la fiche décrit le trajet complet de l'eau ?", T_TRAJET, [T_AMONT, T_DEBIT, T_MEANDRE], pos=1)),
        "second": {"type": "plan", "titre": "Vue d'ensemble d'un cours d'eau", "colonnes": 3, "cases": cases(range(9)),
                   "etiquettes": [S.COURS_EAU[i][0] for i in range(9)] + ["Un glacier"],
                   "consigne": "Place les neuf mots sur leurs repères (une étiquette est en trop), puis choisis la phrase de la fiche qui définit amont et aval." + S.cours_eau(range(9)),
                   "indices": ["« Un glacier » n'est pas demandé sur ce schéma.", "La confluence est le point où deux cours d'eau se rejoignent.", "Pour la justification : cherche « située vers la source »."],
                   "justification": J("Quelle phrase de la fiche définit amont et aval ?", T_AMONT, [T_TRAJET, T_AFFLUENT, T_EMBOUCHURE], pos=2)},
    }
    d["e14-2"] = {
        "mousse": assoc(
            "Relie chaque mot simple à son sens.",
            [("L'amont", "Vers la source"), ("L'aval", "Vers la mer"), ("Un méandre", "Une courbe de la rivière")],
            ["Ouvre la fiche " + FICHE + ".", "Amont = vers la montagne et la source.", "Un méandre tourne."]),
        "lieutenant": trous(
            "Complète les notes de terrain de Claire (un mot est en trop), puis choisis la phrase de la fiche qui définit affluent et confluence.",
            "L'eau descend de l'[[amont]] vers l'[[aval]]. Un [[affluent]] se jette dans un autre cours d'eau à une [[confluence]]. Une courbe du fleuve s'appelle un [[méandre]].",
            ["amont", "aval", "affluent", "confluence", "méandre", "delta"],
            ["On descend de l'amont vers l'aval.", "Deux cours d'eau se rejoignent à une confluence.", "Pour la justification : cherche « s'appelle une confluence »."],
            J("Quelle phrase de la fiche définit affluent et confluence ?", T_AFFLUENT, [T_MEANDRE, T_EMBOUCHURE, T_DEBIT], pos=0)),
        "second": assoc(
            "Relie chaque définition précise au bon mot du cours d'eau, puis choisis la phrase de la fiche qui définit méandre et berge.",
            [("Partie du cours d'eau vers la source", "l'amont"), ("Partie du cours d'eau vers l'embouchure", "l'aval"),
             ("Endroit où deux cours d'eau se rejoignent", "une confluence"), ("Courbe formée par un cours d'eau", "un méandre"),
             ("Bande de terre qui borde le cours d'eau", "la berge"), ("Embouchure ramifiée en plusieurs bras", "un delta")],
            ["La confluence est un point de rencontre.", "La berge borde le cours d'eau.", "Pour la justification : cherche « bande de terre »."],
            J("Quelle phrase de la fiche définit méandre et berge ?", T_MEANDRE, [T_AFFLUENT, T_AMONT, T_TRAJET], pos=3)),
    }
    d["e14-3"] = {
        "mousse": qcm(
            "Claire te pose deux questions sur la rivière.",
            [("Où l'eau d'une rivière sort-elle du sol ?", ["à la source", "à la mer", "sur un pont"], 0, "C'est le point de départ du cours d'eau."),
             ("Pourquoi un fleuve transporte-t-il plus d'eau en arrivant vers la mer ?", ["parce qu'il reçoit l'eau de ses affluents", "parce qu'il fait plus chaud", "parce qu'il y a des bateaux"], 0,
              "Les affluents lui apportent de l'eau.")],
            ["Ouvre la fiche " + FICHE + ".", "La source est le début du cours d'eau.", "Les affluents grossissent le fleuve."]),
        "lieutenant": {"type": "plan", "titre": "Vue d'ensemble d'un cours d'eau", "colonnes": 3, "cases": cases([0, 1, 3, 4, 5, 7]),
                       "etiquettes": [S.COURS_EAU[k][0] for k in (0, 1, 3, 4, 5, 7)],
                       "consigne": "Place ces six repères sur le schéma, puis choisis la phrase de la fiche qui décrit l'embouchure." + S.cours_eau([0, 1, 3, 4, 5, 7]),
                       "indices": ["Amont est tout en haut, près de la source.", "La confluence précède ou rejoint l'affluent.", "Pour la justification : cherche « estuaire simple ou un delta ramifié »."],
                       "justification": J("Quelle phrase de la fiche décrit l'embouchure ?", T_EMBOUCHURE, [T_TRAJET, T_AMONT, T_DEBIT], pos=1)},
        "second": qcm(
            "Réponds aux questions de Claire, puis choisis la phrase de la fiche sur le débit.",
            [("Pourquoi le débit augmente-t-il de l'amont vers l'aval ?", ["le fleuve reçoit l'eau de ses affluents", "la pente devient plus raide", "l'eau s'évapore moins", "le lit se rétrécit"], 0,
              "Chaque affluent apporte de l'eau supplémentaire."),
             ("Quelle différence y a-t-il entre un estuaire et un delta ?", ["un estuaire est une embouchure simple, un delta est ramifié", "un estuaire est en montagne, un delta en plaine", "un delta est toujours en eau douce", "il n'y a aucune différence"], 0,
              "La Seine a un estuaire, le Rhône un delta."),
             ("Comment appelle-t-on l'endroit où un affluent rejoint le cours d'eau principal ?", ["une confluence", "une berge", "un méandre", "une source"], 0,
              "C'est le point de rencontre de deux cours d'eau.")],
            ["Pense aux affluents.", "Un delta se divise en plusieurs bras.", "Pour la justification : cherche « le débit du fleuve augmente »."],
            J("Quelle phrase de la fiche explique l'augmentation du débit ?", T_DEBIT, [T_EMBOUCHURE, T_MEANDRE, T_TRAJET], pos=2)),
    }
    d["e14-4"] = {
        "lieutenant": vf(
            "Vérifie ces affirmations sur le cours d'eau, puis choisis la phrase de la fiche sur le débit.",
            [("L'amont se trouve vers la source.", True, "L'aval se trouve vers l'embouchure."),
             ("Un affluent est un cours d'eau qui se jette directement dans l'océan.", False, "Un affluent se jette dans un autre cours d'eau."),
             ("Le débit d'un fleuve augmente grâce à ses affluents.", True, "Chaque affluent apporte de l'eau."),
             ("Une embouchure peut être un estuaire ou un delta.", True, "Estuaire simple ou delta ramifié.")],
            ["Amont = vers la source.", "Un cours d'eau qui se jette dans la mer est un fleuve.", "Pour la justification : cherche « le débit du fleuve augmente »."],
            J("Quelle phrase de la fiche explique pourquoi le débit augmente ?", T_DEBIT, [T_AMONT, T_AFFLUENT, T_MEANDRE], pos=0)),
        "second": code(
            "Claire te teste sur trois repères numériques de la séance, puis choisis la phrase de la fiche sur le trajet complet.",
            [("Nombre de mots du vocabulaire du cours d'eau (indice cœur)", "10", 2),
             ("Nombre de formes d'embouchure citées dans la fiche (estuaire, delta)", "2", 1),
             ("Nombre d'étapes dans la chaîne source → … → mer de la fiche", "7", 1)],
            ["L'indice cœur vaut 10.", "Estuaire et delta : 2 formes.", "Compte : source, torrent, ruisseau, rivière, fleuve, estuaire, mer. Pour la justification : cherche « source, torrent »."],
            J("Quelle phrase de la fiche donne la chaîne complète de la source à la mer ?", T_TRAJET, [T_EMBOUCHURE, T_DEBIT, T_AFFLUENT], pos=1)),
    }
    return d
