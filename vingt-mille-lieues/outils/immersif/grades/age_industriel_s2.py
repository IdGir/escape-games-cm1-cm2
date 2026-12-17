"""Salle 2 « La mine de Montceau » : grades mousse, lieutenant, second (fiche : Le travail à la mine)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "age-industriel", "tests", "donnees"))
from fiches import *
from schemas import mine, MINE

FICHE = "« Le travail à la mine »"


def _cases(n):
    return [{"libelle": f"Repère {i + 1}", "reponse": r} for i, r in enumerate(MINE[:n])]


def donnees(svg, bloc=None):
    d = {}
    d["e2-1"] = {
        "mousse": {"type": "plan", "titre": "La coupe de la mine", "colonnes": 3, "cases": _cases(3), "etiquettes": MINE[:3],
                   "consigne": "Place chaque nom sur son repère." + mine(3),
                   "indices": ["Ouvre la fiche " + FICHE + ".", "Le chevalement est la tour au-dessus du puits.", "La galerie est le long couloir du fond."]},
        "lieutenant": {"type": "plan", "titre": "La coupe de la mine", "colonnes": 2, "cases": _cases(5), "etiquettes": MINE + ["le haut fourneau", "la filature"],
                       "consigne": "Place chaque nom sur son repère (deux sont en trop), puis choisis la phrase de la fiche qui explique le rôle du chevalement." + mine(5),
                       "indices": ["La taille est au bout de la galerie, dans la couche noire.", "L'écurie est sous terre.", "Pour la justification : cherche « chevalement »."],
                       "justification": J("Quelle phrase de la fiche explique le rôle du chevalement ?", M_CHEVALEMENT, [M_HOUILLE, M_TAILLE, M_CHEVAUX], pos=1)},
        "second": {"type": "plan", "titre": "La coupe de la mine", "colonnes": 2, "cases": _cases(5), "etiquettes": MINE + ["le haut fourneau", "la filature", "la gare"],
                   "consigne": "Place chaque nom sur son repère (trois sont en trop), puis choisis la phrase de la fiche qui dit où travaille le mineur et ce qu'il fait." + mine(5),
                   "indices": ["Seuls les lieux d'une mine sont numérotés.", "Les chevaux vivent au fond.", "Pour la justification : cherche « taille »."],
                   "justification": J("Quelle phrase de la fiche dit où et comment le mineur abat le charbon ?", M_TAILLE, [M_CHEVALEMENT, M_HOUILLE, M_GALIBOT], pos=2)},
    }
    d["e2-2"] = {
        "mousse": vf(
            "Pour chaque phrase, choisis vrai ou faux.",
            [("Le charbon est sous la terre.", True, "On l'atteint par un puits."), ("Les chevaux travaillent au fond de la mine.", True, "Ils tirent les berlines."),
             ("Le grisou est sans danger.", False, "Il peut exploser.")],
            ["Ouvre la fiche " + FICHE + ".", "Le puits descend sous la terre.", "Le grisou peut exploser."]),
        "lieutenant": vf(
            "Trie les phrases de Louis, puis choisis la phrase de la fiche qui explique le danger du grisou.",
            [("Les plus jeunes mineurs s'appellent les galibots.", True, "Des enfants travaillent à la mine."),
             ("Le grisou est un gaz que l'on voit très bien.", False, "Il est invisible."),
             ("La lampe de sûreté protège sa flamme par une toile métallique.", True, "Pour éviter les coups de grisou."),
             ("Les poussières de charbon sont bonnes pour les poumons.", False, "Elles les abîment.")],
            ["Galibot : un jeune mineur.", "Le grisou est invisible.", "Pour la justification : cherche « exploser »."],
            J("Quelle phrase de la fiche explique ce qu'est le grisou ?", M_GRISOU, [M_LAMPE, M_DANGERS, M_TAILLE], pos=0)),
        "second": vf(
            "Vérifie ces affirmations d'un journaliste pressé, puis choisis la phrase de la fiche qui cite la loi de 1874.",
            [("Depuis 1874, les femmes ne peuvent plus travailler au fond de la mine.", True, "La loi du 19 mai 1874 le leur interdit."),
             ("Depuis 1874, un garçon de 11 ans peut descendre au fond.", False, "Il faut avoir au moins 12 ans."),
             ("Le bassin de Blanzy et de Montceau-les-Mines se trouve dans le Nord.", False, "Il est en Saône-et-Loire."),
             ("Les éboulements et les inondations sont aussi des dangers de la mine.", True, "Comme les poussières.")],
            ["Relis la loi : 12 ans.", "Montceau est près du Creusot.", "Pour la justification : cherche « 19 mai 1874 »."],
            J("Quelle phrase de la fiche cite la loi de 1874 sur le travail au fond ?", M_LOI, [M_GALIBOT, M_BASSINS, M_DANGERS], pos=3)),
    }
    d["e2-3"] = {
        "mousse": ordre(
            "Remets dans l'ordre le voyage du charbon.",
            [("le mineur abat le charbon", "au fond"), ("la berline remonte par le puits", "dans la cage"), ("le charbon part en train", "au jour")],
            ["Ouvre la fiche " + FICHE + ".", "On abat le charbon d'abord.", "Le train part à la fin."]),
        "lieutenant": ordre(
            "Remets la journée de travail dans l'ordre, puis choisis la phrase de la fiche qui parle du travail des chevaux.",
            [("le mineur descend dans la cage", "le matin"), ("il abat le charbon au pic dans la taille", "au fond"),
             ("on charge le charbon dans la berline", "au fond"), ("un cheval tire la berline jusqu'au puits", "dans la galerie"),
             ("la cage remonte la berline", "dans le puits")],
            ["On descend avant de travailler.", "Le cheval tire la berline chargée.", "Pour la justification : cherche « écuries »."],
            J("Quelle phrase de la fiche parle du travail des chevaux ?", M_CHEVAUX, [M_TAILLE, M_CHEVALEMENT, M_GALIBOT], pos=2)),
        "second": ordre(
            "Remets dans l'ordre le chemin du charbon, de la couche sous la terre jusqu'au foyer d'une locomotive, puis choisis la phrase de la fiche qui explique comment on atteint le charbon.",
            [("la couche de charbon dort sous la terre", "au fond"), ("le mineur l'abat au pic", "dans la taille"), ("la berline l'emporte dans la galerie", "au fond"),
             ("la cage le remonte par le puits", "sous le chevalement"), ("un train l'emporte vers les usines", "au jour"), ("il brûle dans le foyer d'une machine à vapeur", "à l'usine ou dans une locomotive")],
            ["La couche existe avant tout travail.", "La cage remonte au jour.", "Pour la justification : cherche « houille »."],
            J("Quelle phrase de la fiche explique comment on atteint le charbon ?", M_HOUILLE, [M_BASSINS, M_TAILLE, M_CHEVALEMENT], pos=1)),
    }
    d["e2-4"] = {
        "lieutenant": tri(
            "Range chaque carte sur le bon panneau, puis choisis la phrase de la fiche qui explique comment on limite le danger du grisou.",
            [("danger", "Les dangers de la mine"), ("protection", "Ce qui protège les mineurs")],
            [("le coup de grisou", "danger"), ("l'éboulement d'une galerie", "danger"), ("l'inondation", "danger"),
             ("la lampe de sûreté", "protection"), ("les poutres qui soutiennent la galerie", "protection"), ("la loi du 19 mai 1874", "protection")],
            ["Un danger peut blesser.", "Une loi peut protéger.", "Pour la justification : cherche « lampes de sûreté »."],
            J("Quelle phrase de la fiche explique comment on limite le danger du grisou ?", M_LAMPE, [M_GRISOU, M_DANGERS, M_LOI], pos=1)),
        "second": tri(
            "Joseph veut un panneau sur la vie des mineurs. Range chaque carte : « Ce que la compagnie apporte » ou « Ce que les mineurs réclament », puis choisis la phrase de la fiche qui montre le pouvoir de la compagnie.",
            [("compagnie", "Ce que la compagnie apporte"), ("reclame", "Ce que les mineurs réclament")],
            [("un logement dans la cité ouvrière", "compagnie"), ("une école pour les enfants", "compagnie"), ("un magasin près des puits", "compagnie"),
             ("de meilleurs salaires", "reclame"), ("de meilleures conditions de travail", "reclame"), ("moins de dangers au fond", "reclame")],
            ["La compagnie construit des bâtiments.", "Les mineurs font grève pour obtenir quelque chose.", "Pour la justification : cherche « contrôle »."],
            J("Quelle phrase de la fiche montre que la compagnie contrôle la vie des mineurs ?", M_COMPAGNIE, [M_CITE, M_GREVE, M_BASSINS], pos=3)),
    }
    return d
