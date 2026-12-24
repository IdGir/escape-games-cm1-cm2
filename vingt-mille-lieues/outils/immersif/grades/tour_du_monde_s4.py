"""Salle 4 « Le train qui traverse l'Amérique » : grades mousse, lieutenant, second (fiche : lire une carte, l'échelle, les transports)."""
from aide import *
from tour_du_monde_commun import C, F, FICHES, plan

FICHE = FICHES[4]
ELEMENTS = ["le titre", "la légende", "l'orientation", "l'échelle"]


def donnees(svg, bloc=None):
    d = {}
    d["e4-1"] = {
        "mousse": tri(
            "Passepartout range les billets du voyage. Aide-le : sur terre ou sur mer ?",
            [("terre", "Sur terre"), ("mer", "Sur mer")],
            [("le train", "terre"), ("l'éléphant", "terre"), ("le paquebot", "mer"), ("le voilier", "mer")],
            ["Ouvre la fiche " + FICHE + ".", "Un paquebot est un grand bateau.", "Le train roule sur des rails."]),
        "lieutenant": plan(
            "Le chef de train montre à Passepartout une carte des États-Unis. Place le nom de chaque élément de la carte sur son repère, puis choisis la phrase de la fiche qui les énumère. Attention, une étiquette ne va nulle part."
            + C.elements_carte("Une carte et ses éléments", noms=False),
            "Les éléments d'une carte", 2, ELEMENTS, ELEMENTS + ["la signature du cartographe"],
            ["Le titre est écrit en haut de la carte.", "La légende explique le trait de la voie ferrée ; la flèche indique le nord.",
             "Pour la justification : cherche « une orientation »."],
            J("Quelle phrase de la fiche énumère les éléments d'une carte ?", F.T_ELEMENTS, [F.T_LEGENDE, F.T_ECHELLE, F.T_VOL], pos=1)),
        "second": tri(
            "Passepartout veut classer tous les moyens de transport du voyage selon ce qui les fait avancer. Range chaque transport, puis choisis la phrase de la fiche sur les inventions de 1872.",
            [("vapeur", "La vapeur (machine au charbon)"), ("animal", "La force d'un animal"), ("vent", "Le vent")],
            [("le train du Pacifique", "vapeur"), ("le paquebot Mongolia", "vapeur"), ("l'éléphant Kiouni", "animal"),
             ("le traîneau à voile, sur la neige", "vent"), ("la goélette Tankadère, un voilier", "vent")],
            ["Le train et le paquebot ont une chaudière.", "Une voile se gonfle avec le vent, même sur un traîneau.", "Pour la justification : cherche « deux inventions »."],
            J("Quelle phrase de la fiche parle des inventions de 1872 ?", F.T_VAPEUR, [F.T_FOGG, F.T_AVION, F.T_TRANSCONT], pos=2)),
    }
    d["e4-2"] = {
        "mousse": code(
            "Sur la carte de Passepartout, 1 cm représente 100 km. Combien de kilomètres font 2 cm ? et 5 cm ?",
            [("2 cm sur la carte (en km)", "200", 3, True), ("5 cm sur la carte (en km)", "500", 3, True)],
            ["Ouvre la fiche " + FICHE + ".", "1 cm = 100 km, donc 2 cm = 100 + 100.", "5 cm = 5 × 100."]),
        "lieutenant": code(
            "Passepartout utilise une autre carte, où 1 cm représente 200 km. Il mesure 6 cm entre deux gares, puis 9 cm entre deux autres. Calcule les distances réelles, puis choisis la phrase de la fiche qui donne la méthode.",
            [("6 cm sur la carte (en km)", "1200", 4, True), ("9 cm sur la carte (en km)", "1800", 4, True)],
            ["Distance réelle = mesure sur la carte × 200 km.", "6 × 200 = 1 200.", "Pour la justification : cherche « on multiplie »."],
            J("Quelle phrase de la fiche donne la méthode ?", F.T_CALCUL, [F.T_INVERSE, F.T_ECHELLE, F.T_VOL], pos=0)),
        "second": code(
            "Passepartout veut dessiner le voyage dans le journal, sur une carte où 1 cm représente 250 km. À vol d'oiseau, San Francisco – New York mesure environ 4 000 km et Yokohama – San Francisco environ 8 250 km. Combien de centimètres doit-il tracer pour chaque trajet ? Choisis ensuite la phrase de la fiche qui donne la méthode.",
            [("San Francisco – New York (en cm)", "16", 2, True), ("Yokohama – San Francisco (en cm)", "33", 2, True)],
            ["De la réalité vers la carte, on divise.", "4 000 ÷ 250 : combien de fois 250 dans 1 000 ? 4 fois.", "Pour la justification : cherche « on divise »."],
            J("Quelle phrase de la fiche donne la méthode ?", F.T_INVERSE, [F.T_CALCUL, F.T_ECHELLE, F.T_ELEMENTS], pos=3)),
    }
    d["e4-3"] = {
        "mousse": intrus(
            "Passepartout a écrit une liste de transports. L'un d'eux n'existait pas en 1872. Trouve l'intrus.",
            [("le train", False), ("le paquebot", False), ("le traîneau", False), ("la fusée", True)],
            ["Ouvre la fiche " + FICHE + ".", "Fogg voyage en 1872, il y a très longtemps.", "On n'allait pas dans l'espace en 1872."]),
        "lieutenant": vf(
            "Passepartout compare sa carte et la voie ferrée qui défile. Pour chaque phrase, choisis vrai ou faux, puis la phrase de la fiche qui parle de la distance à vol d'oiseau.",
            [("À vol d'oiseau, c'est la distance en ligne droite.", True, "Sans aucun détour."),
             ("La voie ferrée est en général plus courte que la distance à vol d'oiseau.", False, "Elle fait des détours : elle est plus longue."),
             ("La légende explique les couleurs et les symboles de la carte.", True, "C'est son rôle."),
             ("Sans échelle, on peut quand même calculer les vraies distances.", False, "L'échelle est indispensable.")],
            ["La ligne droite est le chemin le plus court.", "Le train contourne les montagnes et les lacs.", "Pour la justification : cherche « ligne droite »."],
            J("Quelle phrase de la fiche parle de la distance à vol d'oiseau ?", F.T_VOL, [F.T_ECHELLE, F.T_LEGENDE, F.T_CALCUL], pos=2)),
        "second": qcm(
            "Le chef de train interroge Passepartout sur l'Amérique de 1872. Réponds, puis choisis la phrase de la fiche sur la voie ferrée qui traverse les États-Unis.",
            [("Depuis quelle année peut-on traverser les États-Unis en train ?", ["1789", "1869", "1886", "1903"], 1, "La même année que le canal de Suez."),
             ("Sur une carte où 1 cm = 500 km, une voie ferrée de 4 500 km mesure…", ["4,5 cm", "9 cm", "45 cm", "90 cm"], 1, "4 500 ÷ 500 = 9."),
             ("Pourquoi Fogg ne prend-il ni l'avion ni l'automobile ?", ["il a peur", "ils n'existent pas encore", "ils sont trop lents", "ils sont trop chers"], 1, "Automobile à essence : 1886 ; avion : 1903."),
             ("Quel élément de la carte permet de savoir où est le nord ?", ["la légende", "le titre", "l'orientation", "l'échelle"], 2, "La flèche du nord.")],
            ["Le canal de Suez et la voie ferrée datent de la même année.", "Pour passer de la réalité à la carte, on divise.", "Pour la justification : cherche « côte du Pacifique »."],
            J("Quelle phrase de la fiche parle de la voie ferrée qui traverse les États-Unis ?", F.T_TRANSCONT, [F.T_VAPEUR, F.T_FOGG, F.T_AMERIQUE], pos=0)),
    }
    d["e4-4"] = {
        "lieutenant": ordre(
            "Passepartout dessine une frise des inventions dans le journal. Remets ces événements dans l'ordre, du plus ancien au plus récent, puis choisis la phrase de la fiche qui date l'automobile et l'avion.",
            [("une voie ferrée traverse les États-Unis", "mai 1869"), ("le canal de Suez est inauguré", "novembre 1869"), ("le tour du monde de Phileas Fogg", "1872"),
             ("la première automobile à essence", "1886"), ("le premier vol d'un avion à moteur", "1903")],
            ["Les deux premiers événements ont lieu la même année.", "Fogg voyage avant l'automobile et l'avion.", "Pour la justification : cherche « 1903 »."],
            J("Quelle phrase de la fiche date l'automobile et l'avion ?", F.T_AVION, [F.T_VAPEUR, F.T_TRANSCONT, F.T_FOGG], pos=3)),
        "second": ordre(
            "Passepartout reconstitue la traversée de l'Amérique, de l'arrivée sur la côte du Pacifique au départ vers l'Europe. Remets les étapes dans l'ordre, puis choisis la phrase de la fiche qui raconte cette traversée.",
            ["le paquebot de Yokohama arrive à San Francisco", "le train part de San Francisco vers l'est", "le train repart de Fort Kearney sans les voyageurs",
             "un traîneau à voile les conduit sur la neige jusqu'à Omaha", "un train les mène à Chicago puis à New York", "le navire Henrietta quitte New York vers l'Europe"],
            ["Tout commence à San Francisco, sur la côte du Pacifique.", "Le traîneau ne sert qu'après avoir manqué le train.", "Pour la justification : cherche « Fort Kearney »."],
            J("Quelle phrase de la fiche raconte la traversée de l'Amérique ?", F.T_AMERIQUE, [F.T_TRANSCONT, F.T_FOGG, F.T_VAPEUR], pos=1)),
    }
    return d
