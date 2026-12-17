"""Salle 5 « L'Exposition universelle » (1900) : grades mousse, lieutenant, second (fiche : Le progrès technique et l'Exposition universelle)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "age-industriel", "tests", "donnees"))
from fiches import *

FICHE = "« Le progrès technique et l'Exposition universelle »"


def donnees(svg, bloc=None):
    d = {}
    d["e5-1"] = {
        "mousse": ordre(
            "Remets les inventions dans l'ordre, de la plus ancienne à la plus récente.",
            [("la première photographie", "vers 1827"), ("la tour Eiffel", "1889"), ("le métro de Paris", "1900")],
            ["Ouvre la fiche " + FICHE + ".", "Regarde les années : la plus petite d'abord.", "Le métro est le plus récent."]),
        "lieutenant": ordre(
            "Remets la frise du progrès dans l'ordre, puis choisis la phrase de la fiche sur la première ligne pour les voyageurs.",
            [("le train Saint-Étienne–Andrézieux transporte du charbon", "1827"), ("la ligne de voyageurs Paris–Saint-Germain", "1837"),
             ("le daguerréotype", "1839"), ("la tour Eiffel est achevée", "31 mars 1889"), ("la première ligne du métro", "19 juillet 1900")],
            ["Le charbon voyage avant les voyageurs.", "1837 avant 1839.", "Pour la justification : cherche « voyageurs »."],
            J("Quelle phrase de la fiche parle de la première ligne pour les voyageurs ?", P_TRAIN2, [P_TRAIN1, P_TRAIN3, P_METRO], pos=1)),
        "second": ordre(
            "Remets les Expositions et les inventions dans l'ordre, puis choisis la phrase de la fiche qui explique à quoi servent les Expositions universelles.",
            [("la plus ancienne photographie conservée, de Niépce", "vers 1827"), ("le daguerréotype", "1839"), ("la lampe à incandescence d'Edison", "1879"),
             ("la Galerie des machines et la tour Eiffel", "Exposition de 1889"), ("la première ligne du métro", "Exposition de 1900")],
            ["Niépce avant Daguerre.", "1879 avant 1889.", "Pour la justification : cherche « dernières inventions »."],
            J("Quelle phrase de la fiche explique à quoi servent les Expositions universelles ?", P_EXPOS, [P_GALERIE, P_EIFFEL, P_METRO], pos=2)),
    }
    d["e5-2"] = {
        "mousse": vf(
            "Pour chaque phrase, choisis vrai ou faux.",
            [("La tour Eiffel est en pierre.", False, "Elle est en fer."), ("Le train permet de voyager plus vite.", True, "Et moins cher."),
             ("Le métro ouvre en 1900.", True, "Pendant l'Exposition.")],
            ["Ouvre la fiche " + FICHE + ".", "La tour est une tour de fer.", "Le métro ouvre en 1900."]),
        "lieutenant": vf(
            "Relis les panneaux de l'Exposition, puis choisis la phrase de la fiche sur la tour Eiffel.",
            [("L'Exposition de 1889 célèbre le centenaire de la Révolution.", True, "Cent ans après 1789."),
             ("La tour Eiffel mesure 30 mètres.", False, "Elle mesure 300 mètres."),
             ("La Galerie des machines est un hall de fer et de verre.", True, "Elle présente les machines modernes."),
             ("Le télégraphe électrique transmet les messages par des pigeons.", False, "Par des fils.")],
            ["1789 + 100 = 1889.", "La « tour de 300 mètres ».", "Pour la justification : cherche « centenaire »."],
            J("Quelle phrase de la fiche présente la tour Eiffel ?", P_EIFFEL, [P_GALERIE, P_EXPOS, P_METRO], pos=0)),
        "second": vf(
            "Un visiteur vous raconte ce qu'il a lu dans un mauvais journal. Vérifie, puis choisis la phrase de la fiche sur la plus ancienne photographie.",
            [("La plus ancienne photographie conservée a été réalisée en Saône-et-Loire.", True, "À Saint-Loup-de-Varennes, près de Chalon-sur-Saône."),
             ("Le daguerréotype est plus ancien que la photographie de Niépce.", False, "Niépce vers 1827, Daguerre en 1839."),
             ("La tour Eiffel est achevée deux mois avant le centenaire de la prise de la Bastille.", False, "Elle est achevée le 31 mars 1889, plus de trois mois avant le 14 juillet."),
             ("Le métro ouvre 11 ans après l'achèvement de la tour Eiffel.", True, "1900 - 1889 = 11.")],
            ["Niépce habitait près de Chalon-sur-Saône.", "Du 31 mars au 14 juillet : compte les mois.", "Pour la justification : cherche « Saint-Loup-de-Varennes »."],
            J("Quelle phrase de la fiche parle de la plus ancienne photographie conservée ?", P_NIEPCE, [P_DAGUERRE, P_TELEGRAPHE, P_ECLAIRAGE], pos=3)),
    }
    d["e5-3"] = {
        "mousse": tri(
            "Range chaque carte : ce que le progrès apporte, ou ce qu'il coûte ?",
            [("apport", "Ce que le progrès apporte"), ("cout", "Ce qu'il coûte")],
            [("le train rapide", "apport"), ("la lumière électrique", "apport"), ("la fumée des usines", "cout")],
            ["Ouvre la fiche " + FICHE + ".", "Ce qui aide est un progrès.", "La fumée salit l'air."]),
        "lieutenant": tri(
            "Range chaque carte sur le bon panneau, puis choisis la phrase de la fiche qui montre que le progrès ne profite pas à tous.",
            [("apport", "Ce que le progrès apporte"), ("cout", "Le revers du progrès")],
            [("des voyages plus rapides", "apport"), ("des messages envoyés en quelques minutes", "apport"), ("des rues éclairées à l'électricité", "apport"),
             ("des ouvriers qui restent pauvres", "cout"), ("l'air des villes sali par la fumée", "cout")],
            ["Le télégraphe est un progrès.", "La pauvreté est un revers.", "Pour la justification : cherche « ne profite pas »."],
            J("Quelle phrase de la fiche montre que le progrès ne profite pas à tous ?", P_OMBRE, [P_TRAIN3, P_ECLAIRAGE, P_EXPOS], pos=2)),
        "second": tri(
            "Rassemble tout votre reportage. Range chaque carte : « Ce que le progrès apporte » ou « Le revers du progrès », puis choisis la phrase de la fiche sur ce que change le train.",
            [("apport", "Ce que le progrès apporte"), ("cout", "Le revers du progrès")],
            [("des marchandises transportées vite et moins cher", "apport"), ("des vêtements moins chers, fabriqués en série", "apport"), ("des machines qui produisent plus", "apport"),
             ("des journées de plus de douze heures", "cout"), ("des enfants au travail dans les usines et les mines", "cout"), ("les coups de grisou dans les mines", "cout")],
            ["Repense à la filature et à la mine.", "Le train fait baisser les prix.", "Pour la justification : cherche « moins cher »."],
            J("Quelle phrase de la fiche dit ce que change le train ?", P_TRAIN3, [P_TRAIN1, P_TRAIN2, P_OMBRE], pos=1)),
    }
    d["e5-4"] = {
        "lieutenant": code(
            "Ouvre le coffret : l'année où la tour de fer est achevée, sa hauteur en mètres, puis l'année du premier métro de Paris. Choisis ensuite la phrase de la fiche qui date le métro.",
            [("Année de la tour", "1889", 4, True), ("Hauteur en mètres", "300", 3, True), ("Année du métro", "1900", 4, True)],
            ["La tour est construite pour l'Exposition de 1889.", "La « tour de 300 mètres ».", "Pour la justification : cherche « 19 juillet 1900 »."],
            J("Quelle phrase de la fiche date l'ouverture du métro ?", P_METRO, [P_EIFFEL, P_EXPOS, P_GALERIE], pos=3)),
        "second": code(
            "Le coffret demande trois nombres : le nombre d'années entre la Révolution (1789) et l'Exposition qui célèbre son centenaire, la hauteur de la tour en mètres, puis le nombre d'années entre la première ligne de train française (1827) et le premier métro de Paris. Choisis ensuite la phrase de la fiche sur la première ligne de train.",
            [("Années depuis 1789", "100", 3, True), ("Hauteur en mètres", "300", 3, True), ("Années de 1827 au métro", "73", 2, True)],
            ["Un centenaire, c'est cent ans.", "La « tour de 300 mètres ».", "Calcule 1900 moins 1827 ; pour la justification : cherche « Andrézieux »."],
            J("Quelle phrase de la fiche parle de la première ligne de chemin de fer française ?", P_TRAIN1, [P_TRAIN2, P_METRO, P_TRAIN3], pos=0)),
    }
    return d
