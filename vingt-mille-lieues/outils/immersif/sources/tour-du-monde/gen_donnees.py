# -*- coding: utf-8 -*-
"""Génère les données SOURCES (format « salles » des jeux classiques) de la version immersive du « Tour du monde en 80 jours » :
enigmes.json, dialogues.json, lecons.json dans assets/data/ (à côté de ce script), lues ensuite par migrer-jeu.py.

    python gen_donnees.py [dossier de sortie]

Le jeu d'origine tour-du-monde/ (une énigme par escale) n'est PAS modifié ni lu ici : son contenu est repris, corrigé
(itinéraire du roman, distances, climats) et complété (4 énigmes par escale en CM2, 3 en CM1).
Personnages : Phileas Fogg, Jean Passepartout, Mrs Aouda et l'inspecteur Fix sont des personnages du roman de J. Verne
(domaine public) ; Mabel Thorne, assistante de l'observatoire de Greenwich, est inventée. Aucune personne réelle ne parle.
Cartes et schémas : cartes.py (SVG tracés par script, jamais par IA)."""
import json, os, sys
import cartes as C
import fiches as F

BO = "Programme d'histoire-géographie du cycle 3 (arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026), repères et méthodes de géographie : se repérer sur un planisphère, lire une carte (légende, échelle), situer les climats"
VERNE = "J. Verne, « Le Tour du monde en quatre-vingts jours » (feuilleton du Temps, 1872 ; Hetzel, 1873), Wikisource, chapitres III et XXXVII"
NOAA = "NOAA Ocean Service, « How many oceans are there? » et « How much water is in the ocean? »"
SUEZ = "Canal de Suez : inauguration le 17 novembre 1869 (fr.wikipedia.org/wiki/Canal_de_Suez) ; canal de Panama ouvert le 15 août 1914 (Encyclopædia Universalis)"
METEO = "Météo-France, « Pourquoi les températures peuvent être très différentes d'une région à l'autre » (environ 0,65 °C de moins par 100 m d'altitude)"
RAIL = "National Park Service, Golden Spike (première voie ferrée transcontinentale, 10 mai 1869)"
RMG = "Royal Museums Greenwich, « Greenwich Mean Time » (méridien de Greenwich recommandé comme méridien origine en 1884)"
HEURES = "Heures légales d'hiver : Paris UTC+1, Le Caire UTC+2, Hong Kong UTC+8, Tokyo UTC+9, New York UTC−5, San Francisco UTC−8 (timeanddate.com)"
MOTS = ["CONTINENTS", "CANAL", "CLIMATS", "ÉCHELLE", "FUSEAUX"]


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


def tri(cols, cartes, type_=None):
    d = {"colonnes": [{"id": i, "titre": t} for i, t in cols], "cartes": [{"txt": t, "col": c} for t, c in cartes]}
    return dict(d, type=type_) if type_ else d


def qcm(qs):
    return {"questions": [{"q": q, "options": o, "bonne": b, "explication": x} for q, o, b, x in qs]}


def vf(affs):
    return {"type": "vraifaux", "affirmations": [{"txt": t, "vrai": v, "explication": x} for t, v, x in affs]}


def ordre(items):
    return {"items": [{"txt": t, "rang": i + 1, "sous": s} for i, (t, s) in enumerate(items)]}


def assoc(paires):
    return {"paires": [{"g": g, "d": d} for g, d in paires]}


def code(champs, type_=None):
    d = {"champs": [{"libelle": l, "valeur": v, "longueur": len(v), "numerique": True} for l, v in champs]}
    return dict(d, type=type_) if type_ else d


def intrus(cartes):
    return {"cartes": [{"txt": t, "intrus": i} for t, i in cartes]}


def trous(texte, etiq):
    return {"texte": "<p>" + texte + "</p>", "etiquettes": etiq}


def plan(titre, col, cases, etiq):
    return {"titre": titre, "colonnes": col, "cases": [{"libelle": f"Repère {i + 1}", "reponse": r} for i, r in enumerate(cases)], "etiquettes": etiq}


CONT = [n for n, _, _ in C.CONTINENTS]
S = []
# =================================================================== ESCALE 1 — Le Reform Club, Londres (Phileas Fogg)
S.append({"num": 1, "titre": "Escale n°1, le Reform Club à Londres — Le planisphère", "enigmes": [
    E("1-1", "Le grand planisphère du club", "plan",
      {"cm1": "Avant de vous emmener, monsieur Fogg veut des compagnons qui savent lire la carte du monde. Le voleur du carnet a arraché les étiquettes du grand planisphère du club : place chaque continent sur son repère (clique sur une étiquette, puis sur la case du repère)." + C.planisphere([0, 1, 2, 3, 4]),
       "cm2": "Monsieur Fogg ne part qu'avec des compagnons capables de lire la carte du monde. Le voleur du carnet a arraché les étiquettes du grand planisphère du club : place chaque continent sur son repère. Attention, deux étiquettes ne sont pas des continents." + C.planisphere(range(7))},
      BO + " ; " + NOAA,
      "Repère 1 : l'Amérique du Nord ; repère 2 : l'Amérique du Sud ; repère 3 : l'Europe, où se trouve Londres ; repère 4 : l'Afrique ; repère 5 : l'Asie. En CM2, repère 6 : l'Océanie ; repère 7 : l'Antarctique, autour du pôle Sud. L'Inde et l'Angleterre sont des pays, pas des continents.",
      {"cm1": ["L'Europe est en haut, au milieu : c'est là que se trouve Londres.", "L'Afrique est juste sous l'Europe, traversée par l'équateur.", "L'Asie est le très grand continent de droite."],
       "cm2": ["Deux continents s'appellent Amérique : celle du Nord est au-dessus de celle du Sud.", "L'Antarctique est tout en bas, autour du pôle Sud.", "L'Inde et l'Angleterre sont des pays : elles ne vont sur aucun repère."]},
      cm1=plan("Le planisphère du Reform Club", 3, CONT[:5], CONT[:5]),
      cm2=plan("Le planisphère du Reform Club", 3, CONT, CONT + ["l'Inde", "l'Angleterre"]),
      lecon="planisphere"),
    E("1-2", "Les fiches du globe", "tri",
      {"cm1": "Sur le guéridon, à côté du globe, des fiches sont tombées en vrac. Passepartout doit les ranger dans deux boîtes : les continents d'un côté, les océans de l'autre. Range chaque fiche.",
       "cm2": "Monsieur Fogg vous tend des fiches et le planisphère du club, où l'équateur est tracé en pointillés. Range chaque fiche selon la place du continent ou du pays par rapport à l'équateur." + C.planisphere_noms()},
      BO + " ; " + NOAA,
      "Continents : l'Afrique, l'Asie, l'Océanie (attention, l'Océanie est un continent, pas un océan). Océans : le Pacifique, l'Atlantique, l'Arctique. En CM2 : l'Europe et l'Amérique du Nord sont entièrement dans l'hémisphère nord ; l'équateur traverse l'Afrique et l'Amérique du Sud ; l'Australie et l'Antarctique sont entièrement dans l'hémisphère sud.",
      {"cm1": ["Un continent est une grande étendue de terre.", "Un océan est une immense étendue d'eau salée.", "Attention : l'Océanie est un continent, malgré son nom."],
       "cm2": ["L'équateur est la ligne en pointillés au milieu de la carte.", "Regarde si le continent est au-dessus, au-dessous, ou des deux côtés de la ligne.", "L'Australie est la grande île du sud-est de la carte."]},
      cm1=tri([("cont", "Un continent"), ("ocean", "Un océan")],
              [("l'Afrique", "cont"), ("l'Asie", "cont"), ("l'Océanie", "cont"), ("le Pacifique", "ocean"), ("l'Atlantique", "ocean"), ("l'Arctique", "ocean")]),
      cm2=tri([("nord", "Entièrement dans l'hémisphère nord"), ("deux", "Traversé par l'équateur"), ("sud", "Entièrement dans l'hémisphère sud")],
              [("l'Europe", "nord"), ("l'Amérique du Nord", "nord"), ("l'Afrique", "deux"), ("l'Amérique du Sud", "deux"), ("l'Australie", "sud"), ("l'Antarctique", "sud")]),
      lecon="planisphere"),
    E("1-3", "La note de monsieur Fogg", "trous",
      {"cm1": "Monsieur Fogg avait recopié une note sur la Terre au dos d'un menu du club, mais du thé a coulé dessus. Complète sa note avec les bonnes étiquettes.",
       "cm2": "Sur le dos d'un menu du club, monsieur Fogg avait écrit sa note sur la Terre ; du thé a effacé des mots. Complète la note."},
      BO + " ; " + NOAA,
      "Une carte de toute la Terre à plat s'appelle un planisphère. Le plus grand océan est le Pacifique. L'océan Atlantique sépare l'Europe de l'Amérique. Les océans couvrent plus de 70 % de la surface de la Terre. En CM2 : on compte cinq océans ; le plus petit est l'Arctique ; l'équateur partage la Terre en deux hémisphères ; l'Asie est le plus vaste et le plus peuplé des continents.",
      {"cm1": ["Un globe est rond ; la carte à plat a un autre nom.", "Le plus grand océan est aussi celui que Fogg traversera de Yokohama à San Francisco.", "Il y a beaucoup plus d'eau que de terres."],
       "cm2": ["Pacifique, Atlantique, Indien, Austral, Arctique : compte-les.", "Le plus petit océan entoure le pôle Nord.", "Le plus vaste continent est aussi le plus peuplé."]},
      cm1=trous("Une carte de toute la Terre à plat s'appelle un [[planisphère]]. Le plus grand océan est le [[Pacifique]]. L'océan [[Atlantique]] sépare l'Europe de l'Amérique. Les océans couvrent plus de [[70 %]] de la surface de la Terre.",
                ["planisphère", "Pacifique", "Atlantique", "70 %", "globe", "Arctique", "20 %"]),
      cm2=trous("On compte [[cinq]] océans ; le plus petit est l'océan [[Arctique]], autour du pôle Nord. L'[[équateur]] partage la Terre en deux [[hémisphères]]. L'[[Asie]] est le plus vaste et le plus peuplé des continents.",
                ["cinq", "Arctique", "équateur", "hémisphères", "Asie", "sept", "Austral", "méridien", "Afrique"]),
      lecon="planisphere"),
    E("1-4", "Le pari du Reform Club", "vraifaux",
      "Les membres du club parient contre monsieur Fogg et lancent des affirmations pour vous piéger. Pour chacune, choisis vrai ou faux.",
      BO + " ; " + NOAA,
      "Vrai : les formes sont déformées près des pôles ; Londres est dans l'hémisphère nord ; il y a plus d'eau que de terres. Faux : l'Antarctique n'a pas d'habitants permanents ; le plus grand océan est le Pacifique, pas l'Atlantique.",
      {"cm2": ["Un planisphère aplatit une sphère.", "L'Antarctique est couvert de glace.", "Le plus grand océan n'est pas celui qui borde l'Europe."]},
      commun={"affirmations": [
          {"txt": "Sur un planisphère, les formes des continents sont un peu déformées, surtout près des pôles.", "vrai": True, "explication": "On aplatit une sphère."},
          {"txt": "L'Antarctique a des millions d'habitants permanents.", "vrai": False, "explication": "Il est couvert de glace ; seuls des scientifiques y séjournent."},
          {"txt": "Londres, d'où part Phileas Fogg, est dans l'hémisphère nord.", "vrai": True, "explication": "Au-dessus de l'équateur."},
          {"txt": "L'océan Atlantique est le plus grand océan du monde.", "vrai": False, "explication": "C'est le Pacifique."},
          {"txt": "Il y a plus d'eau que de terres à la surface de la Terre.", "vrai": True, "explication": "Les océans en couvrent plus de 70 %."}]},
      lecon="planisphere", cm2_seul=True),
]})

# =================================================================== ESCALE 2 — Suez (l'inspecteur Fix)
S.append({"num": 2, "titre": "Escale n°2, le canal de Suez — Se déplacer dans le monde", "enigmes": [
    E("2-1", "Le carnet de route du Mongolia", "ordre",
      {"cm1": "L'inspecteur Fix vous barre la passerelle du paquebot Mongolia : « Si vous voyagez vraiment avec monsieur Fogg, vous savez par où il passe ! » Sur la carte, remets les escales dans l'ordre du voyage, de Londres vers l'est." + C.itineraire(("Londres", "Suez", "Bombay", "Calcutta"), "Quatre villes du voyage", fleches=False),
       "cm2": "L'inspecteur Fix exige le carnet de route complet, du départ de Londres à l'arrivée en Inde. Sur la carte, remets les six étapes dans l'ordre du voyage, toujours vers l'est." + C.itineraire(("Londres", "Paris", "Brindisi", "Suez", "Aden", "Bombay"), "Six villes du voyage", fleches=False)},
      BO + " ; " + VERNE,
      "Londres (départ en train), Suez (le canal), Bombay (arrivée en Inde), Calcutta (après la traversée de l'Inde). En CM2 : Londres, Paris (la France en train), Brindisi (le port d'Italie), Suez, Aden (escale pour le charbon, à l'entrée de la mer Rouge), Bombay. Le roman suit cet itinéraire : « De Londres à Suez par le Mont-Cenis et Brindisi, railways et paquebots ».",
      {"cm1": ["On part de Londres, à gauche de la carte.", "Vers l'est, c'est vers la droite de la carte.", "Bombay est sur la côte ouest de l'Inde, Calcutta à l'est."],
       "cm2": ["Vers l'est, on avance vers la droite de la carte.", "Paris est tout près de Londres ; Brindisi est au sud de l'Italie.", "Aden est au bout de la mer Rouge, avant l'océan Indien."]},
      cm1=ordre([("Londres", "départ du Reform Club"), ("Suez", "le canal"), ("Bombay", "arrivée en Inde"), ("Calcutta", "à l'est de l'Inde")]),
      cm2=ordre([("Londres", "départ en train"), ("Paris", "la France en train"), ("Brindisi", "un port d'Italie"), ("Suez", "le canal"),
                 ("Aden", "escale pour le charbon"), ("Bombay", "arrivée en Inde")]),
      lecon="deplacer"),
    E("2-2", "Le plan du canal", "plan",
      {"cm1": "Fix sort un plan du canal tout froissé : les noms ont disparu. « Montrez-moi où nous sommes ! » Place chaque étiquette sur son repère." + C.suez(4),
       "cm2": "Fix déplie le plan du canal de Suez : les noms ont été effacés par l'eau de mer. Place chaque étiquette sur son repère. Attention, deux étiquettes ne vont nulle part." + C.suez(6)},
      BO + " ; " + SUEZ,
      "Repère 1 : la mer Méditerranée, au nord ; repère 2 : la mer Rouge, au sud ; repère 3 : le canal de Suez ; repère 4 : l'Afrique (l'Égypte), à l'ouest du canal. En CM2 : repère 5 : l'Asie (le Sinaï), à l'est ; repère 6 : Port-Saïd, à l'entrée nord du canal. L'océan Atlantique et le cap de Bonne-Espérance sont très loin d'ici.",
      {"cm1": ["Le nord est en haut, indiqué par la flèche.", "La Méditerranée est au nord, la mer Rouge au sud.", "Le canal est le trait bleu qui relie les deux mers."],
       "cm2": ["La flèche indique le nord : la Méditerranée est en haut.", "Le canal sépare l'Afrique, à l'ouest, de l'Asie, à l'est.", "Port-Saïd est au bout du canal, sur la Méditerranée."]},
      cm1=plan("Le canal de Suez", 2, C.SUEZ[:4], C.SUEZ[:4]),
      cm2=plan("Le canal de Suez", 3, C.SUEZ, C.SUEZ + ["l'océan Atlantique", "le cap de Bonne-Espérance"]),
      lecon="deplacer"),
    E("2-3", "Les questions de l'inspecteur", "qcm",
      {"cm1": "Fix n'est pas encore convaincu. Il pose ses questions sur le canal. Réponds.",
       "cm2": "Fix sort son carnet de policier et pose ses questions, une à une. Réponds."},
      BO + " ; " + SUEZ,
      "Le canal de Suez relie la mer Méditerranée à la mer Rouge ; il raccourcit le voyage, car on n'a plus à contourner l'Afrique. En CM2 : il est inauguré en 1869 ; un canal est creusé par les hommes ; la ville de Suez est en Afrique, en Égypte.",
      {"cm1": ["Un canal relie deux mers.", "Regarde le plan : une mer au nord, une au sud.", "Avant le canal, il fallait faire le tour d'un continent."],
       "cm2": ["Le canal a été inauguré trois ans avant le voyage de Fogg (1872).", "Un détroit est naturel ; un canal est creusé.", "Suez est en Égypte."]},
      cm1=qcm([("À quoi sert le canal de Suez ?", ["à arroser le désert", "à relier deux mers pour raccourcir le voyage", "à séparer deux pays", "à fabriquer de l'eau douce"], 1, "Il relie la Méditerranée à la mer Rouge."),
               ("Quelles mers relie-t-il ?", ["la Manche et la mer du Nord", "l'océan Atlantique et l'océan Pacifique", "la mer Méditerranée et la mer Rouge", "la mer Noire et la mer Baltique"], 2, "Regarde le plan."),
               ("Avant le canal, comment allait-on d'Europe en Inde en bateau ?", ["en contournant toute l'Afrique", "en traversant le Sahara", "en passant par le pôle Nord", "en remontant le Nil"], 0, "Par le cap de Bonne-Espérance.")]),
      cm2=qcm([("En quelle année le canal de Suez est-il inauguré ?", ["1789", "1903", "1914", "1869"], 3, "Le 17 novembre 1869."),
               ("Un canal maritime est…", ["un passage naturel entre deux terres", "un passage creusé par les hommes pour relier deux mers", "un fleuve qui se jette dans la mer", "une île très longue"], 1, "Un détroit, lui, est naturel."),
               ("Sur quel continent se trouve la ville de Suez ?", ["en Afrique", "en Europe", "en Océanie", "en Amérique"], 0, "En Égypte, à l'ouest du canal."),
               ("Pourquoi le canal fait-il gagner du temps aux navires ?", ["l'eau y coule très vite", "il n'y a jamais de vent", "ils n'ont plus à contourner l'Afrique", "il est en pente"], 2, "Le trajet est beaucoup plus court.")]),
      lecon="deplacer"),
    E("2-4", "Les grands passages du monde", "association",
      "Pour vous laisser embarquer, Fix exige une dernière preuve : relier chaque grand passage maritime aux deux étendues d'eau qu'il fait communiquer.",
      BO + " ; " + SUEZ,
      "Le canal de Suez relie la mer Méditerranée et la mer Rouge ; le canal de Panama, l'océan Atlantique et l'océan Pacifique ; le détroit de Gibraltar, l'océan Atlantique et la mer Méditerranée ; le détroit de Malacca, l'océan Indien et la mer de Chine méridionale (Fogg le franchit entre Calcutta et Hong Kong).",
      {"cm2": ["Suez : regarde le plan du canal.", "Panama traverse l'Amérique.", "Gibraltar est entre l'Espagne et le Maroc."]},
      commun=assoc([("le canal de Suez", "la mer Méditerranée et la mer Rouge"), ("le canal de Panama", "l'océan Atlantique et l'océan Pacifique"),
                    ("le détroit de Gibraltar", "l'océan Atlantique et la mer Méditerranée"), ("le détroit de Malacca", "l'océan Indien et la mer de Chine méridionale")]),
      lecon="deplacer", cm2_seul=True),
]})

# =================================================================== ESCALE 3 — L'Inde (Mrs Aouda)
S.append({"num": 3, "titre": "Escale n°3, la forêt de l'Inde — Climats et paysages", "enigmes": [
    E("3-1", "Le carnet des paysages", "association",
      {"cm1": "Mrs Aouda a retrouvé des pages du carnet : monsieur Fogg y collait des cartes postales de paysages, avec le temps qu'il y fait. Les pages se sont mélangées. Relie chaque paysage à son climat.",
       "cm2": "Mrs Aouda a retrouvé des pages du carnet de route : des paysages du monde, chacun avec le nom de son climat, mais tout est mélangé. Relie chaque paysage à son climat."},
      BO + " ; " + METEO,
      "Le désert du Sahara : chaud et très sec (climat aride). La forêt d'Amazonie : chaude et humide toute l'année (climat équatorial). Les sommets de l'Himalaya : froids à cause de l'altitude (climat montagnard). La campagne anglaise : douce et pluvieuse (climat océanique). En CM2 : la savane africaine (climat tropical) ; la banquise (climat polaire).",
      {"cm1": ["Dans le désert, il ne pleut presque jamais.", "En Angleterre, il pleut souvent, sans grand froid.", "En haut des montagnes, il fait froid."],
       "cm2": ["La savane connaît une saison sèche et une saison des pluies.", "La forêt d'Amazonie est sur l'équateur.", "La banquise est près des pôles."]},
      cm1=assoc([("le désert du Sahara", "chaud et très sec"), ("la forêt d'Amazonie", "chaud et humide toute l'année"),
                 ("les sommets de l'Himalaya", "froid à cause de l'altitude"), ("la campagne anglaise", "doux et pluvieux")]),
      cm2=assoc([("le désert du Sahara", "le climat aride"), ("la forêt d'Amazonie", "le climat équatorial"), ("la savane africaine", "le climat tropical"),
                 ("la campagne anglaise", "le climat océanique"), ("les sommets de l'Himalaya", "le climat montagnard"), ("la banquise", "le climat polaire")]),
      lecon="climats"),
    E("3-2", "La carte des zones", "plan",
      {"cm1": "Pour savoir quel temps attend les voyageurs, Mrs Aouda a colorié une carte en bandes. Il manque les noms : place chaque zone sur son repère." + C.zones_climat([2, 1, 0], "La carte des zones de Mrs Aouda"),
       "cm2": "Mrs Aouda a tracé les grandes zones climatiques du monde, entre l'équateur, les tropiques et les cercles polaires. Place chaque zone sur son repère. Attention, une étiquette est en trop." + C.zones_climat([0, 1, 2, 3, 4], "La carte des zones de Mrs Aouda")},
      BO + " ; " + METEO,
      "La zone chaude est autour de l'équateur (au milieu) ; les zones tempérées sont entre les tropiques et les cercles polaires ; les zones froides sont autour des pôles (en haut et en bas). En CM1 : repère 1, la zone chaude ; repère 2, une zone tempérée ; repère 3, une zone froide. En CM2 : de haut en bas, zone froide (nord), zone tempérée (nord), zone chaude, zone tempérée (sud), zone froide (sud).",
      {"cm1": ["La zone chaude est au milieu, autour de l'équateur.", "Plus on va vers un pôle, plus il fait froid.", "La France et Londres sont dans la zone tempérée."],
       "cm2": ["La carte a cinq bandes : une chaude, deux tempérées, deux froides.", "Le nord est en haut de la carte.", "Il n'y a pas de zone désertique sur cette carte."]},
      cm1=plan("Les zones climatiques", 3, ["la zone chaude", "une zone tempérée", "une zone froide"], ["la zone chaude", "une zone tempérée", "une zone froide"]),
      cm2=plan("Les zones climatiques", 3, [n for n, _, _ in C.ZONES], [n for n, _, _ in C.ZONES] + ["une zone désertique"]),
      lecon="climats"),
    E("3-3", "Le thermomètre de l'Himalaya", "vraifaux",
      {"cm1": "Au loin brillent les neiges de l'Himalaya. Mrs Aouda note ce qu'elle a appris des climats. Pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Au pied des montagnes, à 500 mètres d'altitude, le thermomètre de Mrs Aouda indique 30 °C. Elle veut savoir quel temps il fait plus haut. Dans cet exercice, on retient que la température baisse d'environ 6,5 °C tous les 1 000 mètres. Calcule la température à 2 500 m, puis à 4 500 m."},
      BO + " ; " + METEO,
      "CM1 : vrai, il fait chaud toute l'année près de l'équateur ; faux, plus on monte, plus il fait froid ; vrai, la France est dans une zone tempérée ; faux, au Sahara il ne pleut presque jamais. CM2 : de 500 m à 2 500 m, on monte de 2 000 m, soit 2 × 6,5 = 13 °C de moins : 30 − 13 = 17 °C ; de 500 m à 4 500 m, on monte de 4 000 m, soit 4 × 6,5 = 26 °C de moins : 30 − 26 = 4 °C. Il fait donc froid en altitude, même en Inde.",
      {"cm1": ["L'équateur est dans la zone chaude.", "Pense aux neiges en haut des montagnes.", "Le Sahara est un désert."],
       "cm2": ["Commence par calculer de combien on monte : 2 500 − 500.", "2 000 m, c'est deux fois 1 000 m : 2 × 6,5 °C.", "Pour 4 500 m : on monte de 4 000 m, soit 4 × 6,5 °C de moins."]},
      cm1=vf([("Près de l'équateur, il fait chaud toute l'année.", True, "C'est la zone chaude."),
              ("Plus on monte en montagne, plus il fait chaud.", False, "C'est le contraire : il fait plus froid."),
              ("La France est dans une zone tempérée.", True, "On y vit quatre saisons."),
              ("Au Sahara, il pleut presque tous les jours.", False, "C'est un désert : il ne pleut presque jamais.")]),
      cm2=code([("À 2 500 m (en °C)", "17"), ("À 4 500 m (en °C)", "4")], type_="code"),
      lecon="climats"),
    E("3-4", "La question de Mrs Aouda", "qcm",
      "Avant de repartir à dos d'éléphant vers Allahabad, Mrs Aouda vérifie que vous avez bien compris. Réponds.",
      BO + " ; " + METEO,
      "Les sommets de l'Himalaya sont enneigés à cause de l'altitude. Le climat tropical alterne une saison sèche et une saison des pluies. La France est dans une zone tempérée. Le climat d'un lieu, c'est le temps qu'il y fait en moyenne, année après année.",
      {"cm2": ["Plus on monte, plus il fait froid.", "La savane a deux saisons.", "Le climat, ce n'est pas le temps d'un seul jour."]},
      commun=qcm([("Pourquoi les sommets de l'Himalaya sont-ils enneigés alors que l'Inde est un pays chaud ?", ["à cause de la mer", "à cause de l'altitude", "parce qu'ils sont près du pôle Sud", "parce que le Soleil n'y brille jamais"], 1, "La température baisse quand on monte."),
                  ("Le climat tropical…", ["est glacé toute l'année", "est doux et pluvieux", "alterne une saison sèche et une saison des pluies", "n'a jamais de pluie"], 2, "Il donne la savane."),
                  ("Dans quelle zone se trouve la France ?", ["dans une zone tempérée", "dans la zone chaude", "dans une zone froide", "sur l'équateur"], 0, "On y vit quatre saisons."),
                  ("Le climat d'un lieu, c'est…", ["le temps qu'il fait aujourd'hui", "la hauteur de ses montagnes", "le nombre de ses habitants", "le temps qu'il y fait en moyenne, année après année"], 3, "Températures et pluies.")]),
      lecon="climats", cm2_seul=True),
]})

# =================================================================== ESCALE 4 — Le train du Pacifique (Passepartout)
S.append({"num": 4, "titre": "Escale n°4, le train qui traverse l'Amérique — Lire une carte, l'échelle", "enigmes": [
    E("4-1", "Les bagages de Passepartout", "tri",
      {"cm1": "Dans le wagon, Passepartout range les billets et les reçus de tout le voyage. Aide-le : range chaque moyen de transport selon qu'il roule ou marche sur terre, ou qu'il navigue sur mer.",
       "cm2": "Passepartout rêve : « Un jour, on fera le tour du monde encore plus vite ! » Range chaque moyen de transport : ceux que monsieur Fogg utilise en 1872, et ceux qui ne seront inventés qu'après."},
      BO + " ; " + VERNE + " ; " + RAIL,
      "Sur terre : le train à vapeur, l'éléphant, le traîneau à voile (sur la plaine enneigée du Nebraska). Sur mer : le paquebot à vapeur, la goélette Tankadère, le navire de commerce Henrietta. En CM2 : Fogg utilise le train à vapeur, le paquebot à vapeur, l'éléphant et le traîneau à voile ; l'automobile à essence (1886) et l'avion (1903) sont inventés après 1872.",
      {"cm1": ["Un paquebot est un grand bateau.", "Le traîneau glisse sur la neige : c'est sur terre.", "La goélette est un voilier."],
       "cm2": ["Le roman date de 1872.", "Le premier vol d'un avion à moteur a lieu en 1903.", "L'automobile à essence date de 1886."]},
      cm1=tri([("terre", "Sur terre"), ("mer", "Sur mer")],
              [("le train à vapeur", "terre"), ("l'éléphant", "terre"), ("le traîneau à voile", "terre"), ("le paquebot à vapeur", "mer"), ("la goélette", "mer"), ("le navire de commerce", "mer")]),
      cm2=tri([("fogg", "Utilisé par Fogg en 1872"), ("apres", "Inventé après 1872")],
              [("le train à vapeur", "fogg"), ("le paquebot à vapeur", "fogg"), ("l'éléphant", "fogg"), ("le traîneau à voile", "fogg"), ("l'avion", "apres"), ("l'automobile à essence", "apres")]),
      lecon="carte"),
    E("4-2", "Le calcul du journal de bord", "code",
      {"cm1": "Passepartout doit noter les distances dans le journal de bord, mais il déteste les calculs. Sur sa carte, l'échelle indique que 1 cm représente 100 km. Calcule les vraies distances." + C.train_cm1(),
       "cm2": "Passepartout complète le journal de bord, de Yokohama à New York. Sur sa carte, 1 cm représente 500 km. Calcule chaque distance réelle, puis la distance totale." + C.train_cm2()},
      BO + " ; " + VERNE,
      "CM1 : Omaha → Chicago : 7 × 100 = 700 km ; Chicago → New York : 11 × 100 = 1 100 km. CM2 : Yokohama → San Francisco : 16,5 × 500 = 8 250 km ; San Francisco → New York : 8 × 500 = 4 000 km ; total : 12 250 km. Distances à vol d'oiseau arrondies (environ 700 km, 1 140 km, 8 290 km et 4 130 km).",
      {"cm1": ["Distance réelle = mesure sur la carte × 100 km.", "7 cm × 100 = ?", "11 × 100 = 1 100."],
       "cm2": ["Distance réelle = mesure sur la carte × 500 km.", "16,5 × 500 : calcule 16 × 500, puis ajoute la moitié de 500.", "Pour le total, additionne les deux distances."]},
      cm1=code([("Omaha → Chicago (en km)", "700"), ("Chicago → New York (en km)", "1100")]),
      cm2=code([("Yokohama → San Francisco (en km)", "8250"), ("San Francisco → New York (en km)", "4000"), ("Total (en km)", "12250")]),
      lecon="carte"),
    E("4-3", "L'intrus de Passepartout", "intrus",
      {"cm1": "Passepartout a écrit la liste des moyens de transport du voyage. Mais il s'est trompé : l'un d'eux n'existait pas en 1872. Trouve l'intrus.",
       "cm2": "Le chef de train montre à Passepartout les éléments indispensables d'une carte. Un mot de la liste n'en fait pas partie. Trouve l'intrus."},
      BO + " ; " + VERNE,
      "CM1 : l'avion est l'intrus, il n'existe pas en 1872 (premier vol d'un avion à moteur en 1903). CM2 : une carte comporte un titre, une légende, une orientation et une échelle ; la signature du cartographe n'est pas un des quatre éléments indispensables.",
      {"cm1": ["Trois de ces transports sont dans le roman.", "Fogg traverse l'Inde à dos d'éléphant.", "Le premier avion à moteur vole en 1903."],
       "cm2": ["Une carte a quatre éléments indispensables.", "Titre, légende, orientation, échelle.", "L'intrus ne sert pas à lire la carte."]},
      cm1=intrus([("le paquebot", False), ("le train à vapeur", False), ("l'éléphant", False), ("l'avion", True)]),
      cm2=intrus([("le titre", False), ("la légende", False), ("l'orientation", False), ("l'échelle", False), ("la signature du cartographe", True)]),
      lecon="carte"),
    E("4-4", "La règle de l'échelle", "trous",
      "Passepartout veut écrire la règle de l'échelle sur la première page du journal, pour ne plus jamais se tromper. Complète-la.",
      BO,
      "Pour trouver une distance réelle, on multiplie la mesure sur la carte par la valeur d'un centimètre. Pour trouver la mesure sur la carte, on divise la distance réelle. Avec 1 cm pour 500 km, 4 000 km se dessinent sur 8 cm. La voie ferrée est en général plus longue que la distance à vol d'oiseau.",
      {"cm2": ["De la carte vers la réalité, on multiplie.", "De la réalité vers la carte, on divise : 4 000 ÷ 500.", "Le train fait des détours ; la ligne droite est la plus courte."]},
      commun=trous("Pour trouver une distance réelle, on [[multiplie]] la mesure sur la carte par la valeur d'un centimètre. Pour trouver la mesure sur la carte, on [[divise]] la distance réelle. Avec 1 cm pour 500 km, 4 000 km se dessinent sur [[8 cm]]. La voie ferrée est en général plus [[longue]] que la distance à vol d'oiseau.",
                   ["multiplie", "divise", "8 cm", "longue", "additionne", "80 cm", "courte"]),
      lecon="carte", cm2_seul=True),
]})

# =================================================================== ESCALE 5 — L'observatoire de Greenwich (Mabel Thorne)
S.append({"num": 5, "titre": "Escale n°5, l'observatoire de Greenwich — Méridiens et fuseaux horaires", "enigmes": [
    E("5-1", "Le globe de l'observatoire", "plan",
      {"cm1": "Mabel, l'assistante de l'observatoire, vous montre son grand globe. Pour l'aider à préparer sa démonstration, place chaque étiquette sur son repère." + C.globe(4),
       "cm2": "Mabel prépare son globe pour expliquer le secret de monsieur Fogg. Place chaque étiquette sur son repère. Attention, deux étiquettes ne vont nulle part." + C.globe(6)},
      BO + " ; " + RMG,
      "Repère 1 : le pôle Nord ; repère 2 : l'équateur ; repère 3 : le méridien de Greenwich, qui va d'un pôle à l'autre ; repère 4 : le pôle Sud. En CM2 : repère 5 : le tropique du Cancer, au nord de l'équateur ; repère 6 : l'hémisphère sud. Le tropique du Capricorne est au sud de l'équateur, et il n'existe pas de « pôle Est ».",
      {"cm1": ["Le pôle Nord est en haut, le pôle Sud en bas.", "L'équateur fait le tour du globe, au milieu.", "Le méridien va d'un pôle à l'autre."],
       "cm2": ["Le tropique du Cancer est au nord de l'équateur.", "L'hémisphère sud est la moitié sous l'équateur.", "Il n'y a que deux pôles."]},
      cm1=plan("Le globe de Mabel", 2, C.GLOBE[:4], C.GLOBE[:4]),
      cm2=plan("Le globe de Mabel", 3, C.GLOBE, C.GLOBE + ["le tropique du Capricorne", "le pôle Est"]),
      lecon="fuseaux"),
    E("5-2", "L'horloge du monde", "code",
      {"cm1": "Dans la salle des horloges, Mabel vous montre la carte des fuseaux horaires d'aujourd'hui. Il est midi à Greenwich, en hiver. Vers l'est, on ajoute une heure par fuseau. Quelle heure est-il dans ces villes ?" + C.fuseaux(["Paris", "Le Caire", "Hong Kong"], chiffres=True),
       "cm2": "Mabel montre la carte des fuseaux horaires d'aujourd'hui. Il est midi à Greenwich, en hiver. Compte les fuseaux : vers l'est, on ajoute une heure ; vers l'ouest, on en retire une. Quelle heure est-il dans ces villes ?" + C.fuseaux(["Hong Kong", "Tokyo", "New York", "San Francisco"])},
      BO + " ; " + HEURES,
      "CM1 : Paris, 1 fuseau à l'est : 12 + 1 = 13 h ; Le Caire, 2 fuseaux : 14 h ; Hong Kong, 8 fuseaux : 20 h. CM2 : Hong Kong 20 h ; Tokyo, 9 fuseaux à l'est : 21 h ; New York, 5 fuseaux à l'ouest : 12 − 5 = 7 h ; San Francisco, 8 fuseaux à l'ouest : 4 h.",
      {"cm1": ["Paris est dans le premier fuseau à l'est de Greenwich.", "Compte les bandes entre Greenwich et la ville.", "12 + 8 = 20."],
       "cm2": ["Compte les bandes entre le trait rouge et la ville.", "Vers l'ouest, on retire : 12 − 5.", "San Francisco est 8 fuseaux à l'ouest."]},
      cm1=code([("Paris (heure)", "13"), ("Le Caire (heure)", "14"), ("Hong Kong (heure)", "20")]),
      cm2=code([("Hong Kong (heure)", "20"), ("Tokyo (heure)", "21"), ("New York (heure)", "7"), ("San Francisco (heure)", "4")]),
      lecon="fuseaux"),
    E("5-3", "Le secret du jour gagné", "ordre",
      {"cm1": "Monsieur Fogg croit avoir perdu son pari. Mabel a écrit l'explication sur des cartes, mais elles sont mélangées. Remets-les dans l'ordre.",
       "cm2": "Monsieur Fogg croit avoir perdu son pari d'un seul jour. Mabel reconstitue toute l'histoire sur des cartes, mais elles sont mélangées. Remets-les dans l'ordre."},
      BO + " ; " + VERNE,
      "Fogg quitte Londres le 2 octobre 1872 ; il voyage toujours vers l'est, au-devant du Soleil ; chaque jour dure pour lui un peu moins de 24 heures ; après le tour complet, il a gagné un jour entier. En CM2 : il croit arriver le samedi 21 décembre avec cinq minutes de retard ; on découvre qu'il s'est trompé d'un jour ; le samedi 21 décembre à 20 h 45, il entre au Reform Club : le pari est gagné.",
      {"cm1": ["Tout commence au départ de Londres.", "Fogg va vers l'est, vers le Soleil levant.", "Le jour gagné vient à la fin."],
       "cm2": ["Le départ, puis le voyage vers l'est.", "Fogg se trompe avant que l'erreur soit découverte.", "Le pari gagné est la dernière carte."]},
      cm1=ordre([("Fogg quitte Londres le 2 octobre 1872", "le départ"), ("Il voyage toujours vers l'est, au-devant du Soleil", "le voyage"),
                 ("Chaque jour dure pour lui un peu moins de 24 heures", "4 minutes de moins par degré"), ("Après le tour complet, il a gagné un jour entier", "le jour gagné")]),
      cm2=ordre([("Fogg quitte Londres le 2 octobre 1872", "le départ"), ("Il voyage toujours vers l'est, au-devant du Soleil", "le voyage"),
                 ("Il gagne quatre minutes par degré, soit 24 heures sur 360°", "le calcul"), ("Il croit arriver le samedi 21 décembre, avec cinq minutes de retard", "l'erreur"),
                 ("On découvre qu'il s'est trompé d'un jour", "la découverte"), ("Le samedi 21 décembre à 20 h 45, il entre au Reform Club", "le pari gagné")]),
      lecon="fuseaux"),
    E("5-4", "La dernière question de Mabel", "qcm",
      "Avant que monsieur Fogg ne coure au Reform Club, Mabel vérifie que vous saurez expliquer son secret à toute la ville. Réponds.",
      BO + " ; " + RMG,
      "La Terre fait un tour sur elle-même en 24 heures ; elle tourne de 15° en une heure (360 ÷ 24) ; il y a 24 fuseaux horaires ; en faisant le tour du monde vers l'ouest, Fogg aurait perdu un jour au lieu d'en gagner un.",
      {"cm2": ["Un tour complet, c'est un jour.", "360 ÷ 24 = 15.", "Vers l'ouest, on retire des heures."]},
      commun=qcm([("En combien de temps la Terre fait-elle un tour complet sur elle-même ?", ["12 heures", "24 heures", "80 jours", "une semaine"], 1, "Un jour."),
                  ("De combien de degrés tourne-t-elle en une heure ?", ["15°", "24°", "360°", "4°"], 0, "360 ÷ 24 = 15."),
                  ("Combien y a-t-il de fuseaux horaires ?", ["12", "15", "80", "24"], 3, "Un par heure."),
                  ("Si Fogg avait fait le tour du monde vers l'ouest, il aurait…", ["gagné un jour", "gagné deux jours", "perdu un jour", "ni gagné ni perdu"], 2, "Vers l'ouest, on retire une heure par fuseau.")]),
      lecon="fuseaux", cm2_seul=True),
]})

# =================================================================== dialogues
PHRASE = ("Sur un planisphère, on situe les CONTINENTS et les océans ; un CANAL raccourcit les voyages ; les CLIMATS changent avec la latitude et l'altitude ; "
          "l'ÉCHELLE permet de calculer les distances ; et les FUSEAUX horaires expliquent le jour gagné de Phileas Fogg.")
DIALOGUES = {
    "metadata": {"jeu": "Le Tour du monde en 80 jours",
                 "sujet": "Géographie, cycle 3 : se repérer sur un planisphère (continents, océans, équateur), se déplacer dans le monde (itinéraire, canaux, détroits), climats et paysages, lire une carte et utiliser son échelle, méridiens et fuseaux horaires",
                 "niveaux": ["CM1", "CM2"], "phrase_bilan": PHRASE,
                 "sources": BO + " ; " + VERNE + ". Détail : immersifs/tour-du-monde/A-VERIFIER.md.",
                 "vigilance": "Personnages du roman de J. Verne (domaine public) et une assistante inventée ; aucune personne réelle ne parle. Les fuseaux horaires légaux datent de la fin du XIXᵉ siècle : à l'escale 5, ce sont ceux d'aujourd'hui, présentés comme tels."},
    "personnages": {"passepartout": {"nom": "Jean Passepartout", "role": "valet français de Phileas Fogg, ancien gymnaste, guide des élèves"},
                    "fogg": {"nom": "Phileas Fogg", "role": "gentleman anglais du Reform Club, qui a parié de faire le tour du monde en quatre-vingts jours"},
                    "fix": {"nom": "L'inspecteur Fix", "role": "policier anglais persuadé que Fogg est un voleur"},
                    "aouda": {"nom": "Mrs Aouda", "role": "jeune femme indienne sauvée par Fogg et Passepartout"},
                    "mabel": {"nom": "Mabel Thorne", "role": "jeune assistante de l'observatoire de Greenwich (personnage inventé)"}},
    "intro_accueil": ("Bonjour, je suis Jean Passepartout, le valet de monsieur Phileas Fogg. Ce soir, au Reform Club de Londres, mon maître a parié vingt mille livres "
                      "qu'il ferait le tour du monde en quatre-vingts jours. Catastrophe : son carnet de route a disparu ! Pour repartir à chaque escale, il nous faudra "
                      "savoir lire la carte du monde, choisir le bon passage, prévoir le climat, calculer les distances et comprendre l'heure. "
                      "À chaque escale, notez le mot qu'on vous confie : avec les cinq mots, vous rouvrirez le coffre du carnet. En route, voyageurs !"),
    "salles": [
        {"num": 1, "titre": "Le Reform Club, à Londres", "decor": "reform-club", "motCle": MOTS[0], "lieu": "Le Reform Club, à Londres — mercredi 2 octobre 1872, au soir",
         "description": "Le grand salon du club : un feu dans la cheminée, des fauteuils de cuir, un globe terrestre sur un guéridon d'acajou et, au mur, un grand planisphère dont les étiquettes ont été arrachées.",
         "sens": ["À voir : le globe qui tourne doucement", "À entendre : la pluie sur les vitres", "À sentir : l'odeur du feu de bois"],
         "dialogue_intro": {"perso": "fogg", "nom": "Phileas Fogg", "texte": "Bonsoir. Je pars dans un instant pour faire le tour du monde en quatre-vingts jours, et l'on m'a dérobé mon carnet de route. Je n'emmène que des compagnons capables de lire la carte du monde. Prouvez-le-moi : ce planisphère a perdu ses étiquettes. Le temps, lui, ne nous attendra pas."},
         "dialogue_reussite": {"perso": "fogg", "nom": "Phileas Fogg", "texte": "Parfait. Notez ce premier mot : <b>CONTINENTS</b>. Nous partons vers l'est : la France, l'Italie, puis l'Égypte. Passepartout, les bagages ! Rendez-vous au canal de Suez."}},
        {"num": 2, "titre": "Le canal de Suez", "decor": "suez", "motCle": MOTS[1], "lieu": "Le port de Suez, en Égypte — mercredi 9 octobre 1872",
         "description": "Le quai brûlant de Suez, au bord du canal ouvert trois ans plus tôt. Le paquebot Mongolia fume au mouillage ; sur une caisse, un plan du canal tout froissé et le carnet noir de l'inspecteur Fix.",
         "sens": ["À voir : la longue tranchée d'eau bleue dans le désert", "À entendre : la sirène du paquebot", "À sentir : le sable chaud et le charbon"],
         "dialogue_intro": {"perso": "fix", "nom": "L'inspecteur Fix", "texte": "Halte-là ! Inspecteur Fix, de la police de Londres. Votre monsieur Fogg a tout l'air d'un voleur en fuite. Vous prétendez voyager avec lui ? Alors vous savez par où il passe. Prouvez-le, ou vous ne monterez pas à bord du Mongolia."},
         "dialogue_reussite": {"perso": "fix", "nom": "L'inspecteur Fix", "texte": "Hum. Vous connaissez votre géographie, je vous l'accorde. Notez le mot <b>CANAL</b> : sans lui, il faudrait contourner toute l'Afrique. Filez donc vers l'Inde. Je vous suis de près."}},
        {"num": 3, "titre": "La forêt de l'Inde", "decor": "inde", "motCle": MOTS[2], "lieu": "Une forêt de l'Inde, sur la route d'Allahabad — octobre 1872",
         "description": "Une clairière dans la forêt, loin de la voie ferrée inachevée qui s'est arrêtée au hameau de Kholby. L'éléphant Kiouni se repose sous les arbres ; sur une malle, le carnet des paysages et une carte coloriée ; au loin, des sommets enneigés percent la brume de chaleur.",
         "sens": ["À voir : l'éléphant qui agite ses oreilles à l'ombre", "À entendre : les cris des singes dans les arbres", "À sentir : la terre humide et chaude"],
         "dialogue_intro": {"perso": "aouda", "nom": "Mrs Aouda", "texte": "Vous m'avez aidée cette nuit, je vous aiderai à mon tour. La voie ferrée s'est arrêtée à Kholby : c'est à dos d'éléphant que nous gagnerons Allahabad, où reprend le train. Monsieur Fogg collait dans son carnet les paysages traversés, et les pages se sont mêlées. On ne voyage pas sans savoir quel temps l'on va trouver."},
         "dialogue_reussite": {"perso": "aouda", "nom": "Mrs Aouda", "texte": "C'est cela même. Notez le mot <b>CLIMATS</b> : du désert à la banquise, tout dépend de la distance à l'équateur et de l'altitude. Hâtons-nous, le paquebot de Hong Kong n'attendra pas."}},
        {"num": 4, "titre": "Le train qui traverse l'Amérique", "decor": "train-pacifique", "motCle": MOTS[3], "lieu": "Un wagon du train de San Francisco à New York — décembre 1872",
         "description": "Un wagon de bois verni qui file à travers les grandes plaines enneigées. Sur une tablette, le journal de bord, une carte des États-Unis, un crayon et une règle ; par la fenêtre, des poteaux télégraphiques défilent.",
         "sens": ["À voir : la plaine blanche qui défile", "À entendre : le sifflet de la locomotive", "À sentir : la fumée du charbon"],
         "dialogue_intro": {"perso": "passepartout", "nom": "Jean Passepartout", "texte": "Sacrebleu, quel voyage ! Nous avons traversé le Pacifique, et voici l'Amérique en train. Monsieur Fogg veut un journal de bord parfait, avec les vraies distances. Moi, les calculs, ce n'est pas mon fort. Avec la carte et son échelle, vous allez m'aider, n'est-ce pas ?"},
         "dialogue_reussite": {"perso": "passepartout", "nom": "Jean Passepartout", "texte": "Vous êtes des as ! Notez le mot <b>ÉCHELLE</b> : un centimètre sur la carte, des centaines de kilomètres en vrai. Encore l'Atlantique à traverser, et nous voilà à Londres… si nous arrivons à l'heure."}},
        {"num": 5, "titre": "L'observatoire de Greenwich", "decor": "greenwich", "motCle": MOTS[4], "lieu": "L'observatoire royal de Greenwich, près de Londres — samedi 21 décembre 1872, en fin d'après-midi",
         "description": "La salle des horloges de l'observatoire : des pendules alignées, un grand globe, une ligne de laiton au sol qui marque le méridien d'origine et, sur une table, le coffre du carnet de route.",
         "sens": ["À voir : la ligne de laiton du méridien", "À entendre : le tic-tac de dizaines d'horloges", "À sentir : le froid de décembre"],
         "dialogue_intro": {"perso": "mabel", "nom": "Mabel Thorne", "texte": "Bonjour, je suis Mabel, assistante de l'observatoire. Monsieur Fogg est revenu hier soir avec cinq minutes de retard, croit-il, et il pense avoir perdu son pari. Mais sur mon calendrier, nous sommes samedi 21 décembre, et il est à peine cinq heures. Quelque chose cloche dans ses comptes : aidez-moi à comprendre, et vite !"},
         "dialogue_fin": {"perso": "mabel", "nom": "Mabel Thorne", "texte": "Le dernier mot est <b>FUSEAUX</b>. En allant toujours vers l'est, monsieur Fogg a gagné un jour sans s'en apercevoir. Il est encore temps : à vingt heures quarante-cinq, il entrera au Reform Club. Continents, canal, climats, échelle, fuseaux : vous avez fait le tour du monde, voyageurs !"}},
    ]}


# =================================================================== leçons
def L(id, salle, titre, objectifs, cm1, cm2, lexique, frise, document, svg, sources):
    return {"id": id, "salle": salle, "icone": str(salle), "titre": titre, "duree": "4 min", "niveau": "CM1-CM2", "objectifs": objectifs,
            "contenu": {"cm1": cm1 + svg, "cm2": cm2 + svg}, "lexique": [{"mot": m, "def": d} for m, d in lexique],
            "frise": [{"date": d, "evt": e} for d, e in frise], "document": document, "sources": sources}


def doc(titre, contenu, source):
    return {"type": "text", "titre": titre, "contenu": contenu, "source": source}


LECONS = [
    L("planisphere", 1, "Le planisphère : continents et océans",
      ["Nommer et situer les continents et les océans sur un planisphère", "Savoir ce qu'est un planisphère", "CM2 : situer l'équateur et les deux hémisphères"],
      "<h4>La Terre à plat</h4><p>Un <b>planisphère</b> est une carte de <b>toute la Terre</b>, à plat. On y voit les <b>continents</b> (de très grandes terres) et les <b>océans</b> (d'immenses étendues d'eau salée).</p>"
      "<h4>Continents et océans</h4><p>Les continents : l'<b>Afrique</b>, l'<b>Amérique du Nord</b>, l'<b>Amérique du Sud</b>, l'<b>Antarctique</b>, l'<b>Asie</b>, l'<b>Europe</b> et l'<b>Océanie</b>. Les cinq océans : le <b>Pacifique</b> (le plus grand), l'<b>Atlantique</b>, l'<b>Indien</b>, l'<b>Austral</b> et l'<b>Arctique</b>.</p>"
      "<h4>Beaucoup d'eau</h4><p>Les océans couvrent <b>plus de 70 %</b> de la surface de la Terre. L'<b>équateur</b> est une ligne imaginaire qui coupe la Terre en deux.</p>",
      F.html(F.LECON_PLANISPHERE),
      [("planisphère", "carte qui représente toute la Terre à plat"), ("continent", "très grande étendue de terre"), ("océan", "immense étendue d'eau salée"),
       ("équateur", "ligne imaginaire qui partage la Terre en deux moitiés"), ("hémisphère", "chacune des deux moitiés de la Terre, au nord et au sud de l'équateur")],
      [("1522", "Retour du premier tour du monde (expédition de Magellan)"), ("1872", "Le pari de Phileas Fogg, dans le roman de J. Verne")],
      doc("Le programme du voyage", "« De Londres à Suez par le Mont-Cenis et Brindisi, railways et paquebots : 7 jours. De Suez à Bombay, paquebot : 13 jours. […] Total : 80 jours. »", "J. Verne, Le Tour du monde en quatre-vingts jours, chapitre III."),
      C.planisphere_noms(), BO + " ; " + NOAA + "."),
    L("deplacer", 2, "Se déplacer dans le monde : itinéraire, canaux et détroits",
      ["Ordonner les étapes d'un itinéraire sur une carte", "Connaître les points cardinaux", "Comprendre le rôle d'un canal et d'un détroit",
       "CM2 : situer les grands passages maritimes (Suez, Panama, Gibraltar, Malacca)"],
      "<h4>Un itinéraire</h4><p>Un <b>itinéraire</b>, c'est la liste <b>dans l'ordre</b> des lieux où l'on passe. Phileas Fogg va toujours vers l'<b>est</b> : Londres, Suez, Bombay, Calcutta, Hong Kong, Yokohama, San Francisco, New York, Londres.</p>"
      "<h4>Les points cardinaux</h4><p><b>Nord</b>, <b>est</b>, <b>sud</b>, <b>ouest</b>. Sur une carte, le nord est presque toujours <b>en haut</b> et l'est à <b>droite</b>.</p>"
      "<h4>Un raccourci</h4><p>Le <b>canal de Suez</b>, en Égypte, ouvert en <b>1869</b>, relie la mer <b>Méditerranée</b> à la mer <b>Rouge</b>. Grâce à lui, les navires n'ont plus à faire le tour de l'<b>Afrique</b>.</p>",
      F.html(F.LECON_DEPLACER),
      [("itinéraire", "liste ordonnée des lieux par où l'on passe"), ("canal", "passage creusé par les hommes pour relier deux mers"),
       ("détroit", "passage naturel entre deux terres, qui relie deux mers"), ("escale", "arrêt d'un navire ou d'un voyageur au cours d'un voyage"), ("paquebot", "grand navire qui transporte des passagers")],
      [("1869", "Inauguration du canal de Suez (17 novembre)"), ("1914", "Ouverture du canal de Panama")],
      doc("Le canal dans le roman", "Le paquebot Mongolia traverse le canal de Suez, s'arrête à Suez, puis à Aden pour charger du charbon, avant d'arriver à Bombay.", "D'après J. Verne, Le Tour du monde en quatre-vingts jours, chapitres VI à X."),
      C.itineraire(), BO + " ; " + SUEZ + " ; " + VERNE + "."),
    L("climats", 3, "Les climats et les paysages du monde",
      ["Distinguer les grandes zones climatiques", "Associer un paysage à un climat", "Comprendre le rôle de la latitude et de l'altitude",
       "CM2 : calculer la baisse de la température avec l'altitude"],
      "<h4>Trois grandes zones</h4><p>La <b>zone chaude</b>, autour de l'équateur : chaud toute l'année. Les <b>zones tempérées</b> : quatre saisons ; la <b>France</b> s'y trouve. Les <b>zones froides</b>, autour des pôles : froid presque toute l'année.</p>"
      "<h4>Des paysages</h4><p>Le <b>désert</b> du Sahara : chaud et très sec. La <b>forêt</b> d'Amazonie : chaude et humide toute l'année. La <b>campagne anglaise</b> : douce et pluvieuse. Les <b>sommets</b> de l'Himalaya : froids à cause de l'altitude.</p>"
      "<h4>Plus haut, plus froid</h4><p>Quand on <b>monte</b> en montagne, la température <b>baisse</b> : il y a de la neige au sommet, même dans un pays chaud.</p>",
      F.html(F.LECON_CLIMATS),
      [("climat", "temps qu'il fait en moyenne dans un lieu, année après année"), ("latitude", "distance d'un lieu à l'équateur, en degrés"),
       ("altitude", "hauteur au-dessus du niveau de la mer"), ("tropique", "parallèle situé à environ 23° au nord ou au sud de l'équateur"), ("savane", "paysage d'herbes hautes et d'arbres dispersés")],
      [], doc("L'éléphant de Fogg", "Quand la voie ferrée s'arrête près de Kholby, Phileas Fogg achète un éléphant, Kiouni, pour continuer à travers la forêt jusqu'à Allahabad.", "D'après J. Verne, Le Tour du monde en quatre-vingts jours, chapitres XI et XII."),
      C.zones_climat(noms=True), BO + " ; " + METEO + "."),
    L("carte", 4, "Lire une carte : légende, échelle et transports",
      ["Connaître les quatre éléments d'une carte", "Calculer une distance réelle avec l'échelle", "Identifier des moyens de transport d'hier et d'aujourd'hui",
       "CM2 : passer de la distance réelle à la mesure sur la carte"],
      "<h4>Les éléments d'une carte</h4><p>Une carte a un <b>titre</b>, une <b>légende</b> (ce que veulent dire couleurs et symboles), une <b>orientation</b> (la flèche du nord) et une <b>échelle</b>.</p>"
      "<h4>L'échelle</h4><p>Si <b>1 cm</b> sur la carte représente <b>100 km</b>, alors 7 cm représentent 7 × 100 = <b>700 km</b>. On <b>multiplie</b> la mesure par la valeur d'un centimètre.</p>"
      "<h4>Voyager en 1872</h4><p>Fogg prend des <b>trains à vapeur</b>, des <b>paquebots</b>, un <b>traîneau à voile</b> et même un <b>éléphant</b>. L'<b>avion</b> n'existe pas encore.</p>",
      F.html(F.LECON_CARTE),
      [("échelle", "rapport entre une distance sur la carte et la distance réelle"), ("légende", "explication des couleurs et des symboles d'une carte"),
       ("orientation", "indication du nord sur une carte"), ("à vol d'oiseau", "en ligne droite, sans détour"), ("locomotive", "machine qui tire un train")],
      [("1869", "Première voie ferrée qui traverse les États-Unis"), ("1886", "Première automobile à essence"), ("1903", "Premier vol d'un avion à moteur")],
      doc("Tous les moyens de transport", "« paquebots, railways, voitures, yachts, bâtiments de commerce, traîneaux, éléphant, il avait tout employé »", "J. Verne, Le Tour du monde en quatre-vingts jours, chapitre XXXVII."),
      C.elements_carte(), BO + " ; " + RAIL + " ; " + VERNE + "."),
    L("fuseaux", 5, "Méridiens, parallèles et fuseaux horaires",
      ["Situer l'équateur, les pôles et le méridien de Greenwich", "Comprendre pourquoi il n'est pas la même heure partout", "Calculer l'heure dans une autre ville",
       "CM2 : expliquer le jour gagné de Phileas Fogg"],
      "<h4>Des lignes imaginaires</h4><p>L'<b>équateur</b> coupe la Terre entre le nord et le sud. Le <b>méridien de Greenwich</b>, près de Londres, va du <b>pôle Nord</b> au <b>pôle Sud</b>.</p>"
      "<h4>L'heure change</h4><p>La Terre <b>tourne</b> sur elle-même en <b>24 heures</b> : quand il fait jour d'un côté, il fait nuit de l'autre. La Terre est découpée en <b>24 fuseaux horaires</b>. Vers l'<b>est</b>, on <b>ajoute</b> une heure par fuseau. Quand il est midi à Londres en hiver, il est <b>13 h à Paris</b>.</p>"
      "<h4>Le jour gagné</h4><p>En faisant le tour du monde vers l'<b>est</b>, Fogg a <b>gagné un jour</b> : il croyait avoir perdu, mais il est arrivé à temps.</p>",
      F.html(F.LECON_FUSEAUX),
      [("méridien", "demi-cercle imaginaire qui va d'un pôle à l'autre"), ("parallèle", "cercle imaginaire parallèle à l'équateur"),
       ("longitude", "position à l'est ou à l'ouest du méridien de Greenwich"), ("fuseau horaire", "bande de la Terre où l'on a la même heure"), ("pôle", "chacun des deux points autour desquels tourne la Terre")],
      [("1675", "Fondation de l'observatoire royal de Greenwich"), ("1884", "Greenwich devient le méridien de référence du monde")],
      doc("Le jour gagné", "« En effet, en marchant vers l'est, Phileas Fogg allait au-devant du soleil […] ces trois cent soixante degrés, multipliés par quatre minutes, donnent précisément vingt-quatre heures »", "J. Verne, Le Tour du monde en quatre-vingts jours, chapitre XXXVII."),
      C.globe(6, noms=True) + C.fuseaux(["Paris", "Le Caire", "Hong Kong", "Tokyo", "New York", "San Francisco"], chiffres=True), BO + " ; " + RMG + " ; " + HEURES + "."),
]


def main(dest):
    os.makedirs(dest, exist_ok=True)
    meta = {"jeu": "Le Tour du monde en 80 jours", "auteur": "d'après J. Verne · géographie · cycle 3", "niveaux": ["CM1", "CM2"]}
    ecr = lambda n, o: json.dump(o, open(os.path.join(dest, n), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    ecr("enigmes.json", {"metadata": meta, "salles": S})
    ecr("dialogues.json", DIALOGUES)
    ecr("lecons.json", {"lecons": LECONS})
    print("données : 5 escales,", sum(len(s["enigmes"]) for s in S), "énigmes,", len(LECONS), "leçons →", dest)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "data"))
