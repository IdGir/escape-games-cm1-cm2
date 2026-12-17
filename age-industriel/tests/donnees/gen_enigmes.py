# -*- coding: utf-8 -*-
"""Génère age-industriel/assets/data/enigmes.json (L'Exposition universelle). Lancer : python gen_enigmes.py <dossier data>
En 1900, pour le pavillon du Travail de l'Exposition universelle, l'inspecteur Augustin Delorme envoie des apprentis
reporters recueillir cinq témoignages de l'âge industriel (Le Creusot, la mine de Montceau, une filature, un grand magasin,
l'Exposition). Bilan nuancé : progrès et richesses, mais travail épuisant, travail des enfants, dangers, pauvreté, pollution.
Personnages inventés ; les personnes réelles (Schneider, Eiffel, Boucicaut…) ne parlent jamais."""
import json, os, sys
from schemas import mine, ville

BO = "Programme d'histoire du cycle 3 (arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026), l'âge industriel en France (niveau à confirmer, cf. A-VERIFIER.md) ; progression de l'enseignant : thème 5, année B, période 5"
LOIS = "Lois du 22 mars 1841, du 19 mai 1874 et du 2 novembre 1892 (textes publiés par le ministère du Travail, portail travail-emploi.gouv.fr) ; Archives départementales de Maine-et-Loire, « Le travail des enfants et des filles mineures en Anjou (1841-1892) »"
ECO = "Écomusée Creusot-Montceau ; Ville du Creusot (patrimoine) ; Musée de la mine de Blanzy, dossier pédagogique"
MAG = "Ville de Paris, « 5 anecdotes sur les 5 grands magasins parisiens » ; Fondation Napoléon, « Les grands magasins sous le Second Empire »"
EXPO = "Société d'exploitation de la tour Eiffel (toureiffel.paris) ; RATP, « La naissance et l'histoire du métro parisien » ; Musée d'Orsay et Histoire par l'image (Expositions universelles)"
TECH = "Musée des Arts et Métiers ; Maison Nicéphore Niépce (Saint-Loup-de-Varennes) ; Gallica (BnF)"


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


S = []
# =================================================================== SALLE 1 — Les forges du Creusot (Émile, ingénieur)
S.append({"num": 1, "titre": "Salle n°1, Le Creusot — Énergies et machines", "enigmes": [
    E("1-1", "La frise de l'ingénieur", "ordre",
      {"cm1": "Émile, l'ingénieur, a dessiné sur des cartons les grandes étapes des machines, mais un courant d'air les a mélangés. Remets-les dans l'ordre, de la plus ancienne à la plus récente.",
       "cm2": "Émile prépare une frise pour le pavillon du Travail. Remets les inventions et les événements dans l'ordre chronologique."},
      BO + " ; " + ECO + " ; " + TECH,
      "Avant l'industrie, on utilise les moulins à eau et à vent ; puis vient la machine à vapeur, qui fait rouler les locomotives ; l'électricité arrive à la fin du XIXe siècle. En CM2 : James Watt fait breveter sa machine à vapeur améliorée en 1769 ; la première ligne de chemin de fer française date de 1827 ; les frères Schneider rachètent les forges du Creusot en 1836 ; François Bourdon y met au point le marteau-pilon en 1840 ; Edison met au point sa lampe à incandescence en 1879.",
      {"cm1": ["Les moulins existent depuis très longtemps.", "La locomotive a besoin de la machine à vapeur.", "L'électricité est la plus récente."],
       "cm2": ["Watt est le plus ancien.", "Le train avant le marteau-pilon.", "Edison : en 1879."]},
      cm1=ordre([("le moulin à eau et le moulin à vent", "depuis des siècles"), ("la machine à vapeur", "XVIIIe siècle"),
                 ("la locomotive à vapeur", "XIXe siècle"), ("la lampe électrique", "fin du XIXe siècle")]),
      cm2=ordre([("la machine à vapeur améliorée de James Watt", "1769"), ("la première ligne de chemin de fer française", "1827"),
                 ("les frères Schneider rachètent les forges du Creusot", "1836"), ("le marteau-pilon à vapeur de François Bourdon", "1840"),
                 ("la lampe à incandescence d'Edison", "1879")]),
      lecon="energies"),
    E("1-2", "Chaque machine son énergie", "association",
      {"cm1": "Dans le grand atelier, chaque machine porte une étiquette. Relie chaque machine à l'énergie qui la fait marcher.",
       "cm2": "Émile vérifie les fiches des machines exposées. Relie chaque machine à ce qu'elle fait."},
      BO + " ; " + ECO + " ; " + TECH,
      "Le moulin à vent utilise la force du vent ; le moulin à eau celle d'une rivière ; la locomotive avance grâce à la vapeur produite en brûlant du charbon ; la lampe d'Edison éclaire grâce à l'électricité. En CM2 : la dynamo produit de l'électricité ; le marteau-pilon forge d'énormes pièces de métal grâce à la vapeur ; la machine à vapeur brûle du charbon pour chauffer de l'eau ; la première automobile roule grâce au pétrole.",
      {"cm1": ["Un moulin à vent a des ailes.", "La locomotive fume : elle brûle du charbon.", "Une lampe électrique a besoin d'électricité."],
       "cm2": ["Une dynamo est une machine qui produit du courant.", "Le marteau-pilon est la fierté du Creusot.", "L'automobile utilise un carburant tiré du pétrole."]},
      cm1=assoc([("le moulin à vent", "la force du vent"), ("le moulin à eau", "la force d'une rivière"),
                 ("la locomotive", "la vapeur, grâce au charbon"), ("la lampe d'Edison", "l'électricité")]),
      cm2=assoc([("la machine à vapeur", "brûle du charbon pour transformer l'eau en vapeur"), ("le marteau-pilon", "forge d'énormes pièces de métal"),
                 ("la dynamo", "produit de l'électricité"), ("la lampe à incandescence", "éclaire grâce à l'électricité"),
                 ("l'automobile", "roule grâce à un carburant tiré du pétrole")]),
      lecon="energies"),
    E("1-3", "La notice de la machine", "trous",
      {"cm1": "La notice de la machine à vapeur est tachée d'huile. Complète-la avec les bonnes étiquettes.",
       "cm2": "Émile a écrit la notice de la machine à vapeur pour les visiteurs, mais des mots se sont effacés. Complète-la."},
      BO + " ; " + ECO + " ; " + TECH,
      "La machine à vapeur brûle du charbon pour chauffer de l'eau ; la vapeur pousse un piston qui fait tourner une roue. En CM2 : James Watt fait breveter une machine améliorée en 1769 ; la machine à vapeur fait tourner les machines des usines, pompe l'eau des mines et fait avancer les locomotives ; ce grand changement s'appelle la révolution industrielle et commence au Royaume-Uni.",
      {"cm1": ["On met du charbon dans le foyer.", "L'eau chauffée devient de la vapeur.", "Le piston fait tourner la roue."],
       "cm2": ["Watt est écossais.", "La machine pompe l'eau des mines.", "La révolution industrielle commence au Royaume-Uni."]},
      cm1=trous("La machine à vapeur brûle du [[charbon]] pour chauffer de l'[[eau]]. La [[vapeur]] pousse un piston qui fait tourner une [[roue]].",
                ["charbon", "eau", "vapeur", "roue", "sable", "vent"]),
      cm2=trous("En [[1769]], l'Écossais James [[Watt]] fait breveter une machine à vapeur améliorée. Elle fait tourner les machines des usines, pompe l'eau des [[mines]] et fait avancer les [[locomotives]]. Ce grand changement s'appelle la révolution [[industrielle]] ; il commence au [[Royaume-Uni]].",
                ["1769", "Watt", "mines", "locomotives", "industrielle", "Royaume-Uni", "1889", "Edison", "française"]),
      lecon="energies"),
    E("1-4", "L'examen de l'apprenti ingénieur", "qcm",
      "Avant de vous laisser partir, Émile vous pose les questions de l'examen des apprentis du Creusot. Réponds.",
      BO + " ; " + ECO,
      "Le charbon est la principale source d'énergie du XIXe siècle. Les frères Schneider rachètent les forges du Creusot en 1836 ; l'usine fabrique des locomotives, des rails et des machines. François Bourdon y met au point le marteau-pilon en 1840. À la fin du siècle, l'électricité est produite par des dynamos.",
      {"cm2": ["Le XIXe siècle est l'âge du charbon et de la vapeur.", "Le Creusot est en Saône-et-Loire.", "Bourdon est ingénieur."]},
      commun=qcm([("Quelle est la principale source d'énergie au XIXe siècle ?", ["le vent", "le charbon", "le soleil", "le gaz naturel"], 1, "C'est l'âge du charbon et de la vapeur."),
                  ("En quelle année les frères Schneider rachètent-ils les forges du Creusot ?", ["1769", "1836", "1889", "1900"], 1, "Le Creusot devient une grande ville industrielle."),
                  ("Qui met au point le marteau-pilon à vapeur au Creusot ?", ["James Watt", "Gustave Eiffel", "François Bourdon", "Thomas Edison"], 2, "En 1840."),
                  ("Quelle machine produit de l'électricité ?", ["la dynamo", "le moulin à vent", "le marteau-pilon", "la berline"], 0, "Elle apparaît à la fin du siècle.")]),
      lecon="energies", cm2_seul=True),
]})

# =================================================================== SALLE 2 — La mine de Montceau-les-Mines (Joseph et Louis)
S.append({"num": 2, "titre": "Salle n°2, Montceau-les-Mines — Le travail à la mine", "enigmes": [
    E("2-1", "La coupe de la mine", "plan",
      {"cm1": "Joseph, le mineur, vous montre le dessin de sa mine, mais les noms se sont effacés. Place chaque nom sur son repère : clique sur une étiquette, puis sur la case du repère." + mine(3),
       "cm2": "Joseph vous montre la coupe de la mine. Place chaque nom sur son repère. Attention : il y a des étiquettes en trop." + mine(5)},
      BO + " ; " + ECO,
      "Le repère 1 est le chevalement, au-dessus du puits : il porte les roues des câbles ; le repère 2 est le puits et sa cage, qui descend les mineurs ; le repère 3 est la galerie, où roulent les berlines. En CM2 : le repère 4 est la taille, où le mineur abat le charbon au pic ; le repère 5 est l'écurie des chevaux, au fond. Le haut fourneau et la filature ne sont pas dans une mine.",
      {"cm1": ["Le chevalement est la grande tour au-dessus du puits.", "La cage descend dans le puits.", "La galerie est le long couloir du fond."],
       "cm2": ["La taille est au bout de la galerie, dans la couche noire.", "Les chevaux vivent au fond.", "Deux étiquettes viennent d'autres lieux."]},
      cm1=plan("La coupe de la mine", 3, ["le chevalement", "le puits et sa cage", "la galerie"], ["le chevalement", "le puits et sa cage", "la galerie"]),
      cm2=plan("La coupe de la mine", 2, ["le chevalement", "le puits et sa cage", "la galerie", "la taille", "l'écurie des chevaux"],
               ["le chevalement", "le puits et sa cage", "la galerie", "la taille", "l'écurie des chevaux", "le haut fourneau", "la filature"]),
      lecon="mine"),
    E("2-2", "Les questions de Louis", "vraifaux",
      {"cm1": "Louis, le fils de Joseph, commence à travailler à la mine. Il a entendu beaucoup de choses. Pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Louis a recopié ce que disent les anciens mineurs. Pour chaque phrase, choisis vrai ou faux."},
      BO + " ; " + ECO + " ; " + LOIS,
      "Le charbon se trouve sous la terre : on l'atteint par un puits. Des chevaux tirent les berlines au fond. Le grisou est un gaz invisible qui peut exploser. En CM2 : les plus jeunes mineurs s'appellent les galibots ; la loi du 19 mai 1874 interdit le fond aux filles et aux femmes, et aux garçons de moins de 12 ans ; la lampe de sûreté protège la flamme par une toile métallique ; les poussières abîment les poumons.",
      {"cm1": ["Le charbon est sous la terre.", "Les chevaux travaillent au fond.", "Le grisou ne se voit pas."],
       "cm2": ["Galibot : un jeune mineur.", "Relis la loi de 1874.", "Les poussières sont un danger lent."]},
      cm1=vf([("Le charbon se trouve sous la terre.", True, "On l'atteint par un puits."),
              ("Au fond de la mine, des chevaux tirent les wagonnets.", True, "Ils vivent dans des écuries, sous la terre."),
              ("Le grisou est un gaz sans danger.", False, "Il peut exploser au contact d'une flamme.")]),
      cm2=vf([("Les plus jeunes mineurs s'appellent les galibots.", True, "Des enfants travaillent à la mine."),
              ("Depuis la loi de 1874, les filles et les femmes peuvent travailler au fond de la mine.", False, "La loi le leur interdit."),
              ("Depuis 1874, un garçon de 10 ans peut descendre au fond.", False, "Il faut avoir au moins 12 ans."),
              ("Dans la lampe de sûreté, la flamme est entourée d'une toile métallique.", True, "Pour limiter le risque de coup de grisou."),
              ("Les poussières de charbon abîment les poumons des mineurs.", True, "C'est un danger du métier.")]),
      lecon="mine"),
    E("2-3", "Le voyage du charbon", "ordre",
      {"cm1": "Joseph raconte le voyage d'un morceau de charbon, du fond de la mine jusqu'à l'usine. Remets les étapes dans l'ordre.",
       "cm2": "Joseph explique toute une journée de travail, de la descente au départ du charbon. Remets les étapes dans l'ordre."},
      BO + " ; " + ECO,
      "Le mineur abat le charbon au pic dans la taille ; on le charge dans une berline ; la berline est remontée par le puits ; le charbon part en train vers les usines. En CM2 : le mineur descend d'abord dans la cage ; un cheval tire la berline dans la galerie jusqu'au puits ; au jour, le charbon est trié avant de partir en train.",
      {"cm1": ["Il faut d'abord abattre le charbon.", "La berline sert à le transporter.", "Le train part à la fin."],
       "cm2": ["La journée commence par la descente.", "Le cheval tire la berline jusqu'au puits.", "On trie le charbon une fois remonté."]},
      cm1=ordre([("le mineur abat le charbon avec son pic", "dans la taille"), ("on charge le charbon dans une berline", "au fond"),
                 ("la berline remonte par le puits", "dans la cage"), ("le charbon part en train vers les usines", "au jour")]),
      cm2=ordre([("le mineur descend dans la cage", "le matin"), ("il abat le charbon au pic dans la taille", "au fond"), ("on charge le charbon dans la berline", "au fond"),
                 ("un cheval tire la berline jusqu'au puits", "dans la galerie"), ("la cage remonte la berline", "dans le puits"),
                 ("le charbon est trié puis chargé dans un train", "au jour")]),
      lecon="mine"),
    E("2-4", "Dangers et protections", "tri",
      "Joseph prépare un panneau pour l'Exposition : « Les dangers de la mine » et « Ce qui protège les mineurs ». Range chaque carte.",
      BO + " ; " + ECO + " ; " + LOIS,
      "Le coup de grisou, les éboulements, les inondations et les poussières sont des dangers du métier. Les lampes de sûreté, les poutres de bois qui soutiennent les galeries, les pompes qui évacuent l'eau et la loi du 19 mai 1874, qui interdit le fond aux femmes et aux garçons de moins de 12 ans, protègent les mineurs.",
      {"cm2": ["Un danger peut tuer ou blesser.", "Une protection diminue le danger.", "Une loi peut aussi protéger."]},
      commun=tri([("danger", "Les dangers de la mine"), ("protection", "Ce qui protège les mineurs")],
                 [("le coup de grisou", "danger"), ("l'éboulement d'une galerie", "danger"), ("les poussières de charbon", "danger"),
                  ("la lampe de sûreté", "protection"), ("les poutres qui soutiennent la galerie", "protection"), ("la loi du 19 mai 1874", "protection")]),
      lecon="mine", cm2_seul=True),
]})

# =================================================================== SALLE 3 — La filature (Marie, ouvrière)
S.append({"num": 3, "titre": "Salle n°3, la filature — L'usine et l'atelier", "enigmes": [
    E("3-1", "Usine ou atelier ?", "tri",
      {"cm1": "Marie, l'ouvrière de la filature, compare son usine avec l'atelier de son oncle. Range chaque carte : à l'usine ou à l'atelier ?",
       "cm2": "Marie prépare deux colonnes pour votre reportage : « À l'usine » et « À l'atelier ». Range chaque carte."},
      BO + " ; " + TECH,
      "À l'usine, des centaines d'ouvriers travaillent autour de grandes machines actionnées par la vapeur, et chacun répète le même geste. À l'atelier, quelques artisans fabriquent des objets à la main ou avec de petites machines. En CM2 : à l'usine, la production est très grande et le travail divisé ; à l'atelier, un artisan peut fabriquer un objet du début à la fin.",
      {"cm1": ["Une usine est très grande.", "Un atelier est petit.", "Les grosses machines à vapeur sont à l'usine."],
       "cm2": ["Le travail divisé : chacun son geste.", "L'artisan fait tout l'objet.", "Produire en grande quantité : c'est l'usine."]},
      cm1=tri([("usine", "À l'usine"), ("atelier", "À l'atelier")],
              [("des centaines d'ouvriers", "usine"), ("de grandes machines à vapeur", "usine"), ("quelques artisans", "atelier"), ("des objets faits à la main", "atelier")]),
      cm2=tri([("usine", "À l'usine"), ("atelier", "À l'atelier")],
              [("des machines actionnées par la vapeur", "usine"), ("chaque ouvrier répète le même geste", "usine"), ("une production en très grande quantité", "usine"),
               ("quelques artisans et ouvriers", "atelier"), ("des outils à main et de petites machines", "atelier"), ("un artisan fabrique l'objet du début à la fin", "atelier")]),
      lecon="usine"),
    E("3-2", "Les lois de l'inspecteur", "association",
      {"cm1": "Marie a gardé des affiches sur les lois qui protègent les enfants. Relie chaque date à ce que dit la loi.",
       "cm2": "Marie a classé les textes affichés près de la porte de la filature. Relie chaque date à ce qu'elle a changé."},
      BO + " ; " + LOIS,
      "La loi de 1841 interdit d'employer les enfants de moins de 8 ans dans les grandes usines ; celle de 1874 porte l'âge minimum à 12 ans et crée des inspecteurs ; celle de 1892 interdit en général le travail avant 13 ans. En CM2 : en 1840, le médecin Villermé décrit la misère des ouvriers du textile ; depuis 1882, l'école est obligatoire de 6 à 13 ans ; la loi du 2 novembre 1892 limite aussi la journée à 10 heures avant 16 ans.",
      {"cm1": ["1841 est la première loi.", "1874 : l'âge passe à 12 ans.", "1892 : 13 ans."],
       "cm2": ["Villermé est un médecin qui enquête.", "L'école obligatoire : loi de 1882.", "Les 10 heures datent de 1892."]},
      cm1=assoc([("1841", "pas d'enfant de moins de 8 ans dans les grandes usines"), ("1874", "pas d'enfant de moins de 12 ans, et des inspecteurs"),
                 ("1892", "pas de travail en général avant 13 ans")]),
      cm2=assoc([("1840", "le médecin Villermé décrit la misère des ouvriers du textile"), ("22 mars 1841", "pas d'enfant de moins de 8 ans dans les grandes usines"),
                 ("19 mai 1874", "âge minimum de 12 ans et quinze inspecteurs"), ("28 mars 1882", "l'école obligatoire de 6 à 13 ans"),
                 ("2 novembre 1892", "pas plus de 10 heures par jour avant 16 ans")]),
      lecon="usine"),
    E("3-3", "Le règlement de la filature", "vraifaux",
      {"cm1": "Marie lit le règlement affiché à l'entrée et raconte sa journée. Pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Pour votre journal, Marie vérifie ce que l'on raconte sur la vie des ouvriers. Pour chaque phrase, choisis vrai ou faux."},
      BO + " ; " + LOIS + " ; " + TECH,
      "Une cloche ou une sirène annonce l'heure de l'embauche. Au milieu du XIXe siècle, une journée à l'usine dure souvent plus de douze heures. Les femmes sont moins payées que les hommes. En CM2 : les ouvriers sont payés à la journée ou à la pièce ; le règlement fixe des amendes ; chaque ouvrier répète le même geste, ce qui permet de produire plus vite ; une filature transforme le coton ou la laine en fil.",
      {"cm1": ["La sirène sonne le matin.", "Les journées sont très longues.", "Les femmes gagnent moins."],
       "cm2": ["Payé à la pièce : selon ce qu'on produit.", "Une amende est une punition en argent.", "Une filature fait du fil, pas du tissu."]},
      cm1=vf([("Une sirène annonce l'heure de l'embauche.", True, "Il faut être à l'heure."),
              ("Au milieu du XIXe siècle, on travaille seulement 5 heures par jour à l'usine.", False, "Souvent plus de douze heures."),
              ("Les ouvrières sont payées moins que les ouvriers.", True, "Les femmes et les enfants gagnent moins.")]),
      cm2=vf([("Certains ouvriers sont payés à la pièce, selon ce qu'ils produisent.", True, "D'autres sont payés à la journée."),
              ("Le règlement de l'usine peut fixer des amendes.", True, "Un retard coûte de l'argent."),
              ("À l'usine, chaque ouvrier fabrique un objet entier du début à la fin.", False, "Le travail est divisé : chacun répète le même geste."),
              ("Une filature transforme le coton ou la laine en fil.", True, "Le tissu est fabriqué dans un tissage."),
              ("Au milieu du XIXe siècle, on travaille à l'usine un jour sur deux.", False, "Souvent six jours sur sept.")]),
      lecon="usine"),
    E("3-4", "La loi de 1892", "intrus",
      "L'inspecteur a affiché ce que dit la loi du 2 novembre 1892. Une carte a été ajoutée par erreur : elle vient d'une autre époque. Trouve l'intruse.",
      BO + " ; " + LOIS,
      "La loi du 2 novembre 1892 interdit en général le travail des enfants de moins de 13 ans, limite la journée à 10 heures avant 16 ans, interdit le travail de nuit aux moins de 18 ans et aux femmes, et organise l'inspection du travail. La journée de 8 heures pour tous n'arrive qu'en 1919, bien plus tard.",
      {"cm2": ["Relis la fiche « L'usine et l'atelier ».", "La loi de 1892 protège les enfants et les femmes.", "Une carte concerne tous les ouvriers adultes."]},
      commun=intrus([("pas de travail en général avant 13 ans", False), ("pas plus de 10 heures par jour avant 16 ans", False),
                     ("pas de travail de nuit avant 18 ans", False), ("des inspecteurs du travail pour contrôler", False),
                     ("la journée de 8 heures pour tous les ouvriers", True)]),
      lecon="usine", cm2_seul=True),
]})

# =================================================================== SALLE 4 — Le grand magasin (Céleste, vendeuse)
S.append({"num": 4, "titre": "Salle n°4, Paris — Les grands magasins et la ville industrielle", "enigmes": [
    E("4-1", "Les nouveautés du grand magasin", "association",
      {"cm1": "Céleste, vendeuse dans un grand magasin de Paris, explique ce qui étonne les clients. Relie chaque nouveauté à son explication.",
       "cm2": "Céleste prépare une affiche « Comment marche un grand magasin ». Relie chaque élément à son explication."},
      BO + " ; " + MAG,
      "Dans un grand magasin, les prix sont fixes et écrits sur une étiquette ; on entre librement sans être obligé d'acheter ; on peut rendre un article ; un catalogue est envoyé par la poste. En CM2 : Aristide Boucicaut fait du Bon Marché le premier grand magasin à partir de 1852 ; Jules Jaluzot ouvre le Printemps en 1865 ; les soldes et les vitrines attirent les clients ; les produits vendus sont fabriqués en série dans les usines.",
      {"cm1": ["Un prix fixe ne se discute pas.", "Entrée libre : on peut juste regarder.", "Le catalogue arrive par la poste."],
       "cm2": ["Boucicaut : le Bon Marché.", "Jaluzot : le Printemps.", "En série : beaucoup d'objets identiques."]},
      cm1=assoc([("le prix fixe", "le prix est écrit sur une étiquette"), ("l'entrée libre", "on peut regarder sans acheter"),
                 ("le retour", "on peut rendre un article"), ("le catalogue", "il est envoyé par la poste")]),
      cm2=assoc([("Aristide Boucicaut", "fait du Bon Marché le premier grand magasin, à partir de 1852"), ("Jules Jaluzot", "ouvre le Printemps en 1865"),
                 ("les soldes", "des prix baissés pour vendre beaucoup"), ("les vitrines", "montrent les produits aux passants"),
                 ("les produits en série", "sont fabriqués en grande quantité dans les usines")]),
      lecon="ville"),
    E("4-2", "Le plan de la ville", "plan",
      {"cm1": "Céleste vous montre le plan d'une ville industrielle, mais les noms ont été effacés. Place chaque nom sur son repère." + ville(3),
       "cm2": "Céleste vous montre le plan d'une ville industrielle vers 1900. Place chaque nom sur son repère. Attention : il y a des étiquettes en trop." + ville(5)},
      BO + " ; " + MAG,
      "Le repère 1 est l'usine, avec ses cheminées ; le repère 2 le quartier ouvrier, aux petites maisons serrées près de l'usine ; le repère 3 la gare, sur la voie ferrée. En CM2 : le repère 4 est le grand magasin, et le repère 5 le beau quartier, avec ses larges avenues bordées d'arbres et d'immeubles. Le château fort et l'abbaye sont des lieux du Moyen Âge.",
      {"cm1": ["L'usine a des cheminées qui fument.", "Les petites maisons serrées sont près de l'usine.", "La gare est sur la voie ferrée."],
       "cm2": ["Le grand magasin a une coupole dorée.", "Le beau quartier a de larges avenues.", "Deux étiquettes viennent du Moyen Âge."]},
      cm1=plan("Le plan de la ville", 3, ["l'usine", "le quartier ouvrier", "la gare"], ["l'usine", "le quartier ouvrier", "la gare"]),
      cm2=plan("Le plan de la ville", 2, ["l'usine", "le quartier ouvrier", "la gare", "le grand magasin", "le beau quartier"],
               ["l'usine", "le quartier ouvrier", "la gare", "le grand magasin", "le beau quartier", "le château fort", "l'abbaye"]),
      lecon="ville"),
    E("4-3", "Les questions des clients", "qcm",
      {"cm1": "Des clients venus de la campagne posent des questions à Céleste sur la grande ville. Aide-la à répondre.",
       "cm2": "Céleste répond aux questions d'un journaliste sur la ville qui change. Aide-la."},
      BO + " ; " + MAG + " ; " + EXPO,
      "Avec l'industrie, beaucoup de paysans quittent les campagnes pour travailler en ville : c'est l'exode rural. Les ouvriers vivent dans des quartiers aux logements petits et serrés. En ville, on se déplace en omnibus tiré par des chevaux, puis en tramway et, à Paris, en métro à partir de 1900. En CM2 : entre 1853 et 1870, le préfet Haussmann fait percer de larges avenues à Paris ; les grandes gares sont construites en fer et en verre.",
      {"cm1": ["Les paysans viennent chercher du travail.", "Les logements ouvriers sont petits.", "L'omnibus est tiré par des chevaux."],
       "cm2": ["Exode rural : des campagnes vers les villes.", "Haussmann est préfet.", "Fer et verre : les matériaux modernes."]},
      cm1=qcm([("Pourquoi beaucoup de paysans viennent-ils en ville ?", ["pour travailler dans les usines", "pour devenir chevaliers", "pour aller à la plage", "pour cultiver des vignes"], 0, "C'est l'exode rural."),
               ("Comment sont les logements des quartiers ouvriers ?", ["grands et luxueux", "petits et serrés", "dans des châteaux", "sous des tentes"], 1, "Ils sont près des usines."),
               ("Avec quoi se déplace-t-on dans Paris avant le métro ?", ["en avion", "en omnibus tiré par des chevaux", "en fusée", "en sous-marin"], 1, "Puis en tramway.")]),
      cm2=qcm([("Comment appelle-t-on le départ des paysans vers les villes ?", ["l'exode rural", "la révolution industrielle", "le Concordat", "la grève"], 0, "Ils viennent travailler dans les usines."),
               ("Qui transforme Paris entre 1853 et 1870 ?", ["le préfet Haussmann", "Gustave Eiffel", "Aristide Boucicaut", "James Watt"], 0, "Il fait percer de larges avenues."),
               ("En quels matériaux sont construites les grandes gares ?", ["en bois et en paille", "en fer et en verre", "en terre", "en marbre seulement"], 1, "Comme les grands magasins et la Galerie des machines."),
               ("En quelle année ouvre la première ligne du métro de Paris ?", ["1837", "1865", "1889", "1900"], 3, "Le 19 juillet 1900.")]),
      lecon="ville"),
    E("4-4", "Les étages de l'immeuble", "ordre",
      "Céleste habite sous les toits d'un immeuble haussmannien. Remets les étages dans l'ordre, du bas vers le haut.",
      BO + " ; " + MAG,
      "Dans un immeuble haussmannien, il y a souvent des boutiques au rez-de-chaussée ; les familles riches habitent les premiers étages, avec un balcon ; des familles plus modestes vivent dans les étages supérieurs ; les domestiques et les employés logent sous les toits, dans les chambres de bonne, comme Céleste.",
      {"cm2": ["Le rez-de-chaussée donne sur la rue.", "Le balcon des premiers étages est le plus beau.", "Les chambres de bonne sont sous le toit."]},
      commun=ordre([("les boutiques", "rez-de-chaussée"), ("l'appartement d'une famille riche, avec un balcon", "premiers étages"),
                    ("des appartements plus modestes", "étages supérieurs"), ("les chambres de bonne des domestiques", "sous les toits")]),
      lecon="ville", cm2_seul=True),
]})

# =================================================================== SALLE 5 — L'Exposition universelle de 1900 (Augustin, inspecteur)
S.append({"num": 5, "titre": "Salle n°5, Paris 1900 — Le progrès technique et l'Exposition universelle", "enigmes": [
    E("5-1", "La frise du progrès", "ordre",
      {"cm1": "Augustin, l'inspecteur, installe la frise du pavillon du Travail. Remets les inventions dans l'ordre, de la plus ancienne à la plus récente.",
       "cm2": "Augustin vous confie la grande frise du progrès technique. Remets les événements dans l'ordre chronologique."},
      BO + " ; " + EXPO + " ; " + TECH,
      "La plus ancienne photographie conservée est réalisée par Nicéphore Niépce vers 1827 ; Edison met au point sa lampe électrique en 1879 ; la tour Eiffel est achevée en 1889 ; le métro de Paris ouvre en 1900. En CM2 : la première ligne de chemin de fer française (Saint-Étienne–Andrézieux) date de 1827 ; la ligne de voyageurs Paris–Saint-Germain de 1837 ; le daguerréotype de 1839 ; la tour Eiffel est achevée le 31 mars 1889 et le métro ouvre le 19 juillet 1900.",
      {"cm1": ["La photographie de Niépce est la plus ancienne.", "La tour Eiffel date de 1889.", "Le métro est le plus récent."],
       "cm2": ["Le charbon voyage en train avant les voyageurs.", "1837 avant 1839.", "La tour avant le métro."]},
      cm1=ordre([("la première photographie conservée, de Nicéphore Niépce", "vers 1827"), ("la lampe électrique d'Edison", "1879"),
                 ("la tour Eiffel", "1889"), ("le métro de Paris", "1900")]),
      cm2=ordre([("le train Saint-Étienne–Andrézieux transporte du charbon", "1827"), ("la ligne de voyageurs Paris–Saint-Germain", "1837"),
                 ("le daguerréotype de Louis Daguerre", "1839"), ("la lampe à incandescence d'Edison", "1879"),
                 ("la tour Eiffel est achevée", "31 mars 1889"), ("la première ligne du métro de Paris", "19 juillet 1900")]),
      lecon="progres"),
    E("5-2", "Le guide de l'Exposition", "vraifaux",
      {"cm1": "Un guide de l'Exposition raconte n'importe quoi aux visiteurs. Aide Augustin : pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Augustin relit les panneaux de l'Exposition avant l'ouverture. Pour chaque phrase, choisis vrai ou faux."},
      BO + " ; " + EXPO + " ; " + TECH,
      "La tour Eiffel est en fer et mesure 300 mètres ; elle a été construite pour l'Exposition de 1889. Le train permet de voyager plus vite. En CM2 : l'Exposition de 1889 célèbre le centenaire de la Révolution ; la Galerie des machines est un immense hall de fer et de verre ; la plus ancienne photographie conservée a été réalisée près de Chalon-sur-Saône, à Saint-Loup-de-Varennes ; le télégraphe électrique transmet les messages par des fils ; le métro est ouvert pendant l'Exposition de 1900.",
      {"cm1": ["La tour est en fer, pas en pierre.", "Elle date de 1889.", "Le train va plus vite que la diligence."],
       "cm2": ["1789 + 100 = 1889.", "Niépce vivait en Saône-et-Loire.", "Le télégraphe n'utilise pas d'ondes à cette époque : des fils."]},
      cm1=vf([("La tour Eiffel est construite en pierre.", False, "Elle est en fer."),
              ("La tour Eiffel a été construite pour l'Exposition universelle de 1889.", True, "Elle mesure 300 mètres."),
              ("Grâce au train, on voyage plus vite.", True, "Les marchandises aussi circulent plus vite.")]),
      cm2=vf([("L'Exposition de 1889 célèbre le centenaire de la Révolution française.", True, "Cent ans après 1789."),
              ("La Galerie des machines est un hall de fer et de verre.", True, "Elle présente les machines les plus modernes."),
              ("La plus ancienne photographie conservée a été réalisée en Amérique.", False, "Par Nicéphore Niépce, à Saint-Loup-de-Varennes, en Saône-et-Loire."),
              ("Le télégraphe électrique transmet des messages par des fils.", True, "En quelques minutes, d'une ville à l'autre."),
              ("Le métro de Paris ouvre bien après l'Exposition de 1900.", False, "Il ouvre le 19 juillet 1900, pendant l'Exposition.")]),
      lecon="progres"),
    E("5-3", "Les deux faces du progrès", "tri",
      {"cm1": "Pour un pavillon honnête, Augustin veut montrer les deux faces du progrès. Range chaque carte : ce que le progrès apporte, ou ce qu'il coûte ?",
       "cm2": "Augustin prépare deux panneaux : « Ce que le progrès apporte » et « Le revers du progrès ». Range chaque carte, en t'aidant de tout votre reportage."},
      BO + " ; " + EXPO + " ; " + LOIS + " ; " + ECO,
      "Le train rapide, la lumière électrique, la photographie et les produits moins chers des grands magasins sont des progrès. Mais la fumée des usines salit l'air, beaucoup d'ouvriers restent pauvres, des enfants ont travaillé dans les usines et les mines, et le métier de mineur reste dangereux. Le progrès technique ne profite pas à tous de la même façon.",
      {"cm1": ["Ce qui rend la vie plus facile est un progrès.", "La fumée est un problème.", "Pense aux ouvriers pauvres."],
       "cm2": ["Repense à la mine et à la filature.", "Les produits en série coûtent moins cher.", "Le travail des enfants est un revers."]},
      cm1=tri([("apport", "Ce que le progrès apporte"), ("cout", "Ce qu'il coûte")],
              [("le train qui va vite", "apport"), ("la lumière électrique", "apport"), ("la fumée des usines", "cout"), ("des ouvriers qui restent pauvres", "cout")]),
      cm2=tri([("apport", "Ce que le progrès apporte"), ("cout", "Le revers du progrès")],
              [("des voyages plus rapides en train", "apport"), ("la photographie", "apport"), ("des vêtements moins chers, fabriqués en série", "apport"),
               ("l'air des villes sali par la fumée", "cout"), ("des enfants au travail dans les usines et les mines", "cout"), ("les coups de grisou dans les mines", "cout")]),
      lecon="progres"),
    E("5-4", "Le pass de l'Exposition", "code",
      "Le coffret du pavillon du Travail s'ouvre avec trois nombres. Augustin a laissé un indice : « L'année où la tour de fer a été achevée, sa hauteur en mètres, puis l'année où le métro a transporté ses premiers voyageurs. » Trouve les trois nombres.",
      BO + " ; " + EXPO,
      "La tour Eiffel est achevée le 31 mars 1889 ; elle mesure 300 mètres. La première ligne du métro de Paris ouvre le 19 juillet 1900. Le code est donc 1889, 300, 1900.",
      {"cm2": ["La tour est construite pour l'Exposition de 1889.", "On l'appelait « la tour de 300 mètres ».", "Le métro ouvre pendant l'Exposition de 1900."]},
      commun=code([("Année de la tour", "1889"), ("Hauteur en mètres", "300"), ("Année du métro", "1900")]),
      lecon="progres", cm2_seul=True),
]})


def main(dest):
    meta = {"jeu": "L'Exposition universelle", "version": 1,
            "differenciation": "CM1 : 3 énigmes par salle (15 au total). CM2 : 4 énigmes par salle (20 au total). Le champ \"niveaux\" limite une énigme à un niveau ; les blocs \"cm1\" / \"cm2\" / \"commun\" portent les données. Repères en CM1, dates exactes en CM2.",
            "types": sorted({e["type"] for s in S for e in s["enigmes"]}),
            "sources": " ; ".join([BO, LOIS, ECO, MAG, EXPO, TECH]) + ". Détail : README.md, section Sources.",
            "vigilance": "Bilan nuancé de l'âge industriel : progrès technique et produits moins chers, mais journées épuisantes, travail des enfants, dangers de la mine, pauvreté ouvrière et pollution ; le travail des enfants est traité sans complaisance ni scène dramatique ; personnages inventés ; les personnes réelles ne parlent jamais.",
            "media": "Chaque énigme accepte un bloc \"media\" : {\"base\":\"e2-1\",\"legende\":\"…\",\"source\":\"…\"}. La coupe de la mine, le plan de la ville, la machine à vapeur et les frises sont dessinés en SVG par script : ne jamais les remplacer par des images générées par IA. Lieux et objets réels (marteau-pilon du Creusot, chevalement, tour Eiffel, Bon Marché) : photographies Wikimedia Commons uniquement."}
    json.dump({"metadata": meta, "salles": S}, open(os.path.join(dest, "enigmes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
