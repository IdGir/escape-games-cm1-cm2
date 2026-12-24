"""Salle 3 « Le faubourg Saint-Antoine et la Bastille » : grades mousse, lieutenant, second (fiche : le 14 juillet 1789)."""
from aide import *
from declaration_commun import herite
from fiches import *

FICHE = "« Le 14 juillet 1789 : la prise de la Bastille »"


def donnees(svg, bloc):
    d = {}
    d["e3-1"] = {
        "mousse": ordre(
            "Rose raconte sa journée du 14 juillet. Remets les étapes dans l'ordre.",
            [("on prend des fusils", "le matin"), ("on va chercher de la poudre à la Bastille", "ensuite"), ("la Bastille est prise", "à la fin")],
            ["Ouvre la fiche " + FICHE + ".", "D'abord les fusils, puis la poudre.", "La prise vient à la fin."]),
        "lieutenant": herite(bloc("e3-1", "timonier"), "ordre",
            "Remets les événements de juillet 1789 dans l'ordre chronologique, puis choisis la phrase de la fiche qui dit où les Parisiens prennent des fusils.",
            ["L'inquiétude vient avant la journée.", "Les Invalides le matin, la Bastille l'après-midi.", "Pour la justification : cherche « hôtel des Invalides »."],
            J("Quelle phrase de la fiche dit où les Parisiens prennent des fusils ?", C_INVALIDES, [C_POUDRE, C_PRISE, C_PEUR], pos=1)),
        "second": ordre(
            "Rose a retrouvé des copeaux où elle avait noté des événements de 1789 à 1880. Remets-les dans l'ordre chronologique, puis choisis la phrase de la fiche qui explique pourquoi les Parisiens ont peur.",
            ["des soldats du roi sont rassemblés autour de Paris", "les Parisiens prennent des fusils aux Invalides", "la Bastille est prise",
             "la forteresse commence à être démolie", "la fête de la Fédération célèbre l'unité de la nation", "le 14 juillet devient la fête nationale"],
            ["La peur vient avant la journée.", "1789, puis 1790, puis 1880.", "Pour la justification : cherche « dispersée par la force »."],
            J("Quelle phrase de la fiche explique pourquoi les Parisiens ont peur en juillet 1789 ?", C_PEUR, [C_SYMBOLE, C_INVALIDES, C_DEMOLIE], pos=0)),
    }
    d["e3-2"] = {
        "mousse": qcm(
            "Rose te pose deux questions sur la Bastille. Réponds.",
            [("Qu'est-ce que la Bastille ?", ["une forteresse-prison", "une église", "une boulangerie", "un jardin"], 0, "Une forteresse avec de hautes tours."),
             ("Quel jour la Bastille est-elle prise ?", ["le 14 juillet 1789", "le 1er janvier 1789", "le 25 décembre 1789", "le 1er mai 1789"], 0, "C'est notre fête nationale.")],
            ["Ouvre la fiche " + FICHE + ".", "On y enfermait des prisonniers.", "C'est aujourd'hui la fête nationale."]),
        "lieutenant": herite(bloc("e3-2", "timonier"), "qcm",
            "Réponds aux questions de Rose, puis choisis la phrase de la fiche qui explique pourquoi la Bastille est un symbole.",
            ["Il y avait très peu de prisonniers.", "Un symbole : enfermer sans jugement.", "Pour la justification : cherche « sans jugement »."],
            J("Quelle phrase de la fiche explique pourquoi la Bastille est un symbole ?", C_SYMBOLE, [C_PRISE, C_POUDRE, C_DEMOLIE], pos=3)),
        "second": qcm(
            "Rose réfléchit à voix haute. Réponds à ses questions de raisonnement, puis choisis la phrase de la fiche qui dit combien de prisonniers on trouve à la Bastille.",
            [("La Bastille ne contenait que sept prisonniers. Pourquoi sa prise compte-t-elle autant ?", ["parce qu'elle représentait le pouvoir du roi d'enfermer sans jugement", "parce qu'elle contenait le trésor du roi", "parce que le roi y habitait", "parce que c'était la plus grande prison d'Europe"], 0, "C'est un symbole."),
             ("Pourquoi les Parisiens vont-ils à la Bastille après les Invalides ?", ["ils ont des fusils mais il leur faut de la poudre", "ils veulent y loger", "ils y cherchent du pain", "ils veulent y rencontrer le roi"], 0, "Sans poudre, un fusil ne sert à rien."),
             ("Pourquoi choisit-on le 14 juillet pour la fête de la Fédération, en 1790 ?", ["pour fêter l'unité de la nation un an après la Bastille", "parce que c'est l'anniversaire du roi", "parce que c'est le premier jour de l'été", "par hasard"], 0, "Un an jour pour jour."),
             ("Depuis quand le 14 juillet est-il la fête nationale ?", ["depuis une loi de 1880", "depuis 1789", "depuis 1790", "depuis 1944"], 0, "La loi du 6 juillet 1880.")],
            ["Un symbole compte plus que le nombre de prisonniers.", "Un fusil sans poudre ne tire pas.", "Pour la justification : cherche « sept prisonniers »."],
            J("Quelle phrase de la fiche dit combien de prisonniers on trouve à la Bastille ?", C_PRISE, [C_SYMBOLE, C_FEDERATION, C_POUDRE], pos=2)),
    }
    d["e3-3"] = {
        "mousse": intrus(
            "Dans la boîte à souvenirs de Rose, un objet n'a rien à faire là. Trouve l'intrus.",
            [("une pierre de la Bastille", False), ("un fusil", False), ("un tonneau de poudre", False), ("un téléphone portable", True)],
            ["Ouvre la fiche " + FICHE + ".", "Pense à ce qui existait en 1789.", "Le téléphone n'existait pas en 1789."]),
        "lieutenant": herite(bloc("e3-3", "timonier"), "intrus",
            "Trouve l'étiquette qui ne parle pas du 14 juillet, puis choisis la phrase de la fiche qui parle de la fête de 1790.",
            ["La fête de la Fédération a lieu un 14 juillet.", "La fête nationale est fixée le 14 juillet.", "Pour la justification : cherche « Fédération »."],
            J("Quelle phrase de la fiche parle de la fête de 1790 ?", C_FEDERATION, [C_1880, C_DEMOLIE, C_PRISE], pos=0)),
        "second": intrus(
            "Rose a classé ses souvenirs par date. Une étiquette n'est pas de l'été 1789 : trouve l'intrus, puis choisis la phrase de la fiche qui dit ce que devient la forteresse.",
            [("les fusils pris aux Invalides, le 14 juillet", False), ("la poudre cherchée à la Bastille, le 14 juillet", False),
             ("le début de la démolition de la Bastille, en juillet", False), ("la Grande Peur dans les campagnes, pendant l'été", False),
             ("la fête de la Fédération, au Champ-de-Mars", True)],
            ["Lis bien les dates : une seule n'est pas de 1789.", "La fête de la Fédération a lieu un an plus tard.", "Pour la justification : cherche « démolie »."],
            J("Quelle phrase de la fiche dit ce que devient la forteresse ?", C_DEMOLIE, [C_FEDERATION, C_PRISE, C_SYMBOLE], pos=1)),
    }
    d["e3-4"] = {
        "lieutenant": herite(bloc("e3-4", "timonier"), "trous",
            "Complète l'affiche de Rose, puis choisis la phrase de la fiche qui date la fête nationale.",
            ["La prise de la Bastille : 1789.", "La Fédération : un an plus tard.", "Pour la justification : cherche « 6 juillet 1880 »."],
            J("Quelle phrase de la fiche date la fête nationale ?", C_1880, [C_FEDERATION, C_PRISE, C_PEUR], pos=2)),
        "second": trous(
            "Rose écrit le récit complet de la journée pour un journal. Complète-le, puis choisis la phrase de la fiche qui dit ce que cherchent les Parisiens à la Bastille.",
            "En juillet 1789, des [[soldats]] du roi entourent Paris. Le matin du 14 juillet, les Parisiens prennent des fusils aux [[Invalides]]. Ils vont ensuite à la Bastille, une [[forteresse]]-prison, chercher de la [[poudre]]. Elle est prise l'après-midi : on n'y trouve que [[sept]] prisonniers. Elle était le symbole du pouvoir [[absolu]] du roi.",
            ["soldats", "Invalides", "forteresse", "poudre", "sept", "absolu", "Tuileries", "pain", "cent", "partagé"],
            ["Les fusils viennent d'un grand hôtel militaire.", "La prison était presque vide.", "Pour la justification : cherche « pour y trouver de la poudre »."],
            J("Quelle phrase de la fiche dit ce que cherchent les Parisiens à la Bastille ?", C_POUDRE, [C_INVALIDES, C_SYMBOLE, C_PEUR], pos=3)),
    }
    return d
