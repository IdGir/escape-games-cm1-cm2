"""Salle 1 « Le village et son cahier de doléances » : grades mousse, lieutenant, second (fiche : la France en 1789)."""
from aide import *
from declaration_commun import herite, plan
from fiches import *
from schemas import pyramide

FICHE = "« La France en 1789 : trois ordres et une crise »"
ORDRES = [("clerge", "le clergé"), ("noblesse", "la noblesse"), ("tiers", "le tiers état")]


def donnees(svg, bloc):
    d = {}
    d["e1-1"] = {
        "mousse": tri(
            "Margot te présente des habitants. Range chaque personne dans son ordre.", ORDRES,
            [("le curé", "clerge"), ("le seigneur du château", "noblesse"), ("le paysan", "tiers")],
            ["Ouvre la fiche " + FICHE + ".", "Le curé est un homme d'Église.", "Le paysan est du tiers état."]),
        "lieutenant": herite(bloc("e1-1", "timonier"), "tri",
            "Range chaque personne dans son ordre, puis choisis la phrase de la fiche qui dit qui forme le tiers état.",
            ["Un abbé dirige un monastère : il est d'Église.", "Être riche ne rend pas noble.", "Pour la justification : cherche « immense majorité »."],
            J("Quelle phrase de la fiche dit qui forme le tiers état ?", A_TIERS, [A_ORDRES, A_NOBLESSE, A_CLERGE], pos=2)),
        "second": tri(
            "Margot a noté les personnes qui ont signé, lu ou entendu le cahier de doléances. Range chacune dans son ordre, puis choisis la phrase de la fiche qui dit ce que fait la noblesse.",
            ORDRES,
            [("l'abbé d'un grand monastère", "clerge"), ("une religieuse qui tient l'école des filles", "clerge"), ("le seigneur qui perçoit des droits sur les paysans", "noblesse"),
             ("un officier noble de l'armée du roi", "noblesse"), ("un riche marchand de grains", "tiers"), ("un avocat de la ville, bourgeois", "tiers"),
             ("un forgeron", "tiers"), ("une marquise qui vit à la cour", "noblesse")],
            ["La religieuse enseigne : c'est une femme d'Église.", "Un marchand riche reste du tiers état.", "Pour la justification : cherche « droits seigneuriaux »."],
            J("Quelle phrase de la fiche dit ce que fait la noblesse ?", A_NOBLESSE, [A_TIERS, A_PRIVILEGES, A_ROI], pos=0)),
    }
    d["e1-2"] = {
        "mousse": trous(
            "Complète le cahier de doléances du village.",
            "Les habitants se plaignent : le [[pain]] coûte trop cher. Ils écrivent un [[cahier]] de doléances pour le [[roi]].",
            ["pain", "cahier", "roi", "gâteau"],
            ["Ouvre la fiche " + FICHE + ".", "On se plaint du prix du pain.", "Le cahier est écrit pour le roi."]),
        "lieutenant": herite(bloc("e1-2", "timonier"), "trous",
            "Complète l'introduction du cahier de doléances, puis choisis la phrase de la fiche qui explique pourquoi le roi convoque les États généraux.",
            ["Les caisses du roi sont vides.", "Le cahier est écrit dans chaque paroisse.", "Pour la justification : cherche « trouver de l'argent »."],
            J("Quelle phrase de la fiche explique pourquoi le roi convoque les États généraux ?", A_CONVOQUE, [A_CAHIERS, A_ROI, A_CRISE], pos=1)),
        "second": trous(
            "Margot recopie les plaintes du cahier. Complète-les, puis choisis la phrase de la fiche qui décrit la crise de 1789.",
            "Après de mauvaises [[récoltes]], le pain devient très cher. Les caisses du roi sont [[vides]]. Le clergé et la noblesse ont des [[privilèges]] : ils échappent à la [[taille]], que paie le [[tiers état]]. Le roi est un monarque [[absolu]] : il décide seul des impôts.",
            ["récoltes", "vides", "privilèges", "taille", "tiers état", "absolu", "pleines", "dîme", "noblesse", "élu"],
            ["Le prix du pain dépend des récoltes.", "La taille est payée par le tiers état.", "Pour la justification : cherche « en crise »."],
            J("Quelle phrase de la fiche décrit la crise de 1789 ?", A_CRISE, [A_PRIVILEGES, A_CAHIERS, A_ORDRES], pos=3)),
    }
    d["e1-3"] = {
        "mousse": plan(
            "La société d'ordres", 3, ["le clergé", "la noblesse", "le tiers état"], ["le clergé", "la noblesse", "le tiers état"],
            "Place chaque nom sur son repère du dessin de Margot. Clique sur une étiquette, puis sur la case du repère.\n" + pyramide(False),
            ["Ouvre la fiche " + FICHE + ".", "Tout en bas, la bande la plus large : le tiers état.", "Le clergé est tout en haut, sous le roi."]),
        "lieutenant": plan(
            "La société d'ordres", 2, ["le roi", "le clergé", "la noblesse", "le tiers état"],
            ["le roi", "le clergé", "la noblesse", "le tiers état", "l'Assemblée nationale", "les philosophes"],
            "Place chaque nom sur son repère (deux étiquettes sont en trop), puis choisis la phrase de la fiche qui dit comment la société est divisée.\n" + svg("e1-3", "timonier"),
            ["Le roi est tout en haut.", "Deux étiquettes ne sont pas des ordres.", "Pour la justification : cherche « trois ordres »."],
            J("Quelle phrase de la fiche dit comment la société est divisée ?", A_ORDRES, [A_TIERS, A_ROI, A_PRIVILEGES], pos=0)),
        "second": plan(
            "La société d'ordres", 2, ["le roi", "le clergé", "la noblesse", "le tiers état"],
            ["le roi", "le clergé", "la noblesse", "le tiers état", "l'Assemblée nationale", "les philosophes", "la bourgeoisie seule", "les députés"],
            "Margot a ajouté des étiquettes trompeuses. Place les bons noms sur les repères (quatre sont en trop), puis choisis la phrase de la fiche qui dit qui décide des impôts.\n" + svg("e1-3", "timonier"),
            ["La bourgeoisie fait partie du tiers état : ce n'est pas un ordre à part.", "Les députés n'existent qu'aux États généraux.", "Pour la justification : cherche « monarque absolu »."],
            J("Quelle phrase de la fiche dit qui décide des impôts ?", A_ROI, [A_CONVOQUE, A_PRIVILEGES, A_CRISE], pos=2)),
    }
    d["e1-4"] = {
        "lieutenant": herite(bloc("e1-4", "timonier"), "qcm",
            "Réponds aux questions du curé, puis choisis la phrase de la fiche qui parle des privilèges.",
            ["Le roi de 1789 est Louis XVI.", "Les récoltes ont été mauvaises.", "Pour la justification : cherche « privilèges »."],
            J("Quelle phrase de la fiche parle des privilèges ?", A_PRIVILEGES, [A_NOBLESSE, A_CRISE, A_CLERGE], pos=1)),
        "second": qcm(
            "Le curé pose des questions de réflexion. Réponds, puis choisis la phrase de la fiche qui parle des cahiers de doléances.",
            [("Pourquoi le tiers état trouve-t-il les impôts injustes ?", ["parce que le clergé et la noblesse échappent à certains impôts", "parce qu'il n'y a pas d'impôts", "parce que le roi paie tout", "parce que les impôts sont trop bas"], 0, "Ce sont les privilèges."),
             ("Quel lien y a-t-il entre les mauvaises récoltes et la colère du peuple ?", ["moins de blé, donc du pain plus cher", "plus de blé, donc du pain gratuit", "aucun lien", "les récoltes ne concernent que les nobles"], 0, "Le pain est la base de l'alimentation."),
             ("Pourquoi les États généraux sont-ils une chance pour le tiers état ?", ["ses plaintes peuvent enfin être entendues par le roi", "il peut choisir un nouveau roi", "il n'y aura plus d'impôts du tout", "il pourra devenir noble"], 0, "Les cahiers de doléances accompagnent les députés."),
             ("Dans une monarchie absolue, qui décide des impôts ?", ["le roi", "les paysans", "les curés", "les philosophes"], 0, "Le roi fait les lois et décide des impôts.")],
            ["Les privilégiés échappent à la taille.", "Le pain dépend du blé.", "Pour la justification : cherche « printemps 1789 »."],
            J("Quelle phrase de la fiche parle des cahiers de doléances ?", A_CAHIERS, [A_CONVOQUE, A_CRISE, A_ORDRES], pos=3)),
    }
    return d
