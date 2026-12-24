"""Salle 3 « La forêt de l'Inde » : grades mousse, lieutenant, second (fiche : les climats et les paysages du monde)."""
from aide import *
from tour_du_monde_commun import C, F, FICHES, plan

FICHE = FICHES[3]


def donnees(svg, bloc=None):
    d = {}
    d["e3-1"] = {
        "mousse": assoc(
            "Mrs Aouda a retrouvé trois cartes postales du carnet. Relie chaque paysage au temps qu'il y fait.",
            [("le désert du Sahara", "chaud et très sec"), ("la banquise", "glacé presque toute l'année"), ("la campagne anglaise", "doux et pluvieux")],
            ["Ouvre la fiche " + FICHE + ".", "Dans le désert, il ne pleut presque jamais.", "La banquise est près des pôles."]),
        "lieutenant": tri(
            "Mrs Aouda classe les cartes postales du carnet par zone climatique. Range chaque paysage, puis choisis la phrase de la fiche qui décrit les trois grandes zones.",
            [("chaude", "La zone chaude"), ("temperee", "Une zone tempérée"), ("froide", "Une zone froide")],
            [("la forêt d'Amazonie", "chaude"), ("la savane africaine", "chaude"), ("la campagne anglaise", "temperee"), ("la Bretagne", "temperee"),
             ("la banquise de l'Arctique", "froide"), ("les glaces de l'Antarctique", "froide")],
            ["La zone chaude est autour de l'équateur.", "L'Angleterre et la France ont quatre saisons.", "Pour la justification : cherche « trois grandes zones »."],
            J("Quelle phrase de la fiche décrit les trois grandes zones ?", F.C_ZONES, [F.C_DEF, F.C_LATITUDE, F.C_FRANCE], pos=0)),
        "second": assoc(
            "Mrs Aouda veut un carnet de savant : chaque climat avec sa description exacte. Relie chaque climat à sa description, puis choisis la phrase de la fiche qui explique le paysage de savane.",
            [("le climat équatorial", "chaud et humide toute l'année, avec la forêt dense"), ("le climat tropical", "une saison sèche et une saison des pluies"),
             ("le climat aride", "très sec : il ne pleut presque jamais"), ("le climat océanique", "doux et pluvieux"),
             ("le climat montagnard", "plus froid à cause de l'altitude"), ("le climat polaire", "glacé presque toute l'année")],
            ["L'équatorial et le tropical sont chauds tous les deux : regarde les pluies.", "Le climat de l'Angleterre est doux et pluvieux.", "Pour la justification : cherche « savane »."],
            J("Quelle phrase de la fiche explique le paysage de savane ?", F.C_TROPICAL, [F.C_EQUATORIAL, F.C_ARIDE, F.C_ZONES], pos=1)),
    }
    d["e3-2"] = {
        "mousse": tri(
            "Avant de monter sur l'éléphant, Mrs Aouda prépare les bagages : un sac pour les pays chauds, un sac pour les pays froids. Range chaque paysage.",
            [("chaud", "Il y fait chaud"), ("froid", "Il y fait froid")],
            [("le désert du Sahara", "chaud"), ("la forêt d'Amazonie", "chaud"), ("la banquise", "froid"), ("le sommet de l'Himalaya", "froid")],
            ["Ouvre la fiche " + FICHE + ".", "Près de l'équateur, il fait chaud.", "En haut des montagnes et près des pôles, il fait froid."]),
        "lieutenant": code(
            "Au bord de la mer, le thermomètre de Mrs Aouda indique 28 °C. Dans cet exercice, la température baisse d'environ 6,5 °C tous les 1 000 mètres. Calcule la température à 2 000 m puis à 4 000 m, et choisis la phrase de la fiche qui donne cette règle.",
            [("À 2 000 m (en °C)", "15", 2, True), ("À 4 000 m (en °C)", "2", 1, True)],
            ["2 000 m, c'est deux fois 1 000 m : 2 × 6,5 = 13 °C de moins.", "4 000 m : 4 × 6,5 = 26 °C de moins.", "Pour la justification : cherche « tous les 1 000 mètres »."],
            J("Quelle phrase de la fiche donne la règle de l'altitude ?", F.C_ALTITUDE, [F.C_LATITUDE, F.C_MONTAGNARD, F.C_HIMALAYA], pos=2)),
        "second": plan(
            "Mrs Aouda a marqué sur une carte du monde cinq lieux du carnet. Place chaque climat sur son repère, puis choisis la phrase de la fiche qui explique la neige de l'Himalaya. Attention, une étiquette ne va nulle part."
            + C.planisphere_lieux([(lo, la) for _, lo, la in C.CLIMATS_LIEUX], "Cinq lieux, cinq climats"),
            "Cinq lieux, cinq climats", 3, [n for n, _, _ in C.CLIMATS_LIEUX], [n for n, _, _ in C.CLIMATS_LIEUX] + ["le climat tropical"],
            ["Le repère 1 est dans le grand désert du nord de l'Afrique ; le repère 2 sur l'équateur, en Amérique du Sud.",
             "Le repère 3 est sur les plus hautes montagnes du monde ; le repère 4 en Angleterre.", "Pour la justification : cherche « Himalaya »."],
            J("Quelle phrase de la fiche explique la neige de l'Himalaya ?", F.C_HIMALAYA, [F.C_MONTAGNARD, F.C_POLAIRE, F.C_LATITUDE], pos=0)),
    }
    d["e3-3"] = {
        "mousse": vf(
            "Mrs Aouda relit ses notes à voix haute. Pour chaque phrase, choisis vrai ou faux.",
            [("Près de l'équateur, il fait chaud.", True, "C'est la zone chaude."),
             ("En haut des montagnes, il fait plus chaud qu'en bas.", False, "C'est le contraire : il fait plus froid."),
             ("En France, on a quatre saisons.", True, "La France est dans une zone tempérée.")],
            ["Ouvre la fiche " + FICHE + ".", "Pense à la neige en haut des montagnes.", "Printemps, été, automne, hiver."]),
        "lieutenant": qcm(
            "Mrs Aouda veut savoir si vous comprenez pourquoi les climats changent. Réponds, puis choisis la phrase de la fiche sur la latitude.",
            [("Plus on s'éloigne de l'équateur vers un pôle…", ["plus il fait chaud", "plus il fait froid en moyenne", "plus il pleut", "rien ne change"], 1, "Les pôles sont froids."),
             ("La France est dans…", ["la zone chaude", "une zone froide", "une zone tempérée de l'hémisphère nord", "une zone tempérée de l'hémisphère sud"], 2, "Elle est au nord de l'équateur."),
             ("Pourquoi peut-il y avoir de la neige dans un pays chaud comme l'Inde ?", ["à cause de l'altitude des montagnes", "à cause de la mer", "parce que l'Inde est au pôle", "c'est impossible"], 0, "Les sommets de l'Himalaya."),
             ("Le climat, c'est…", ["le temps d'aujourd'hui", "le temps qu'il fait en moyenne, année après année", "la hauteur d'une montagne", "le nombre de pluies d'une semaine"], 1, "Sur de longues années.")],
            ["Les zones froides sont autour des pôles.", "La France est au-dessus de l'équateur.", "Pour la justification : cherche « vers un pôle »."],
            J("Quelle phrase de la fiche parle de la distance à l'équateur ?", F.C_LATITUDE, [F.C_ZONES, F.C_ALTITUDE, F.C_FRANCE], pos=1)),
        "second": code(
            "Au bord de la mer, il fait 30 °C. Au sommet d'une montagne, le thermomètre indique 4 °C. Dans cet exercice, la température baisse de 6,5 °C tous les 1 000 mètres. Calcule l'altitude du sommet, puis la température à 2 000 m, et choisis la phrase de la fiche qui donne la règle.",
            [("Altitude du sommet (en m)", "4000", 4, True), ("Température à 2 000 m (en °C)", "17", 2, True)],
            ["La température a baissé de 30 − 4 = 26 °C.", "26 °C, c'est 4 fois 6,5 °C : on est monté de 4 fois 1 000 m.", "Pour la justification : cherche « 1 000 mètres »."],
            J("Quelle phrase de la fiche donne la règle de l'altitude ?", F.C_ALTITUDE, [F.C_HIMALAYA, F.C_MONTAGNARD, F.C_DEF], pos=3)),
    }
    d["e3-4"] = {
        "lieutenant": ordre(
            "Mrs Aouda imagine un voyage de l'équateur jusqu'au pôle Nord, à travers l'Afrique puis l'Europe. Remets les paysages dans l'ordre de ce voyage, puis choisis la phrase de la fiche qui l'explique.",
            [("la forêt dense d'Afrique centrale", "sur l'équateur"), "la savane", "le désert du Sahara", "la campagne française", ("la banquise de l'Arctique", "près du pôle Nord")],
            ["On part de la forêt, chaude et humide.", "La savane est entre la forêt et le désert.", "Pour la justification : cherche « plus il fait froid »."],
            J("Quelle phrase de la fiche explique ce changement de paysages ?", F.C_LATITUDE, [F.C_ALTITUDE, F.C_DEF, F.C_ARIDE], pos=2)),
        "second": vf(
            "Avant de repartir à dos d'éléphant, Mrs Aouda vérifie vos raisonnements. Pour chaque phrase, choisis vrai ou faux, puis la phrase de la fiche qui définit le climat.",
            [("Un seul jour de pluie à Londres suffit à dire que son climat est pluvieux.", False, "Le climat se mesure année après année."),
             ("Deux villes à la même latitude peuvent avoir des climats différents si l'une est en montagne.", True, "L'altitude refroidit."),
             ("Le climat aride est celui des déserts chauds comme le Sahara.", True, "Il ne pleut presque jamais."),
             ("Dans la zone chaude, il y a toujours une saison sèche et une saison des pluies.", False, "Le climat équatorial est humide toute l'année."),
             ("La France est dans la zone tempérée de l'hémisphère nord.", True, "On y vit quatre saisons.")],
            ["Le climat, ce n'est pas le temps d'un jour.", "Le climat équatorial et le climat tropical sont différents.", "Pour la justification : cherche « en moyenne »."],
            J("Quelle phrase de la fiche définit le climat ?", F.C_DEF, [F.C_ZONES, F.C_FRANCE, F.C_OCEANIQUE], pos=0)),
    }
    return d
