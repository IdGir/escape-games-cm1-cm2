"""Salle 4 « Le grand magasin » : grades mousse, lieutenant, second (fiche : Les grands magasins et la ville industrielle)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "age-industriel", "tests", "donnees"))
from fiches import *
from schemas import ville, VILLE

FICHE = "« Les grands magasins et la ville industrielle »"


def _cases(n):
    return [{"libelle": f"Repère {i + 1}", "reponse": r} for i, r in enumerate(VILLE[:n])]


def donnees(svg, bloc=None):
    d = {}
    d["e4-1"] = {
        "mousse": assoc(
            "Relie chaque nouveauté à son explication.",
            [("le prix fixe", "le prix est écrit sur une étiquette"), ("l'entrée libre", "on peut regarder sans acheter"), ("le catalogue", "il arrive par la poste")],
            ["Ouvre la fiche " + FICHE + ".", "Un prix fixe ne se discute pas.", "Le catalogue est envoyé."]),
        "lieutenant": assoc(
            "Relie chaque élément à son explication, puis choisis la phrase de la fiche qui parle du premier grand magasin.",
            [("Aristide Boucicaut", "fait du Bon Marché le premier grand magasin"), ("Jules Jaluzot", "ouvre le Printemps en 1865"),
             ("les soldes", "des prix baissés pour vendre beaucoup"), ("les produits en série", "fabriqués en grande quantité dans les usines")],
            ["Boucicaut : le Bon Marché.", "Jaluzot : le Printemps.", "Pour la justification : cherche « premier grand magasin »."],
            J("Quelle phrase de la fiche parle du premier grand magasin ?", V_BONMARCHE, [V_PRINTEMPS, V_NOUVEAU, V_PUB], pos=0)),
        "second": assoc(
            "Relie chaque nouveauté du grand magasin à ce qu'elle change pour le client, puis choisis la phrase de la fiche qui décrit ces nouveautés.",
            [("le prix fixe et affiché", "plus besoin de discuter le prix"), ("l'entrée libre", "on peut flâner sans être obligé d'acheter"),
             ("le droit de rendre un article", "on achète sans crainte de se tromper"), ("le catalogue envoyé par la poste", "on peut commander depuis la campagne")],
            ["Avant, on marchandait.", "Le catalogue voyage par la poste.", "Pour la justification : cherche « on entre librement »."],
            J("Quelle phrase de la fiche décrit les nouveautés d'un grand magasin ?", V_NOUVEAU, [V_PUB, V_SERIE, V_BONMARCHE], pos=2)),
    }
    d["e4-2"] = {
        "mousse": {"type": "plan", "titre": "Le plan de la ville", "colonnes": 3, "cases": _cases(3), "etiquettes": VILLE[:3],
                   "consigne": "Place chaque nom sur son repère." + ville(3),
                   "indices": ["Ouvre la fiche " + FICHE + ".", "L'usine a des cheminées.", "La gare est sur la voie ferrée."]},
        "lieutenant": {"type": "plan", "titre": "Le plan de la ville", "colonnes": 2, "cases": _cases(5), "etiquettes": VILLE + ["le château fort", "l'abbaye"],
                       "consigne": "Place chaque nom sur son repère (deux sont en trop), puis choisis la phrase de la fiche qui oppose les quartiers." + ville(5),
                       "indices": ["Les petites maisons serrées sont près de l'usine.", "Le beau quartier a de larges avenues.", "Pour la justification : cherche « beaux quartiers »."],
                       "justification": J("Quelle phrase de la fiche oppose les quartiers de la ville industrielle ?", V_QUARTIERS, [V_EXODE, V_HAUSSMANN, V_GARES], pos=1)},
        "second": {"type": "plan", "titre": "Le plan de la ville", "colonnes": 2, "cases": _cases(5), "etiquettes": VILLE + ["le château fort", "l'abbaye", "le moulin à vent"],
                   "consigne": "Place chaque nom sur son repère (trois sont en trop), puis choisis la phrase de la fiche qui explique pourquoi la ville grandit." + ville(5),
                   "indices": ["Seuls les lieux de la ville de 1900 sont numérotés.", "Le grand magasin a une coupole dorée.", "Pour la justification : cherche « exode rural »."],
                   "justification": J("Quelle phrase de la fiche explique pourquoi les villes grandissent ?", V_EXODE, [V_QUARTIERS, V_TRANSPORTS, V_GARES], pos=3)},
    }
    d["e4-3"] = {
        "mousse": qcm(
            "Aide Céleste à répondre aux clients.",
            [("Pourquoi des paysans viennent-ils en ville ?", ["pour travailler dans les usines", "pour devenir rois", "pour chasser"], 0, "C'est l'exode rural."),
             ("Comment se déplace-t-on en ville avant le métro ?", ["en avion", "en omnibus tiré par des chevaux", "en fusée"], 1, "Puis en tramway.")],
            ["Ouvre la fiche " + FICHE + ".", "Les usines ont besoin d'ouvriers.", "L'omnibus est tiré par des chevaux."]),
        "lieutenant": qcm(
            "Réponds au journaliste, puis choisis la phrase de la fiche sur les transports en ville.",
            [("Comment appelle-t-on le départ des paysans vers les villes ?", ["l'exode rural", "la révolution", "la grève", "le Concordat"], 0, "Ils viennent travailler en ville."),
             ("Qui transforme Paris entre 1853 et 1870 ?", ["le préfet Haussmann", "Gustave Eiffel", "Jules Jaluzot", "James Watt"], 0, "Il fait percer de larges avenues."),
             ("En quoi sont construites les grandes gares ?", ["en fer et en verre", "en bois", "en paille", "en terre"], 0, "Comme les grands magasins."),
             ("Quel transport ouvre à Paris en 1900 ?", ["le métro", "l'omnibus", "la diligence", "le dirigeable"], 0, "Le 19 juillet 1900.")],
            ["Exode rural : des campagnes vers les villes.", "Haussmann est préfet.", "Pour la justification : cherche « omnibus »."],
            J("Quelle phrase de la fiche parle des transports en ville ?", V_TRANSPORTS, [V_GARES, V_EXODE, V_HAUSSMANN], pos=1)),
        "second": qcm(
            "Le journaliste pose des questions de réflexion. Réponds, puis choisis la phrase de la fiche sur les travaux d'Haussmann.",
            [("Combien d'années durent les grands travaux d'Haussmann (1853-1870) ?", ["7 ans", "17 ans", "27 ans", "70 ans"], 1, "1870 - 1853 = 17."),
             ("Pourquoi les quartiers ouvriers sont-ils près des usines ?", ["pour que les ouvriers aillent à pied au travail", "parce que l'air y est pur", "parce que les loyers y sont les plus chers", "parce que les patrons y habitent"], 0, "Les longues journées laissent peu de temps."),
             ("Pourquoi les grands magasins peuvent-ils vendre moins cher ?", ["ils vendent beaucoup de produits fabriqués en série", "ils ne paient pas leurs vendeuses", "ils volent les marchandises", "ils ne vendent qu'un seul objet"], 0, "La production en série baisse les prix."),
             ("Combien d'années séparent le Bon Marché de Boucicaut (1852) et le Printemps (1865) ?", ["3 ans", "13 ans", "23 ans", "31 ans"], 1, "1865 - 1852 = 13.")],
            ["Calcule 1870 moins 1853.", "En série : beaucoup d'objets identiques.", "Pour la justification : cherche « préfet Haussmann »."],
            J("Quelle phrase de la fiche parle des travaux d'Haussmann ?", V_HAUSSMANN, [V_IMMEUBLE, V_QUARTIERS, V_EXODE], pos=2)),
    }
    d["e4-4"] = {
        "lieutenant": ordre(
            "Remets les étages de l'immeuble de Céleste dans l'ordre, du bas vers le haut, puis choisis la phrase de la fiche qui décrit cet immeuble.",
            [("les boutiques", "rez-de-chaussée"), ("l'appartement d'une famille riche, avec un balcon", "premiers étages"),
             ("des appartements plus modestes", "étages supérieurs"), ("les chambres de bonne", "sous les toits")],
            ["Les boutiques donnent sur la rue.", "Les domestiques logent tout en haut.", "Pour la justification : cherche « chambres de bonne »."],
            J("Quelle phrase de la fiche décrit un immeuble haussmannien ?", V_IMMEUBLE, [V_HAUSSMANN, V_QUARTIERS, V_EMPLOYES], pos=0)),
        "second": ordre(
            "Remets dans l'ordre le chemin d'une robe vendue par Céleste, du mouton jusqu'à la cliente, puis choisis la phrase de la fiche qui dit ce que vendent les grands magasins.",
            [("la laine est tondue sur les moutons", "à la campagne"), ("la filature transforme la laine en fil", "à l'usine"), ("le tissage fabrique le tissu", "à l'usine"),
             ("des robes sont cousues en série", "à l'atelier de confection"), ("le train apporte les robes à Paris", "à la gare"), ("Céleste vend la robe à prix fixe", "au grand magasin")],
            ["Le fil avant le tissu.", "La robe voyage en train.", "Pour la justification : cherche « en série »."],
            J("Quelle phrase de la fiche dit ce que vendent les grands magasins ?", V_SERIE, [V_NOUVEAU, V_PUB, V_PRINTEMPS], pos=3)),
    }
    return d
