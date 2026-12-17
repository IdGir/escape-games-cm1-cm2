# -*- coding: utf-8 -*-
"""Génère europe/assets/data/enigmes.json (Le Traité perdu de Rome). Lancer : python gen_enigmes.py <dossier data>
À Bruxelles, le Traité de Rome de 1957 a disparu des archives. Les élèves, jeunes stagiaires de l'Union européenne,
reconstituent l'histoire de l'Europe depuis 1945 pour retrouver le texte. Chaque salle donne un mot-clé (un principe de
l'Europe) ; les cinq mots ouvrent le coffre, et le sixième nom est la devise « Unie dans la diversité ».
Personnages inventés ; les personnes réelles (Schuman, Monnet) ne parlent jamais."""
import json, os, sys
from schemas import carte_six

BO = "Programme d'histoire du cycle 3 (arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026), la construction européenne ; progression de l'enseignant : thème 7, année B, période 5"
SCHUMAN = "Conseil de l'UE, « La déclaration Schuman » (consilium.europa.eu) ; Commission européenne"
CECA = "France Diplomatie, « La Communauté européenne du charbon et de l'acier » ; BnF, « Passerelles »"
ELARG = "Commission européenne, « Ensemble dans l'Union » ; Eurostat (élargissements)"
BREXIT = "Commission européenne, « Questions et réponses sur le retrait du Royaume-Uni » (24 janvier 2020)"
EURO = "Banque centrale européenne (BCE) ; Banque de France"
INST = "Parlement européen ; vie-publique.fr (institutions européennes)"
SYMB = "Europa.eu, « L'UE pour les enfants » ; Union européenne (symboles)"


def E(id, titre, type_, consigne, source, correction, indices, cm1=None, cm2=None, commun=None, lecon="", cm2_seul=False):
    e = {"id": id, "titre": titre, "type": type_}
    if cm2_seul:
        e["niveaux"] = ["CM2"]
    e["consigne"] = consigne
    e["source"] = source
    e["correction"] = correction
    e["indices"] = indices
    if cm1 is not None: e["cm1"] = cm1
    if cm2 is not None: e["cm2"] = cm2
    if commun is not None: e["commun"] = commun
    e["lecon"] = lecon
    return e


def tri(cols, cartes):
    return {"colonnes": [{"id": i, "titre": t} for i, t in cols], "cartes": [{"txt": t, "col": c} for t, c in cartes]}


def qcm(qs):
    return {"questions": [{"q": q, "options": o, "bonne": b, "explication": x} for q, o, b, x in qs]}


def vf(affs):
    return {"affirmations": [{"txt": t, "vrai": v, "explication": x} for t, v, x in affs]}


def ordre(items):
    out = []
    for i, t in enumerate(items):
        d = {"txt": t[0] if isinstance(t, tuple) else t, "rang": i + 1}
        if isinstance(t, tuple):
            d["sous"] = t[1]
        out.append(d)
    return {"items": out}


def assoc(paires):
    return {"paires": [{"g": g, "d": d} for g, d in paires]}


def code(champs):
    return {"champs": [{"libelle": l, "valeur": v, "longueur": len(v)} for l, v in champs]}


def intrus(cartes):
    return {"cartes": [{"txt": t, "intrus": i} for t, i in cartes]}


def trous(texte, etiq):
    return {"texte": "<p>" + texte + "</p>", "etiquettes": etiq}


def plan(titre, col, cases, etiq):
    return {"titre": titre, "colonnes": col, "cases": [{"libelle": f"Repère {i + 1}", "reponse": r} for i, r in enumerate(cases)], "etiquettes": etiq}


FONDATEURS = ["la France", "l'Allemagne de l'Ouest", "l'Italie", "la Belgique", "les Pays-Bas", "le Luxembourg"]

S = []
# =================================================================== SALLE 1 — 1945, l'Europe en ruines (Paul, grand-père témoin)
S.append({"num": 1, "titre": "Salle n°1, 1945 — L'Europe en ruines et la réconciliation", "enigmes": [
    E("1-1", "La frise de la reconstruction", "ordre",
      {"cm1": "Paul, le grand-père de Léna, a dessiné sur des cartons les grandes étapes de la reconstruction de l'Europe, mais un courant d'air les a mélangés. Remets-les dans l'ordre, du plus ancien au plus récent.",
       "cm2": "Paul prépare une frise pour les jeunes stagiaires. Remets les événements de la construction européenne dans l'ordre chronologique."},
      BO + " ; " + SCHUMAN,
      "La guerre se termine en 1945 ; le plan Marshall aide l'Europe à se reconstruire à partir de 1948 ; Robert Schuman prononce sa déclaration le 9 mai 1950 ; le traité de Paris crée la CECA en 1951. En CM2 : la déclaration Schuman précède la CECA, et les traités de Rome (CEE) viennent en 1957.",
      {"cm1": ["La guerre se termine d'abord.", "La déclaration Schuman vient après la guerre.", "La CECA est la plus récente."],
       "cm2": ["Le plan Marshall aide à reconstruire.", "Schuman en 1950, la CECA en 1951.", "Rome est le plus récent."]},
      cm1=ordre([("la fin de la Seconde Guerre mondiale", "1945"), ("la déclaration de Robert Schuman", "9 mai 1950"), ("la création de la CECA", "1951")]),
      cm2=ordre([("la fin de la Seconde Guerre mondiale", "1945"), ("le plan Marshall aide l'Europe", "1948"), ("la déclaration de Robert Schuman", "9 mai 1950"),
                 ("le traité de Paris crée la CECA", "18 avril 1951"), ("les traités de Rome créent la CEE", "25 mars 1957")]),
      lecon="reconstruction"),
    E("1-2", "Chaque événement son explication", "association",
      {"cm1": "Paul montre de vieilles photos. Relie chaque événement à ce qu'il signifie.",
       "cm2": "Paul vérifie vos fiches. Relie chaque événement ou personne à son explication."},
      BO + " ; " + SCHUMAN,
      "En 1945, la guerre se termine et l'Europe est en ruines. Le 9 mai 1950, Robert Schuman propose de mettre en commun le charbon et l'acier. La réconciliation rapproche la France et l'Allemagne. En CM2 : le plan Marshall vient des États-Unis ; Jean Monnet a préparé le projet ; le 9 mai est devenu la Journée de l'Europe.",
      {"cm1": ["1945 : la guerre est finie.", "Le 9 mai 1950 : c'est la déclaration Schuman.", "Se réconcilier : redevenir amis."],
       "cm2": ["Le plan Marshall vient des États-Unis.", "Jean Monnet prépare le projet en secret.", "Le 9 mai est la Journée de l'Europe."]},
      cm1=assoc([("1945", "la guerre se termine, l'Europe est en ruines"), ("le 9 mai 1950", "la déclaration de Robert Schuman"),
                 ("la réconciliation", "la France et l'Allemagne redeviennent amies")]),
      cm2=assoc([("le plan Marshall", "les États-Unis aident l'Europe à se reconstruire, à partir de 1948"),
                 ("la déclaration Schuman", "mettre en commun le charbon et l'acier, le 9 mai 1950"),
                 ("Jean Monnet", "prépare en secret le projet de Robert Schuman"),
                 ("la Journée de l'Europe", "le 9 mai")]),
      lecon="reconstruction"),
    E("1-3", "La lettre du grand-père", "trous",
      {"cm1": "Paul a écrit une lettre à Léna, mais la pluie a effacé des mots. Complète-la avec les bonnes étiquettes.",
       "cm2": "Paul a rédigé une page pour votre dossier, mais des mots ont disparu. Complète-la."},
      BO + " ; " + SCHUMAN,
      "Après la guerre, l'Europe est en ruines : il faut reconstruire et se réconcilier. Le 9 mai 1950, Robert Schuman propose de mettre en commun le charbon et l'acier. En CM2 : le projet est préparé par Jean Monnet ; mettre en commun ces matériaux rend la guerre impossible entre la France et l'Allemagne.",
      {"cm1": ["La guerre est terminée.", "Il faut se réconcilier.", "Schuman parle du charbon et de l'acier."],
       "cm2": ["Jean Monnet prépare le projet.", "1950 est l'année de la déclaration.", "Le but : rendre la guerre impossible."]},
      cm1=trous("Après la [[guerre]], l'Europe est en [[ruines]]. Il faut reconstruire et surtout se [[réconcilier]]. Le 9 mai [[1950]], Robert [[Schuman]] propose de mettre en commun le charbon et l'[[acier]].",
                ["guerre", "ruines", "réconcilier", "1950", "Schuman", "acier", "1960", "Monnet", "pétrole"]),
      cm2=trous("Le 9 mai [[1950]], le Français Robert [[Schuman]] propose de mettre en commun le [[charbon]] et l'[[acier]]. Son projet a été préparé par [[Jean Monnet]]. Mettre en commun ces matériaux rend la [[guerre]] entre la France et l'Allemagne impossible.",
                ["1950", "Schuman", "charbon", "acier", "Jean Monnet", "guerre", "1914", "De Gaulle", "blé"]),
      lecon="reconstruction"),
    E("1-4", "L'examen des jeunes stagiaires", "qcm",
      "Avant de vous laisser partir, Paul vous pose les questions de l'examen des jeunes stagiaires de l'Union. Réponds.",
      BO + " ; " + SCHUMAN,
      "La Seconde Guerre mondiale se termine en 1945. Le 9 mai 1950, Robert Schuman propose de mettre en commun le charbon et l'acier ; Jean Monnet a préparé le projet en secret. Le 9 mai est devenu la Journée de l'Europe.",
      {"cm2": ["La guerre se termine en 1945.", "Schuman est ministre français.", "Monnet prépare le projet en secret."]},
      commun=qcm([("En quelle année la Seconde Guerre mondiale se termine-t-elle ?", ["1918", "1945", "1950", "1962"], 1, "L'Europe sort détruite de cette guerre."),
                  ("Qui propose, le 9 mai 1950, de mettre en commun le charbon et l'acier ?", ["Jean Monnet", "Charles de Gaulle", "Robert Schuman", "Konrad Adenauer"], 2, "Il est alors ministre français des Affaires étrangères."),
                  ("Qui a préparé ce projet en secret ?", ["Jean Monnet", "Robert Schuman", "Gustave Eiffel", "Jules Ferry"], 0, "Il dirigeait le plan de modernisation de la France."),
                  ("Quel jour est devenu la Journée de l'Europe ?", ["le 1er mai", "le 14 juillet", "le 9 mai", "le 25 mars"], 2, "En souvenir de la déclaration Schuman.")]),
      lecon="reconstruction", cm2_seul=True),
]})

# =================================================================== SALLE 2 — La CECA (Théo, ancien mineur)
S.append({"num": 2, "titre": "Salle n°2, la CECA — Mettre en commun le charbon et l'acier", "enigmes": [
    E("2-1", "La carte des six pays fondateurs", "plan",
      {"cm1": "Théo, l'ancien mineur, vous montre la carte des pays fondateurs, mais les noms se sont effacés. Place chaque nom sur son repère : clique sur une étiquette, puis sur la case du repère." + carte_six(4),
       "cm2": "Théo vous montre la carte des six pays fondateurs de la CECA. Place chaque nom sur son repère. Attention : il y a des étiquettes en trop." + carte_six(6)},
      BO + " ; " + CECA,
      "Les six pays fondateurs de la CECA sont la France, l'Allemagne de l'Ouest, l'Italie, la Belgique, les Pays-Bas et le Luxembourg. En CM2 : l'Espagne et le Royaume-Uni ne sont pas des fondateurs (ils rejoindront l'Europe bien plus tard).",
      {"cm1": ["La France est le grand pays à l'ouest.", "L'Italie a la forme d'une botte.", "La Belgique est un petit pays au nord."],
       "cm2": ["Les Pays-Bas sont tout au nord.", "Le Luxembourg est un tout petit pays.", "Deux étiquettes viennent de pays entrés plus tard."]},
      cm1=plan("La carte des pays fondateurs", 2, FONDATEURS[:4], FONDATEURS[:4]),
      cm2=plan("La carte des six pays fondateurs", 2, FONDATEURS, FONDATEURS + ["l'Espagne", "le Royaume-Uni"]),
      lecon="ceca"),
    E("2-2", "Les questions de Théo", "vraifaux",
      {"cm1": "Théo, qui a travaillé toute sa vie dans une mine de charbon, vous raconte la CECA. Pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Théo a recopié ce que disent les anciens de la mine sur la CECA. Pour chaque phrase, choisis vrai ou faux."},
      BO + " ; " + CECA,
      "La CECA met en commun le charbon et l'acier ; elle est fondée par six pays. Le charbon et l'acier servaient à fabriquer les armes. En CM2 : le traité de Paris la crée le 18 avril 1951 ; elle entre en vigueur le 23 juillet 1952 ; c'est la première organisation supranationale, dirigée par une Haute Autorité.",
      {"cm1": ["Le charbon est une source d'énergie.", "Six pays fondent la CECA.", "La CECA naît après la guerre, pas avant."],
       "cm2": ["Le traité de Paris date de 1951.", "Une organisation supranationale décide pour les pays membres.", "La CECA dure cinquante ans."]},
      cm1=vf([("La CECA met en commun le charbon et l'acier.", True, "C'est le cœur du projet de Schuman."),
              ("Six pays fondent la CECA.", True, "La France, l'Allemagne de l'Ouest, l'Italie et les trois du Benelux."),
              ("La CECA a été créée avant la guerre.", False, "Elle est créée en 1951, après la guerre.")]),
      cm2=vf([("Le traité de Paris crée la CECA le 18 avril 1951.", True, "Par la France, la RFA, l'Italie et le Benelux."),
              ("La CECA entre en vigueur le 23 juillet 1952.", True, "Après la ratification des six pays."),
              ("La CECA est la première organisation européenne supranationale.", True, "Ses décisions s'imposent aux États."),
              ("La CECA est dirigée par un roi.", False, "Par une Haute Autorité, présidée d'abord par Jean Monnet."),
              ("La CECA est prévue pour durer toujours.", False, "Pour cinquante ans : elle disparaît en 2002.")]),
      lecon="ceca"),
    E("2-3", "Ce qu'on met en commun", "tri",
      {"cm1": "Théo prépare un panneau : « Ce que les six pays mettent en commun » et « Ce qui reste à chaque pays ». Range chaque carte.",
       "cm2": "Théo prépare deux colonnes pour votre dossier : « Mis en commun » et « Reste national ». Range chaque carte."},
      BO + " ; " + CECA,
      "Les six pays mettent en commun le charbon et l'acier, et les décisions qui les concernent. Chaque pays garde son armée, ses impôts, ses écoles et ses routes. En CM2 : en partageant le charbon et l'acier, les pays ne peuvent plus préparer la guerre en secret.",
      {"cm1": ["Le charbon se met en commun.", "L'acier se met en commun.", "Chaque pays garde son armée."],
       "cm2": ["Les décisions sur l'acier sont communes.", "Les impôts restent nationaux.", "Mettre en commun empêche la guerre secrète."]},
      cm1=tri([("commun", "Mis en commun"), ("national", "Reste à chaque pays")],
              [("le charbon", "commun"), ("l'acier", "commun"), ("l'armée de chaque pays", "national"), ("les écoles de chaque pays", "national")]),
      cm2=tri([("commun", "Mis en commun"), ("national", "Reste à chaque pays")],
              [("le charbon", "commun"), ("le fer et l'acier", "commun"), ("les décisions sur le charbon et l'acier", "commun"),
               ("l'armée de chaque pays", "national"), ("les impôts de chaque pays", "national"), ("les routes et les écoles de chaque pays", "national")]),
      lecon="ceca"),
    E("2-4", "L'intrus de la liste", "intrus",
      "Théo a affiché la liste des six pays fondateurs de la CECA. Une carte a été glissée par erreur : elle nomme un pays entré bien plus tard. Trouve l'intruse.",
      BO + " ; " + CECA + " ; " + ELARG,
      "Les six pays fondateurs de la CECA sont la France, l'Allemagne de l'Ouest, l'Italie, la Belgique, les Pays-Bas et le Luxembourg. L'Espagne n'est pas un pays fondateur : elle rejoint la CEE en 1986, bien plus tard.",
      {"cm2": ["Relis la carte de la salle.", "L'Espagne n'entre qu'en 1986.", "Les six fondateurs sont tous en Europe de l'Ouest."]},
      commun=intrus([("la France", False), ("l'Allemagne de l'Ouest", False), ("l'Italie", False), ("la Belgique", False),
                     ("les Pays-Bas", False), ("le Luxembourg", False), ("l'Espagne", True)]),
      lecon="ceca", cm2_seul=True),
]})

# =================================================================== SALLE 3 — La CEE, le marché commun, les élargissements (Camille, archiviste)
S.append({"num": 3, "titre": "Salle n°3, la CEE — Le marché commun et les élargissements", "enigmes": [
    E("3-1", "La frise des élargissements", "ordre",
      {"cm1": "Camille, l'archiviste de Bruxelles, installe la frise des élargissements de l'Europe. Remets les étapes dans l'ordre, de la plus ancienne à la plus récente.",
       "cm2": "Camille vous confie la grande frise des élargissements. Remets les événements dans l'ordre chronologique."},
      BO + " ; " + ELARG,
      "Les traités de Rome créent la CEE en 1957 ; l'Espagne et le Portugal entrent en 1986 ; dix nouveaux pays entrent en 2004 ; le Royaume-Uni sort en 2020. En CM2 : le Royaume-Uni entre en 1973, la Grèce en 1981, l'Union européenne remplace la CEE en 1993, la Croatie entre en 2013.",
      {"cm1": ["Rome est le plus ancien.", "2004 est un grand élargissement.", "Le Brexit est le plus récent."],
       "cm2": ["Le Royaume-Uni entre en 1973, puis sort en 2020.", "L'Union européenne naît en 1993.", "La Croatie entre en 2013."]},
      cm1=ordre([("les six pays fondateurs signent les traités de Rome", "1957"), ("l'Espagne et le Portugal rejoignent la CEE", "1986"),
                 ("dix nouveaux pays rejoignent l'Union", "2004"), ("le Royaume-Uni quitte l'Union", "2020")]),
      cm2=ordre([("les traités de Rome créent la CEE", "25 mars 1957"), ("le Royaume-Uni rejoint la CEE", "1973"), ("la Grèce entre", "1981"),
                 ("l'Espagne et le Portugal entrent", "1986"), ("l'Union européenne remplace la CEE", "1993"), ("dix nouveaux pays rejoignent l'Union", "2004"),
                 ("la Croatie entre", "2013"), ("le Royaume-Uni sort : le Brexit", "2020")]),
      lecon="cee"),
    E("3-2", "Les pays et leur année", "association",
      {"cm1": "Camille a mélangé ses fiches. Relie chaque pays à l'année où il est entré dans l'Europe.",
       "cm2": "Camille vérifie le catalogue des adhésions. Relie chaque pays à son année d'entrée."},
      BO + " ; " + ELARG,
      "La Grèce entre en 1981 ; l'Espagne et le Portugal en 1986 ; dix nouveaux pays entrent en 2004. En CM2 : le Royaume-Uni entre en 1973 ; l'Autriche, la Finlande et la Suède entrent en 1995 ; la Croatie entre en 2013.",
      {"cm1": ["La Grèce entre avant l'Espagne.", "1986 : deux pays de la péninsule ibérique.", "2004 : le grand élargissement."],
       "cm2": ["Le Royaume-Uni entre en 1973.", "1995 : trois pays du nord.", "La Croatie est la plus récente."]},
      cm1=assoc([("la Grèce", "1981"), ("l'Espagne et le Portugal", "1986"), ("dix nouveaux pays", "2004")]),
      cm2=assoc([("le Royaume-Uni", "1973"), ("la Grèce", "1981"), ("l'Espagne et le Portugal", "1986"),
                 ("l'Autriche, la Finlande et la Suède", "1995"), ("la Croatie", "2013")]),
      lecon="cee"),
    E("3-3", "Les questions de l'archiviste", "qcm",
      {"cm1": "Des visiteurs posent des questions à Camille sur le marché commun. Aide-la à répondre.",
       "cm2": "Camille répond aux questions d'un journaliste sur la CEE et le Brexit. Aide-la."},
      BO + " ; " + ELARG + " ; " + BREXIT,
      "Le marché commun permet aux marchandises et aux personnes de circuler librement. Les traités de Rome créent la CEE en 1957. Depuis 2020, l'Union compte 27 États membres. En CM2 : le Royaume-Uni quitte l'UE le 31 janvier 2020 ; le traité de Maastricht transforme la CEE en Union européenne en 1993 ; en 2004, dix pays entrent d'un coup.",
      {"cm1": ["Un marché commun : échanger librement.", "Les traités de Rome : 1957.", "27 pays depuis 2020."],
       "cm2": ["Le Brexit : 31 janvier 2020.", "Maastricht : 1993.", "2004 : dix pays."]},
      cm1=qcm([("Qu'est-ce qu'un marché commun ?", ["des pays qui échangent librement entre eux", "un marché qui ne vend qu'un produit", "une armée commune", "une monnaie unique"], 0, "Marchandises, services, personnes et capitaux y circulent librement."),
               ("Quels traités créent la CEE ?", ["les traités de Rome", "le traité de Paris", "le traité de Maastricht", "le traité de Versailles"], 0, "Signés le 25 mars 1957."),
               ("Combien d'États l'Union compte-t-elle depuis 2020 ?", ["15", "21", "27", "28"], 2, "Depuis le départ du Royaume-Uni.")]),
      cm2=qcm([("À quelle date les traités de Rome sont-ils signés ?", ["le 9 mai 1950", "le 18 avril 1951", "le 25 mars 1957", "le 1er janvier 1999"], 2, "Ils créent la CEE et Euratom."),
               ("Quand le Royaume-Uni quitte-t-il l'Union européenne ?", ["le 31 janvier 2020", "le 23 juin 2016", "le 1er janvier 2021", "le 1er janvier 1993"], 0, "C'est le Brexit ; une période de transition suit jusqu'au 31 décembre 2020."),
               ("Quel traité transforme la CEE en Union européenne ?", ["le traité de Rome", "le traité de Paris", "le traité de Maastricht", "le traité de Lisbonne"], 2, "En 1993."),
               ("Combien de pays entrent dans l'Union en 2004 ?", ["deux", "cinq", "dix", "vingt"], 2, "Le plus grand élargissement de son histoire.")]),
      lecon="cee"),
    E("3-4", "Entrer ou sortir", "tri",
      "Camille prépare deux panneaux pour les archives : « Un pays qui entre » et « Un pays qui sort ». Range chaque carte.",
      BO + " ; " + ELARG + " ; " + BREXIT,
      "La Grèce (1981), l'Espagne et le Portugal (1986), dix pays en 2004 et la Croatie (2013) sont des adhésions. Le Royaume-Uni, lui, sort de l'Union en 2020 : c'est le seul retrait de l'histoire de l'Union.",
      {"cm2": ["Une adhésion : le pays rejoint l'Union.", "Un retrait : le pays quitte l'Union.", "Le Brexit est un retrait."]},
      commun=tri([("adhesion", "Un pays qui entre"), ("retrait", "Un pays qui sort")],
                 [("la Grèce en 1981", "adhesion"), ("l'Espagne et le Portugal en 1986", "adhesion"), ("dix pays en 2004", "adhesion"),
                  ("la Croatie en 2013", "adhesion"), ("le Royaume-Uni en 2020", "retrait")]),
      lecon="cee", cm2_seul=True),
]})

# =================================================================== SALLE 4 — L'euro et les institutions (Marc, guide au Parlement)
S.append({"num": 4, "titre": "Salle n°4, l'euro et les institutions — Élire ses députés", "enigmes": [
    E("4-1", "Chaque institution son rôle", "association",
      {"cm1": "Marc, guide au Parlement européen, explique les institutions. Relie chaque institution à son rôle.",
       "cm2": "Marc prépare une affiche « Comment fonctionne l'Union ». Relie chaque institution à son rôle."},
      BO + " ; " + INST,
      "Le Parlement européen réunit les députés élus par les citoyens ; la Commission européenne propose les lois ; la Cour de justice veille au respect du droit. En CM2 : le Conseil de l'Union européenne réunit les ministres des États ; le Parlement est élu au suffrage universel direct depuis 1979.",
      {"cm1": ["Les députés sont élus.", "La Commission propose.", "La Cour juge."],
       "cm2": ["Le Parlement est élu depuis 1979.", "Le Conseil réunit les ministres.", "La Cour veille au droit."]},
      cm1=assoc([("le Parlement européen", "les citoyens élisent leurs députés"), ("la Commission européenne", "propose les lois"),
                 ("la Cour de justice", "veille au respect du droit")]),
      cm2=assoc([("le Parlement européen", "élu au suffrage universel direct depuis 1979"), ("la Commission européenne", "propose les lois et veille au respect des traités"),
                 ("le Conseil de l'Union européenne", "réunit les ministres des États membres"), ("la Cour de justice", "veille au respect du droit européen")]),
      lecon="institutions"),
    E("4-2", "Europe ou France ?", "tri",
      {"cm1": "Marc montre deux colonnes : « Les institutions de l'Union européenne » et « Les institutions de la France ». Range chaque carte.",
       "cm2": "Marc prépare un jeu pour les visiteurs. Range chaque institution dans la bonne colonne."},
      BO + " ; " + INST,
      "Le Parlement européen, la Commission européenne et la Cour de justice sont des institutions de l'Union. L'Assemblée nationale et le Sénat sont des institutions de la France. En CM2 : le Conseil de l'Union européenne appartient à l'Union.",
      {"cm1": ["Le Parlement européen est européen.", "L'Assemblée nationale est française.", "La Commission est européenne."],
       "cm2": ["Le Sénat est français.", "Le Conseil de l'UE est européen.", "La Cour de justice de l'UE est européenne."]},
      cm1=tri([("ue", "Institutions de l'Union européenne"), ("fr", "Institutions de la France")],
              [("le Parlement européen", "ue"), ("la Commission européenne", "ue"), ("le Parlement français", "fr"), ("le gouvernement français", "fr")]),
      cm2=tri([("ue", "Institutions de l'Union européenne"), ("fr", "Institutions de la France")],
              [("le Parlement européen", "ue"), ("la Commission européenne", "ue"), ("le Conseil de l'Union européenne", "ue"), ("la Cour de justice de l'UE", "ue"),
               ("l'Assemblée nationale", "fr"), ("le Sénat", "fr")]),
      lecon="institutions"),
    E("4-3", "Vrai ou faux sur l'euro", "vraifaux",
      {"cm1": "Un visiteur raconte n'importe quoi sur l'euro. Pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Marc relit les panneaux de l'exposition sur l'euro. Pour chaque phrase, choisis vrai ou faux."},
      BO + " ; " + EURO,
      "L'euro est la monnaie de plusieurs pays d'Europe, mais pas de tous. Les citoyens élisent leurs députés européens. En CM2 : l'euro devient la monnaie des banques le 1er janvier 1999 ; les pièces et billets circulent depuis le 1er janvier 2002 ; la zone euro compte vingt et un pays depuis 2026 ; le Parlement est élu au suffrage universel depuis 1979.",
      {"cm1": ["L'euro n'est pas partout.", "Tous les pays n'ont pas l'euro.", "Les députés sont élus par les citoyens."],
       "cm2": ["1999 : monnaie des banques.", "2002 : pièces et billets.", "Vingt et un pays depuis 2026."]},
      cm1=vf([("L'euro est la monnaie de plusieurs pays d'Europe.", True, "C'est la monnaie unique de la zone euro."),
              ("Tous les pays de l'Union utilisent l'euro.", False, "Certains gardent leur propre monnaie."),
              ("Les citoyens européens élisent leurs députés.", True, "Au Parlement européen.")]),
      cm2=vf([("L'euro devient la monnaie des banques le 1er janvier 1999.", True, "D'abord sans pièces ni billets."),
              ("Les pièces et les billets en euros circulent depuis le 1er janvier 2002.", True, "Dans douze pays au départ."),
              ("Le Parlement européen est élu au suffrage universel depuis 1979.", True, "Par les citoyens européens."),
              ("Depuis 2026, la zone euro compte vingt et un pays.", True, "Avec l'entrée de la Bulgarie le 1er janvier 2026."),
              ("La Commission européenne réunit les ministres des États.", False, "C'est le rôle du Conseil de l'Union européenne.")]),
      lecon="institutions"),
    E("4-4", "Le code des archives", "code",
      "Le tiroir des archives s'ouvre avec trois nombres. Marc a laissé un indice : « L'année du traité de Paris qui crée la CECA, l'année des traités de Rome, puis l'année où les billets en euros sont mis en circulation. » Trouve les trois nombres.",
      BO + " ; " + CECA + " ; " + EURO,
      "Le traité de Paris crée la CECA en 1951 ; les traités de Rome sont signés en 1957 ; les billets en euros sont mis en circulation le 1er janvier 2002. Le code est donc 1951, 1957, 2002.",
      {"cm2": ["Le traité de Paris date de 1951.", "Les traités de Rome datent de 1957.", "Les billets en euros : 2002."]},
      commun=code([("Année du traité de Paris (CECA)", "1951"), ("Année des traités de Rome", "1957"), ("Année des billets en euros", "2002")]),
      lecon="institutions", cm2_seul=True),
]})

# =================================================================== SALLE 5 — Vivre en Europe (Sofia, étudiante Erasmus)
S.append({"num": 5, "titre": "Salle n°5, vivre en Europe — Les symboles et la devise", "enigmes": [
    E("5-1", "Les symboles de l'Europe", "association",
      {"cm1": "Sofia, étudiante Erasmus, présente les symboles de l'Europe. Relie chaque symbole à ce qu'il est.",
       "cm2": "Sofia prépare une affiche des symboles de l'Union. Relie chaque symbole à sa signification."},
      BO + " ; " + SYMB,
      "Le drapeau porte douze étoiles d'or sur fond bleu ; l'hymne est l'« Ode à la joie » de Beethoven ; le 9 mai est la Journée de l'Europe ; la devise est « Unie dans la diversité ». En CM2 : ces symboles rappellent l'unité des Européens malgré leurs différences.",
      {"cm1": ["Le drapeau a des étoiles.", "L'hymne est une musique.", "Le 9 mai : la journée de l'Europe."],
       "cm2": ["Douze étoiles sur fond bleu.", "L'« Ode à la joie » est de Beethoven.", "La devise : « Unie dans la diversité »."]},
      cm1=assoc([("le drapeau", "douze étoiles d'or sur fond bleu"), ("l'hymne", "l'« Ode à la joie » de Beethoven"),
                 ("le 9 mai", "la Journée de l'Europe")]),
      cm2=assoc([("le drapeau", "douze étoiles d'or sur fond bleu"), ("l'hymne", "l'« Ode à la joie » de Beethoven"),
                 ("le 9 mai", "la Journée de l'Europe, en souvenir de Schuman"), ("la devise", "« Unie dans la diversité »")]),
      lecon="citoyen"),
    E("5-2", "Ce que change l'Europe pour les enfants", "tri",
      {"cm1": "Sofia demande ce que l'Union européenne change pour vous. Range chaque carte : « Ce que l'Europe permet » ou « Ce qui ne dépend pas de l'Europe » ?",
       "cm2": "Sofia prépare deux panneaux pour une journée des écoles. Range chaque carte."},
      BO + " ; " + SYMB,
      "L'Europe permet de voyager librement, d'étudier avec Erasmus+, de travailler avec eTwinning et de faire respecter des règles communes. La cantine de l'école et les horaires de classe dépendent de chaque pays. En CM2 : l'espace Schengen supprime les contrôles aux frontières intérieures.",
      {"cm1": ["Voyager sans frontière : c'est l'Europe.", "Erasmus+ : c'est l'Europe.", "La cantine : c'est chaque pays."],
       "cm2": ["L'espace Schengen est européen.", "eTwinning relie les classes européennes.", "Les horaires de classe sont nationaux."]},
      cm1=tri([("ue", "Ce que l'Europe permet"), ("pays", "Ce qui dépend de chaque pays")],
              [("voyager librement entre les pays", "ue"), ("partir étudier avec Erasmus+", "ue"), ("le menu de la cantine", "pays"), ("les horaires de la classe", "pays")]),
      cm2=tri([("ue", "Ce que l'Europe permet"), ("pays", "Ce qui dépend de chaque pays")],
              [("circuler sans contrôle dans l'espace Schengen", "ue"), ("étudier dans un autre pays avec Erasmus+", "ue"), ("travailler avec une classe européenne sur eTwinning", "ue"),
               ("le menu de la cantine", "pays"), ("les horaires de la classe", "pays"), ("le choix des manuels scolaires", "pays")]),
      lecon="citoyen"),
    E("5-3", "Voyager et étudier en Europe", "vraifaux",
      {"cm1": "Sofia raconte son année d'études à l'étranger. Pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Sofia vérifie ce que l'on raconte sur la vie des Européens. Pour chaque phrase, choisis vrai ou faux."},
      BO + " ; " + SYMB,
      "Dans l'espace Schengen, on circule sans contrôle aux frontières. Erasmus+ permet d'étudier dans un autre pays ; eTwinning relie les classes. En CM2 : l'Union européenne compte vingt-sept pays, unis dans leur diversité.",
      {"cm1": ["Schengen : sans frontière.", "Erasmus+ : étudier ailleurs.", "eTwinning : relier les classes."],
       "cm2": ["Vingt-sept pays.", "La devise : « Unie dans la diversité ».", "eTwinning se fait par internet."]},
      cm1=vf([("Dans l'espace Schengen, on circule sans contrôle aux frontières.", True, "Entre les pays membres."),
              ("Le programme Erasmus+ permet d'étudier dans un autre pays.", True, "Pour les étudiants et les jeunes."),
              ("eTwinning relie les classes des différents pays.", True, "Pour travailler ensemble par internet.")]),
      cm2=vf([("L'Union européenne compte vingt-sept pays.", True, "Depuis le Brexit, en 2020."),
              ("La devise de l'Union est « Unie dans la diversité ».", True, "Unis malgré nos différences."),
              ("eTwinning permet de voyager sans passeport.", False, "Il relie les classes par internet."),
              ("Erasmus+ s'adresse seulement aux adultes.", False, "Aux étudiants et aux jeunes, y compris en formation."),
              ("L'hymne européen est l'« Ode à la joie » de Beethoven.", True, "Sans paroles officielles.")]),
      lecon="citoyen"),
    E("5-4", "La devise retrouvée", "qcm",
      "Le traité peut enfin être signé. Sofia pose les dernières questions, et il faut retrouver la devise de l'Europe, le sixième nom à écrire au bas du texte. Réponds.",
      BO + " ; " + SYMB,
      "La devise de l'Union européenne est « Unie dans la diversité ». Le drapeau porte douze étoiles d'or ; l'hymne est l'« Ode à la joie » ; la Journée de l'Europe est le 9 mai. L'Union compte vingt-sept États membres, unis dans leur diversité.",
      {"cm2": ["Douze étoiles sur le drapeau.", "La devise : « Unie dans la diversité ».", "Vingt-sept pays unis."]},
      commun=qcm([("Quelle est la devise de l'Union européenne ?", ["« Unie dans la diversité »", "« Liberté, égalité, fraternité »", "« Plus vite, plus haut, plus fort »", "« L'Europe d'abord »"], 0, "Elle exprime l'unité des Européens malgré leurs différences."),
                  ("Combien d'étoiles porte le drapeau européen ?", ["six", "dix", "douze", "vingt-sept"], 2, "Un nombre qui symbolise la perfection et l'unité, pas le nombre de pays."),
                  ("Quel est l'hymne de l'Europe ?", ["la Marseillaise", "l'« Ode à la joie » de Beethoven", "un chant de Noël", "une chanson moderne"], 1, "Tirée de la Neuvième Symphonie."),
                  ("Combien d'États l'Union compte-t-elle aujourd'hui ?", ["vingt", "vingt-sept", "vingt-huit", "trente"], 1, "Depuis le départ du Royaume-Uni.")]),
      lecon="citoyen", cm2_seul=True),
]})


def main(dest):
    meta = {"jeu": "Le Traité perdu de Rome", "version": 1,
            "differenciation": "CM1 : 3 énigmes par salle (15 au total). CM2 : 4 énigmes par salle (20 au total). Le champ \"niveaux\" limite une énigme à un niveau ; les blocs \"cm1\" / \"cm2\" / \"commun\" portent les données. Repères en CM1, dates exactes en CM2.",
            "types": sorted({e["type"] for s in S for e in s["enigmes"]}),
            "sources": " ; ".join([BO, SCHUMAN, CECA, ELARG, BREXIT, EURO, INST, SYMB]) + ". Détail : README.md, section Sources.",
            "vigilance": "Faits à jour au 17/12/2026 : 27 États membres, zone euro à 21 pays (Bulgarie depuis le 1er janvier 2026), Royaume-Uni sorti le 31 janvier 2020. Différencier Europe (continent) et Union européenne (organisation). Rester factuel et pluraliste sur les débats contemporains (Brexit). Personnages inventés ; les personnes réelles (Schuman, Monnet) ne parlent jamais.",
            "media": "Chaque énigme accepte un bloc \"media\" : {\"base\":\"e2-1\",\"legende\":\"…\",\"source\":\"…\"}. La carte des six pays fondateurs et les frises sont dessinées en SVG par script : ne jamais les remplacer par des images générées par IA."}
    json.dump({"metadata": meta, "salles": S}, open(os.path.join(dest, "enigmes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
