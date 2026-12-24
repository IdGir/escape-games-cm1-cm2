# -*- coding: utf-8 -*-
"""Génère climat/assets/data/enigmes.json (Mission Climat). Lancer : python gen_enigmes.py <dossier data>
Le Centre Climat, un centre de recherche imaginaire près de Dijon, doit remettre ce soir aux élèves de l'école un rapport :
comment est le climat chez nous, comment il change, comment y répondre. Les pages du rapport sont réparties dans cinq salles ;
les élèves, jeunes climatologues, remontent d'indice en indice. Chaque salle donne un mot-clé, qui est aussi un engagement
du plan d'action de la classe (OBSERVER, MESURER, ÉCONOMISER, PROTÉGER, PLANTER). Personnages inventés.
Ton constructif : faits sourcés et datés, marges d'incertitude, pistes d'action ; pas de catastrophisme, neutralité politique."""
import json, os, sys
from schemas import echelle, climatogramme, DIJON, MARIGNANE, BREST, serre, ELEMENTS

BO = "Programme de sciences et technologie du cycle 3 (arrêté du 5 juin 2026, BO n° 24 du 11 juin 2026, annexe 2), CM2, « La Terre, une planète active » : « Le climat local » ; progression de l'enseignant : année B, période 5"
MF = "Météo-France, fiches climatologiques « Statistiques 1991-2020 » de Dijon-Longvic, Marignane et Brest-Guipavas (éditées le 06/06/2025) ; Météo-France, « De nouvelles normales pour qualifier le climat en France »"
GIEC = "GIEC, sixième rapport d'évaluation (AR6), groupe de travail I, Résumé à l'intention des décideurs et Résumé pour tous (2021)"
MTE = "Ministère de la Transition écologique, « Changement climatique : causes, effets et enjeux » (mise à jour du 31/10/2025) et « Impacts du changement climatique : montagne et glaciers » (mise à jour du 08/07/2026)"
SDES = "SDES, « Chiffres clés du climat : France, Europe et Monde », édition 2026, chapitre « Observations du changement climatique »"
BEAUNE = "T. Labbé et al., « The longest homogeneous series of grape harvest dates, Beaune 1354–2018 », Climate of the Past, 2019 (résultats repris par l'AFP, août 2019)"
ADEME = "ADEME, « Calculer son empreinte carbone » (agirpourlatransition.ademe.fr) : empreinte moyenne d'environ 8,2 t CO2e par Français et par an ; transports, alimentation et logement en tête"
TRACC = "Ministère de la Transition écologique, trajectoire de réchauffement de référence pour l'adaptation au changement climatique (TRACC, décret n° 2026-23 du 23 janvier 2026, JO du 25 janvier 2026) et PNACC-3"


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
    return {"items": [{"txt": t, "rang": i + 1} for i, t in enumerate(items)]}


def assoc(paires):
    return {"paires": [{"g": g, "d": d} for g, d in paires]}


def code(champs):
    """champs : (libelle, valeur) ; un champ fait de lettres ouvre le clavier texte (numerique: false)."""
    out = []
    for l, v in champs:
        c = {"libelle": l, "valeur": v, "longueur": len(v)}
        if not v.isdigit():
            c["numerique"] = False
        out.append(c)
    return {"champs": out}


def intrus(cartes):
    return {"cartes": [{"txt": t, "intrus": i} for t, i in cartes]}


def trous(texte, etiq):
    return {"texte": "<p>" + texte + "</p>", "etiquettes": etiq}


def plan(titre, col, cases, etiq):
    return {"titre": titre, "colonnes": col, "cases": [{"libelle": f"Repère {i + 1}", "reponse": r} for i, r in enumerate(cases)], "etiquettes": etiq}


def carnet(titre, corps):
    return f"<div class='doc-carnet'><b>{titre}</b> {corps}</div>"


def tableau(titre, entetes, lignes):
    th = "".join(f"<th>{h}</th>" for h in entetes)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in lignes)
    return f'<div class="doc-titre"><i>{titre}</i></div><table class="tableau-releves"><tr>{th}</tr>{tr}</table>'


COMPARE_CM1 = tableau("Normales 1991-2020 (Météo-France)", ["", "Dijon", "Marignane (près de Marseille)"],
                      [["janvier", "2,7 °C ; 56,8 mm", "7,7 °C ; 47,1 mm"], ["juillet", "20,8 °C ; 64,9 mm", "25,2 °C ; 10,8 mm"],
                       ["année", "11,4 °C ; 743 mm", "15,9 °C ; 532 mm"]])
COMPARE_CM2 = tableau("Normales 1991-2020 (Météo-France), valeurs arrondies au millimètre pour l'année", ["", "Dijon", "Marignane (près de Marseille)", "Brest"],
                      [["janvier", "2,7 °C ; 56,8 mm", "7,7 °C ; 47,1 mm", "7,1 °C ; 142,6 mm"], ["juillet", "20,8 °C ; 64,9 mm", "25,2 °C ; 10,8 mm", "17,0 °C ; 70,7 mm"],
                       ["décembre", "3,4 °C ; 61,6 mm", "8,4 °C ; 40,9 mm", "7,7 °C ; 154,6 mm"], ["année", "11,4 °C ; 743 mm", "15,9 °C ; 532 mm", "11,7 °C ; 1 230 mm"]])

S = []
# =================================================================== SALLE 1 — Météo ou climat ? (Lucas, technicien de la station météo)
S.append({"num": 1, "titre": "Salle n°1, la station météo — Météo ou climat ?", "enigmes": [
    E("1-1", "Le tableau des messages", "tri",
      {"cm1": "Lucas, le technicien de la station météo du Centre Climat, a reçu des messages. Range chaque carte : parle-t-elle de la météo ou du climat ?" + echelle(),
       "cm2": "Lucas trie les messages arrivés à la station. Range chaque carte dans la bonne colonne : le temps qu'il fait (ou qu'il a fait), ou des moyennes sur de longues années." + echelle()},
      BO + " ; " + MF,
      "La météo décrit le temps qu'il fait à un moment donné (demain, ce matin, cet après-midi, l'hiver dernier). Le climat décrit des moyennes calculées sur au moins trente ans : juillet est en moyenne le mois le plus chaud à Dijon, il y pleut en moyenne tous les mois, et la température moyenne de l'année y est de 11,4 °C (normales 1991-2020). Un seul hiver doux ne dit rien du climat.",
      {"cm1": ["La météo parle d'aujourd'hui ou de demain.", "« En moyenne » : c'est un indice de climat.", "Le climat se calcule sur de longues années."],
       "cm2": ["Une saison, c'est encore la météo.", "Trente ans de mesures : c'est le climat.", "Cherche les mots « en moyenne » et « sur trente ans »."]},
      cm1=tri([("meteo", "La météo (le temps qu'il fait)"), ("climat", "Le climat (sur de longues années)")],
              [("Demain, il pleuvra à Dijon.", "meteo"), ("Ce matin, le thermomètre de l'école indique 3 °C.", "meteo"),
               ("À Dijon, juillet est en moyenne le mois le plus chaud.", "climat"), ("En moyenne, il pleut tous les mois à Dijon.", "climat")]),
      cm2=tri([("meteo", "Météo : le temps qu'il fait ou qu'il a fait"), ("climat", "Climat : des moyennes sur au moins trente ans")],
              [("Cet après-midi, un orage a éclaté au-dessus de l'école.", "meteo"), ("L'hiver dernier a été très doux.", "meteo"), ("Demain matin, il gèlera.", "meteo"),
               ("Sur la période 1991-2020, la température moyenne de l'année à Dijon est de 11,4 °C.", "climat"),
               ("En moyenne, juillet est le mois le plus chaud à Dijon.", "climat"), ("En moyenne, il tombe 743 millimètres de pluie par an à Dijon.", "climat")]),
      lecon="meteo"),
    E("1-2", "Les instruments de la station", "association",
      {"cm1": "Lucas fait visiter la station météo. Relie chaque instrument à ce qu'il mesure.",
       "cm2": "Lucas vérifie les instruments de la station. Relie chaque instrument à ce qu'il mesure."},
      BO + " ; " + MF,
      "Le thermomètre mesure la température (en degrés Celsius), le pluviomètre la quantité de pluie tombée (en millimètres) et l'anémomètre la vitesse du vent. En CM2 : la girouette indique la direction du vent et le baromètre mesure la pression de l'air. Ces mesures, faites chaque jour pendant des dizaines d'années, permettent de calculer le climat.",
      {"cm1": ["Thermo : la chaleur.", "Pluvio : la pluie.", "Anémo : le vent."],
       "cm2": ["La girouette tourne avec le vent.", "Le baromètre : la pression.", "L'anémomètre a des coupelles qui tournent."]},
      cm1=assoc([("le thermomètre", "la température"), ("le pluviomètre", "la quantité de pluie"), ("l'anémomètre", "la vitesse du vent")]),
      cm2=assoc([("le thermomètre", "la température, en degrés Celsius"), ("le pluviomètre", "les précipitations, en millimètres"), ("l'anémomètre", "la vitesse du vent"),
                 ("la girouette", "la direction du vent"), ("le baromètre", "la pression de l'air")]),
      lecon="meteo"),
    E("1-3", "Le registre des normales", "code",
      {"cm1": "Le cadenas du registre de la station s'ouvre avec deux nombres. Lis la note de Lucas, puis écris-les." +
              carnet("Note de Lucas :", "« Pour décrire le climat, Météo-France calcule des moyennes appelées normales. Celles d'aujourd'hui utilisent les mesures de chaque année, de 1991 à 2020, sans en oublier une. »"),
       "cm2": "Le registre de la station est fermé par un cadenas à trois nombres. Lis la note de Lucas, puis calcule." +
              carnet("Note de Lucas :", "« Les normales climatiques d'aujourd'hui utilisent les mesures de chaque année de 1991 à 2020, sans en oublier une. Météo-France recalcule les normales tous les dix ans : la prochaine période commencera et finira dix ans plus tard. »")},
      BO + " ; " + MF,
      "De 1991 à 2020, il y a 30 années (2020 − 1991 + 1 = 30, car on compte la première et la dernière année). En CM2 : les normales sont recalculées tous les dix ans, la prochaine période ira donc de 2001 à 2030. Trente ans, c'est la durée retenue pour décrire un climat.",
      {"cm1": ["Compte la première et la dernière année.", "2020 − 1991, puis ajoute 1.", "La première année est écrite dans la note."],
       "cm2": ["2020 − 1991 + 1.", "Ajoute 10 à chaque année de la période.", "La période garde la même durée : trente ans."]},
      cm1=code([("Nombre d'années de mesures", "30"), ("Première année de la période", "1991")]),
      cm2=code([("Nombre d'années de mesures", "30"), ("Première année de la prochaine période", "2001"), ("Dernière année de la prochaine période", "2030")]),
      lecon="meteo"),
    E("1-4", "Le badge de la station", "qcm",
      "Avant de vous laisser sortir de la station, Lucas vous remet le badge de jeune climatologue… si vous réussissez son questionnaire. Réponds.",
      BO + " ; " + MF,
      "Le climat local est l'ensemble des conditions météorologiques d'une région pendant de nombreuses années. Météo-France calcule les normales sur trente ans. Une semaine très froide ne prouve rien sur le climat : il faut comparer des moyennes sur plusieurs décennies. Les précipitations se mesurent avec un pluviomètre.",
      {"cm2": ["Le climat : de nombreuses années.", "Les normales : trente ans.", "Une semaine, c'est la météo."]},
      commun=qcm([("Qu'est-ce que le climat local ?", ["le temps qu'il fait aujourd'hui", "l'ensemble des conditions météorologiques d'une région pendant de nombreuses années", "la météo de la semaine prochaine", "la température de la classe"], 1, "C'est la définition du programme."),
                  ("Sur combien d'années Météo-France calcule-t-il les normales climatiques ?", ["1 an", "10 ans", "30 ans", "100 ans"], 2, "Période actuelle : 1991-2020."),
                  ("Une semaine très froide en hiver prouve-t-elle que le climat se refroidit ?", ["oui, forcément", "non : il faut comparer des moyennes sur plusieurs décennies", "oui, si le thermomètre est neuf", "non, car il ne fait plus jamais froid"], 1, "Une semaine, c'est la météo."),
                  ("Avec quel instrument mesure-t-on les précipitations ?", ["le pluviomètre", "l'anémomètre", "la girouette", "le thermomètre"], 0, "En millimètres.")]),
      lecon="meteo", cm2_seul=True),
]})

# =================================================================== SALLE 2 — Le climat de chez nous (Margot, agricultrice)
S.append({"num": 2, "titre": "Salle n°2, la ferme de Margot — Le climat de chez nous", "enigmes": [
    E("2-1", "Le climatogramme de la ferme", "qcm",
      {"cm1": "Margot, agricultrice près de Dijon, a affiché dans sa grange le climatogramme de Dijon. Lis-le, puis réponds à ses questions." + climatogramme(DIJON),
       "cm2": "Margot prépare son calendrier de cultures à partir du climatogramme de Dijon. Lis-le avec précision, puis réponds." + climatogramme(DIJON)},
      BO + " ; " + MF,
      "À Dijon (normales 1991-2020), le mois le plus chaud est juillet (20,8 °C) et le plus froid janvier (2,7 °C) ; il pleut tous les mois. En CM2 : le mois le plus pluvieux est novembre (77,6 mm), le plus sec février (42,9 mm) ; l'écart entre juillet et janvier est de 20,8 − 2,7 = 18,1 °C ; il tombe 743,4 mm de précipitations par an.",
      {"cm1": ["Le mois le plus chaud a le point carré le plus haut.", "Le mois le plus froid a le point carré le plus bas.", "Regarde si chaque mois a une barre."],
       "cm2": ["La barre la plus haute : le mois le plus pluvieux.", "La barre la plus basse : le mois le plus sec.", "Soustrais la température de janvier à celle de juillet."]},
      cm1=qcm([("Quel est le mois le plus chaud à Dijon ?", ["janvier", "avril", "juillet", "octobre"], 2, "20,8 °C en moyenne."),
               ("Quel est le mois le plus froid ?", ["janvier", "mars", "juillet", "novembre"], 0, "2,7 °C en moyenne."),
               ("Pleut-il tous les mois à Dijon ?", ["oui, chaque mois a une barre de précipitations", "non, il ne pleut jamais en été", "non, il ne pleut qu'en hiver", "on ne peut pas le savoir"], 0, "Il n'y a pas de saison sèche.")]),
      cm2=qcm([("Quel est le mois le plus pluvieux ?", ["février", "mai", "juillet", "novembre"], 3, "77,6 mm, juste devant mai (76,1 mm)."),
               ("Quel est le mois le plus sec ?", ["février", "juin", "août", "octobre"], 0, "42,9 mm."),
               ("Quel est l'écart de température moyenne entre juillet et janvier ?", ["2,7 °C", "11,4 °C", "18,1 °C", "20,8 °C"], 2, "20,8 − 2,7 = 18,1."),
               ("Combien de précipitations tombe-t-il en moyenne en une année ?", ["11,4 mm", "77,6 mm", "743,4 mm", "1 229,8 mm"], 2, "C'est le total de l'année.")]),
      lecon="cheznous"),
    E("2-2", "Les cartes postales des cousines", "tri",
      {"cm1": "Margot compare son climat avec celui de sa cousine, qui vit près de Marseille. Range chaque carte sous le bon lieu, à l'aide du tableau." + COMPARE_CM1,
       "cm2": "Margot compare le climat de Dijon avec ceux de ses deux cousines, près de Marseille et à Brest. Range chaque carte sous le bon lieu, à l'aide du tableau." + COMPARE_CM2},
      BO + " ; " + MF,
      "Dijon a l'hiver le plus froid (2,7 °C en janvier) et plus de pluie que Marignane (743 mm contre 532 mm) ; Marignane a l'été le plus chaud (25,2 °C en juillet) et un mois de juillet presque sec (10,8 mm). En CM2 : Brest reçoit le plus de pluie (1 230 mm), surtout en décembre (154,6 mm) ; Marignane le moins (532 mm) ; Dijon a le plus grand écart entre janvier et juillet (18,1 °C, contre 17,5 °C à Marignane et 9,9 °C à Brest).",
      {"cm1": ["Compare les températures de janvier.", "Compare les températures de juillet.", "Compare la pluie de l'année."],
       "cm2": ["Brest est au bord de l'océan : beaucoup de pluie.", "Calcule juillet − janvier pour chaque lieu.", "Le moins de pluie : la plus petite valeur de l'année."]},
      cm1=tri([("dijon", "Dijon"), ("marignane", "Marignane (près de Marseille)")],
              [("l'hiver le plus froid : 2,7 °C en janvier", "dijon"), ("l'été le plus chaud : 25,2 °C en juillet", "marignane"),
               ("le plus de pluie dans l'année : 743 mm", "dijon"), ("un mois de juillet presque sec : 10,8 mm", "marignane")]),
      cm2=tri([("dijon", "Dijon"), ("marignane", "Marignane (près de Marseille)"), ("brest", "Brest")],
              [("le mois de janvier le plus froid : 2,7 °C", "dijon"), ("le plus grand écart entre janvier et juillet : 18,1 °C", "dijon"),
               ("le mois de juillet le plus chaud : 25,2 °C", "marignane"), ("le moins de pluie dans l'année : 532 mm", "marignane"),
               ("le plus de pluie dans l'année : 1 230 mm", "brest"), ("le mois le plus pluvieux est décembre : 154,6 mm", "brest")]),
      lecon="cheznous"),
    E("2-3", "Le pluviomètre de Margot", "code",
      {"cm1": "Le coffre à semences de Margot s'ouvre avec la différence de pluie entre deux lieux. Calcule, avec les valeurs de l'année arrondies au millimètre." +
              carnet("Précipitations moyennes par an (Météo-France, 1991-2020) :", "Dijon : 743 mm. Marignane : 532 mm."),
       "cm2": "Le coffre à semences de Margot a deux molettes. Calcule les différences de pluie, avec les valeurs de l'année arrondies au millimètre." +
              carnet("Précipitations moyennes par an (Météo-France, 1991-2020) :", "Dijon : 743 mm. Marignane : 532 mm. Brest : 1 230 mm.")},
      BO + " ; " + MF,
      "Il tombe en moyenne 743 − 532 = 211 mm de pluie de plus par an à Dijon qu'à Marignane. En CM2 : il en tombe 1 230 − 743 = 487 mm de plus à Brest qu'à Dijon. On compare des valeurs calculées sur la même période (1991-2020), sinon la comparaison n'aurait pas de sens.",
      {"cm1": ["Pose la soustraction : 743 − 532.", "Le résultat est entre 200 et 220.", "Vérifie : résultat + 532 = 743."],
       "cm2": ["Première molette : 743 − 532.", "Seconde molette : 1 230 − 743.", "Vérifie chaque résultat par une addition."]},
      cm1=code([("Dijon − Marignane (mm)", "211")]),
      cm2=code([("Dijon − Marignane (mm)", "211"), ("Brest − Dijon (mm)", "487")]),
      lecon="cheznous"),
    E("2-4", "Le carnet des comparaisons", "vraifaux",
      "Margot a noté des conclusions dans son carnet, mais certaines sont fausses. Pour chaque phrase, choisis vrai ou faux, à l'aide du tableau." + COMPARE_CM2,
      BO + " ; " + MF,
      "À Brest, il pleut plus en hiver qu'en été (154,6 mm en décembre, 70,7 mm en juillet). À Marignane, l'été est la saison la plus sèche (10,8 mm en juillet). Les trois climats sont calculés sur la même période, 1991-2020. On ne compare pas deux climats avec une seule journée de météo. À Dijon, il pleut aussi en été (64,9 mm en juillet).",
      {"cm2": ["Compare décembre et juillet à Brest.", "Une journée, c'est la météo.", "Regarde la pluie de juillet à Dijon."]},
      commun=vf([("À Brest, il pleut plus en hiver qu'en été.", True, "154,6 mm en décembre contre 70,7 mm en juillet."),
                 ("À Marignane, l'été est la saison la plus sèche.", True, "10,8 mm en juillet."),
                 ("Pour comparer deux climats, il suffit de comparer une journée à Dijon et une journée à Brest.", False, "Il faut comparer des moyennes sur trente ans."),
                 ("Les trois climats du tableau sont calculés sur la même période, 1991-2020.", True, "C'est ce qui permet de les comparer."),
                 ("À Dijon, il ne pleut jamais en été.", False, "64,9 mm en moyenne en juillet.")]),
      lecon="cheznous", cm2_seul=True),
]})

# =================================================================== SALLE 3 — L'effet de serre (Samir, physicien de l'atmosphère)
S.append({"num": 3, "titre": "Salle n°3, le laboratoire de l'atmosphère — L'effet de serre", "enigmes": [
    E("3-1", "Le schéma de l'effet de serre", "plan",
      {"cm1": "Samir, physicien de l'atmosphère, a dessiné l'effet de serre au tableau, mais les étiquettes sont tombées. Place chaque nom sur son repère : clique sur une étiquette, puis sur la case du repère." + serre(4),
       "cm2": "Samir vous confie son schéma de l'effet de serre. Place chaque nom sur son repère. Attention : il y a des étiquettes en trop." + serre(5)},
      BO + " ; " + GIEC + " ; " + MTE,
      "Repère 1 : le Soleil. Repère 2 : les gaz à effet de serre de l'atmosphère. Repère 3 : le sol et les océans, qui chauffent. Repère 4 : la chaleur renvoyée vers le sol par ces gaz. En CM2, repère 5 : la chaleur qui s'échappe vers l'espace. La Lune et le trou de la couche d'ozone ne jouent aucun rôle dans l'effet de serre.",
      {"cm1": ["Le Soleil est le disque jaune.", "Les gaz forment la couche du milieu.", "La chaleur renvoyée redescend vers le sol."],
       "cm2": ["Traits pleins : la lumière ; tirets : la chaleur.", "Une partie de la chaleur part vers le haut de l'image.", "L'ozone et la Lune sont en trop."]},
      cm1=plan("L'effet de serre", 2, ELEMENTS[:4], ELEMENTS[:4]),
      cm2=plan("L'effet de serre", 2, ELEMENTS, ELEMENTS + ["la Lune", "le trou de la couche d'ozone"]),
      lecon="serre"),
    E("3-2", "Les affirmations du tableau", "vraifaux",
      {"cm1": "Des visiteurs ont écrit des phrases sur l'effet de serre au tableau de Samir. Pour chaque phrase, choisis vrai ou faux.",
       "cm2": "Samir veut corriger les idées fausses de ses visiteurs. Pour chaque phrase, choisis vrai ou faux."},
      BO + " ; " + GIEC + " ; " + MTE,
      "L'effet de serre est naturel et utile : sans lui, la Terre serait beaucoup plus froide (environ −18 °C en moyenne au lieu d'environ 14 °C). Brûler du pétrole rejette du dioxyde de carbone. En CM2 : le dioxyde de carbone, le méthane et la vapeur d'eau sont des gaz à effet de serre ; le trou de la couche d'ozone est un autre problème, qui ne cause pas l'effet de serre ; le GIEC conclut que les activités humaines ont réchauffé le climat.",
      {"cm1": ["L'effet de serre existe sans les humains.", "Sans lui, il ferait très froid.", "Brûler rejette des gaz."],
       "cm2": ["−18 °C : sans effet de serre.", "La vapeur d'eau est aussi un gaz à effet de serre.", "L'ozone, c'est une autre question."]},
      cm1=vf([("L'effet de serre est un phénomène naturel.", True, "Il existait bien avant les humains."),
              ("Sans effet de serre, la Terre serait beaucoup plus froide.", True, "Environ −18 °C en moyenne."),
              ("Brûler du pétrole ne rejette aucun gaz.", False, "Cela rejette du dioxyde de carbone.")]),
      cm2=vf([("Sans effet de serre, la température moyenne de la Terre serait d'environ −18 °C.", True, "Au lieu d'environ 14 °C."),
              ("Le dioxyde de carbone et le méthane sont des gaz à effet de serre.", True, "Comme la vapeur d'eau et le protoxyde d'azote."),
              ("L'effet de serre est causé par le trou dans la couche d'ozone.", False, "Ce sont deux phénomènes différents."),
              ("Les scientifiques du GIEC concluent que les activités humaines ont réchauffé le climat.", True, "« Sans équivoque » (2021)."),
              ("La vapeur d'eau n'est pas un gaz à effet de serre.", False, "C'est même le principal gaz de l'effet de serre naturel.")]),
      lecon="serre"),
    E("3-3", "La note de Samir", "trous",
      {"cm1": "La note de Samir a été mouillée et des mots ont disparu. Complète-la avec les bonnes étiquettes.",
       "cm2": "Samir a rédigé l'explication pour le rapport, mais des mots manquent. Complète-la."},
      BO + " ; " + GIEC + " ; " + MTE,
      "Le Soleil chauffe la Terre ; des gaz de l'atmosphère retiennent une partie de la chaleur : c'est l'effet de serre ; en brûlant du pétrole, les humains rejettent du dioxyde de carbone. En CM2 : le dioxyde de carbone et le méthane retiennent une partie de la chaleur renvoyée par la Terre ; les activités humaines renforcent cet effet (combustion du charbon, du pétrole et du gaz, déforestation, élevage).",
      {"cm1": ["Qui chauffe la Terre ?", "Le nom vient des serres des jardiniers.", "Les voitures brûlent ce carburant."],
       "cm2": ["Deux gaz : l'un se note CO2, l'autre vient aussi de l'élevage.", "Les activités humaines rendent l'effet plus fort.", "Couper les forêts : la déforestation."]},
      cm1=trous("Le [[Soleil]] chauffe la Terre. Des [[gaz]] de l'atmosphère retiennent une partie de la chaleur : c'est l'effet de [[serre]]. En brûlant du [[pétrole]], les humains rejettent du dioxyde de carbone.",
                ["Soleil", "gaz", "serre", "pétrole", "Lune", "froid", "sable"]),
      cm2=trous("Certains gaz de l'atmosphère, comme le [[dioxyde de carbone]] et le [[méthane]], retiennent une partie de la [[chaleur]] renvoyée par la Terre. Les activités humaines [[renforcent]] cet effet : la combustion du charbon, du pétrole et du gaz, la [[déforestation]] et l'élevage rejettent ces gaz.",
                ["dioxyde de carbone", "méthane", "chaleur", "renforcent", "déforestation", "oxygène", "diminuent", "lumière"]),
      lecon="serre"),
    E("3-4", "D'où viennent les gaz ?", "association",
      "Samir termine son rapport : il relie chaque activité au gaz à effet de serre qu'elle rejette surtout. Relie chaque activité à son gaz.",
      BO + " ; " + MTE,
      "Rouler en voiture à essence rejette du dioxyde de carbone (combustion du pétrole). L'élevage des vaches produit du méthane. Les engrais azotés produisent du protoxyde d'azote. L'eau des océans qui s'évapore donne de la vapeur d'eau, un gaz à effet de serre naturel.",
      {"cm2": ["L'essence vient du pétrole.", "Les vaches : le méthane.", "Les engrais azotés : le protoxyde d'azote."]},
      commun=assoc([("rouler en voiture à essence", "du dioxyde de carbone"), ("élever des vaches", "du méthane"),
                     ("épandre des engrais azotés", "du protoxyde d'azote"), ("l'eau des océans qui s'évapore", "de la vapeur d'eau")]),
      lecon="serre", cm2_seul=True),
]})

# =================================================================== SALLE 4 — Quelques conséquences (Chloé, écologue)
S.append({"num": 4, "titre": "Salle n°4, la salle des observations — Quelques conséquences", "enigmes": [
    E("4-1", "La fiche qui se trompe", "intrus",
      {"cm1": "Chloé, écologue du Centre Climat, a préparé quatre fiches d'observation, mais l'une d'elles est fausse. Trouve l'intrus.",
       "cm2": "Chloé relit les fiches d'observation du rapport. Une seule est fausse : trouve l'intrus."},
      BO + " ; " + SDES + " ; " + GIEC + " ; " + MTE,
      "Il fait plus chaud en France qu'au début du XXe siècle, les glaciers fondent et le niveau de la mer monte. L'intrus dit que les glaciers des Alpes grossissent : c'est faux, ils perdent de la glace. En CM2 : le record de Dijon (39,5 °C) date du 24 juillet 2019, les vendanges de Beaune ont lieu plus tôt, la mer a monté d'environ 20 cm entre 1901 et 2018 ; l'intrus confond météo et climat : un hiver avec de la neige ne prouve pas que le climat ne se réchauffe pas.",
      {"cm1": ["Trois fiches parlent de réchauffement.", "La glace fond quand il fait plus chaud.", "Cherche la fiche qui dit le contraire."],
       "cm2": ["Un hiver, c'est la météo.", "Le climat se juge sur trente ans.", "Les quatre autres fiches sont sourcées."]},
      cm1=intrus([("En France, il fait plus chaud qu'au début du XXe siècle.", False), ("Les glaciers des montagnes fondent.", False),
                  ("Le niveau de la mer monte.", False), ("Les glaciers des Alpes grossissent chaque année.", True)]),
      cm2=intrus([("Le record de chaleur de Dijon, 39,5 °C, date du 24 juillet 2019.", False), ("À Beaune, les vendanges ont lieu plus tôt qu'autrefois.", False),
                  ("Le niveau moyen des mers a monté d'environ 20 cm entre 1901 et 2018.", False), ("Les sécheresses peuvent devenir plus sévères.", False),
                  ("Puisqu'il a neigé cet hiver, le climat ne se réchauffe pas.", True)]),
      lecon="consequences"),
    E("4-2", "La chaîne des conséquences", "ordre",
      {"cm1": "Chloé explique pourquoi le niveau de la mer monte, mais ses cartes sont mélangées. Remets-les dans l'ordre, de la cause à la conséquence.",
       "cm2": "Chloé reconstitue la chaîne qui va de nos activités à la hausse du niveau des mers. Remets les étapes dans l'ordre."},
      BO + " ; " + GIEC + " ; " + MTE,
      "Il fait plus chaud, la glace des glaciers fond, l'eau de fonte rejoint les rivières puis la mer, le niveau de la mer monte. En CM2 : on brûle du charbon, du pétrole et du gaz ; il y a plus de dioxyde de carbone dans l'air ; l'effet de serre est renforcé et la Terre se réchauffe ; la glace fond et l'eau de mer se dilate en se réchauffant ; le niveau moyen des mers monte (environ 20 cm entre 1901 et 2018).",
      {"cm1": ["Tout commence par la chaleur.", "La glace fond avant que l'eau n'arrive à la mer.", "La mer monte en dernier."],
       "cm2": ["La cause : ce que l'on brûle.", "Le gaz s'accumule avant que la Terre ne chauffe.", "La mer monte à la fin."]},
      cm1=ordre(["il fait plus chaud", "la glace des glaciers fond", "l'eau de fonte rejoint les rivières puis la mer", "le niveau de la mer monte"]),
      cm2=ordre(["on brûle du charbon, du pétrole et du gaz", "il y a plus de dioxyde de carbone dans l'air", "l'effet de serre est renforcé et la Terre se réchauffe",
                 "la glace fond et l'eau de mer se dilate", "le niveau moyen des mers monte"]),
      lecon="consequences"),
    E("4-3", "Le registre des vendanges", "code",
      {"cm1": "Chloé a retrouvé le registre des vendanges de Beaune, en Bourgogne. Lis-le, puis calcule le jour où commencent en moyenne les vendanges depuis 1988." +
              carnet("Registre de Beaune :", "« De 1354 à 1987, les vendanges commençaient en moyenne le 28 septembre. Depuis 1988, elles commencent en moyenne 13 jours plus tôt. »"),
       "cm2": "Chloé étudie le registre des vendanges de Beaune, l'un des plus longs du monde. Lis-le, puis calcule." +
              carnet("Registre de Beaune :", "« De 1354 à 1987, les vendanges commençaient en moyenne le 28 septembre. Pendant la période de réchauffement rapide, de 1988 à 2018, elles ont commencé en moyenne 13 jours plus tôt. »")},
      BO + " ; " + BEAUNE,
      "Depuis 1988, les vendanges de Beaune commencent en moyenne vers le 28 − 13 = 15 septembre. En CM2 : la période de réchauffement rapide va de 1988 à 2018, soit 2018 − 1988 + 1 = 31 années de vendanges. Le raisin mûrit plus tôt quand il fait plus chaud : c'est une conséquence du changement climatique sur le vivant, tout près de chez nous.",
      {"cm1": ["Pars du 28 septembre.", "Recule de 13 jours.", "28 − 13."],
       "cm2": ["28 − 13 pour la première molette.", "Compte la première et la dernière année.", "2018 − 1988, puis ajoute 1."]},
      cm1=code([("Jour de septembre", "15")]),
      cm2=code([("Jour de septembre depuis 1988", "15"), ("Années de 1988 à 2018", "31")]),
      lecon="consequences"),
    E("4-4", "L'eau ou le vivant ?", "tri",
      "Chloé classe les observations du rapport en deux familles. Range chaque carte dans la bonne colonne.",
      BO + " ; " + MTE + " ; " + BEAUNE,
      "Sur l'eau et la glace : les glaciers fondent et reculent, le niveau des mers monte, les sécheresses deviennent plus sévères. Sur le vivant : les vendanges ont lieu plus tôt, certaines plantes fleurissent plus tôt, certains oiseaux migrent à d'autres dates.",
      {"cm2": ["La glace, la mer, les rivières : l'eau.", "Le raisin et les fleurs sont vivants.", "Les oiseaux migrateurs : le vivant."]},
      commun=tri([("eau", "Sur l'eau et la glace"), ("vivant", "Sur le vivant")],
                 [("les glaciers fondent et reculent", "eau"), ("le niveau des mers monte", "eau"), ("les sécheresses deviennent plus sévères", "eau"),
                  ("les vendanges ont lieu plus tôt", "vivant"), ("certaines plantes fleurissent plus tôt", "vivant"), ("certains oiseaux migrent à d'autres dates", "vivant")]),
      lecon="consequences", cm2_seul=True),
]})

# =================================================================== SALLE 5 — Atténuer ou s'adapter (Léna, élève de CM2)
S.append({"num": 5, "titre": "Salle n°5, la salle du plan d'action — Atténuer ou s'adapter", "enigmes": [
    E("5-1", "Atténuer ou s'adapter ?", "tri",
      {"cm1": "Léna, élève de CM2 de l'école, a mené un projet sur le climat. Elle a écrit des idées d'actions. Range chaque carte : réduit-elle les gaz à effet de serre (atténuer), ou aide-t-elle à vivre avec un climat plus chaud (s'adapter) ?",
       "cm2": "Léna prépare le plan d'action de l'école. Range chaque action : atténuer (agir sur la cause) ou s'adapter (agir sur les conséquences)."},
      BO + " ; " + ADEME + " ; " + TRACC,
      "Venir à pied ou à vélo et éteindre la lumière réduisent les émissions : c'est atténuer. Planter des arbres pour faire de l'ombre et récupérer l'eau de pluie aident à vivre avec la chaleur et les sécheresses : c'est s'adapter. En CM2 : manger de saison et réparer un objet, c'est atténuer ; choisir des cultures plus résistantes à la sécheresse, c'est s'adapter. Un arbre peut faire les deux : il fait de l'ombre et il absorbe du dioxyde de carbone en grandissant.",
      {"cm1": ["Atténuer : moins de gaz rejetés.", "S'adapter : se protéger de la chaleur ou du manque d'eau.", "L'ombre des arbres protège de la chaleur."],
       "cm2": ["Agir sur la cause : les émissions.", "Agir sur les conséquences : chaleur, sécheresse.", "Les cultures résistantes : une adaptation."]},
      cm1=tri([("attenuer", "Atténuer"), ("adapter", "S'adapter")],
              [("venir à l'école à pied ou à vélo", "attenuer"), ("éteindre la lumière en sortant", "attenuer"),
               ("planter des arbres pour faire de l'ombre dans la cour", "adapter"), ("récupérer l'eau de pluie pour arroser", "adapter")]),
      cm2=tri([("attenuer", "Atténuer : agir sur la cause"), ("adapter", "S'adapter : agir sur les conséquences")],
              [("venir à l'école à pied ou à vélo", "attenuer"), ("manger des fruits et des légumes de saison", "attenuer"), ("réparer un objet au lieu de le remplacer", "attenuer"),
               ("planter des arbres pour faire de l'ombre dans la cour", "adapter"), ("récupérer l'eau de pluie pour arroser le potager", "adapter"),
               ("choisir des cultures qui résistent mieux à la sécheresse", "adapter")]),
      lecon="agir"),
    E("5-2", "Les gestes de la classe", "association",
      {"cm1": "Léna a trouvé, sur le site de l'ADEME, les grands postes de notre empreinte carbone. Relie chaque poste à un geste possible.",
       "cm2": "Léna présente les postes de l'empreinte carbone (ADEME). Relie chaque poste au geste qui le réduit."},
      BO + " ; " + ADEME,
      "Transports : venir à l'école à pied ou à vélo. Alimentation : ne pas gaspiller, finir son assiette. Logement : baisser un peu le chauffage. En CM2 : objets et équipements : réparer au lieu de racheter. Selon l'ADEME, les transports, l'alimentation et le logement pèsent le plus dans l'empreinte carbone d'un Français (environ 8,2 tonnes de CO2e par an en moyenne).",
      {"cm1": ["Les transports : se déplacer.", "L'alimentation : ce que l'on mange.", "Le logement : la maison."],
       "cm2": ["Se déplacer : transports.", "Chauffer la maison : logement.", "Réparer : les objets."]},
      cm1=assoc([("les transports", "venir à l'école à pied ou à vélo"), ("l'alimentation", "ne pas gaspiller la nourriture"), ("le logement", "baisser un peu le chauffage")]),
      cm2=assoc([("les transports", "prendre le bus ou le vélo plutôt que la voiture"), ("l'alimentation", "manger de saison et ne pas gaspiller"),
                 ("le logement", "baisser un peu le chauffage et bien isoler"), ("les objets", "réparer un objet au lieu d'en racheter un neuf")]),
      lecon="agir"),
    E("5-3", "Le code du plan d'action", "code",
      {"cm1": "Le rapport du Centre Climat est enfermé dans une boîte à code : écris la première lettre de chacun des cinq mots-clés gagnés, dans l'ordre des salles. Ouvre ta fiche de mission si besoin.",
       "cm2": "La boîte du rapport a deux serrures : écris la première lettre de chacun des cinq mots-clés gagnés, dans l'ordre des salles, puis le nombre total de lettres des cinq mots."},
      BO + " ; " + ADEME,
      "Les cinq mots-clés sont OBSERVER, MESURER, ÉCONOMISER, PROTÉGER et PLANTER. Premières lettres : OMEPP. En CM2 : 8 + 7 + 10 + 8 + 7 = 40 lettres. Ce sont les cinq engagements du plan d'action de la classe.",
      {"cm1": ["Salle 1 : regarder le ciel avec attention.", "Salle 2 : on le fait avec des instruments.", "Les mots sont sur ta fiche de mission."],
       "cm2": ["Les mots : OBSERVER, MESURER, ÉCONOMISER, PROTÉGER, PLANTER.", "Écris sans accent.", "Compte les lettres de chaque mot, puis additionne."]},
      cm1=code([("Premières lettres", "OMEPP")]),
      cm2=code([("Premières lettres", "OMEPP"), ("Nombre total de lettres", "40")]),
      lecon="agir"),
    E("5-4", "Le dernier contrôle du rapport", "qcm",
      "Avant de signer le rapport, Léna vérifie que tout le monde a compris. Réponds à ses questions.",
      BO + " ; " + ADEME + " ; " + TRACC,
      "Atténuer, c'est réduire les émissions de gaz à effet de serre. Selon l'ADEME, les transports, l'alimentation et le logement pèsent le plus dans l'empreinte carbone. La France prépare son adaptation à un réchauffement de référence de 4 °C en 2100 en métropole (TRACC). Végétaliser une cour d'école fait de l'ombre et la rafraîchit pendant les fortes chaleurs.",
      {"cm2": ["Atténuer : la cause.", "Trois postes : se déplacer, manger, se loger.", "La trajectoire de référence : 4 °C en 2100."]},
      commun=qcm([("Que veut dire « atténuer » le changement climatique ?", ["réduire les émissions de gaz à effet de serre", "se préparer aux canicules", "arrêter de mesurer la température", "déplacer les villes"], 0, "C'est agir sur la cause."),
                  ("Selon l'ADEME, quels postes pèsent le plus dans l'empreinte carbone d'un Français ?", ["les jouets et les livres", "les transports, l'alimentation et le logement", "l'eau du robinet", "les cahiers de l'école"], 1, "Environ 8,2 tonnes de CO2e par personne et par an."),
                  ("À quel réchauffement la France métropolitaine prépare-t-elle son adaptation pour 2100 ?", ["1 °C", "2 °C", "4 °C", "10 °C"], 2, "C'est la trajectoire de référence (TRACC)."),
                  ("Pourquoi végétaliser une cour d'école ?", ["pour avoir plus de bruit", "pour faire de l'ombre et rafraîchir la cour pendant les fortes chaleurs", "pour que les arbres mesurent la pluie", "pour supprimer la récréation"], 1, "C'est une adaptation.")]),
      lecon="agir", cm2_seul=True),
]})


def main(dest):
    meta = {"jeu": "Mission Climat", "version": 1,
            "differenciation": "CM1 : 3 énigmes par salle (15 au total). CM2 : 4 énigmes par salle (20 au total). Le champ \"niveaux\" limite une énigme à un niveau ; les blocs \"cm1\" / \"cm2\" / \"commun\" portent les données. Repères en CM1 (mois le plus chaud, plus froid, deux lieux comparés) ; valeurs et dates exactes en CM2 (normales 1991-2020, trois lieux, gaz à effet de serre nommés, 1901-2018, 1988, 2019, TRACC).",
            "types": sorted({e["type"] for s in S for e in s["enigmes"]}),
            "sources": " ; ".join([BO, MF, GIEC, MTE, SDES, BEAUNE, ADEME, TRACC]) + ". Détail et dates de vérification : README.md et A-VERIFIER.md.",
            "vigilance": "Ton constructif : des faits sourcés et datés, des marges d'incertitude, des pistes d'action ; pas de catastrophisme. Météo, climat et changement climatique sont distingués. Les mécanismes de l'effet de serre ne sont qu'approchés (le programme les renvoie au cycle 4). Neutralité sur les débats politiques. Personnages inventés.",
            "media": "Chaque énigme accepte un bloc \"media\" : {\"base\":\"e2-1\",\"legende\":\"…\",\"source\":\"…\"}. Les climatogrammes (données Météo-France), le schéma de l'effet de serre et l'échelle de temps sont dessinés en SVG par script : ne jamais les remplacer par des images générées par IA."}
    json.dump({"metadata": meta, "salles": S}, open(os.path.join(dest, "enigmes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
