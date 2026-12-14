# -*- coding: utf-8 -*-
"""Génère programmation-robot/assets/data/enigmes.json (Le Robot de l'atelier). Lancer : python gen_enigmes.py <dossier data>
Programme 2026 de sciences et technologie, cycle 3 : « Programmation d'objets techniques — Algorithmes et programmation ».
CM1 : traduire un programme simple en langage naturel, associer chaque instruction à son effet, utiliser un programme ;
CM2 : comprendre un algorithme, repérer les boucles et les conditions, modifier, tester et valider un programme (essai-erreur).
Toutes les arrivées de robot sont calculées dans scenes.py (simulateur robot.py). Personnages inventés."""
import json, os, sys
from scenes import *
from robot import carte_prog, compact, texte_prog, capteurs, demarche

BO = "Programme de sciences et technologie du cycle 3 (2026), « Les objets techniques au cœur de la société », « Programmation d'objets techniques — Algorithmes et programmation » ; progression de l'enseignant : année B, période 4"
LAMAP = "Fondation La main à la pâte, projet « 1, 2, 3… codez ! » (séquences « Jouons au robot » et « Programmer avec Scratch », cycle 3)"
EDUSCOL = "Eduscol, ressources d'accompagnement du programme de sciences et technologie au cycle 3 (algorithmique et programmation)"
MATHS = "Programme de mathématiques du cycle 3 : se repérer et se déplacer sur un quadrillage (à confirmer, cf. A-VERIFIER.md)"
CLASSCODE = "Class'Code (Inria et partenaires), ressources d'initiation à la pensée informatique"


def E(id, titre, type_, consigne, source, correction, indices, cm1=None, cm2=None, commun=None, lecon="", cm2_seul=False):
    e = {"id": id, "titre": titre, "type": type_}
    if cm2_seul:
        e["niveaux"] = ["CM2"]
    e.update({"consigne": consigne, "source": source, "correction": correction, "indices": indices})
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
# =================================================================== SALLE 1 — Le tableau des consignes (Maëlle)
S.append({"num": 1, "titre": "Salle n°1 — Le tableau des consignes : lire un programme", "enigmes": [
    E("1-1", "Les étiquettes du tableau", "association",
      {"cm1": "Maëlle, la roboticienne, a écrit sur le tableau les instructions que Boulon sait exécuter. Les explications se sont décollées. Relie chaque instruction à ce que fait le robot.",
       "cm2": "Maëlle veut traduire en langage naturel des morceaux de programme de Boulon. Relie chaque morceau de programme à la phrase qui dit la même chose."},
      BO + " ; " + LAMAP,
      "« Avancer » fait passer le robot sur la case devant lui ; « tourner à droite » le fait pivoter d'un quart de tour sur place, sans changer de case ; « ramasser » lui fait prendre l'objet de sa case ; « déposer » lui fait poser l'objet qu'il porte. En CM2 : trois « avancer » font trois pas tout droit ; deux quarts de tour à droite font un demi-tour ; trois quarts de tour à droite reviennent à un quart de tour à gauche ; « tourner à gauche, avancer » mène sur la case de gauche ; « avancer, ramasser » prend l'objet posé devant.",
      {"cm1": ["Une instruction = une seule action.", "Tourner ne fait pas changer de case.", "Ramasser, c'est prendre ; déposer, c'est poser."],
       "cm2": ["Compte les quarts de tour.", "Deux quarts de tour = un demi-tour.", "Trois quarts de tour à droite : on regarde à gauche."]},
      cm1=assoc([("avancer", "le robot va sur la case devant lui"), ("tourner à droite", "le robot pivote d'un quart de tour sur place, vers sa droite"),
                 ("ramasser", "le robot prend l'objet posé sur sa case"), ("déposer", "le robot pose l'objet qu'il transporte")]),
      cm2=assoc([("avancer, avancer, avancer", "fais trois pas tout droit"), ("tourner à droite, tourner à droite", "fais demi-tour sur place"),
                 ("tourner à droite, tourner à droite, tourner à droite", "tourne d'un quart de tour vers ta gauche"),
                 ("tourner à gauche, avancer", "va sur la case qui est à ta gauche"), ("avancer, ramasser", "prends l'objet posé juste devant toi")]),
      lecon="lire"),
    E("1-2", "Le message à traduire", "ordre",
      {"cm1": "Maëlle a reçu un message : « Boulon, la boîte de vis est deux cases devant toi, puis une case sur ta gauche. Va la chercher. » Remets les instructions dans l'ordre pour traduire ce message en programme.",
       "cm2": "Maëlle a reçu un message : « Boulon, la clé est trois cases devant toi. Prends-la, fais demi-tour et rapporte-la à ton point de départ, où tu la poseras. » Remets les instructions dans l'ordre pour traduire ce message en programme."},
      BO + " ; " + LAMAP,
      "On suit le message dans l'ordre où le robot doit agir : d'abord aller jusqu'à l'objet, puis le prendre. En CM1 : avancer de 2 cases, tourner à gauche, avancer d'une case, ramasser la boîte de vis. En CM2 : avancer de 3 cases vers la clé, ramasser la clé, faire demi-tour (deux quarts de tour), avancer de 3 cases vers le départ, déposer la clé. « Avancer de 2 cases » est une façon courte d'écrire « avancer, avancer ».",
      {"cm1": ["Le robot doit d'abord aller jusqu'à la boîte.", "On tourne seulement après les deux premières cases.", "On ramasse à la fin."],
       "cm2": ["On ne peut pas ramasser la clé avant d'être sur sa case.", "Le demi-tour vient juste après avoir pris la clé.", "On dépose la clé en dernier."]},
      cm1=ordre(["avancer de 2 cases", "tourner à gauche", "avancer d'une case", "ramasser la boîte de vis"]),
      cm2=ordre(["avancer de 3 cases vers la clé", "ramasser la clé", "faire demi-tour (tourner deux fois à droite)", "avancer de 3 cases vers le départ", "déposer la clé"]),
      lecon="lire"),
    E("1-3", "Ce que croit l'apprenti", "vraifaux",
      {"cm1": "Un apprenti de l'atelier a des idées sur les robots. Aide Maëlle à les vérifier : pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Maëlle prépare un quiz pour les nouveaux apprentis. Pour chaque phrase, choisis vrai ou faux."},
      BO + " ; " + EDUSCOL,
      "Un programme est une suite d'instructions exécutées une par une, dans l'ordre. Le robot ne devine rien : « va par là » est trop vague. Quand il tourne, le robot pivote sur place : il ne change pas de case. En CM2 : traduire un programme en langage naturel, c'est l'expliquer avec des phrases de tous les jours ; trois quarts de tour à droite ont le même effet qu'un quart de tour à gauche ; dans Scratch, les instructions sont des blocs emboîtés ; l'ordre des instructions change le résultat.",
      {"cm1": ["Pense à une recette : l'ordre compte.", "Un robot ne comprend pas « par là ».", "Tourner, c'est pivoter sur place."],
       "cm2": ["Langage naturel : celui que nous parlons.", "Dessine les quarts de tour avec ton doigt.", "Avancer puis tourner, ce n'est pas tourner puis avancer."]},
      cm1=vf([("Un programme est une suite d'instructions exécutées dans l'ordre.", True, "Une par une, de la première à la dernière."),
              ("Le robot comprend l'ordre « va par là-bas ».", False, "Il lui faut des instructions précises."),
              ("Quand il tourne à droite, le robot change de case.", False, "Il pivote sur place.")]),
      cm2=vf([("Traduire un programme en langage naturel, c'est l'expliquer avec des phrases de tous les jours.", True, "Le langage naturel est celui que nous parlons."),
              ("Trois quarts de tour à droite ont le même effet qu'un quart de tour à gauche.", True, "Le robot regarde du même côté."),
              ("Dans Scratch, les instructions sont des blocs que l'on emboîte.", True, "Les blocs s'empilent les uns sous les autres."),
              ("On peut mélanger l'ordre des instructions : le robot arrive toujours au même endroit.", False, "L'ordre change le trajet.")]),
      lecon="lire"),
    E("1-4", "Le quiz de la roboticienne", "qcm",
      "Maëlle vérifie que tu sais lire et écrire un programme. Réponds à ses questions.",
      BO + " ; " + EDUSCOL + " ; " + LAMAP,
      "« Avancer, tourner à gauche, avancer, avancer » se traduit par « fais un pas, tourne vers ta gauche, puis fais deux pas ». Deux quarts de tour à droite font un demi-tour sur place. « Prends la pièce posée devant toi » se traduit par « avancer, ramasser ». Un algorithme est la suite des étapes pour résoudre un problème ; le programme l'écrit dans un langage que la machine comprend.",
      {"cm2": ["Lis le programme instruction par instruction.", "Deux quarts de tour = un demi-tour.", "Un algorithme, c'est comme une recette."]},
      commun=qcm([("Quelle phrase traduit le programme « avancer, tourner à gauche, avancer, avancer » ?",
                   ["fais deux pas, puis tourne vers ta gauche", "fais un pas, tourne vers ta gauche, puis fais deux pas", "tourne vers ta gauche et fais trois pas", "fais trois pas tout droit"], 1, "On lit les instructions dans l'ordre."),
                  ("Que fait le robot avec « tourner à droite, tourner à droite » ?", ["il avance de deux cases", "il fait demi-tour sur place", "il ne bouge pas du tout", "il va sur la case de droite"], 1, "Deux quarts de tour font un demi-tour."),
                  ("Comment traduire « prends la pièce posée juste devant toi » ?", ["ramasser, avancer", "avancer, ramasser", "tourner à droite, ramasser", "avancer, déposer"], 1, "Il faut d'abord aller sur la case de la pièce."),
                  ("Qu'est-ce qu'un algorithme ?", ["un robot très rapide", "la suite des étapes pour résoudre un problème", "un capteur de lumière", "une panne de l'ordinateur"], 1, "Le programme l'écrit pour la machine.")]),
      lecon="lire", cm2_seul=True),
]})

# =================================================================== SALLE 2 — L'entrepôt quadrillé (Karim)
NOTE_GRILLE = "<p class='question-doc'>Boulon est le carré bleu ; sa flèche montre la direction dans laquelle il regarde. Une instruction « avancer » le fait passer sur la case suivante, dans cette direction.</p>"
S.append({"num": 2, "titre": "Salle n°2 — L'entrepôt quadrillé : exécuter une séquence", "enigmes": [
    E("2-1", "Les arrivées des programmes", "plan",
      {"cm1": "Karim, le technicien de maintenance, a testé trois programmes. Boulon part de la case A5 en regardant vers le haut. Exécute chaque programme à la main, puis place chaque étiquette sur le repère où le robot arrive." + NOTE_GRILLE + e21_progs(E21_ORDRE_CM1) + e21_svg(E21_ORDRE_CM1),
       "cm2": "Karim a testé cinq programmes. Boulon part de la case A5 en regardant vers le haut. Exécute chaque programme à la main, puis place chaque étiquette sur le repère où le robot arrive. Attention : deux étiquettes sont en trop." + NOTE_GRILLE + e21_progs(E21_ORDRE_CM2) + e21_svg(E21_ORDRE_CM2)},
      BO + " ; " + LAMAP + " ; " + MATHS,
      "On suit les instructions une par une avec le doigt, en partant de A5, regard vers le haut. " + " ; ".join(f"programme {k} : arrivée en {E21_ARR[k]}" for k in "ABCDE") + " (les programmes D et E sont seulement en CM2). Après « tourner à droite », le robot regarde vers la droite ; après « tourner à gauche », il regarde de nouveau vers le haut s'il regardait vers la droite.",
      {"cm1": ["Pose ton doigt sur A5 et suis le programme A.", "Après « tourner à droite », Boulon regarde vers la droite.", "Le programme C part d'abord vers la droite."],
       "cm2": ["Note la case après chaque instruction.", "Le programme E fait deux quarts de tour à droite : à la fin, Boulon regarde vers le bas.", "La case de départ n'est pas une arrivée."]},
      cm1=plan("L'entrepôt de Karim", 3, [f"arrivée du programme {k}" for k in E21_ORDRE_CM1], [f"arrivée du programme {k}" for k in "ABC"]),
      cm2=plan("L'entrepôt de Karim", 2, [f"arrivée du programme {k}" for k in E21_ORDRE_CM2],
               [f"arrivée du programme {k}" for k in "ABCDE"] + ["la case de départ", "la borne de recharge"]),
      lecon="sequences"),
    E("2-2", "L'étoile entre les caisses", "qcm",
      {"cm1": "Une pièce de rechange (l'étoile) est rangée entre les caisses. Boulon part de B5 en regardant vers le haut. Il ne doit jamais avancer contre une caisse. Réponds aux questions de Karim." + NOTE_GRILLE + E22_SVG,
       "cm2": "Une pièce de rechange (l'étoile) est rangée entre les caisses. Boulon part de B5 en regardant vers le haut. Il ne doit jamais avancer contre une caisse. Réponds aux questions de Karim." + NOTE_GRILLE + E22_SVG},
      BO + " ; " + LAMAP + " ; " + MATHS,
      f"Le seul programme qui mène sur l'étoile en {E22_CIBLE} sans toucher de caisse est « {compact(E22_OPTS[E22_BONNE])} ». Les autres heurtent une caisse (en B3 ou en D4). Un robot qui regarde vers le haut et tourne à droite regarde ensuite vers la droite. En CM2 : trois quarts de tour à droite le font regarder vers la gauche ; le programme « avancer ×3, … » est bloqué par la caisse de B3.",
      {"cm1": ["Teste chaque programme avec ton doigt.", "Dès qu'un programme touche une caisse, il est faux.", "Un quart de tour à droite : la flèche passe du haut à la droite."],
       "cm2": ["Note la case et la direction après chaque instruction.", "Les caisses sont en B3 et en D4.", "Trois quarts de tour à droite = un quart de tour à gauche."]},
      cm1=qcm([("Quel programme amène Boulon sur l'étoile sans toucher de caisse ?", [compact(p) for p in E22_OPTS], E22_BONNE, "Il contourne les deux caisses."),
               ("Boulon regarde vers le haut. Il tourne à droite. Vers où regarde-t-il ?", ["vers le haut", "vers la droite", "vers le bas", "vers la gauche"], 1, "Un quart de tour vers la droite.")]),
      cm2=qcm([("Quel programme amène Boulon sur l'étoile sans toucher de caisse ?", [compact(p) for p in E22_OPTS], E22_BONNE, "Il contourne les deux caisses."),
               ("Boulon regarde vers le haut. Il exécute « tourner à droite, tourner à droite, tourner à droite ». Vers où regarde-t-il ?", ["vers le haut", "vers la droite", "vers le bas", "vers la gauche"], 3, "Trois quarts de tour à droite."),
               ("Pourquoi le programme « avancer ×3, tourner à droite, avancer ×2 » ne marche-t-il pas ?", ["il est trop court", "Boulon avance contre la caisse de B3", "Boulon sort du quadrillage", "il oublie de ramasser"], 1, "Au deuxième pas, la case B3 est occupée.")]),
      lecon="sequences"),
    E("2-3", "Le programme à compléter", "trous",
      {"cm1": "Karim a commencé un programme, mais des mots se sont effacés. Boulon part de A1 en regardant vers la droite et doit aller sur l'étoile. Complète le programme." + E23_SVG_CM1,
       "cm2": "Karim a commencé un programme pour contourner les caisses, mais des mots se sont effacés. Boulon part de A5 en regardant vers le haut et doit aller sur l'étoile. Complète le programme." + E23_SVG_CM2},
      BO + " ; " + LAMAP + " ; " + MATHS,
      "En CM1 : de A1, regard vers la droite, Boulon avance de 3 cases (jusqu'en D1), tourne à droite pour regarder vers le bas, puis avance de 2 cases jusqu'à l'étoile en D3. En CM2 : de A5, il avance de 3 cases (A2), tourne à droite, avance de 4 cases (E2), tourne à gauche et avance d'une case jusqu'à l'étoile en E1, sans toucher les caisses de B4 et de D3.",
      {"cm1": ["Compte les cases jusqu'à la colonne D.", "Pour descendre, Boulon doit regarder vers le bas.", "Compte les cases de D1 à D3."],
       "cm2": ["Monte d'abord jusqu'à la ligne 2.", "Puis va vers la droite jusqu'à la colonne E.", "Pour monter de nouveau, il faut tourner à gauche."]},
      cm1=trous("Avancer de [[3]] cases, tourner à [[droite]], puis avancer de [[2]] cases.", ["3", "droite", "2", "gauche", "5"]),
      cm2=trous("Avancer de [[3]] cases, tourner à [[droite]], avancer de [[4]] cases, tourner à [[gauche]], puis avancer de [[1]] case.",
                ["3", "droite", "4", "gauche", "1", "2", "5"]),
      lecon="sequences"),
    E("2-4", "Le cadenas du chariot", "code",
      "Le chariot de Karim est fermé par un cadenas. Pour l'ouvrir, il faut la case où arrive Boulon avec ce programme. Il part de C5 en regardant vers le haut." + carte_prog("Programme du chariot", E24_PROG) + E24_SVG,
      BO + " ; " + MATHS,
      f"De C5 : avancer (C4), avancer (C3), tourner à gauche (Boulon regarde vers la gauche), avancer (B3), avancer (A3), tourner à droite (il regarde vers le haut), avancer ({E24_ARR}). Le code est la colonne {E24_ARR[0]} et la ligne {E24_ARR[1:]}.",
      {"cm2": ["Note la case après chaque « avancer ».", "Après « tourner à gauche », Boulon va vers la colonne A.", "Le dernier pas monte d'une ligne."]},
      commun=code([("Colonne (lettre)", E24_ARR[0]), ("Ligne (nombre)", E24_ARR[1:])]),
      lecon="sequences", cm2_seul=True),
]})

# =================================================================== SALLE 3 — Le coin des jeux (Lou)
S.append({"num": 3, "titre": "Salle n°3 — Le coin des jeux : les boucles", "enigmes": [
    E("3-1", "Le programme trop long", "trous",
      {"cm1": "Lou, une élève de CM2 qui programme un jeu, trouve le programme de son lutin trop long : « avancer, avancer, avancer, avancer ». Aide-la à l'écrire avec une boucle.",
       "cm2": "Lou trouve ce programme trop long : « avancer, tourner à droite, avancer, tourner à droite, avancer, tourner à droite ». Aide-la à l'écrire avec une boucle, puis complète sa remarque."},
      BO + " ; " + LAMAP + " ; " + CLASSCODE,
      "Quand la même instruction revient plusieurs fois de suite, on utilise une boucle. En CM1 : « avancer » revient 4 fois, donc « répéter 4 fois [avancer] ». En CM2 : le motif « avancer, tourner à droite » revient 3 fois, donc « répéter 3 fois [avancer, tourner à droite] » ; avec une boucle, le programme est plus court.",
      {"cm1": ["Compte les « avancer ».", "Le nombre va après « répéter ».", "Dans la boucle, on écrit l'instruction qui revient."],
       "cm2": ["Cherche le motif qui revient.", "Compte combien de fois il revient.", "Une boucle rend le programme plus court."]},
      cm1=trous("répéter [[4]] fois [ [[avancer]] ]", ["4", "avancer", "2", "tourner à droite"]),
      cm2=trous("répéter [[3]] fois [ [[avancer]], [[tourner à droite]] ]. Avec une boucle, le programme est plus [[court]].",
                ["3", "avancer", "tourner à droite", "court", "6", "long", "tourner à gauche"]),
      lecon="boucles"),
    E("3-2", "La méthode de Lou", "ordre",
      {"cm1": "Lou a noté sa méthode pour raccourcir un programme avec une boucle, mais ses étiquettes sont tombées. Remets les étapes dans l'ordre.",
       "cm2": "Lou explique sa méthode à un camarade. Remets les étapes dans l'ordre, de la première à la dernière."},
      BO + " ; " + LAMAP,
      "On repère d'abord le motif qui se répète, on compte combien de fois il revient, on écrit « répéter … fois », on place le motif à l'intérieur de la boucle, puis (en CM2) on teste le nouveau programme pour vérifier que le lutin fait toujours la même chose.",
      {"cm1": ["Avant de compter, il faut savoir quoi compter.", "Le nombre de répétitions s'écrit dans la boucle.", "Le motif va à l'intérieur de la boucle."],
       "cm2": ["Repérer, compter, écrire, placer…", "On teste toujours à la fin.", "Le test vérifie que rien n'a changé pour le lutin."]},
      cm1=ordre(["repérer le motif qui se répète", "compter combien de fois il revient", "écrire « répéter … fois »", "placer le motif à l'intérieur de la boucle"]),
      cm2=ordre(["repérer le motif qui se répète", "compter combien de fois il revient", "écrire « répéter … fois » avec ce nombre", "placer le motif à l'intérieur de la boucle",
                 "tester le nouveau programme"]),
      lecon="boucles"),
    E("3-3", "Les paires de programmes", "association",
      {"cm1": "Lou a écrit chaque programme deux fois : en long et avec une boucle. Relie chaque programme long au programme court qui fait exactement la même chose.",
       "cm2": "Lou a écrit chaque programme deux fois : en long et avec une boucle. Relie chaque programme long au programme court qui fait exactement la même chose."},
      BO + " ; " + LAMAP,
      "On compte combien de fois le motif revient. En CM1 : " + " ; ".join(f"« {a} » = « {b} »" for a, b in E33_PAIRES_CM1) + ". En CM2 : " + " ; ".join(f"« {a} » = « {b} »" for a, b in E33_PAIRES_CM2) + ".",
      {"cm1": ["Compte les instructions identiques.", "Le motif peut avoir deux instructions.", "« avancer, ramasser » revient 3 fois."],
       "cm2": ["Découpe chaque programme long en morceaux identiques.", "Compte les morceaux.", "Vérifie que chaque morceau est exactement le motif de la boucle."]},
      cm1=assoc(E33_PAIRES_CM1), cm2=assoc(E33_PAIRES_CM2),
      lecon="boucles"),
    E("3-4", "Le carré raté", "intrus",
      f"Dans le jeu de Lou, le lutin doit faire le tour d'un carré et revenir sur sa case de départ, {E34_DEPART}, en regardant vers le haut au départ. Trois programmes le ramènent à son départ. Trouve celui qui ne le ramène pas.",
      BO + " ; " + LAMAP + " ; " + MATHS,
      "Un carré a 4 côtés et 4 coins : le motif doit être répété 4 fois. « Répéter 4 fois [avancer, tourner à droite] », « répéter 4 fois [avancer, avancer, tourner à gauche] » (un carré plus grand, dans l'autre sens) et « répéter 4 fois [tourner à droite, avancer] » ramènent le lutin à son départ. « Répéter 3 fois [avancer, tourner à droite] » ne fait que trois côtés : c'est l'intrus.",
      {"cm2": ["Un carré a combien de côtés ?", "Tourner à gauche fait aussi un carré, dans l'autre sens.", "Cherche le programme qui ne répète pas 4 fois."]},
      commun=intrus(E34_CARTES),
      lecon="boucles", cm2_seul=True),
]})

# =================================================================== SALLE 4 — Le hall des capteurs (Samuel)
S.append({"num": 4, "titre": "Salle n°4 — Le hall des capteurs : les conditions", "enigmes": [
    E("4-1", "Les objets qui réagissent", "association",
      {"cm1": "Samuel, ingénieur en automatismes, installe des objets qui réagissent tout seuls. Relie chaque objet à sa règle « si … alors … »." + capteurs(3),
       "cm2": "Samuel range ses capteurs. Relie chaque capteur à l'information qu'il donne au programme." + capteurs(4)},
      BO + " ; " + EDUSCOL,
      "Un capteur donne une information ; le programme décide de l'action. En CM1 : l'éclairage de rue s'allume s'il fait sombre ; la porte automatique s'ouvre si quelqu'un approche ; l'aspirateur robot change de direction s'il rencontre un obstacle. En CM2 : un capteur de lumière indique s'il fait clair ou sombre ; un capteur de distance, si un obstacle est proche ou loin ; un capteur de contact, si l'objet touche quelque chose ; un capteur de température, s'il fait chaud ou froid ; un détecteur de mouvement, si quelque chose bouge devant lui.",
      {"cm1": ["Une lampe a besoin de savoir s'il fait nuit.", "Une porte a besoin de savoir si quelqu'un arrive.", "Un aspirateur a besoin de savoir s'il touche un mur."],
       "cm2": ["Lis le nom de chaque capteur : il dit ce qu'il mesure.", "La distance : proche ou loin.", "Le contact : toucher."]},
      cm1=assoc([("l'éclairage de rue", "s'il fait sombre, alors la lampe s'allume"), ("la porte automatique", "si quelqu'un approche, alors la porte s'ouvre"),
                 ("l'aspirateur robot", "s'il rencontre un obstacle, alors il change de direction")]),
      cm2=assoc([("un capteur de lumière", "il fait clair ou il fait sombre"), ("un capteur de distance", "un obstacle est proche ou loin"),
                 ("un capteur de contact", "l'objet touche quelque chose ou non"), ("un capteur de température", "il fait chaud ou il fait froid"),
                 ("un détecteur de mouvement", "quelque chose bouge devant lui ou non")]),
      lecon="conditions"),
    E("4-2", "La règle de Boulon", "tri",
      {"cm1": "Samuel a donné une règle à Boulon : « si un obstacle est juste devant moi, alors je tourne à droite, sinon j'avance ». Trie les situations : que fait Boulon ?",
       "cm2": "Samuel a programmé le capteur de distance de Boulon : « si la distance mesurée est plus petite que 20 cm, alors tourner à droite, sinon avancer ». Trie les situations : que fait Boulon ?"},
      BO + " ; " + EDUSCOL,
      "On vérifie la condition pour chaque situation : si elle est vraie, Boulon tourne ; si elle est fausse, il avance. En CM1 : une caisse juste devant ou le mur juste devant font tourner Boulon ; une case libre devant lui ou un chariot à trois cases de lui le font avancer. En CM2 : 10 cm, 5 cm et 15 cm sont plus petits que 20 cm (il tourne) ; 2 m, 50 cm et 30 cm ne le sont pas (il avance).",
      {"cm1": ["La règle ne parle que de ce qui est juste devant.", "Un mur est un obstacle.", "Loin devant, ce n'est pas « juste devant »."],
       "cm2": ["Compare chaque distance à 20 cm.", "2 m = 200 cm.", "Condition vraie : il tourne ; condition fausse : il avance."]},
      cm1=tri([("tourne", "Boulon tourne à droite"), ("avance", "Boulon avance")],
              [("une caisse est juste devant lui", "tourne"), ("le mur de l'atelier est juste devant lui", "tourne"),
               ("la case devant lui est libre", "avance"), ("un chariot est loin, à trois cases devant lui", "avance")]),
      cm2=tri([("tourne", "Boulon tourne à droite"), ("avance", "Boulon avance")],
              [("un carton à 10 cm", "tourne"), ("le mur à 5 cm", "tourne"), ("une chaise à 15 cm", "tourne"),
               ("la porte à 2 m", "avance"), ("rien devant lui sur 50 cm", "avance"), ("un ballon à 30 cm", "avance")]),
      lecon="conditions"),
    E("4-3", "L'intrus du hall", "intrus",
      {"cm1": "Dans le hall, Samuel a réuni des objets. Trois d'entre eux réagissent tout seuls grâce à un capteur. Trouve celui qui n'en a pas.",
       "cm2": "Samuel a écrit des lignes de programme. Trois d'entre elles contiennent une condition. Trouve celle qui n'en contient pas."},
      BO + " ; " + EDUSCOL,
      "En CM1 : l'aspirateur robot, la porte automatique et l'éclairage de rue qui s'allume la nuit réagissent grâce à un capteur ; le marteau n'a ni capteur ni programme : c'est l'intrus. En CM2 : une condition commence par « si » et teste une information ; « avancer de 3 cases, puis tourner à droite » est une séquence, sans condition.",
      {"cm1": ["Un capteur sert à recevoir une information.", "Quel objet ne réagit jamais tout seul ?", "Le marteau a besoin d'une main."],
       "cm2": ["Une condition commence par « si ».", "Une condition peut être vraie ou fausse.", "L'intrus est une simple séquence."]},
      cm1=intrus([("un aspirateur robot", False), ("une porte automatique", False), ("un éclairage de rue qui s'allume la nuit", False), ("un marteau", True)]),
      cm2=intrus([("si une caisse est devant, alors tourner à droite", False), ("si la pièce est sombre, alors allumer la lampe", False),
                  ("si la température dépasse 25 °C, alors ouvrir la fenêtre", False), ("avancer de 3 cases, puis tourner à droite", True)]),
      lecon="conditions"),
    E("4-4", "Les affirmations de Samuel", "vraifaux",
      "Samuel teste tes connaissances sur les capteurs et les conditions. Pour chaque phrase, choisis vrai ou faux.",
      BO + " ; " + EDUSCOL,
      "Le capteur donne une information, mais c'est le programme qui décide de l'action. Avec « si … alors … sinon … », l'objet choisit entre deux actions. Une condition est soit vraie, soit fausse. Un portail automatique a souvent une cellule : si quelque chose coupe son faisceau pendant la fermeture, il s'arrête. Une suite d'instructions sans « si » n'a pas de condition.",
      {"cm2": ["Qui décide : le capteur ou le programme ?", "« Sinon » donne une deuxième action.", "Une condition a deux réponses possibles."]},
      commun=vf([("Le capteur décide tout seul de l'action de l'objet.", False, "C'est le programme qui décide."),
                 ("Avec « si … alors … sinon … », l'objet choisit entre deux actions.", True, "Une action si c'est vrai, une autre si c'est faux."),
                 ("Une condition est soit vraie, soit fausse.", True, "Le programme la vérifie à chaque fois."),
                 ("Un portail automatique peut s'arrêter si quelque chose coupe le faisceau de sa cellule.", True, "C'est une sécurité.")]),
      lecon="conditions", cm2_seul=True),
]})

# =================================================================== SALLE 5 — La porte de l'atelier (Boulon)
S.append({"num": 5, "titre": "Salle n°5 — La porte de l'atelier : déboguer", "enigmes": [
    E("5-1", "Le trajet raté", "qcm",
      {"cm1": "Boulon devait aller sur l'étoile, mais il s'est cogné au mur. Il part de A5 en regardant vers le haut. Aide-le à trouver son erreur." + carte_prog("Programme de Boulon", E51_BUG) + E51_SVG,
       "cm2": "Boulon devait aller sur l'étoile, mais il s'est arrêté une case trop bas. Il part de A5 en regardant vers le haut. Aide-le à trouver son erreur." + carte_prog("Programme de Boulon", E51_BUG_CM2) + E51_SVG_CM2},
      BO + " ; " + LAMAP,
      "On exécute le programme instruction par instruction et on repère la première qui ne donne pas le bon résultat. En CM1 : après deux pas, Boulon est en A3 ; « tourner à gauche » le fait regarder vers le mur : il fallait « tourner à droite » (instruction 3). En CM2 : la première boucle ne fait monter Boulon que jusqu'en A2, puis il arrive en D2 ; il faut « répéter 4 fois » dans la première boucle pour monter jusqu'en A1 et arriver en D1. Corriger ainsi un programme, c'est déboguer.",
      {"cm1": ["Suis le programme avec ton doigt.", "Où est Boulon après les deux premières instructions ?", "L'étoile est à droite de lui, pas à gauche."],
       "cm2": ["Compte les lignes que Boulon doit monter.", "De A5 à A1, il y a 4 cases.", "La deuxième boucle est juste : de A1 à D1, 3 cases."]},
      cm1=qcm([("Quelle instruction faut-il corriger ?", ["l'instruction 1 (avancer)", "l'instruction 2 (avancer)", "l'instruction 3 (tourner à gauche)", "l'instruction 5 (avancer)"], 2, "Il fallait tourner à droite."),
               ("Comment appelle-t-on une erreur dans un programme ?", ["un bug", "un capteur", "une boucle", "une case"], 0, "Corriger un bug, c'est déboguer.")]),
      cm2=qcm([("Quelle correction fait arriver Boulon sur l'étoile ?", ["la première boucle doit répéter 4 fois", "il faut tourner à gauche au lieu de tourner à droite", "la deuxième boucle doit répéter 4 fois", "il faut ajouter « ramasser » à la fin"], 0, "Il doit monter de 4 cases."),
               ("Quelle est la meilleure façon de trouver une erreur ?", ["tout effacer et recommencer", "exécuter le programme instruction par instruction", "changer les instructions au hasard", "ajouter des boucles"], 1, "On repère la première instruction qui donne un mauvais résultat."),
               ("Quel type d'erreur Boulon a-t-il faite ?", ["une instruction oubliée", "une mauvaise direction", "un mauvais nombre de répétitions", "une instruction en trop"], 2, "3 au lieu de 4.")]),
      lecon="deboguer"),
    E("5-2", "Le carnet de débogage", "ordre",
      {"cm1": "Boulon a noté dans son carnet comment on corrige un programme. Les pages sont mélangées. Remets les étapes dans l'ordre.",
       "cm2": "Boulon explique la démarche par essai et erreur. Remets les étapes dans l'ordre, de la première à la dernière." + demarche()},
      BO + " ; " + LAMAP + " ; " + EDUSCOL,
      "On teste le programme, on observe où le robot s'écarte du trajet prévu, on trouve l'instruction fausse, puis on corrige et on teste à nouveau. En CM2 : écrire le programme, le tester sur le robot, observer et noter où il s'écarte du trajet prévu, repérer la première instruction fausse, corriger puis tester à nouveau jusqu'à la réussite. C'est la démarche par essai et erreur.",
      {"cm1": ["On ne peut pas trouver une erreur sans avoir testé.", "On observe avant de corriger.", "Après la correction, on teste encore."],
       "cm2": ["Tout commence par un programme écrit.", "Observer vient juste après tester.", "La dernière étape se répète jusqu'à la réussite."]},
      cm1=ordre(["tester le programme", "observer où le robot s'arrête", "trouver l'instruction fausse", "corriger, puis tester à nouveau"]),
      cm2=ordre(["écrire le programme", "le tester sur le robot", "observer et noter où il s'écarte du trajet prévu", "repérer la première instruction fausse",
                 "corriger, puis tester à nouveau jusqu'à la réussite"]),
      lecon="deboguer"),
    E("5-3", "Les programmes de sortie", "tri",
      {"cm1": "Pour sortir de l'atelier, Boulon doit arriver sur la case SORTIE (F1) sans toucher de caisse. Il part de A5 en regardant vers le haut. Teste chaque programme et trie-les." + E53_SVG,
       "cm2": "Pour sortir de l'atelier, Boulon doit arriver sur la case SORTIE (F1) sans toucher de caisse ni de mur. Il part de A5 en regardant vers le haut. Teste chaque programme et trie-les." + E53_SVG},
      BO + " ; " + LAMAP + " ; " + MATHS,
      "On exécute chaque programme à la main. En CM1 : « " + E53_CM1[0][0] + " » et « " + E53_CM1[2][0] + " » mènent à la sortie ; « " + E53_CM1[1][0] + " » cogne la caisse de A2 ; « " + E53_CM1[3][0] + " » finit en F5, loin de la sortie. En CM2 : trois programmes sortent (dont un écrit avec des boucles) ; « " + E53_CM2[1][0] + " » cogne le mur du bas, « " + E53_CM2[5][0] + " » cogne la caisse de E2 et « " + E53_CM2[3][0] + " » ne va pas jusqu'à la sortie. Plusieurs programmes justes peuvent exister.",
      {"cm1": ["Suis chaque programme avec ton doigt.", "La caisse de A2 bloque le chemin tout droit.", "À la fin, Boulon doit être sur F1."],
       "cm2": ["Déplie les boucles : « répéter 5 fois [avancer] » = 5 pas.", "Vérifie la direction après chaque quart de tour.", "Un programme bloqué ou qui s'arrête ailleurs ne sort pas."]},
      cm1=tri([("sort", "Boulon sort"), ("non", "Boulon ne sort pas")], E53_CM1),
      cm2=tri([("sort", "Boulon sort"), ("non", "Boulon ne sort pas")], E53_CM2),
      lecon="deboguer"),
    E("5-4", "Le code de la porte", "code",
      "La porte de l'atelier s'ouvre avec le programme de sortie le plus court, écrit avec deux boucles : « tourner à droite, répéter … fois [avancer], tourner à gauche, répéter … fois [avancer] ». Trouve les deux nombres de répétitions, puis le nombre de cases parcourues en tout." + E53_SVG,
      BO + " ; " + LAMAP,
      "De A5, Boulon tourne à droite et avance de 5 cases jusqu'en F5 (répéter 5 fois), tourne à gauche et monte de 4 cases jusqu'en F1 (répéter 4 fois). Il parcourt 5 + 4 = 9 cases. Le code est 5, 4, 9.",
      {"cm2": ["De la colonne A à la colonne F, combien de pas ?", "De la ligne 5 à la ligne 1, combien de pas ?", "Additionne les deux nombres."]},
      commun=code([("Première boucle : répéter … fois", "5"), ("Deuxième boucle : répéter … fois", "4"), ("Cases parcourues en tout", str(E54_CASES))]),
      lecon="deboguer", cm2_seul=True),
]})


def main(dest):
    meta = {"jeu": "Le Robot de l'atelier", "version": 1,
            "differenciation": "CM1 : 3 énigmes par salle (15 au total) : lire un programme, l'exécuter sur un quadrillage, associer chaque instruction à son effet, premières boucles et conditions simples. CM2 : 4 énigmes par salle (20 au total) : programmes plus longs, boucles et conditions repérées, débogage par essai et erreur. Le champ \"niveaux\" limite une énigme à un niveau ; les blocs \"cm1\" / \"cm2\" / \"commun\" portent les données.",
            "types": sorted({e["type"] for s in S for e in s["enigmes"]}),
            "sources": " ; ".join([BO, LAMAP, EDUSCOL, MATHS, CLASSCODE]) + ". Détail : README.md, section Sources.",
            "vigilance": "Un seul petit langage, le même dans tout le jeu (avancer, tourner à droite, tourner à gauche, ramasser, déposer, répéter, si … alors … sinon). Tout se fait dans le jeu, sans logiciel ni robot ; le guide propose une version débranchée et une passerelle vers Scratch ou un robot de classe. Personnages inventés.",
            "media": "Les quadrillages, le schéma des objets à capteurs et le cycle d'essai et erreur sont dessinés en SVG par script (tests/donnees/robot.py) et toutes les arrivées sont calculées (scenes.py) : ne jamais les remplacer par des images générées par IA."}
    json.dump({"metadata": meta, "salles": S}, open(os.path.join(dest, "enigmes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
