"""Salle 2 « Le canal de Suez » : grades mousse, lieutenant, second (fiche : se déplacer dans le monde, itinéraire, canaux et détroits)."""
from aide import *
from tour_du_monde_commun import C, F, FICHES, plan

FICHE = FICHES[2]


def donnees(svg, bloc=None):
    d = {}
    d["e2-1"] = {
        "mousse": ordre(
            "L'inspecteur Fix veut savoir par où passe monsieur Fogg. Remets ces trois villes dans l'ordre du voyage, de Londres vers l'est (vers la droite de la carte)."
            + C.itineraire(("Londres", "Suez", "Bombay"), "Trois villes du voyage", fleches=False),
            [("Londres", "le départ"), ("Suez", "le canal"), ("Bombay", "l'Inde")],
            ["Ouvre la fiche " + FICHE + ".", "On part de Londres, à gauche de la carte.", "L'est, c'est vers la droite de la carte."]),
        "lieutenant": ordre(
            "Fix exige le tour du monde complet, ville par ville. Sur la carte, remets les huit villes dans l'ordre du voyage vers l'est, puis choisis la phrase de la fiche qui donne cet itinéraire."
            + C.itineraire(("Londres", "Suez", "Bombay", "Calcutta", "Hong Kong", "Yokohama", "San Francisco", "New York"), "Huit villes du voyage", fleches=False),
            ["Londres", "Suez", "Bombay", "Calcutta", "Hong Kong", "Yokohama", "San Francisco", "New York"],
            ["Vers l'est, on va vers la droite de la carte.", "Après le Japon, on sort de la carte à droite et on rentre à gauche, en Amérique.",
             "Pour la justification : cherche « toujours vers l'est »."],
            J("Quelle phrase de la fiche donne l'itinéraire de Fogg ?", F.D_EST, [F.D_ITIN, F.D_CARDINAUX, F.D_SUEZ], pos=0)),
        "second": ordre(
            "Fix a recopié les escales des paquebots, de l'Italie au Japon, mais dans le désordre. Sur la carte, remets-les dans l'ordre du voyage, puis choisis la phrase de la fiche qui parle de l'escale de Singapour."
            + C.itineraire(("Brindisi", "Suez", "Aden", "Bombay", "Calcutta", "Singapour", "Hong Kong", "Yokohama"), "Les escales des paquebots", fleches=False),
            ["Brindisi", "Suez", "Aden", "Bombay", "Calcutta", "Singapour", "Hong Kong", "Yokohama"],
            ["Brindisi est en Italie : c'est là qu'on embarque.", "Aden est au bout de la mer Rouge ; Singapour est entre l'Inde et la Chine.",
             "Pour la justification : cherche « Singapour »."],
            J("Quelle phrase de la fiche parle de l'escale de Singapour ?", F.D_SINGAPOUR, [F.D_MALACCA, F.D_EST, F.D_ITIN], pos=1)),
    }
    d["e2-2"] = {
        "mousse": plan(
            "Fix déplie un plan du canal : trois noms ont disparu. Place chaque étiquette sur son repère." + C.suez(3, "Le canal de Suez (schéma)"),
            "Le canal de Suez", 3, C.SUEZ[:3], C.SUEZ[:3],
            ["Ouvre la fiche " + FICHE + ".", "Le nord est en haut : la mer Méditerranée est en haut.", "Le canal est le trait bleu qui relie les deux mers."]),
        "lieutenant": tri(
            "Fix range ses fiches de géographie. Classe chaque passage : creusé par les hommes ou naturel. Puis choisis la phrase de la fiche qui définit un détroit.",
            [("canal", "Creusé par les hommes (un canal)"), ("detroit", "Naturel (un détroit)")],
            [("le passage de Suez", "canal"), ("le passage de Panama", "canal"), ("le passage de Gibraltar", "detroit"), ("le passage de Malacca", "detroit")],
            ["Un canal est creusé ; un détroit existe naturellement entre deux terres.", "Suez et Panama ont été creusés.", "Pour la justification : cherche « passage naturel »."],
            J("Quelle phrase de la fiche définit un détroit ?", F.D_DETROIT, [F.D_CANAL, F.D_GIBRALTAR, F.D_MALACCA], pos=0)),
        "second": plan(
            "Fix déroule une carte du monde : quatre grands passages maritimes y sont marqués. Place chaque nom sur son repère, puis choisis la phrase de la fiche sur le détroit de Gibraltar. Attention, deux étiquettes ne vont nulle part."
            + C.planisphere_lieux([(lo, la) for _, lo, la in C.PASSAGES], "Les grands passages du monde"),
            "Les grands passages du monde", 2, [n for n, _, _ in C.PASSAGES],
            [n for n, _, _ in C.PASSAGES] + ["le cap de Bonne-Espérance", "le canal de la Manche"],
            ["Suez est entre l'Afrique et l'Asie ; Panama entre les deux Amériques.", "Gibraltar est à l'entrée de la Méditerranée, entre l'Espagne et le Maroc.",
             "Pour la justification : cherche « Gibraltar »."],
            J("Quelle phrase de la fiche parle du détroit de Gibraltar ?", F.D_GIBRALTAR, [F.D_PANAMA, F.D_DETROIT, F.D_SUEZ], pos=2)),
    }
    d["e2-3"] = {
        "mousse": vf(
            "Fix lance trois affirmations sur le canal. Pour chacune, choisis vrai ou faux.",
            [("Le canal de Suez relie deux mers.", True, "La Méditerranée et la mer Rouge."),
             ("Grâce au canal, les bateaux n'ont plus à faire le tour de l'Afrique.", True, "Le voyage est plus court."),
             ("Le canal de Suez est en France.", False, "Il est en Égypte.")],
            ["Ouvre la fiche " + FICHE + ".", "Regarde le plan : une mer en haut, une en bas.", "Suez est en Égypte."]),
        "lieutenant": qcm(
            "Fix vérifie que vous savez vous orienter. Réponds, puis choisis la phrase de la fiche sur les points cardinaux.",
            [("Sur la plupart des cartes, où est le nord ?", ["en bas", "en haut", "à gauche", "à droite"], 1, "La flèche du nord pointe vers le haut."),
             ("Fogg part de Londres vers l'Inde. Dans quelle direction va-t-il ?", ["vers l'ouest", "vers le nord", "vers l'est", "vers le sud"], 2, "L'Inde est à droite de Londres sur la carte."),
             ("En descendant le canal de Suez vers la mer Rouge, dans quelle direction navigue le Mongolia ?", ["vers le sud", "vers le nord", "vers l'ouest", "vers l'est"], 0, "La mer Rouge est en bas du plan."),
             ("Quel point cardinal est à l'opposé de l'est ?", ["le nord", "le sud", "l'ouest", "le haut"], 2, "Est et ouest sont opposés.")],
            ["Le nord est en haut, le sud en bas.", "L'est est à droite, l'ouest à gauche.", "Pour la justification : cherche « points cardinaux »."],
            J("Quelle phrase de la fiche parle des points cardinaux ?", F.D_CARDINAUX, [F.D_ITIN, F.D_EST, F.D_CANAL], pos=3)),
        "second": vf(
            "Fix a entendu des rumeurs sur le canal. Démêle le vrai du faux, puis choisis la phrase de la fiche qui dit comment on allait en Inde avant le canal.",
            [("Avant 1869, un navire allant de Londres à Bombay devait contourner toute l'Afrique.", True, "Par le cap de Bonne-Espérance."),
             ("Le canal de Suez relie l'océan Atlantique à l'océan Pacifique.", False, "C'est le rôle du canal de Panama."),
             ("Quand Fogg passe à Suez, en 1872, le canal est ouvert depuis moins de trois ans.", True, "Inauguré le 17 novembre 1869."),
             ("Le canal de Panama existait déjà lors du voyage de Fogg.", False, "Il ouvre en 1914, 42 ans plus tard."),
             ("Le détroit de Gibraltar a été creusé par les hommes.", False, "C'est un passage naturel.")],
            ["Le cap de Bonne-Espérance est au sud de l'Afrique.", "Suez : 1869 ; Panama : 1914.", "Pour la justification : cherche « contourner »."],
            J("Quelle phrase de la fiche dit comment on allait en Inde avant le canal ?", F.D_AFRIQUE, [F.D_SUEZ, F.D_CANAL, F.D_PANAMA], pos=0)),
    }
    d["e2-4"] = {
        "lieutenant": code(
            "Fix note des dates dans son carnet. Fogg passe à Suez en 1872. Calcule, puis choisis la phrase de la fiche qui date le canal de Panama.",
            [("Années entre l'inauguration du canal de Suez (1869) et le passage de Fogg (1872)", "3", 1, True),
             ("Années entre le passage de Fogg (1872) et l'ouverture du canal de Panama (1914)", "42", 2, True)],
            ["Suez est inauguré en 1869.", "1914 − 1872 = ?", "Pour la justification : cherche « Panama »."],
            J("Quelle phrase de la fiche date le canal de Panama ?", F.D_PANAMA, [F.D_SUEZ, F.D_GIBRALTAR, F.D_AFRIQUE], pos=1)),
        "second": qcm(
            "Fix pose sa dernière série de questions, les plus difficiles. Réponds, puis choisis la phrase de la fiche qui date et situe le canal de Suez.",
            [("Pourquoi le canal de Suez a-t-il rendu possible un tour du monde en 80 jours ?", ["il évite le grand détour par le sud de l'Afrique", "il traverse l'Inde", "il relie Londres à Paris", "il raccourcit la traversée du Pacifique"], 0, "C'est un raccourci entre l'Europe et l'Asie."),
             ("Un navire va de la mer Méditerranée à l'océan Indien. Dans quel ordre passe-t-il ?", ["mer Rouge, canal, Aden", "canal de Suez, mer Rouge, Aden", "Aden, canal, mer Rouge", "détroit de Gibraltar, canal de Panama"], 1, "Le canal d'abord, puis la mer Rouge."),
             ("Le canal de Suez sépare deux continents. Lesquels ?", ["l'Europe et l'Afrique", "l'Afrique et l'Asie", "l'Asie et l'Océanie", "l'Europe et l'Asie"], 1, "L'Égypte d'un côté, le Sinaï de l'autre."),
             ("Le détroit de Malacca, franchi par Fogg vers Hong Kong, relie…", ["l'océan Indien et la mer de Chine méridionale", "la Méditerranée et la mer Rouge", "l'Atlantique et le Pacifique", "la mer du Nord et la Manche"], 0, "Il passe près de Singapour.")],
            ["Avant le canal, il fallait faire le tour de l'Afrique.", "La mer Rouge s'ouvre sur l'océan Indien près d'Aden.", "Pour la justification : cherche « 17 novembre 1869 »."],
            J("Quelle phrase de la fiche date et situe le canal de Suez ?", F.D_SUEZ, [F.D_CANAL, F.D_PANAMA, F.D_MALACCA], pos=2)),
    }
    return d
