# -*- coding: utf-8 -*-
"""Génère cerveau/assets/data/enigmes.json (Le Labo des illusions). Lancer : python gen_enigmes.py <dossier data>
Le Labo des illusions, un laboratoire de sciences du cerveau, ferme ses portes ce soir : pour en sortir, les élèves, apprentis
neuroscientifiques, mènent cinq expériences sur leur propre cerveau. Chaque salle donne un mot-clé ; les cinq mots
(ORGANE, SENS, ILLUSION, ATTENTION, MÉMOIRE) ouvrent le coffre du labo. Personnages inventés.
Aucun contenu sur les troubles ou les diagnostics ; on ne « teste » pas les élèves : on fait des expériences sur la perception."""
import json, os, sys
from schemas import tete, PARTIES, chaine, muller, stroop

BO = "Programme de sciences et technologie du cycle 3 (arrêté du 5 juin 2026, BO n° 24 du 11 juin 2026, annexe 2), « Le cerveau : introduction à quelques grandes fonctions » ; progression de l'enseignant : année B, périodes 4 et 5"
ICM = "Institut du Cerveau, livrets « À la découverte du cerveau » (institutducerveau.org)"
LAMAP_P = "Fondation La main à la pâte, « Les écrans, le cerveau… et l'enfant » (séquences « Une illusion de mouvement » et « Grand ou petit ? Une illusion de taille »)"
LAMAP_A = "Fondation La main à la pâte, « Mon cerveau à l'écran, mon cerveau qui apprend » (« L'attention et ses limites ») et séquence « Attention, concentration et distraction »"
DEHAENE = "S. Dehaene, Collège de France, « Fondements cognitifs des apprentissages scolaires » (les quatre piliers de l'apprentissage : attention, engagement actif, retour d'information, consolidation)"
EXPE = "D. Simons et C. Chabris, « Gorillas in our midst » (1999), expérience du gorille invisible ; J. R. Stroop (1935), effet Stroop"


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
# =================================================================== SALLE 1 — Le cerveau, un organe (Hugo, professeur du labo)
S.append({"num": 1, "titre": "Salle n°1, la salle d'anatomie — Le cerveau, un organe", "enigmes": [
    E("1-1", "Le schéma de la tête", "plan",
      {"cm1": "Le professeur Hugo a préparé un grand schéma de la tête vue de profil, mais les étiquettes sont tombées. Place chaque nom sur son repère : clique sur une étiquette, puis sur la case du repère." + tete(4),
       "cm2": "Le professeur Hugo vous confie le schéma de la tête vue de profil. Place chaque nom sur son repère. Attention : il y a des étiquettes en trop." + tete(5)},
      BO + " ; " + ICM,
      "Repère 1 : le crâne, l'os qui entoure et protège le cerveau. Repère 2 : le cerveau. Repère 3 : la moelle épinière, qui descend dans le dos et relie le cerveau au corps. Repère 4 : l'œil. En CM2, repère 5 : le cervelet, sous l'arrière du cerveau ; le cœur et l'estomac ne sont pas dans la tête.",
      {"cm1": ["Le crâne est l'os tout autour.", "La moelle épinière descend dans le cou.", "L'œil est à l'avant du visage."],
       "cm2": ["Le cerveau est la grande masse plissée.", "Le cervelet est petit, sous l'arrière du cerveau.", "Deux étiquettes désignent des organes qui ne sont pas dans la tête."]},
      cm1=plan("La tête vue de profil", 2, PARTIES[:4], PARTIES[:4]),
      cm2=plan("La tête vue de profil", 2, PARTIES, PARTIES + ["le cœur", "l'estomac"]),
      lecon="organe"),
    E("1-2", "Les fonctions du cerveau", "association",
      {"cm1": "Sur le tableau du labo, Hugo a noté ce que fait le cerveau, avec des exemples. Relie chaque fonction à son exemple.",
       "cm2": "Hugo complète son tableau des fonctions du cerveau. Relie chaque fonction à l'exemple qui lui correspond."},
      BO + " ; " + ICM,
      "Le cerveau perçoit (je vois un arc-en-ciel), commande les mouvements (je lance un ballon) et garde des souvenirs (je me rappelle mon anniversaire). En CM2 : il permet aussi de parler (je raconte une histoire), de ressentir des émotions (j'ai peur devant un film) et de rêver (pendant le sommeil).",
      {"cm1": ["Percevoir, c'est voir, entendre, sentir.", "Bouger, c'est faire un mouvement.", "Se souvenir, c'est la mémoire."],
       "cm2": ["Parler : utiliser des mots.", "Une émotion : la peur, la joie.", "Rêver se passe la nuit."]},
      cm1=assoc([("percevoir", "je vois un arc-en-ciel"), ("bouger", "je lance un ballon"), ("se souvenir", "je me rappelle mon anniversaire")]),
      cm2=assoc([("percevoir", "j'entends la sonnerie de l'école"), ("commander un mouvement", "je lance un ballon"), ("parler", "je raconte une histoire"),
                 ("ressentir une émotion", "j'ai peur devant un film"), ("rêver", "je vois des images en dormant")]),
      lecon="organe"),
    E("1-3", "Les idées reçues du labo", "vraifaux",
      {"cm1": "Des visiteurs ont laissé des phrases sur le cerveau dans la boîte à idées. Pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Hugo veut chasser les idées fausses sur le cerveau. Pour chaque phrase, choisis vrai ou faux."},
      BO + " ; " + ICM,
      "Le cerveau est dans la tête, protégé par le crâne ; il est formé de milliards de neurones. On utilise tout son cerveau : l'idée qu'on n'en utiliserait que 10 % est fausse. En CM2 : le cerveau pèse environ 1,3 kg chez l'adulte ; le cervelet aide à garder l'équilibre ; le casque protège la tête.",
      {"cm1": ["Le crâne est un os.", "Les neurones sont des cellules.", "On utilise tout son cerveau."],
       "cm2": ["Environ 1,3 kg chez l'adulte.", "Le cervelet : l'équilibre.", "Plusieurs zones travaillent ensemble."]},
      cm1=vf([("Le cerveau est protégé par les os du crâne.", True, "Il baigne aussi dans un liquide qui amortit les chocs."),
              ("Le cerveau est formé de cellules appelées neurones.", True, "Des milliards de neurones communiquent entre eux."),
              ("On n'utilise que 10 % de son cerveau.", False, "C'est une idée fausse : toutes les zones du cerveau servent.")]),
      cm2=vf([("Chez l'adulte, le cerveau pèse environ 1,3 kilogramme.", True, "Source : Institut du Cerveau."),
              ("Le cervelet aide à garder l'équilibre.", True, "Il coordonne aussi les mouvements."),
              ("On n'utilise que 10 % de son cerveau.", False, "Idée fausse : plusieurs zones travaillent ensemble pour presque chaque activité."),
              ("Le cerveau est relié au corps par la moelle épinière et les nerfs.", True, "Les messages circulent dans les deux sens."),
              ("Porter un casque à vélo ne sert à rien pour le cerveau.", False, "Le casque protège la tête en cas de chute.")]),
      lecon="organe"),
    E("1-4", "L'examen de l'apprenti", "qcm",
      "Avant d'ouvrir la porte de la salle suivante, Hugo vous fait passer l'examen des apprentis neuroscientifiques. Réponds.",
      BO + " ; " + ICM,
      "Les neurones sont les cellules nerveuses du cerveau. La moelle épinière relie le cerveau au reste du corps. Le cerveau pèse environ 1,3 kg chez l'adulte. Le cervelet aide à garder l'équilibre.",
      {"cm2": ["Les neurones sont des cellules.", "La moelle épinière est dans le dos.", "Le cervelet : l'équilibre."]},
      commun=qcm([("Comment s'appellent les cellules nerveuses du cerveau ?", ["les globules", "les neurones", "les muscles", "les os"], 1, "Ils communiquent entre eux."),
                  ("Qu'est-ce qui relie le cerveau au reste du corps ?", ["l'estomac", "le cœur", "la moelle épinière et les nerfs", "les poumons"], 2, "Les messages y circulent."),
                  ("Combien pèse environ le cerveau d'un adulte ?", ["13 grammes", "130 grammes", "1,3 kilogramme", "13 kilogrammes"], 2, "À peu près le poids d'une grosse bouteille d'eau."),
                  ("À quoi sert surtout le cervelet ?", ["à garder l'équilibre", "à digérer", "à respirer", "à voir les couleurs"], 0, "Il coordonne aussi les mouvements.")]),
      lecon="organe", cm2_seul=True),
]})

# =================================================================== SALLE 2 — Percevoir (Nora, ingénieure du labo des sens)
S.append({"num": 2, "titre": "Salle n°2, le labo des sens — Percevoir le monde", "enigmes": [
    E("2-1", "Chaque sens son organe", "association",
      {"cm1": "Nora, l'ingénieure du labo des sens, range ses boîtes d'expériences. Relie chaque sens à son organe.",
       "cm2": "Nora prépare les stations d'expériences. Relie chaque organe des sens à ce que ses récepteurs captent."},
      BO + " ; " + ICM,
      "La vue correspond à l'œil, l'ouïe à l'oreille, le toucher à la peau. En CM2 : les récepteurs de l'œil captent la lumière, ceux de l'oreille les sons, ceux de la peau le contact, ceux de la langue les saveurs et ceux du nez les odeurs.",
      {"cm1": ["On voit avec les yeux.", "L'ouïe sert à entendre.", "On touche avec la peau."],
       "cm2": ["L'œil capte la lumière.", "La langue capte les saveurs.", "Le nez capte les odeurs."]},
      cm1=assoc([("la vue", "l'œil"), ("l'ouïe", "l'oreille"), ("le toucher", "la peau")]),
      cm2=assoc([("l'œil", "la lumière"), ("l'oreille", "les sons"), ("la peau", "le contact, le chaud, le froid"), ("la langue", "les saveurs"), ("le nez", "les odeurs")]),
      lecon="sens"),
    E("2-2", "Le chemin du message", "ordre",
      {"cm1": "Nora fait sonner une cloche, et vous levez la main. Remets dans l'ordre le chemin du message, du début à la fin." + chaine(),
       "cm2": "Nora allume une lampe dans le noir, et vous tournez la tête. Remets dans l'ordre le chemin du message nerveux." + chaine()},
      BO + " ; " + ICM,
      "Le son arrive à l'oreille ; le message nerveux part par un nerf ; le cerveau perçoit le son et commande le geste ; la main se lève. En CM2 : stimulus (la lumière), organe des sens (l'œil et ses récepteurs), message nerveux dans le nerf optique, cerveau, puis réponse (les muscles du cou tournent la tête).",
      {"cm1": ["Tout commence par le son de la cloche.", "Le nerf transporte le message.", "La main se lève en dernier."],
       "cm2": ["Le stimulus vient d'abord.", "Les récepteurs sont dans l'œil.", "La réponse est un mouvement."]},
      cm1=ordre([("le son de la cloche arrive à l'oreille", "stimulus"), ("un message part le long d'un nerf", "nerf"), ("le cerveau perçoit le son et décide", "cerveau"), ("les muscles lèvent la main", "réponse")]),
      cm2=ordre([("la lumière de la lampe", "stimulus"), ("les récepteurs de l'œil captent la lumière", "organe des sens"), ("un message nerveux voyage dans le nerf optique", "nerf"),
                 ("le cerveau perçoit la lumière et commande un mouvement", "cerveau"), ("les muscles du cou tournent la tête", "réponse")]),
      lecon="sens"),
    E("2-3", "Le carnet de Nora", "trous",
      {"cm1": "Nora a écrit le résultat de l'expérience, mais l'encre a coulé. Complète son carnet avec les bonnes étiquettes.",
       "cm2": "Nora a rédigé la conclusion des expériences, mais des mots ont disparu. Complète-la."},
      BO + " ; " + ICM,
      "Nous avons cinq sens. L'œil, l'oreille, la peau, la langue et le nez captent des informations ; les messages vont au cerveau par les nerfs ; c'est le cerveau qui perçoit. En CM2 : les récepteurs transforment ce qu'ils captent en messages nerveux ; le goût et l'odorat se mêlent pour reconnaître un aliment.",
      {"cm1": ["Compte les sens : vue, ouïe, toucher, goût, odorat.", "Les messages voyagent dans les nerfs.", "C'est le cerveau qui perçoit."],
       "cm2": ["Les récepteurs sont dans les organes des sens.", "Le message est nerveux.", "Le goût travaille avec l'odorat."]},
      cm1=trous("Nous avons [[cinq]] sens. Les organes des sens captent des informations. Les messages voyagent le long des [[nerfs]] jusqu'au [[cerveau]]. C'est le cerveau qui [[perçoit]].",
                ["cinq", "nerfs", "cerveau", "perçoit", "trois", "muscles", "cœur"]),
      cm2=trous("Les [[récepteurs]] de nos organes des sens transforment ce qu'ils captent en messages [[nerveux]]. Ces messages voyagent le long des [[nerfs]] jusqu'au [[cerveau]], qui les transforme en perceptions. Quand on mange, le goût et l'[[odorat]] se mêlent pour reconnaître un aliment.",
                ["récepteurs", "nerveux", "nerfs", "cerveau", "odorat", "muscles", "os", "ouïe"]),
      lecon="sens"),
    E("2-4", "Le quiz des sens", "qcm",
      "Pour ouvrir le sas du labo des sens, Nora pose ses dernières questions. Réponds.",
      BO + " ; " + ICM,
      "Les récepteurs captent la lumière, les sons, le contact, les saveurs ou les odeurs. Les messages nerveux voyagent dans les nerfs. C'est le cerveau qui perçoit. On protège ses sens : jamais le Soleil en face, pas de musique trop forte.",
      {"cm2": ["Les récepteurs captent.", "Le cerveau perçoit.", "Protéger ses yeux et ses oreilles."]},
      commun=qcm([("Que font les récepteurs de l'œil ?", ["ils captent la lumière", "ils fabriquent des larmes", "ils commandent les muscles", "ils captent les sons"], 0, "Puis ils envoient un message nerveux."),
                  ("Par où le message va-t-il de l'oreille au cerveau ?", ["par le sang", "par un nerf", "par la bouche", "par l'air"], 1, "C'est un message nerveux."),
                  ("Quel organe transforme les messages en perceptions ?", ["l'œil", "la peau", "le cœur", "le cerveau"], 3, "On voit avec les yeux, mais c'est le cerveau qui perçoit."),
                  ("Comment protéger ses sens ?", ["regarder le Soleil en face", "écouter la musique très fort", "ne jamais regarder le Soleil en face", "se frotter les yeux"], 2, "Et baisser le volume du casque.")]),
      lecon="sens", cm2_seul=True),
]})

# =================================================================== SALLE 3 — Illusions et perception (Malik, médiateur scientifique)
S.append({"num": 3, "titre": "Salle n°3, la galerie des illusions — Le cerveau interprète", "enigmes": [
    E("3-1", "Les deux traits", "code",
      {"cm1": "Malik, le médiateur de la galerie, vous montre deux traits. Le trait A paraît plus long que le trait B. Mesure-les avec la règle dessinée dessous, puis écris leurs longueurs en centimètres." + muller(6, 6),
       "cm2": "Malik vous met au défi : lequel des deux traits est le plus long ? Mesure-les avec la règle, écris leurs longueurs en centimètres, puis la différence entre les deux." + muller(5, 5)},
      BO + " ; " + LAMAP_P,
      "Les deux traits mesurent la même longueur (6 cm en CM1, 5 cm en CM2), la différence est de 0 cm. Les petites flèches tournées vers l'extérieur ou vers l'intérieur trompent le cerveau : c'est une illusion d'optique. Seule la mesure dit la réalité.",
      {"cm1": ["Pose l'œil sur le zéro de la règle.", "Les deux traits commencent au même endroit.", "Ne regarde pas les petites flèches, seulement le trait."],
       "cm2": ["Mesure du début à la fin du trait, sans les flèches.", "Les deux traits commencent au même endroit.", "Si les longueurs sont égales, la différence vaut 0."]},
      cm1=code([("Trait A (en cm)", "6"), ("Trait B (en cm)", "6")]),
      cm2=code([("Trait A (en cm)", "5"), ("Trait B (en cm)", "5"), ("Différence (en cm)", "0")]),
      lecon="illusions"),
    E("3-2", "Illusion ou réalité ?", "tri",
      {"cm1": "Malik a écrit des situations sur des cartes. Range chaque carte : est-ce une illusion, ou la réalité mesurée ?",
       "cm2": "Malik prépare deux panneaux pour la galerie. Range chaque carte : « Une illusion (le cerveau est trompé) » ou « Une mesure (la réalité) »."},
      BO + " ; " + LAMAP_P,
      "Deux traits égaux qui paraissent inégaux, des images fixes qui semblent bouger au cinéma et l'eau tiède qui paraît chaude à une main et froide à l'autre sont des illusions. La règle, le thermomètre et la balance donnent des mesures. En CM2 : une figure ambiguë vue de deux façons est aussi une perception construite par le cerveau.",
      {"cm1": ["Une règle mesure : ce n'est pas une illusion.", "Au cinéma, les images sont fixes.", "Le thermomètre mesure la température."],
       "cm2": ["Les instruments mesurent.", "L'eau tiède paraît différente selon la main.", "Une figure ambiguë change selon le regard."]},
      cm1=tri([("illusion", "Une illusion"), ("mesure", "Une mesure")],
              [("deux traits égaux paraissent inégaux", "illusion"), ("au cinéma, des images fixes semblent bouger", "illusion"), ("la règle indique 6 cm", "mesure"), ("le thermomètre indique 20 degrés", "mesure")]),
      cm2=tri([("illusion", "Une illusion (le cerveau est trompé)"), ("mesure", "Une mesure (la réalité)")],
              [("deux traits égaux paraissent inégaux", "illusion"), ("la même eau tiède paraît chaude à une main et froide à l'autre", "illusion"),
               ("une figure ambiguë montre tantôt un vase, tantôt deux visages", "illusion"), ("la règle indique que les deux traits mesurent 5 cm", "mesure"),
               ("le thermomètre indique que l'eau est à 25 degrés", "mesure"), ("la balance indique 300 grammes", "mesure")]),
      lecon="illusions"),
    E("3-3", "La carte qui se trompe", "intrus",
      {"cm1": "Malik a écrit quatre cartes sur les illusions, mais l'une d'elles est fausse. Trouve l'intrus.",
       "cm2": "Malik a écrit des cartes sur la tache aveugle et les illusions. Une seule est fausse : trouve l'intrus."},
      BO + " ; " + LAMAP_P,
      "Les illusions trompent tout le monde : ce n'est pas un défaut des yeux, c'est la façon dont le cerveau interprète. L'intrus est la carte qui dit que seules les personnes qui voient mal sont trompées. En CM2 : chaque œil a une tache aveugle, là où le nerf optique quitte l'œil, et le cerveau complète l'image ; l'intrus dit que le cerveau laisse un trou noir dans l'image.",
      {"cm1": ["Les illusions trompent tout le monde.", "Le cerveau interprète.", "Cherche la carte qui parle d'un défaut des yeux."],
       "cm2": ["La tache aveugle n'a pas de récepteurs.", "On ne la remarque pas.", "Le cerveau complète l'image."]},
      cm1=intrus([("Le cerveau interprète les messages des sens.", False), ("Une illusion trompe tout le monde.", False),
                  ("Pour vérifier, on peut mesurer.", False), ("Seules les personnes qui voient mal sont trompées par les illusions.", True)]),
      cm2=intrus([("Chaque œil a une tache aveugle, sans récepteurs.", False), ("La tache aveugle se trouve là où le nerf optique quitte l'œil.", False),
                  ("Le cerveau complète l'image avec ce qui l'entoure.", False), ("Au cinéma, des images fixes donnent l'illusion du mouvement.", False),
                  ("À cause de la tache aveugle, on voit toujours un trou noir dans l'image.", True)]),
      lecon="illusions"),
    E("3-4", "Le grand jeu de la galerie", "qcm",
      "Malik vous laisse sortir de la galerie si vous répondez à ses dernières questions. Réponds.",
      BO + " ; " + LAMAP_P,
      "Une illusion, c'est une perception différente de la réalité que l'on mesure. Le cerveau interprète les messages des sens. La tache aveugle n'a pas de récepteurs, mais le cerveau complète l'image. L'eau tiède paraît chaude ou froide selon la main.",
      {"cm2": ["L'illusion vient du cerveau.", "La règle donne la réalité.", "Le cerveau complète la tache aveugle."]},
      commun=qcm([("Qu'est-ce qu'une illusion ?", ["une perception différente de la réalité mesurée", "une maladie des yeux", "un tour de magie truqué", "un rêve"], 0, "Elle trompe tout le monde."),
                  ("Qui « fabrique » ce que l'on perçoit ?", ["l'œil tout seul", "le cerveau, qui interprète", "la lumière", "la règle"], 1, "L'œil capte, le cerveau interprète."),
                  ("Pourquoi ne voit-on pas sa tache aveugle ?", ["parce qu'elle est minuscule", "parce que le cerveau complète l'image", "parce qu'on ferme les yeux", "parce qu'elle n'existe pas"], 1, "Avec ce qui l'entoure."),
                  ("Une main sort de l'eau chaude, l'autre de l'eau froide ; les deux plongent dans l'eau tiède. Que ressent-on ?", ["la même chose aux deux mains", "l'eau paraît chaude à une main et froide à l'autre", "rien du tout", "une douleur"], 1, "Le toucher aussi peut être trompé.")]),
      lecon="illusions", cm2_seul=True),
]})

# =================================================================== SALLE 4 — L'attention (Jade, psychologue scolaire, rôle de conseil)
S.append({"num": 4, "titre": "Salle n°4, la salle du projecteur — Faire attention", "enigmes": [
    E("4-1", "Les expériences de l'attention", "vraifaux",
      {"cm1": "Jade, psychologue scolaire et amie du labo, raconte des expériences célèbres sur l'attention. Pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Jade vous présente des expériences sur l'attention. Pour chaque phrase, choisis vrai ou faux."},
      BO + " ; " + LAMAP_A + " ; " + EXPE,
      "L'attention choisit une information et laisse les autres de côté. On ne peut pas bien faire deux tâches difficiles en même temps. Quand on compte très fort les passes d'un ballon dans une vidéo, on peut ne pas voir un personnage déguisé en gorille qui traverse l'image. En CM2 : la lecture est automatique, elle gêne quand on doit compter des mots qui sont des noms de nombres ; les écrans et les notifications attirent l'attention.",
      {"cm1": ["L'attention fait un choix.", "Deux tâches difficiles à la fois : c'est dur.", "Dans l'expérience du gorille, beaucoup ne le voient pas."],
       "cm2": ["Lire est automatique.", "Les notifications distraient.", "On peut entraîner son attention."]},
      cm1=vf([("L'attention permet de choisir une information et de laisser les autres de côté.", True, "Comme un projecteur."),
              ("On peut très bien faire deux tâches difficiles en même temps.", False, "L'attention a des limites."),
              ("Quand on compte des passes de ballon, on peut ne pas voir un gorille qui traverse l'image.", True, "C'est l'expérience du « gorille invisible ».")]),
      cm2=vf([("Quand on se concentre très fort, on peut ne pas voir quelque chose d'inattendu.", True, "Expérience du gorille invisible (1999)."),
              ("Lire est devenu automatique : cela peut gêner pour compter des mots.", True, "C'est un effet de type Stroop."),
              ("Les notifications d'un téléphone aident à se concentrer.", False, "Elles attirent l'attention et distraient."),
              ("On peut apprendre à remarquer quand on est distrait.", True, "Faire attention à son attention."),
              ("Écouter une histoire et résoudre un problème difficile en même temps, c'est facile.", False, "Deux tâches difficiles se gênent.")]),
      lecon="attention"),
    E("4-2", "Le bureau de la concentration", "tri",
      {"cm1": "Jade aménage un bureau pour bien se concentrer. Range chaque carte : est-ce que cela aide, ou est-ce que cela distrait ?",
       "cm2": "Jade prépare l'affiche des stratégies d'attention. Range chaque carte dans la bonne colonne."},
      BO + " ; " + LAMAP_A + " ; " + DEHAENE,
      "Savoir ce que l'on doit faire, ranger son bureau et éteindre l'écran aident à se concentrer ; un téléphone qui sonne et la télévision allumée distraient. En CM2 : faire une seule tâche à la fois et revenir à sa tâche quand on remarque qu'on est distrait sont des stratégies ; passer d'une tâche à l'autre sans arrêt et garder les notifications distraient.",
      {"cm1": ["Un bureau rangé aide.", "Un écran allumé attire le regard.", "Savoir quoi faire aide à commencer."],
       "cm2": ["Une seule tâche à la fois.", "Les notifications distraient.", "Revenir à sa tâche est une stratégie."]},
      cm1=tri([("aide", "Cela m'aide à me concentrer"), ("distrait", "Cela me distrait")],
              [("savoir exactement ce que je dois faire", "aide"), ("ranger mon bureau", "aide"), ("la télévision allumée à côté", "distrait"), ("un téléphone qui sonne", "distrait")]),
      cm2=tri([("aide", "Stratégie pour se concentrer"), ("distrait", "Source de distraction")],
              [("se fixer un objectif précis", "aide"), ("faire une seule tâche à la fois", "aide"), ("éteindre l'écran et travailler au calme", "aide"),
               ("remarquer qu'on est distrait et revenir à sa tâche", "aide"), ("garder les notifications du téléphone", "distrait"), ("passer sans arrêt d'une tâche à l'autre", "distrait")]),
      lecon="attention"),
    E("4-3", "Le cadenas des mots qui comptent", "code",
      {"cm1": "Le cadenas de Jade s'ouvre avec un code : pour chaque ligne, compte combien de mots sont écrits. Attention, les mots eux-mêmes sont des nombres et ils essaient de te tromper !" + stroop([("deux", 3), ("quatre", 1), ("un", 2)]),
       "cm2": "Le cadenas de Jade a cinq chiffres : pour chaque ligne, compte combien de mots sont écrits, sans te laisser tromper par ce que tu lis." + stroop([("trois", 2), ("cinq", 4), ("deux", 1), ("un", 3), ("quatre", 5)])},
      BO + " ; " + LAMAP_A + " ; " + EXPE,
      "En CM1, il faut compter les mots : 3, 1 et 2. En CM2 : 2, 4, 1, 3 et 5. Le cerveau lit automatiquement les mots et veut répondre « deux » ou « quatre » : il faut garder son attention sur la tâche demandée, compter, et ne pas se laisser entraîner par la lecture. C'est une version de l'effet Stroop.",
      {"cm1": ["Ne lis pas les mots : compte-les.", "Pose ton doigt sur chaque mot.", "La ligne 1 contient le mot « deux » plusieurs fois."],
       "cm2": ["Compte avec ton doigt, mot par mot.", "Le mot écrit ne dit pas la réponse.", "Vérifie chaque ligne deux fois."]},
      cm1=code([("Ligne 1", "3"), ("Ligne 2", "1"), ("Ligne 3", "2")]),
      cm2=code([("Ligne 1", "2"), ("Ligne 2", "4"), ("Ligne 3", "1"), ("Ligne 4", "3"), ("Ligne 5", "5")]),
      lecon="attention"),
    E("4-4", "Les conseils de Jade", "qcm",
      "Jade vous confie ses conseils, mais vérifie d'abord que vous les avez compris. Réponds.",
      BO + " ; " + LAMAP_A + " ; " + DEHAENE,
      "L'attention choisit une information. Pour se concentrer, on se fixe un objectif précis, on éloigne ce qui distrait et on fait une seule tâche à la fois. Quand on remarque qu'on est distrait, on revient à sa tâche.",
      {"cm2": ["L'attention choisit.", "Une tâche à la fois.", "Revenir à sa tâche."]},
      commun=qcm([("À quoi sert l'attention ?", ["à choisir une information et laisser les autres de côté", "à dormir", "à digérer", "à voir dans le noir"], 0, "Comme un projecteur."),
                  ("Que faire avant de commencer un exercice ?", ["allumer la télévision", "savoir précisément ce que l'on doit faire", "regarder son téléphone", "parler avec son voisin"], 1, "Un objectif clair aide à se concentrer."),
                  ("Que faire quand on remarque qu'on est distrait ?", ["abandonner", "faire autre chose", "revenir à sa tâche", "changer de place sans arrêt"], 2, "Faire attention à son attention."),
                  ("Pourquoi ne pas faire ses devoirs devant un écran allumé ?", ["parce que l'écran attire l'attention", "parce que l'écran rend malade", "parce que c'est interdit", "parce que l'écran est trop lourd"], 0, "Les écrans sont faits pour capter l'attention.")]),
      lecon="attention", cm2_seul=True),
]})

# =================================================================== SALLE 5 — Mémoriser (Tom, élève volontaire du labo)
S.append({"num": 5, "titre": "Salle n°5, la salle des souvenirs — Mémoriser", "enigmes": [
    E("5-1", "Comment apprendre une leçon", "ordre",
      {"cm1": "Tom, un élève volontaire du labo, a noté comment il apprend sa leçon, mais ses cartes sont mélangées. Remets-les dans l'ordre.",
       "cm2": "Tom prépare la méthode du labo pour apprendre une leçon et la garder longtemps. Remets les étapes dans l'ordre."},
      BO + " ; " + DEHAENE,
      "Pour apprendre une leçon, on fait d'abord attention, on comprend, puis on se teste sans regarder et on révise un autre jour. En CM2 : on regroupe et on associe pour comprendre, on se teste le soir, le sommeil consolide pendant la nuit, et on révise quelques jours plus tard.",
      {"cm1": ["D'abord, faire attention.", "Se tester vient après avoir compris.", "Réviser un autre jour, c'est la fin."],
       "cm2": ["Faire attention d'abord.", "La nuit, le cerveau consolide.", "Réviser plus tard, en espaçant."]},
      cm1=ordre([("je fais attention à la leçon", "1"), ("je comprends ce qu'elle dit", "2"), ("je me teste sans regarder", "3"), ("je révise un autre jour", "4")]),
      cm2=ordre([("je fais attention à la leçon, sans écran à côté", "en classe"), ("je regroupe et j'associe les idées à des images", "en classe"), ("je me teste en cachant la leçon", "le soir"),
                 ("je dors : mon cerveau consolide", "la nuit"), ("je me teste de nouveau quelques jours plus tard", "plus tard")]),
      lecon="memoire"),
    E("5-2", "Les astuces de mémoire", "association",
      {"cm1": "Tom a des astuces pour retenir. Relie chaque astuce à son exemple.",
       "cm2": "Tom présente les stratégies de mémoire. Relie chaque stratégie à son exemple."},
      BO + " ; " + DEHAENE,
      "Regrouper : 06 12 34 au lieu de 0 6 1 2 3 4. Associer : relier un mot à une image. Se tester : réciter sans regarder. En CM2 : espacer les révisions (lundi, mercredi, la semaine suivante) et dormir pour consolider.",
      {"cm1": ["Regrouper : faire des paquets.", "Associer : relier à une image.", "Se tester : sans regarder."],
       "cm2": ["Espacer : plusieurs jours différents.", "Dormir : la nuit.", "Regrouper : des paquets de deux."]},
      cm1=assoc([("regrouper", "retenir 06 12 34 au lieu de 0 6 1 2 3 4"), ("associer", "relier le mot « crâne » à l'image d'un casque"), ("se tester", "réciter sa leçon sans regarder")]),
      cm2=assoc([("regrouper", "retenir un numéro en paquets de deux chiffres"), ("associer", "inventer une petite histoire avec les mots à retenir"),
                 ("se tester", "cacher la leçon et essayer de la retrouver"), ("espacer", "réviser lundi, mercredi, puis la semaine suivante"),
                 ("dormir", "laisser le cerveau consolider pendant la nuit")]),
      lecon="memoire"),
    E("5-3", "Le code des souvenirs", "code",
      {"cm1": "Le coffre du labo demande un code fait de souvenirs : écris la première lettre de chacun des cinq mots-clés que vous avez gagnés, dans l'ordre des salles. Ouvre ton carnet si ta mémoire hésite !",
       "cm2": "Le coffre du labo demande deux codes faits de souvenirs : la première lettre, puis la dernière lettre, de chacun des cinq mots-clés gagnés, dans l'ordre des salles. Essaie d'abord sans regarder ton carnet."},
      BO + " ; " + DEHAENE,
      "Les cinq mots-clés sont ORGANE, SENS, ILLUSION, ATTENTION et MÉMOIRE. Premières lettres : OSIAM. En CM2, dernières lettres : ESNNE. Essayer de retrouver les mots sans regarder, c'est se tester : la meilleure façon de mémoriser.",
      {"cm1": ["Salle 1 : le cerveau est un…", "Salle 2 : on en a cinq.", "Les mots sont dans ton carnet."],
       "cm2": ["Les mots : ORGANE, SENS, ILLUSION, ATTENTION, MÉMOIRE.", "Écris sans accent.", "Les dernières lettres : E, S, N…"]},
      cm1=code([("Premières lettres", "OSIAM")]),
      cm2=code([("Premières lettres", "OSIAM"), ("Dernières lettres", "ESNNE")]),
      lecon="memoire"),
    E("5-4", "Le dernier souvenir", "qcm",
      "Le coffre va s'ouvrir. Tom pose les dernières questions du labo. Réponds.",
      BO + " ; " + DEHAENE,
      "La mémoire à court terme garde une information quelques instants ; la mémoire à long terme la garde des années. Se tester est plus efficace que relire. Pendant le sommeil, le cerveau consolide ce que l'on a appris. Oublier est normal : on garde une information en y revenant.",
      {"cm2": ["Court terme : quelques instants.", "Se tester bat relire.", "La nuit consolide."]},
      commun=qcm([("Quelle mémoire garde un numéro le temps de le composer ?", ["la mémoire à court terme", "la mémoire à long terme", "aucune", "le cervelet"], 0, "Elle garde l'information quelques instants."),
                  ("Quelle méthode est la plus efficace pour retenir une leçon ?", ["la relire dix fois de suite", "se tester sans regarder, plusieurs jours", "la lire une fois très vite", "la recopier sans réfléchir"], 1, "Se tester et espacer."),
                  ("Que fait le cerveau pendant le sommeil ?", ["il s'arrête complètement", "il consolide ce que l'on a appris", "il efface tout", "il grandit de 10 %"], 1, "Bien dormir aide à apprendre."),
                  ("Que penser de l'oubli ?", ["c'est grave", "c'est normal : on revient sur l'information pour la garder", "il faut tout réapprendre de zéro", "c'est la faute des yeux"], 1, "Revenir sur l'information la consolide.")]),
      lecon="memoire", cm2_seul=True),
]})


def main(dest):
    meta = {"jeu": "Le Labo des illusions", "version": 1,
            "differenciation": "CM1 : 3 énigmes par salle (15 au total). CM2 : 4 énigmes par salle (20 au total). Le champ \"niveaux\" limite une énigme à un niveau ; les blocs \"cm1\" / \"cm2\" / \"commun\" portent les données. Repères simples en CM1 ; vocabulaire précis en CM2 (récepteurs, message nerveux, tache aveugle, mémoire à court et à long terme, consolidation).",
            "types": sorted({e["type"] for s in S for e in s["enigmes"]}),
            "sources": " ; ".join([BO, ICM, LAMAP_P, LAMAP_A, DEHAENE, EXPE]) + ". Détail : README.md, section Sources.",
            "vigilance": "Aucun contenu sur les troubles, les maladies ou les diagnostics ; on ne « teste » pas les élèves : on fait des expériences sur la perception, l'attention et la mémoire de chacun, sans comparer ni classer. Neuromythes présentés comme faux (10 % du cerveau) ; pas d'hémisphère « gauche » ou « droit », pas de « styles d'apprentissage ». Personnages inventés.",
            "media": "Chaque énigme accepte un bloc \"media\" : {\"base\":\"e2-1\",\"legende\":\"…\",\"source\":\"…\"}. Le schéma de la tête, la chaîne de la perception, les traits à mesurer et les lignes à compter sont dessinés en SVG par script : ne jamais les remplacer par des images générées par IA."}
    json.dump({"metadata": meta, "salles": S}, open(os.path.join(dest, "enigmes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
