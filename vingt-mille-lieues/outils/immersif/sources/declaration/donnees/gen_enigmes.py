# -*- coding: utf-8 -*-
"""Génère sources/declaration/assets/data/enigmes.json (Le Secret de la Déclaration, variante immersive). Lancer : python gen_enigmes.py <dossier data>
Paris, 7 octobre 1789. Jeanne, maîtresse imprimeuse, garde dans un coffre la forme d'imprimerie de la Déclaration des droits
de l'homme et du citoyen, prête à être tirée en affiches. Elle ne l'ouvrira qu'avec les cinq mots que les apprentis (les élèves)
rapportent de cinq témoins de l'année 1789 : un village (cahiers de doléances), Versailles (États généraux, Jeu de paume),
le faubourg Saint-Antoine (Bastille), la salle de l'Assemblée (nuit du 4 août), l'imprimerie (Déclaration, marche des femmes).
Le jeu d'origine declaration/ n'est pas modifié. Personnages inventés ; les personnes réelles ne parlent jamais."""
import json, os, sys
from schemas import pyramide

BO = "Programme d'histoire-géographie du cycle 3 (arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026, annexe 4), CM1, thème 4 « 1789, une année révolutionnaire en France »"
ORDRES = "World History Encyclopedia, « Les trois ordres de la France prérévolutionnaire » ; Archives départementales des Côtes-d'Armor, « Les cahiers de doléances » (printemps 1789)"
LUMIERES = "BnF, dossier pédagogique « Les Lumières » (classes.bnf.fr)"
AN = "Assemblée nationale, « Le serment du Jeu de paume » (les actes fondateurs de la démocratie) ; Hérodote, « 5 mai 1789 » (États généraux, 1614)"
BASTILLE = "Hérodote, « 14 juillet 1789 » ; Universalis, « Quatorze juillet 1789 » ; vie-publique.fr, « Que célèbre-t-on le 14 juillet ? » (loi du 6 juillet 1880) ; musée Carnavalet (démolition de la Bastille)"
AOUT = "Décrets des 4, 6, 7, 8 et 11 août 1789 (texte) ; Hérodote, « 4 août 1789 »"
DDHC = "Conseil constitutionnel, « Déclaration des droits de l'homme et du citoyen de 1789 »"
FEMMES = "BnF (journées des 5 et 6 octobre 1789) ; Universalis, « Journées des 5 et 6 octobre 1789 » ; O. de Gouges, Déclaration des droits de la femme et de la citoyenne (1791)"


def E(id, titre, type_, consigne, source, correction, indices, cm1=None, cm2=None, commun=None, lecon="", cm2_seul=False):
    e = {"id": id, "titre": titre, "type": type_}
    if cm2_seul:
        e["niveaux"] = ["CM2"]
    e.update(consigne=consigne, source=source, correction=correction, indices=indices)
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
# =================================================================== SALLE 1 — Le village et son cahier de doléances (Margot)
S.append({"num": 1, "titre": "Salle n°1, le village — Trois ordres et un cahier de doléances", "enigmes": [
    E("1-1", "Qui est de quel ordre ?", "tri",
      {"cm1": "Margot montre les habitants de son village et des environs. Range chaque personne dans son ordre : le clergé, la noblesse ou le tiers état.",
       "cm2": "Margot a dressé la liste des personnes venues à l'assemblée de la paroisse et des voyageurs de passage. Range chacune dans son ordre."},
      BO + " ; " + ORDRES,
      "Les gens d'Église (curé, religieuse, abbé) forment le clergé. Les seigneurs et les nobles (officier noble, dame de la cour) forment la noblesse. Tous les autres, paysans, artisans, boulangers, bourgeois, forment le tiers état. En CM2 : un bourgeois, même riche, reste du tiers état.",
      {"cm1": ["Le clergé, ce sont les gens d'Église.", "La noblesse, ce sont les seigneurs et les nobles.", "Tous les autres sont du tiers état."],
       "cm2": ["Un abbé dirige un monastère : il est d'Église.", "Être riche ne rend pas noble.", "La cour de Versailles réunit des nobles."]},
      cm1=tri([("clerge", "le clergé"), ("noblesse", "la noblesse"), ("tiers", "le tiers état")],
              [("le curé du village", "clerge"), ("une religieuse qui soigne les malades", "clerge"), ("le seigneur du château", "noblesse"),
               ("un officier noble de l'armée du roi", "noblesse"), ("le père de Margot, paysan", "tiers"), ("le boulanger", "tiers")]),
      cm2=tri([("clerge", "le clergé"), ("noblesse", "la noblesse"), ("tiers", "le tiers état")],
              [("le curé du village", "clerge"), ("l'abbé d'un grand monastère", "clerge"), ("le seigneur du château", "noblesse"),
               ("une dame de la cour de Versailles", "noblesse"), ("un riche bourgeois de Paris, avocat", "tiers"), ("un artisan menuisier", "tiers"),
               ("une paysanne qui vend ses œufs au marché", "tiers"), ("un officier noble de l'armée du roi", "noblesse")]),
      lecon="societe"),
    E("1-2", "Le cahier de doléances", "trous",
      {"cm1": "Le cahier de doléances du village a été mouillé par la pluie : des mots ont disparu. Complète-le avec les bonnes étiquettes.",
       "cm2": "Margot recopie l'introduction du cahier de doléances, mais il manque des mots. Complète-la avec les bonnes étiquettes."},
      BO + " ; " + ORDRES,
      "Au printemps 1789, les habitants de chaque paroisse rédigent un cahier de doléances. Ils se plaignent du prix du pain et des impôts, que le tiers état paie seul, comme la taille. En CM2 : les caisses du roi sont vides ; Louis XVI convoque les États généraux ; les cahiers réclament l'égalité devant l'impôt et la fin des privilèges.",
      {"cm1": ["Les cahiers sont écrits au printemps.", "Le pain coûte très cher.", "C'est le tiers état qui paie la taille."],
       "cm2": ["Les caisses du roi sont vides.", "Le cahier est écrit dans chaque paroisse.", "On réclame la fin des privilèges."]},
      cm1=trous("Au [[printemps]] 1789, les habitants du village écrivent un [[cahier]] de doléances. Ils se plaignent : le [[pain]] coûte trop cher, et c'est le [[tiers état]] qui paie la taille. Ils demandent que les [[impôts]] soient payés par tous.",
                ["printemps", "cahier", "pain", "tiers état", "impôts", "hiver", "journal", "clergé"]),
      cm2=trous("Au printemps [[1789]], Louis XVI convoque les [[États généraux]] pour trouver de l'argent, car les caisses du roi sont [[vides]]. Dans chaque [[paroisse]], les habitants rédigent un cahier de [[doléances]]. Beaucoup réclament l'[[égalité]] devant l'impôt et la fin des [[privilèges]].",
                ["1789", "États généraux", "vides", "paroisse", "doléances", "égalité", "privilèges", "1715", "pleines", "Bastille", "chansons"]),
      lecon="societe"),
    E("1-3", "La pyramide de la société", "plan",
      {"cm1": "Margot a dessiné la société de 1789 en forme de pyramide, mais les noms se sont effacés. Place chaque nom sur son repère : clique sur une étiquette, puis sur la case du repère." + pyramide(False),
       "cm2": "Margot a dessiné la société d'ordres. Place chaque nom sur son repère. Attention : deux étiquettes sont en trop." + pyramide(True)},
      BO + " ; " + ORDRES,
      "En haut, le roi, monarque absolu. Viennent ensuite le clergé (premier ordre) et la noblesse (deuxième ordre), qui ont des privilèges. Tout en bas, la bande la plus large : le tiers état, l'immense majorité de la population. En CM2 : l'Assemblée nationale et les philosophes ne sont pas des ordres de la société.",
      {"cm1": ["Le tiers état est le plus nombreux : la bande la plus large.", "Le clergé est le premier ordre.", "La noblesse vient juste au-dessus du tiers état."],
       "cm2": ["Le roi est tout en haut.", "Le clergé est le premier ordre, la noblesse le deuxième.", "Deux étiquettes ne sont pas des ordres."]},
      cm1=plan("La société d'ordres", 3, ["le clergé", "la noblesse", "le tiers état"], ["le clergé", "la noblesse", "le tiers état"]),
      cm2=plan("La société d'ordres", 2, ["le roi", "le clergé", "la noblesse", "le tiers état"],
               ["le roi", "le clergé", "la noblesse", "le tiers état", "l'Assemblée nationale", "les philosophes"]),
      lecon="societe"),
    E("1-4", "Les questions du curé", "qcm",
      "Avant de signer le cahier, le curé du village vérifie que vous avez compris la crise de 1789. Réponds à ses questions.",
      BO + " ; " + ORDRES,
      "Louis XVI est roi de France en 1789. Après de mauvaises récoltes, le pain devient très cher. Les caisses du roi sont vides : il convoque les États généraux pour trouver de l'argent. Le clergé et la noblesse échappent à certains impôts, comme la taille.",
      {"cm2": ["Le roi de 1789 est Louis XVI.", "Les récoltes ont été mauvaises.", "Les privilégiés ne paient pas la taille."]},
      commun=qcm([("Qui est le roi de France en 1789 ?", ["Louis XIV", "Louis XVI", "Napoléon Bonaparte", "Henri IV"], 1, "Il est roi depuis 1774."),
                  ("Pourquoi le pain coûte-t-il si cher en 1789 ?", ["parce que les récoltes ont été mauvaises", "parce que le roi l'a interdit", "parce que les boulangers sont partis", "parce que la farine vient d'Amérique"], 0, "Moins de blé, donc du pain plus cher."),
                  ("Pourquoi Louis XVI convoque-t-il les États généraux ?", ["pour trouver de l'argent, car ses caisses sont vides", "pour déclarer la guerre", "pour fêter son anniversaire", "pour choisir un nouveau roi"], 0, "Le royaume est en crise."),
                  ("Qui échappe à la taille ?", ["les paysans", "les artisans", "le clergé et la noblesse", "les marchands"], 2, "C'est un de leurs privilèges.")]),
      lecon="societe", cm2_seul=True),
]})

# =================================================================== SALLE 2 — Versailles, la salle du Jeu de paume (Étienne)
S.append({"num": 2, "titre": "Salle n°2, Versailles — Les Lumières et les États généraux", "enigmes": [
    E("2-1", "Les livres des Lumières", "association",
      {"cm1": "Étienne a apporté les livres qui inspirent les députés. Relie chaque philosophe à son idée.",
       "cm2": "Étienne range les livres des Lumières dans la malle de son député. Relie chaque auteur à son livre et à son idée."},
      BO + " ; " + LUMIERES,
      "Montesquieu propose de séparer les pouvoirs ; Rousseau explique que la loi doit exprimer la volonté générale du peuple ; Diderot et d'Alembert dirigent l'Encyclopédie. En CM2 : De l'esprit des lois date de 1748, Du contrat social de 1762, le Traité sur la tolérance de Voltaire de 1763, et le premier volume de l'Encyclopédie de 1751.",
      {"cm1": ["Montesquieu veut que personne n'ait tous les pouvoirs.", "Rousseau parle de la volonté du peuple.", "Diderot rassemble les connaissances."],
       "cm2": ["Montesquieu : De l'esprit des lois.", "Voltaire combat le fanatisme.", "L'Encyclopédie commence en 1751."]},
      cm1=assoc([("Montesquieu", "séparer les pouvoirs"), ("Rousseau", "la loi doit exprimer la volonté du peuple"),
                 ("Diderot", "l'Encyclopédie, pour rassembler les connaissances")]),
      cm2=assoc([("Montesquieu", "De l'esprit des lois (1748) : séparer les pouvoirs"), ("Rousseau", "Du contrat social (1762) : la volonté générale"),
                 ("Voltaire", "Traité sur la tolérance (1763) : combattre le fanatisme"), ("Diderot et d'Alembert", "l'Encyclopédie, premier volume en 1751")]),
      lecon="etats-generaux"),
    E("2-2", "Le journal d'Étienne", "ordre",
      {"cm1": "Les pages du journal d'Étienne se sont mélangées. Remets les événements dans l'ordre, du plus ancien au plus récent.",
       "cm2": "Étienne recopie son journal pour son député, mais les pages sont mélangées. Remets les événements dans l'ordre chronologique."},
      BO + " ; " + AN,
      "Le 5 mai 1789, Louis XVI ouvre les États généraux à Versailles. Le 17 juin, les députés du tiers état se proclament Assemblée nationale. Le 20 juin, ils prêtent le serment du Jeu de paume. En CM2 : les cahiers de doléances sont rédigés au printemps ; le 9 juillet, l'Assemblée se proclame constituante.",
      {"cm1": ["Les États généraux s'ouvrent d'abord.", "Le tiers état devient Assemblée nationale en juin.", "Le serment vient trois jours plus tard."],
       "cm2": ["Les cahiers sont écrits avant la réunion.", "Le 17 juin précède le 20 juin.", "Le 9 juillet est le plus récent."]},
      cm1=ordre([("Louis XVI ouvre les États généraux à Versailles", "mai 1789"), ("les députés du tiers état se proclament Assemblée nationale", "juin 1789"),
                 ("les députés prêtent le serment du Jeu de paume", "trois jours plus tard")]),
      cm2=ordre(["les habitants rédigent les cahiers de doléances", "Louis XVI ouvre les États généraux à Versailles",
                 "les députés du tiers état se proclament Assemblée nationale", "les députés prêtent le serment du Jeu de paume",
                 "l'Assemblée se proclame Assemblée nationale constituante"]),
      lecon="etats-generaux"),
    E("2-3", "Les rumeurs de Versailles", "vraifaux",
      {"cm1": "Dans les couloirs de Versailles, on entend beaucoup de choses. Pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Étienne trie les nouvelles qui circulent à Versailles. Pour chaque phrase, choisis vrai ou faux."},
      BO + " ; " + AN,
      "Les États généraux réunissent des députés des trois ordres ; ils ne s'étaient pas réunis depuis 1614. Au Jeu de paume, les députés jurent de donner une constitution au royaume. En CM2 : le tiers état a autant de députés que les deux autres ordres réunis, mais le vote par ordre ne lui donne qu'une voix sur trois ; le serment a lieu à Versailles, et l'Assemblée devient constituante le 9 juillet 1789.",
      {"cm1": ["Il y a trois ordres aux États généraux.", "Ils ne s'étaient pas réunis depuis très longtemps.", "Le serment parle d'une constitution."],
       "cm2": ["Voter par ordre : une voix par ordre.", "Le Jeu de paume est à Versailles.", "Constituante : le 9 juillet."]},
      cm1=vf([("Les États généraux réunissent des députés des trois ordres.", True, "Clergé, noblesse et tiers état."),
              ("Les États généraux se réunissent chaque année.", False, "Ils ne s'étaient pas réunis depuis 1614."),
              ("Au Jeu de paume, les députés jurent de donner une constitution au royaume.", True, "C'est le serment du 20 juin 1789.")]),
      cm2=vf([("Le tiers état a autant de députés que le clergé et la noblesse réunis.", True, "C'est le doublement du tiers."),
              ("Si l'on vote par ordre, le tiers état a autant de voix que les deux autres ordres réunis.", False, "Chaque ordre n'a qu'une voix : le tiers état peut perdre deux voix contre une."),
              ("Le 17 juin 1789, les députés du tiers état se proclament Assemblée nationale.", True, "Rejoints par une partie du clergé."),
              ("Le serment du Jeu de paume a lieu à Paris.", False, "Il a lieu à Versailles, près de la salle des députés."),
              ("Le 9 juillet 1789, l'Assemblée se proclame constituante.", True, "Elle va écrire une constitution.")]),
      lecon="etats-generaux"),
    E("2-4", "Le cadenas de la malle", "code",
      "La malle du député est fermée par un cadenas à chiffres. Étienne se souvient : « Le premier code est l'année de la dernière réunion des États généraux avant 1789 ; le second, le nombre d'années écoulées entre cette réunion et 1789. » Trouve les deux codes.",
      BO + " ; " + AN,
      "Avant 1789, les États généraux s'étaient réunis pour la dernière fois en 1614. De 1614 à 1789, il s'est écoulé 1789 − 1614 = 175 ans : c'est pourquoi leur réunion du 5 mai 1789 est un événement exceptionnel.",
      {"cm2": ["Cherche la date dans la fiche des États généraux.", "La dernière réunion date de 1614.", "Calcule 1789 − 1614."]},
      commun=code([("Dernière réunion des États généraux avant 1789", "1614"), ("Nombre d'années écoulées jusqu'en 1789", "175")]),
      lecon="etats-generaux", cm2_seul=True),
]})

# =================================================================== SALLE 3 — Le faubourg Saint-Antoine et la Bastille (Rose)
S.append({"num": 3, "titre": "Salle n°3, le faubourg Saint-Antoine — Le 14 juillet 1789", "enigmes": [
    E("3-1", "La journée du 14 juillet", "ordre",
      {"cm1": "Rose raconte la journée du 14 juillet, mais elle mélange tout quand elle est émue. Remets les étapes dans l'ordre.",
       "cm2": "Rose a noté les événements de juillet 1789 sur des copeaux de bois de l'atelier. Remets-les dans l'ordre chronologique."},
      BO + " ; " + BASTILLE,
      "Le matin du 14 juillet 1789, les Parisiens prennent des fusils aux Invalides ; ils vont ensuite à la Bastille chercher de la poudre ; la forteresse est prise l'après-midi. En CM2 : avant cela, des soldats du roi sont rassemblés autour de Paris ; après, on ne trouve que sept prisonniers, et la forteresse commence à être démolie.",
      {"cm1": ["Il faut d'abord des fusils.", "Puis il faut de la poudre.", "La prise vient à la fin."],
       "cm2": ["L'inquiétude vient avant la journée.", "Les Invalides le matin, la Bastille l'après-midi.", "La démolition commence après."]},
      cm1=ordre([("les Parisiens prennent des fusils aux Invalides", "le matin"), ("ils vont à la Bastille chercher de la poudre", "ensuite"),
                 ("la Bastille est prise", "l'après-midi")]),
      cm2=ordre(["des soldats du roi sont rassemblés autour de Paris", "les Parisiens prennent des fusils à l'hôtel des Invalides",
                 "la foule se rend à la Bastille pour trouver de la poudre", "la Bastille est prise : on n'y trouve que sept prisonniers",
                 "la forteresse commence à être démolie"]),
      lecon="bastille"),
    E("3-2", "Pourquoi la Bastille ?", "qcm",
      {"cm1": "Rose vous pose ses questions sur la Bastille. Réponds.",
       "cm2": "Rose veut comprendre pourquoi tout Paris parle encore de la Bastille. Réponds à ses questions."},
      BO + " ; " + BASTILLE,
      "La Bastille est une forteresse-prison ; les Parisiens y cherchent de la poudre et la prennent le 14 juillet 1789. En CM2 : on n'y trouve que sept prisonniers ; elle était le symbole du pouvoir absolu du roi, qui pouvait y faire enfermer quelqu'un sans jugement ; les fusils venaient des Invalides ; les Parisiens craignaient les soldats rassemblés autour de la ville.",
      {"cm1": ["C'est une forteresse qui sert de prison.", "Pour se servir des fusils, il faut de la poudre.", "C'est devenu le jour de la fête nationale."],
       "cm2": ["Il y avait très peu de prisonniers.", "Un symbole : enfermer sans jugement.", "Les fusils viennent d'un grand hôtel militaire."]},
      cm1=qcm([("Qu'est-ce que la Bastille ?", ["une forteresse-prison", "un château du roi à Versailles", "une église", "un marché"], 0, "Une forteresse avec de hautes tours."),
               ("Que cherchent les Parisiens à la Bastille ?", ["de la poudre", "du pain", "de l'or", "le roi"], 0, "Pour leurs fusils."),
               ("Quel jour la Bastille est-elle prise ?", ["le 1er mai 1789", "le 14 juillet 1789", "le 4 août 1789", "le 25 décembre 1789"], 1, "C'est aujourd'hui notre fête nationale.")]),
      cm2=qcm([("Combien de prisonniers trouve-t-on dans la Bastille ?", ["aucun", "sept", "cent", "mille"], 1, "La prison était presque vide."),
               ("Pourquoi la Bastille était-elle un symbole ?", ["le roi pouvait y faire enfermer quelqu'un sans jugement", "c'était le palais du roi", "on y imprimait les journaux", "c'était la plus haute tour du monde"], 0, "Le symbole du pouvoir absolu."),
               ("Où les Parisiens prennent-ils des fusils le matin ?", ["à l'hôtel des Invalides", "à Notre-Dame", "au Louvre", "à Versailles"], 0, "Un grand hôtel militaire de Paris."),
               ("Pourquoi les Parisiens sont-ils inquiets en juillet 1789 ?", ["des soldats du roi sont rassemblés autour de Paris", "il neige", "le roi est malade", "la Seine déborde"], 0, "Ils craignent que l'Assemblée soit dispersée.")]),
      lecon="bastille"),
    E("3-3", "Les souvenirs de Rose", "intrus",
      {"cm1": "Rose garde dans une boîte des souvenirs du 14 juillet 1789. Un objet n'a rien à faire là : trouve l'intrus.",
       "cm2": "Rose a écrit des étiquettes pour sa boîte à souvenirs du 14 juillet. Une étiquette ne parle pas du 14 juillet : trouve l'intrus."},
      BO + " ; " + BASTILLE + " ; " + AN,
      "La pierre de la Bastille démolie, le fusil pris aux Invalides et le tonneau de poudre rappellent le 14 juillet 1789 ; la couronne de l'empereur Napoléon n'a rien à voir (l'Empire commence en 1804). En CM2 : le serment du Jeu de paume a eu lieu le 20 juin 1789, à Versailles ; la fête de la Fédération (14 juillet 1790) et la loi de 1880 sur la fête nationale se rattachent au 14 juillet.",
      {"cm1": ["Pense à ce que les Parisiens cherchaient.", "La Bastille est démolie après sa prise.", "Napoléon devient empereur bien plus tard."],
       "cm2": ["La fête de la Fédération a lieu un 14 juillet.", "La fête nationale est fixée le 14 juillet.", "Le serment a lieu en juin."]},
      cm1=intrus([("une pierre de la Bastille démolie", False), ("un fusil pris aux Invalides", False), ("un tonneau de poudre", False),
                  ("la couronne de l'empereur Napoléon", True)]),
      cm2=intrus([("la fête de la Fédération, le 14 juillet 1790", False), ("la loi de 1880 sur la fête nationale", False),
                  ("les sept prisonniers libérés", False), ("les fusils des Invalides", False), ("le serment du Jeu de paume", True)]),
      lecon="bastille"),
    E("3-4", "L'affiche de la fête", "trous",
      "Rose prépare une affiche pour expliquer aux enfants du futur pourquoi le 14 juillet est un jour de fête. Complète-la.",
      BO + " ; " + BASTILLE,
      "Le 14 juillet 1789, le peuple de Paris prend la Bastille. Un an plus tard, le 14 juillet 1790, la fête de la Fédération célèbre l'unité de la nation. Depuis une loi de 1880, le 14 juillet est la fête nationale de la France.",
      {"cm2": ["La prise de la Bastille : 1789.", "La Fédération : un an plus tard.", "La loi sur la fête nationale date de 1880."]},
      commun=trous("Le 14 juillet [[1789]], le peuple de Paris prend la Bastille. Un an plus tard, le 14 juillet [[1790]], la fête de la [[Fédération]] célèbre l'unité de la nation. Depuis une loi de [[1880]], le 14 juillet est la fête [[nationale]] de la France.",
                    ["1789", "1790", "Fédération", "1880", "nationale", "1804", "Libération", "royale", "1914"]),
      lecon="bastille", cm2_seul=True),
]})

# =================================================================== SALLE 4 — La salle de l'Assemblée et la nuit du 4 août (Basile)
S.append({"num": 4, "titre": "Salle n°4, la salle de l'Assemblée — La nuit du 4 août", "enigmes": [
    E("4-1", "Avant et après la nuit du 4 août", "tri",
      {"cm1": "Basile, l'huissier de l'Assemblée, a mélangé ses notes. Range chaque phrase : avant ou après la nuit du 4 août 1789 ?",
       "cm2": "Basile prépare un tableau pour les nouveaux députés. Range chaque phrase : avant ou après la nuit du 4 août 1789 ?"},
      BO + " ; " + AOUT,
      "Avant le 4 août 1789, la société est divisée en ordres et le clergé et la noblesse ont des privilèges, comme celui de ne pas payer la taille. Après, les privilèges sont abolis et tous les Français doivent payer l'impôt. En CM2 : les privilèges des provinces et des villes disparaissent aussi, et tous les citoyens peuvent obtenir tous les emplois, quelle que soit leur naissance.",
      {"cm1": ["Les privilèges existent avant.", "Abolir, c'est supprimer.", "Après, l'impôt est pour tous."],
       "cm2": ["Les villes et les provinces avaient aussi des privilèges.", "Après, la naissance ne compte plus pour les emplois.", "La société d'ordres, c'est avant."]},
      cm1=tri([("avant", "avant le 4 août"), ("apres", "après le 4 août")],
              [("La société est divisée en trois ordres.", "avant"), ("Les nobles ne paient pas la taille.", "avant"), ("Le clergé et la noblesse ont des privilèges.", "avant"),
               ("Les privilèges sont abolis.", "apres"), ("Tous les Français doivent payer l'impôt.", "apres")]),
      cm2=tri([("avant", "avant le 4 août"), ("apres", "après le 4 août")],
              [("La société est divisée en trois ordres.", "avant"), ("Des villes et des provinces ont leurs propres privilèges.", "avant"),
               ("Le clergé et la noblesse échappent à la taille.", "avant"), ("Les privilèges sont abolis.", "apres"),
               ("Tous les Français doivent payer l'impôt.", "apres"), ("Tous les citoyens peuvent obtenir tous les emplois, quelle que soit leur naissance.", "apres")]),
      lecon="quatre-aout"),
    E("4-2", "Le récit de la nuit", "vraifaux",
      {"cm1": "Basile a passé la nuit du 4 août dans la salle. Il raconte. Pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Basile relit le compte rendu de la séance. Pour chaque phrase, choisis vrai ou faux."},
      BO + " ; " + AOUT,
      "Dans la nuit du 4 août 1789, les députés de l'Assemblée nationale votent l'abolition des privilèges : tous les Français doivent désormais payer l'impôt. En CM2 : des députés de la noblesse le proposent les premiers ; la Grande Peur agite les campagnes pendant l'été ; les emplois s'ouvrent à tous ; la société d'ordres disparaît ; la constitution ne sera achevée qu'en 1791.",
      {"cm1": ["Ce sont des députés qui votent.", "Le vote a lieu la nuit.", "Après, l'impôt est pour tous."],
       "cm2": ["Les premiers à proposer sont des nobles.", "La Grande Peur : l'été 1789.", "La constitution n'est pas écrite en une nuit."]},
      cm1=vf([("L'abolition des privilèges est votée dans la nuit du 4 août 1789.", True, "Par les députés de l'Assemblée nationale."),
              ("Cette nuit-là, ce sont les paysans du royaume qui votent dans la salle.", False, "Ce sont les députés de l'Assemblée nationale."),
              ("Après le 4 août, tous les Français doivent payer l'impôt.", True, "Les privilèges sont abolis.")]),
      cm2=vf([("Des députés de la noblesse proposent les premiers de renoncer aux privilèges.", True, "Ils ouvrent la séance de la nuit."),
              ("La Grande Peur agite les campagnes pendant l'été 1789.", True, "Des paysans s'en prennent aux châteaux."),
              ("Après le 4 août, les emplois restent réservés aux nobles.", False, "Tous les citoyens peuvent obtenir tous les emplois."),
              ("La nuit du 4 août met fin à la société d'ordres.", True, "C'est la fin de l'Ancien Régime."),
              ("La constitution est achevée dès le lendemain, le 5 août 1789.", False, "Elle sera achevée en 1791.")]),
      lecon="quatre-aout"),
    E("4-3", "Les mots de l'Assemblée", "association",
      {"cm1": "Les nouveaux mots de l'Assemblée sont difficiles. Relie chaque mot à sa définition.",
       "cm2": "Basile prépare un petit dictionnaire pour les visiteurs. Relie chaque expression à sa définition."},
      BO + " ; " + AOUT + " ; " + DDHC,
      "Un privilège est un avantage réservé à certains ; l'abolition est la suppression ; une constitution est un texte qui fixe les règles du pouvoir. En CM2 : dans la monarchie absolue, le roi gouverne seul ; la souveraineté nationale signifie que le pouvoir appartient à la nation ; l'Ancien Régime désigne la France d'avant 1789 et sa société d'ordres.",
      {"cm1": ["Privilège : un avantage.", "Abolir : supprimer.", "Constitution : les règles du pouvoir."],
       "cm2": ["Absolu : le roi décide seul.", "Souveraineté : qui détient le pouvoir.", "Ancien Régime : avant 1789."]},
      cm1=assoc([("un privilège", "un avantage réservé à certains"), ("l'abolition", "la suppression"), ("une constitution", "un texte qui fixe les règles du pouvoir")]),
      cm2=assoc([("la monarchie absolue", "le roi gouverne seul"), ("la souveraineté nationale", "le pouvoir appartient à la nation"),
                 ("l'Ancien Régime", "la France d'avant 1789 et sa société d'ordres"), ("une constitution", "un texte qui fixe les règles du pouvoir")]),
      lecon="quatre-aout"),
    E("4-4", "L'examen de l'huissier", "qcm",
      "Avant de vous laisser sortir, Basile vous fait passer l'examen des huissiers de l'Assemblée. Réponds.",
      BO + " ; " + AOUT + " ; " + DDHC,
      "Avant 1789, le roi fait seul les lois : c'est la monarchie absolue. Désormais, la souveraineté appartient à la nation, représentée par ses députés ; la constitution sera achevée en 1791. La Grande Peur est la révolte inquiète des paysans dans les campagnes, à l'été 1789.",
      {"cm2": ["Monarchie absolue : le roi décide seul.", "La souveraineté passe à la nation.", "La constitution est achevée deux ans après 1789."]},
      commun=qcm([("Avant 1789, qui fait les lois ?", ["le roi seul", "les paysans", "les philosophes", "le pape"], 0, "C'est la monarchie absolue."),
                  ("Désormais, à qui appartient la souveraineté ?", ["au roi seul", "à la nation", "à la noblesse", "au clergé"], 1, "La nation est représentée par ses députés."),
                  ("En quelle année la constitution est-elle achevée ?", ["1789", "1791", "1804", "1880"], 1, "Deux ans de travail."),
                  ("Qu'est-ce que la Grande Peur ?", ["la révolte inquiète des paysans dans les campagnes, à l'été 1789", "une maladie", "une guerre contre l'Angleterre", "un hiver très froid"], 0, "Des paysans s'en prennent aux châteaux et aux papiers des seigneurs.")]),
      lecon="quatre-aout", cm2_seul=True),
]})

# =================================================================== SALLE 5 — L'imprimerie de Jeanne (la Déclaration, les femmes de 1789)
S.append({"num": 5, "titre": "Salle n°5, l'imprimerie — La Déclaration et les femmes de 1789", "enigmes": [
    E("5-1", "Les articles sur le marbre", "association",
      {"cm1": "Jeanne a composé les articles de la Déclaration avec des lettres de plomb, mais les numéros se sont mélangés. Relie chaque article à ce qu'il dit.",
       "cm2": "Sur le marbre de l'imprimerie, les articles sont composés, mais les numéros sont tombés. Relie chaque article à ce qu'il proclame."},
      BO + " ; " + DDHC,
      "L'article 1 proclame que les hommes naissent et demeurent libres et égaux en droits ; l'article 6, que la loi est la même pour tous ; l'article 11, que tout citoyen peut parler, écrire et imprimer librement. En CM2 : l'article 2 cite la liberté, la propriété, la sûreté et la résistance à l'oppression ; l'article 4 définit la liberté ; l'article 13 répartit l'impôt selon les moyens de chacun.",
      {"cm1": ["L'article 1 parle de liberté et d'égalité.", "L'article 6 parle de la loi.", "L'article 11 intéresse beaucoup les imprimeurs."],
       "cm2": ["L'article 2 cite quatre droits.", "L'article 4 dit ce qu'est la liberté.", "L'article 13 parle de l'impôt."]},
      cm1=assoc([("article 1", "les hommes naissent libres et égaux en droits"), ("article 6", "la loi est la même pour tous"),
                 ("article 11", "on peut parler, écrire et imprimer librement")]),
      cm2=assoc([("article 1", "les hommes naissent et demeurent libres et égaux en droits"), ("article 2", "la liberté, la propriété, la sûreté, la résistance à l'oppression"),
                 ("article 4", "la liberté, c'est pouvoir faire tout ce qui ne nuit pas à autrui"), ("article 11", "tout citoyen peut parler, écrire, imprimer librement"),
                 ("article 13", "l'impôt est réparti selon les moyens de chacun")]),
      lecon="droits"),
    E("5-2", "Ce que dit la Déclaration", "tri",
      {"cm1": "Des clients de l'imprimerie racontent n'importe quoi sur la Déclaration. Range chaque phrase : la Déclaration le proclame, ou elle ne le dit pas.",
       "cm2": "Jeanne vérifie les brouillons d'un journaliste pressé. Range chaque phrase : la Déclaration le proclame, ou elle ne le dit pas."},
      BO + " ; " + DDHC + " ; " + FEMMES,
      "La Déclaration proclame que les hommes naissent libres et égaux en droits, que la loi est la même pour tous et que l'on peut écrire et imprimer librement. Elle ne permet pas d'enfermer quelqu'un sans jugement et ne garde aucun privilège d'impôt. En CM2 : elle protège les opinions, même religieuses, et répartit l'impôt selon les moyens de chacun ; la souveraineté appartient à la nation, pas au roi seul ; elle ne donne pas le droit de vote aux femmes.",
      {"cm1": ["La Déclaration parle d'égalité.", "Elle met fin aux privilèges.", "Enfermer sans jugement, c'était la Bastille."],
       "cm2": ["L'article 3 parle de la nation.", "Les femmes ne votent pas en 1789.", "L'article 13 parle de l'impôt."]},
      cm1=tri([("oui", "la Déclaration le proclame"), ("non", "elle ne le dit pas")],
              [("Les hommes naissent libres et égaux en droits.", "oui"), ("La loi est la même pour tous.", "oui"), ("On peut écrire et imprimer librement.", "oui"),
               ("Le roi peut faire enfermer qui il veut sans jugement.", "non"), ("Les nobles ne paient pas d'impôts.", "non")]),
      cm2=tri([("oui", "la Déclaration le proclame"), ("non", "elle ne le dit pas")],
              [("Chacun peut avoir ses opinions, même religieuses.", "oui"), ("L'impôt est réparti selon les moyens de chacun.", "oui"),
               ("La loi est la même pour tous.", "oui"), ("La souveraineté appartient au roi seul.", "non"),
               ("Les femmes votent comme les hommes.", "non"), ("Le roi peut faire enfermer qui il veut sans jugement.", "non")]),
      lecon="droits"),
    E("5-3", "La frise de l'année 1789", "ordre",
      {"cm1": "Pour l'almanach de l'imprimerie, Colette prépare la frise de l'année 1789. Remets les événements dans l'ordre.",
       "cm2": "Pour l'almanach de l'imprimerie, remets les grands événements de l'année 1789 dans l'ordre chronologique."},
      BO + " ; " + AN + " ; " + BASTILLE + " ; " + DDHC + " ; " + FEMMES,
      "Printemps 1789 : cahiers de doléances ; 14 juillet : prise de la Bastille ; nuit du 4 août : abolition des privilèges ; 26 août : Déclaration des droits de l'homme et du citoyen ; 5 et 6 octobre : marche des femmes à Versailles. En CM2 : le 5 mai, ouverture des États généraux ; le 20 juin, serment du Jeu de paume.",
      {"cm1": ["Les cahiers sont écrits au printemps.", "Juillet vient avant août.", "La marche des femmes est la plus récente."],
       "cm2": ["Mai, puis juin.", "Le 4 août précède le 26 août.", "Octobre termine la frise."]},
      cm1=ordre([("les cahiers de doléances", "printemps"), ("la prise de la Bastille", "juillet"), ("l'abolition des privilèges", "août"),
                 ("la Déclaration des droits de l'homme et du citoyen", "fin août"), ("la marche des femmes à Versailles", "octobre")]),
      cm2=ordre(["la rédaction des cahiers de doléances", "l'ouverture des États généraux", "le serment du Jeu de paume", "la prise de la Bastille",
                 "l'abolition des privilèges", "la Déclaration des droits de l'homme et du citoyen", "la marche des femmes à Versailles"]),
      lecon="droits"),
    E("5-4", "Les femmes de 1789", "vraifaux",
      "Jeanne revient de Versailles, où elle a marché avec les femmes de Paris. Elle pose une question : « Et nous, les femmes, avons-nous les mêmes droits ? » Pour chaque phrase, choisis vrai ou faux.",
      BO + " ; " + FEMMES,
      "Le 5 octobre 1789, des milliers de Parisiennes marchent jusqu'à Versailles pour réclamer du pain ; le 6, le roi et sa famille sont ramenés à Paris, aux Tuileries. Pourtant, les femmes ne votent pas : en 1791, Olympe de Gouges écrit la Déclaration des droits de la femme et de la citoyenne ; les Françaises n'obtiennent le droit de vote qu'en 1944.",
      {"cm2": ["Les femmes réclament du pain.", "Le roi quitte Versailles le 6 octobre.", "Le droit de vote des femmes arrive bien plus tard."]},
      commun=vf([("Le 5 octobre 1789, des milliers de Parisiennes marchent jusqu'à Versailles pour réclamer du pain.", True, "C'est la marche des femmes."),
                 ("Après la marche, le roi et sa famille restent à Versailles.", False, "Le 6 octobre, ils sont ramenés à Paris, au palais des Tuileries."),
                 ("En 1789, les femmes votent comme les hommes.", False, "Elles n'ont pas les mêmes droits politiques."),
                 ("En 1791, Olympe de Gouges écrit la Déclaration des droits de la femme et de la citoyenne.", True, "Elle réclame l'égalité."),
                 ("Les Françaises obtiennent le droit de vote en 1944.", True, "Plus de cent cinquante ans après 1789.")]),
      lecon="droits", cm2_seul=True),
]})


def main(dest):
    meta = {"jeu": "Le Secret de la Déclaration", "version": 2,
            "differenciation": "CM1 : 3 énigmes par salle (15 au total). CM2 : 4 énigmes par salle (20 au total). Repères (mois, saisons) en CM1, dates exactes en CM2.",
            "types": sorted({e["type"] for s in S for e in s["enigmes"]}),
            "sources": " ; ".join([BO, ORDRES, LUMIERES, AN, BASTILLE, AOUT, DDHC, FEMMES]) + ". Détail : immersifs/declaration/A-VERIFIER.md.",
            "vigilance": "Personnages inventés ; les personnes réelles (Louis XVI, les philosophes, Olympe de Gouges) ne parlent jamais. Violence de la prise de la Bastille évoquée sans détail. Le coffre et la forme d'imprimerie de Jeanne sont une invention du jeu.",
            "media": "La pyramide de la société et la frise de 1789 sont dessinées en SVG par script : ne jamais les remplacer par des images générées par IA."}
    os.makedirs(dest, exist_ok=True)
    json.dump({"metadata": meta, "salles": S}, open(os.path.join(dest, "enigmes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
