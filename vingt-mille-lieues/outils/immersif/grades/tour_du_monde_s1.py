"""Salle 1 « Le Reform Club, à Londres » : grades mousse, lieutenant, second (fiche : le planisphère, continents et océans)."""
from aide import *
from tour_du_monde_commun import C, F, FICHES, plan

FICHE = FICHES[1]
CO = {n: (x, y) for n, x, y in C.CONTINENTS}
OC = {n: (x, y) for n, x, y in C.OCEANS}


def donnees(svg, bloc=None):
    d = {}
    d["e1-1"] = {
        "mousse": plan(
            "Le voleur a arraché trois étiquettes du planisphère du club. Place chaque continent sur son repère." + C.planisphere([2, 3, 4], "Trois continents à retrouver"),
            "Le planisphère du Reform Club", 3, ["l'Europe", "l'Afrique", "l'Asie"], ["l'Europe", "l'Afrique", "l'Asie"],
            ["Ouvre la fiche " + FICHE + ".", "Londres est en Europe, en haut au milieu de la carte.", "L'Asie est le très grand continent de droite."]),
        "lieutenant": plan(
            "Sur le planisphère du club, les noms des océans ont disparu aussi. Place chaque océan sur son repère, puis choisis la phrase de la fiche qui les nomme."
            + C.planisphere_oceans(range(5), "Les cinq océans du planisphère"),
            "Les océans du planisphère", 3, [n for n, _, _ in C.OCEANS], [n for n, _, _ in C.OCEANS] + ["la mer Méditerranée"],
            ["L'océan Atlantique est entre l'Europe et l'Amérique.", "L'Arctique est en haut, autour du pôle Nord ; l'Austral tout en bas.",
             "Pour la justification : cherche « cinq océans »."],
            J("Quelle phrase de la fiche nomme les océans ?", F.PL_OCEANS, [F.PL_CONT, F.PL_EAU, F.PL_ATLANTIQUE], pos=0)),
        "second": plan(
            "Monsieur Fogg teste ses futurs compagnons : sur ce planisphère, des repères marquent à la fois des océans et des continents. Place chaque étiquette, puis choisis la phrase de la fiche qui dit où se trouve l'Antarctique. Attention, deux étiquettes ne vont nulle part."
            + C.MG.avec_reperes("planisphere-muet", [OC["l'océan Pacifique"], OC["l'océan Atlantique"], OC["l'océan Indien"], OC["l'océan Austral"],
                                                     CO["l'Océanie"], CO["l'Antarctique"], CO["l'Amérique du Sud"]], "Océans et continents mêlés"),
            "Océans et continents", 3,
            ["l'océan Pacifique", "l'océan Atlantique", "l'océan Indien", "l'océan Austral", "l'Océanie", "l'Antarctique", "l'Amérique du Sud"],
            ["l'océan Pacifique", "l'océan Atlantique", "l'océan Indien", "l'océan Austral", "l'Océanie", "l'Antarctique", "l'Amérique du Sud", "l'Australie", "la mer Méditerranée"],
            ["L'océan Austral entoure l'Antarctique, tout en bas.", "L'Australie est un pays de l'Océanie : l'étiquette du continent est « l'Océanie ».",
             "Pour la justification : cherche « pôle Sud »."],
            J("Quelle phrase de la fiche dit où se trouve l'Antarctique ?", F.PL_ANTARCTIQUE, [F.PL_HEMIS, F.PL_DEFORME, F.PL_PACIFIQUE], pos=2)),
    }
    d["e1-2"] = {
        "mousse": tri(
            "Des fiches sont tombées du guéridon. Range chaque fiche : un continent (de la terre) ou un océan (de l'eau).",
            [("cont", "Un continent"), ("ocean", "Un océan")],
            [("l'Europe", "cont"), ("l'Afrique", "cont"), ("le Pacifique", "ocean"), ("l'Atlantique", "ocean")],
            ["Ouvre la fiche " + FICHE + ".", "Un continent, c'est une très grande terre.", "Un océan, c'est une immense étendue d'eau salée."]),
        "lieutenant": tri(
            "Les fiches du globe mélangent des continents, des océans et des pays. Range chaque fiche, puis choisis la phrase de la fiche qui donne la liste des continents.",
            [("cont", "Un continent"), ("ocean", "Un océan"), ("pays", "Un pays")],
            [("l'Asie", "cont"), ("l'Océanie", "cont"), ("l'Antarctique", "cont"), ("l'océan Indien", "ocean"), ("l'Arctique", "ocean"),
             ("l'Inde", "pays"), ("l'Angleterre", "pays")],
            ["Il y a sept continents.", "Attention : l'Océanie est un continent, malgré son nom.", "Pour la justification : cherche « très grandes étendues de terre »."],
            J("Quelle phrase de la fiche donne la liste des continents ?", F.PL_CONT, [F.PL_OCEANS, F.PL_ASIE, F.PL_DEF], pos=1)),
        "second": tri(
            "Monsieur Fogg trace l'équateur sur le planisphère. Range chaque continent ou océan selon sa place par rapport à l'équateur, puis choisis la phrase de la fiche qui le justifie." + C.planisphere_noms(),
            [("nord", "Entièrement au nord de l'équateur"), ("deux", "Traversé par l'équateur"), ("sud", "Entièrement au sud de l'équateur")],
            [("l'Europe", "nord"), ("l'océan Arctique", "nord"), ("l'Afrique", "deux"), ("l'océan Atlantique", "deux"), ("l'océan Pacifique", "deux"),
             ("l'Australie", "sud"), ("l'Antarctique", "sud"), ("l'océan Austral", "sud")],
            ["L'équateur passe au milieu de la carte.", "L'Atlantique et le Pacifique s'étendent d'un pôle à l'autre.", "Pour la justification : cherche « traverse l'Afrique »."],
            J("Quelle phrase de la fiche justifie ce classement ?", F.PL_HEMIS, [F.PL_EQUATEUR, F.PL_ANTARCTIQUE, F.PL_ATLANTIQUE], pos=0)),
    }
    d["e1-3"] = {
        "mousse": trous(
            "Le thé a coulé sur la note de monsieur Fogg. Remets les mots à leur place.",
            "Une carte de toute la Terre à plat s'appelle un [[planisphère]]. Les [[océans]] sont d'immenses étendues d'eau salée. Londres est en [[Europe]].",
            ["planisphère", "océans", "Europe", "déserts", "Afrique"],
            ["Ouvre la fiche " + FICHE + ".", "La carte du monde à plat a un nom en « -sphère ».", "Londres est sur le même continent que la France."]),
        "lieutenant": qcm(
            "Un membre du club veut parier contre vous. Réponds à ses questions, puis choisis la phrase de la fiche qui explique pourquoi un planisphère déforme les continents.",
            [("Quel est le plus grand océan ?", ["l'Atlantique", "l'Indien", "le Pacifique", "l'Arctique"], 2, "Fogg le traversera de Yokohama à San Francisco."),
             ("Quel est le plus vaste continent ?", ["l'Afrique", "l'Asie", "l'Europe", "l'Amérique du Nord"], 1, "C'est aussi le plus peuplé."),
             ("Quelle part de la surface de la Terre les océans couvrent-ils ?", ["moins de 30 %", "environ la moitié", "plus de 70 %", "100 %"], 2, "Il y a beaucoup plus d'eau que de terres."),
             ("Où les formes des continents sont-elles le plus déformées sur un planisphère ?", ["près des pôles", "sur l'équateur", "au centre de la carte", "nulle part"], 0, "On aplatit une sphère.")],
            ["Le Pacifique borde l'Asie et l'Amérique.", "Regarde comme le Groenland paraît grand en haut de la carte.", "Pour la justification : cherche « aplatit »."],
            J("Quelle phrase de la fiche explique pourquoi un planisphère déforme les continents ?", F.PL_DEFORME, [F.PL_DEF, F.PL_EAU, F.PL_EQUATEUR], pos=1)),
        "second": vf(
            "Les membres du club lancent des affirmations pour vous piéger. Pour chacune, choisis vrai ou faux, puis choisis la phrase de la fiche qui classe les océans par taille.",
            [("L'océan Indien est plus grand que l'océan Atlantique.", False, "L'Atlantique est le deuxième, l'Indien le troisième."),
             ("L'Arctique est le plus petit des cinq océans.", True, "Il entoure le pôle Nord."),
             ("L'Asie est le plus vaste et le plus peuplé des continents.", True, "C'est écrit dans la fiche."),
             ("L'Antarctique a des habitants permanents, comme l'Europe.", False, "Seuls des scientifiques y séjournent."),
             ("Un planisphère montre toute la surface de la Terre en une seule fois.", True, "Contrairement au globe, qu'il faut tourner.")],
            ["Le Pacifique, puis l'Atlantique, puis l'Indien.", "L'Antarctique est couvert de glace.", "Pour la justification : cherche « du plus grand au plus petit »."],
            J("Quelle phrase de la fiche classe les océans par taille ?", F.PL_RANG, [F.PL_OCEANS, F.PL_PACIFIQUE, F.PL_ATLANTIQUE], pos=3)),
    }
    d["e1-4"] = {
        "lieutenant": ordre(
            "Pour gagner le pari, il faut connaître les océans. Range-les du plus grand au plus petit, puis choisis la phrase de la fiche qui donne ce classement.",
            [("l'océan Pacifique", "le plus grand"), "l'océan Atlantique", "l'océan Indien", "l'océan Austral", ("l'océan Arctique", "le plus petit")],
            ["Le plus grand est celui que Fogg traversera de Yokohama à San Francisco.", "L'Atlantique arrive juste après.", "Pour la justification : cherche « du plus grand »."],
            J("Quelle phrase de la fiche classe les océans par taille ?", F.PL_RANG, [F.PL_OCEANS, F.PL_PACIFIQUE, F.PL_EAU], pos=2)),
        "second": qcm(
            "Avant le départ, monsieur Fogg pose ses questions de réflexion. Réponds, puis choisis la phrase de la fiche qui dit où passe l'équateur.",
            [("Fogg part de Londres et va toujours vers l'est. Quel océan devra-t-il traverser après l'Asie ?", ["l'Atlantique", "l'Arctique", "le Pacifique", "l'Austral"], 2, "Entre le Japon et l'Amérique."),
             ("Quel océan traversera-t-il en dernier, pour revenir en Europe ?", ["l'Atlantique", "l'Indien", "le Pacifique", "l'Arctique"], 0, "Entre New York et l'Angleterre."),
             ("Pourquoi Fogg ne traverse-t-il pas l'Antarctique ?", ["c'est un océan", "c'est un continent glacé, loin au sud, sans voie de passage", "il est trop petit", "il est au nord de Londres"], 1, "Il est autour du pôle Sud."),
             ("Quels continents l'équateur traverse-t-il ?", ["l'Europe et l'Amérique du Nord", "l'Afrique et l'Amérique du Sud", "l'Europe et l'Antarctique", "l'Antarctique et l'Arctique"], 1, "Regarde le milieu de la carte.")],
            ["Après le Japon vient le plus grand océan.", "L'Atlantique sépare l'Europe de l'Amérique.", "Pour la justification : cherche « traverse l'Afrique »."],
            J("Quelle phrase de la fiche dit où passe l'équateur ?", F.PL_HEMIS, [F.PL_EQUATEUR, F.PL_ATLANTIQUE, F.PL_CONT], pos=1)),
    }
    return d
