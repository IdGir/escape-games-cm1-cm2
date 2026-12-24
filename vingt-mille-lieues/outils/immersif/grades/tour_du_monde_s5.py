"""Salle 5 « L'observatoire de Greenwich » : grades mousse, lieutenant, second (fiche : méridiens, parallèles et fuseaux horaires)."""
from aide import *
from tour_du_monde_commun import C, F, FICHES, plan

FICHE = FICHES[5]
VILLES_SECOND = ["Paris", "Hong Kong", "Tokyo", "New York", "San Francisco"]


def donnees(svg, bloc=None):
    d = {}
    d["e5-1"] = {
        "mousse": plan(
            "Mabel vous montre son grand globe. Place chaque étiquette sur son repère." + C.globe(titre="Le globe de Mabel", idx=[0, 1, 3]),
            "Le globe de Mabel", 3, ["le pôle Nord", "l'équateur", "le pôle Sud"], ["le pôle Nord", "l'équateur", "le pôle Sud"],
            ["Ouvre la fiche " + FICHE + ".", "Le pôle Nord est en haut, le pôle Sud en bas.", "L'équateur fait le tour du globe, au milieu."]),
        "lieutenant": assoc(
            "Mabel a écrit des étiquettes pour son globe, mais les définitions se sont détachées. Relie chaque ligne imaginaire à sa définition, puis choisis la phrase de la fiche sur le méridien de Greenwich.",
            [("l'équateur", "partage la Terre entre l'hémisphère nord et l'hémisphère sud"), ("un parallèle", "cercle imaginaire parallèle à l'équateur"),
             ("un méridien", "demi-cercle imaginaire qui va d'un pôle à l'autre"), ("le méridien de Greenwich", "méridien d'origine, de longitude 0°")],
            ["Les parallèles sont parallèles à l'équateur.", "Les méridiens vont du pôle Nord au pôle Sud.", "Pour la justification : cherche « méridien d'origine »."],
            J("Quelle phrase de la fiche parle du méridien de Greenwich ?", F.F_GREENWICH, [F.F_MERIDIENS, F.F_1884, F.F_PARALLELES], pos=0)),
        "second": assoc(
            "Mabel interroge ses visiteurs les plus savants : relie chaque notion à ce qu'elle mesure ou indique, puis choisis la phrase de la fiche sur les méridiens.",
            [("la latitude", "de 0° à 90° nord ou sud, mesurée avec les parallèles"), ("la longitude", "de 0° à 180° est ou ouest, mesurée avec les méridiens"),
             ("1884", "Greenwich devient le méridien de référence du monde"), ("15°", "la rotation de la Terre en une heure")],
            ["La latitude se compte à partir de l'équateur.", "La longitude se compte à partir de Greenwich.", "Pour la justification : cherche « demi-cercles »."],
            J("Quelle phrase de la fiche parle des méridiens ?", F.F_MERIDIENS, [F.F_PARALLELES, F.F_GREENWICH, F.F_TOUR], pos=1)),
    }
    d["e5-2"] = {
        "mousse": vf(
            "Mabel pose trois questions sur la Terre qui tourne. Pour chaque phrase, choisis vrai ou faux.",
            [("La Terre fait un tour sur elle-même en 24 heures.", True, "Un tour, c'est un jour."),
             ("Quand il fait jour d'un côté de la Terre, il fait nuit de l'autre côté.", True, "Le Soleil n'éclaire qu'une moitié à la fois."),
             ("Il est toujours la même heure partout dans le monde.", False, "L'heure change d'un fuseau à l'autre.")],
            ["Ouvre la fiche " + FICHE + ".", "Un tour complet de la Terre dure une journée.", "Pense au jour et à la nuit."]),
        "lieutenant": code(
            "Dans la salle des horloges, il est 10 h à Greenwich, en hiver. Compte les fuseaux sur la carte : vers l'est, on ajoute une heure par fuseau ; vers l'ouest, on en retire une. Quelle heure est-il dans ces villes ? Choisis ensuite la phrase de la fiche qui donne l'exemple de midi."
            + C.fuseaux(["Paris", "Hong Kong", "New York"], "Les fuseaux horaires, en hiver (schéma)", chiffres=True, heure="10 h"),
            [("Paris (heure)", "11", 2, True), ("Hong Kong (heure)", "18", 2, True), ("New York (heure)", "5", 1, True)],
            ["Paris est un fuseau à l'est : 10 + 1.", "Hong Kong est 8 fuseaux à l'est : 10 + 8.", "New York est 5 fuseaux à l'ouest : 10 − 5. Pour la justification : cherche « midi à Londres »."],
            J("Quelle phrase de la fiche donne l'exemple de midi ?", F.F_HEURES, [F.F_EST, F.F_FUSEAUX, F.F_TOUR], pos=2)),
        "second": code(
            "Un télégramme de Hong Kong est daté de 20 h, heure de Hong Kong, en hiver. Hong Kong est 8 fuseaux à l'est de Greenwich ; New York 5 fuseaux à l'ouest ; San Francisco 8 fuseaux à l'ouest. Quelle heure est-il au même moment dans ces trois villes ? Choisis ensuite la phrase de la fiche qui donne la règle.",
            [("Londres (heure)", "12", 2, True), ("New York (heure)", "7", 1, True), ("San Francisco (heure)", "4", 1, True)],
            ["De Hong Kong vers Londres, on va vers l'ouest : on retire 8 heures.", "Puis de Londres vers New York : on retire encore 5 heures.", "Pour la justification : cherche « vers l'est, on ajoute »."],
            J("Quelle phrase de la fiche donne la règle ?", F.F_EST, [F.F_HEURES, F.F_FUSEAUX, F.F_TOUR], pos=0)),
    }
    d["e5-3"] = {
        "mousse": ordre(
            "Monsieur Fogg croit avoir perdu son pari. Mabel a écrit l'explication sur trois cartes mélangées. Remets-les dans l'ordre.",
            [("Fogg quitte Londres le 2 octobre 1872", "le départ"), ("Il voyage toujours vers l'est", "le voyage"), ("Il a gagné un jour sans le savoir", "la surprise")],
            ["Ouvre la fiche " + FICHE + ".", "Tout commence par le départ.", "La surprise vient à la fin."]),
        "lieutenant": tri(
            "Mabel accroche des horloges au mur, à gauche et à droite de celle de Greenwich. Range chaque ville : à l'est de Greenwich (on ajoute des heures) ou à l'ouest (on en retire). Puis choisis la phrase de la fiche qui donne la règle.",
            [("est", "À l'est : on ajoute des heures"), ("ouest", "À l'ouest : on retire des heures")],
            [("Paris", "est"), ("Le Caire", "est"), ("Hong Kong", "est"), ("Tokyo", "est"), ("New York", "ouest"), ("San Francisco", "ouest")],
            ["L'Amérique est à l'ouest de Londres.", "L'Asie est à l'est.", "Pour la justification : cherche « vers l'est »."],
            J("Quelle phrase de la fiche donne la règle ?", F.F_EST, [F.F_FUSEAUX, F.F_HEURES, F.F_MERIDIENS], pos=1)),
        "second": plan(
            "Sur la carte des fuseaux de Mabel, cinq villes sont marquées par des repères. Compte les fuseaux depuis Greenwich et place chaque ville, puis choisis la phrase de la fiche sur le découpage de la Terre. Attention, une étiquette ne va nulle part."
            + C.fuseaux(VILLES_SECOND, "Cinq villes à retrouver", chiffres=True, reperes=True),
            "Cinq villes à retrouver", 3, VILLES_SECOND, VILLES_SECOND + ["Rio de Janeiro"],
            ["Paris : 1 fuseau à l'est ; Hong Kong : 8 ; Tokyo : 9.", "New York : 5 fuseaux à l'ouest ; San Francisco : 8.", "Pour la justification : cherche « 24 fuseaux »."],
            J("Quelle phrase de la fiche parle du découpage de la Terre ?", F.F_FUSEAUX, [F.F_TOUR, F.F_EST, F.F_GREENWICH], pos=3)),
    }
    d["e5-4"] = {
        "lieutenant": ordre(
            "Mabel écrit son raisonnement au tableau pour monsieur Fogg, mais les lignes sont mélangées. Remets-les dans l'ordre, puis choisis la phrase de la fiche qui explique le jour gagné.",
            ["la Terre fait un tour complet, 360°, en 24 heures", "elle tourne donc de 15° en une heure", "un degré correspond à 4 minutes",
             "vers l'est, Fogg gagne 4 minutes à chaque degré franchi", "sur 360°, il gagne 24 heures : un jour entier"],
            ["On part du tour complet de la Terre.", "360 ÷ 24 = 15 ; 60 minutes ÷ 15 = 4 minutes.", "Pour la justification : cherche « au-devant du Soleil »."],
            J("Quelle phrase de la fiche explique le jour gagné ?", F.F_JOUR, [F.F_TOUR, F.F_ERREUR, F.F_EST], pos=0)),
        "second": vf(
            "Avant que monsieur Fogg ne coure au Reform Club, Mabel vérifie que vous saurez raconter toute l'histoire. Pour chaque phrase, choisis vrai ou faux, puis la phrase de la fiche sur l'erreur de Fogg.",
            [("Fogg est en réalité arrivé à Londres un vendredi, le 20 décembre.", True, "Il croyait être le samedi 21."),
             ("En voyageant vers l'est, Fogg a perdu un jour.", False, "Il en a gagné un."),
             ("S'il avait fait le tour du monde vers l'ouest, il aurait perdu un jour.", True, "Vers l'ouest, on retire une heure par fuseau."),
             ("Fogg a mis exactement 80 jours au calendrier de Londres.", False, "Seulement 79 jours."),
             ("Le pari est gagné : Fogg entre au Reform Club le samedi 21 décembre à 20 h 45, à l'heure fixée.", True, "Juste à temps.")],
            ["Il croyait être samedi : on était vendredi.", "Vers l'est, au-devant du Soleil, on gagne du temps.", "Pour la justification : cherche « 79 jours »."],
            J("Quelle phrase de la fiche raconte l'erreur de Fogg ?", F.F_ERREUR, [F.F_JOUR, F.F_GAGNE, F.F_HEURES], pos=2)),
    }
    return d
