"""Salle 5 « L'imprimerie de Jeanne » : grades mousse, lieutenant, second (fiche : la Déclaration et les femmes de 1789)."""
from aide import *
from declaration_commun import herite
from fiches import *

FICHE = "« La Déclaration des droits de l'homme et du citoyen et les femmes de 1789 »"
OUI_NON = [("oui", "la Déclaration le proclame"), ("non", "elle ne le dit pas")]


def donnees(svg, bloc):
    d = {}
    d["e5-1"] = {
        "mousse": assoc(
            "Jeanne a composé deux articles en lettres de plomb. Relie chaque article à ce qu'il dit.",
            [("article 1", "les hommes naissent libres et égaux en droits"), ("article 6", "la loi est la même pour tous")],
            ["Ouvre la fiche " + FICHE + ".", "L'article 1 parle de liberté et d'égalité.", "L'article 6 parle de la loi."]),
        "lieutenant": herite(bloc("e5-1", "timonier"), "association",
            "Relie chaque article à ce qu'il proclame, puis choisis la phrase de la fiche qui cite les droits naturels.",
            ["L'article 2 cite quatre droits.", "L'article 4 dit ce qu'est la liberté.", "Pour la justification : cherche « résistance à l'oppression »."],
            J("Quelle phrase de la fiche cite les droits naturels ?", E_ART2, [E_ART1, E_ART4, E_ART13], pos=1)),
        "second": assoc(
            "Des lecteurs ont écrit à l'imprimerie pour raconter leur situation. Relie chaque situation à l'article de la Déclaration qui la protège, puis choisis la phrase de la fiche qui définit la liberté.",
            [("Un imprimeur veut publier un journal sans demander la permission.", "article 11"),
             ("Un riche marchand paie plus d'impôt qu'un pauvre journalier.", "article 13"),
             ("Un fils de paysan et un fils de noble sont jugés par la même loi.", "article 6"),
             ("Un voisin fait du bruit toute la nuit : sa liberté s'arrête là où elle gêne les autres.", "article 4"),
             ("Une famille réclame la sûreté et le droit de résister à l'oppression.", "article 2")],
            ["L'article 11 parle d'imprimer librement ; l'article 13, de l'impôt.", "La liberté s'arrête là où elle nuit aux autres.", "Pour la justification : cherche « ne nuit pas à autrui »."],
            J("Quelle phrase de la fiche définit la liberté ?", E_ART4, [E_ART2, E_ART6, E_ART11], pos=0)),
    }
    d["e5-2"] = {
        "mousse": tri(
            "Des clients racontent des choses sur la Déclaration. Range chaque phrase : vrai pour la Déclaration, ou non ?", OUI_NON,
            [("Les hommes naissent libres et égaux.", "oui"), ("La loi est la même pour tous.", "oui"), ("Le roi peut enfermer qui il veut.", "non")],
            ["Ouvre la fiche " + FICHE + ".", "La Déclaration parle de liberté et d'égalité.", "Enfermer sans jugement, c'était la Bastille."]),
        "lieutenant": herite(bloc("e5-2", "timonier"), "tri",
            "Range chaque phrase du journaliste, puis choisis la phrase de la fiche qui parle de l'impôt.",
            ["L'article 3 parle de la nation.", "Les femmes ne votent pas en 1789.", "Pour la justification : cherche « selon leurs moyens »."],
            J("Quelle phrase de la fiche parle de l'impôt ?", E_ART13, [E_ART6, E_ART11, E_ART2], pos=2)),
        "second": tri(
            "Jeanne relit les épreuves d'un journal. Range chaque phrase : la Déclaration le proclame, ou elle ne le dit pas. Attention aux pièges. Puis choisis la phrase de la fiche qui parle de la liberté d'opinion.", OUI_NON,
            [("Nul ne doit être inquiété pour ses opinions, même religieuses.", "oui"), ("La propriété est un droit naturel.", "oui"),
             ("La loi exprime la volonté générale.", "oui"), ("Les citoyens doivent tous payer exactement la même somme d'impôt.", "non"),
             ("Seuls les nobles peuvent imprimer des journaux.", "non"), ("Les femmes obtiennent le droit de vote.", "non"),
             ("La liberté permet de faire tout ce que l'on veut, même nuire aux autres.", "non")],
            ["L'impôt est réparti selon les moyens : pas la même somme pour tous.", "La liberté s'arrête là où elle nuit à autrui.", "Pour la justification : cherche « même religieuses »."],
            J("Quelle phrase de la fiche parle de la liberté d'opinion ?", E_ART11, [E_ART4, E_ART1, E_ART6], pos=1)),
    }
    d["e5-3"] = {
        "mousse": ordre(
            "Colette prépare la frise de 1789. Remets ces trois événements dans l'ordre.",
            [("la prise de la Bastille", "juillet"), ("la Déclaration des droits", "fin août"), ("la marche des femmes à Versailles", "octobre")],
            ["Ouvre la fiche " + FICHE + ".", "Juillet vient avant août.", "Octobre est le plus tard."]),
        "lieutenant": herite(bloc("e5-3", "timonier"), "ordre",
            "Remets les grands événements de 1789 dans l'ordre, puis choisis la phrase de la fiche qui date la Déclaration.",
            ["Mai, puis juin.", "Le 4 août précède le 26 août.", "Pour la justification : cherche « dix-sept articles »."],
            J("Quelle phrase de la fiche date la Déclaration ?", E_26AOUT, [E_5OCT, E_ART1, E_AUJ], pos=0)),
        "second": ordre(
            "Pour l'almanach de l'an prochain, Jeanne veut une frise qui va de 1789 jusqu'à aujourd'hui. Remets les événements dans l'ordre chronologique, puis choisis la phrase de la fiche qui parle des femmes et du vote.",
            ["l'Assemblée adopte la Déclaration des droits de l'homme et du citoyen", "des milliers de Parisiennes marchent jusqu'à Versailles",
             "le roi et sa famille sont ramenés à Paris, aux Tuileries", "Olympe de Gouges écrit la Déclaration des droits de la femme et de la citoyenne",
             "les Françaises obtiennent le droit de vote"],
            ["Le 26 août, puis le 5 octobre, puis le 6 octobre 1789.", "1791, puis 1944.", "Pour la justification : cherche « droits politiques »."],
            J("Quelle phrase de la fiche dit que les femmes n'ont pas les mêmes droits politiques ?", E_EXCLUES, [E_GOUGES, E_1944, E_6OCT], pos=3)),
    }
    d["e5-4"] = {
        "lieutenant": herite(bloc("e5-4", "timonier"), "vraifaux",
            "Pour chaque phrase, choisis vrai ou faux, puis choisis la phrase de la fiche qui parle d'Olympe de Gouges.",
            ["Les femmes réclament du pain.", "Le roi quitte Versailles le 6 octobre.", "Pour la justification : cherche « 1791 »."],
            J("Quelle phrase de la fiche parle d'Olympe de Gouges ?", E_GOUGES, [E_EXCLUES, E_1944, E_5OCT], pos=2)),
        "second": vf(
            "Jeanne et Colette discutent de l'avenir. Pour chaque phrase, choisis vrai ou faux, puis choisis la phrase de la fiche qui montre que la Déclaration compte encore aujourd'hui.",
            [("L'article 1 dit « les hommes » : en 1789, les femmes n'ont pas les mêmes droits politiques.", True, "Elles ne votent pas."),
             ("La marche des 5 et 6 octobre 1789 ramène le roi à Paris.", True, "Il s'installe au palais des Tuileries."),
             ("Olympe de Gouges écrit sa déclaration avant celle de 1789.", False, "Elle l'écrit en 1791, deux ans après."),
             ("Les Françaises votent pour la première fois au XIXe siècle.", False, "Elles obtiennent le droit de vote en 1944, au XXe siècle."),
             ("La Déclaration de 1789 fait encore partie des textes de la Constitution française.", True, "Elle est toujours en vigueur.")],
            ["1791 vient après 1789.", "1944 est au XXe siècle.", "Pour la justification : cherche « aujourd'hui »."],
            J("Quelle phrase de la fiche montre que la Déclaration compte encore aujourd'hui ?", E_AUJ, [E_26AOUT, E_GOUGES, E_ART1], pos=0)),
    }
    return d
