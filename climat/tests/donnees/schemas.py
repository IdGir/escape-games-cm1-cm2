# -*- coding: utf-8 -*-
"""Schémas SVG du jeu « Mission Climat », tracés par script (jamais par IA) : échelle de temps météo / climat,
climatogrammes (données Météo-France 1991-2020), effet de serre avec repères numérotés pour l'énigme « plan »,
chaîne des conséquences, deux façons d'agir. Aucune information n'est portée par la seule couleur
(barres et courbe distinguées par leur forme, étiquettes et numéros)."""
import math

POLICE = "font-family='Atkinson Hyperlegible,Arial,sans-serif'"
STYLE = "style='max-width:100%;height:auto;display:block;margin:10px auto'"
FOND, ENCRE, BLEU, VERT, ORANGE, GRIS = "#eef5f3", "#1d2a30", "#2f6f9f", "#2f6b4a", "#c8641e", "#6b777c"

MOIS = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
MOIS_LONGS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]

# Normales 1991-2020, fiches climatologiques Météo-France (éditées le 06/06/2025) : température moyenne (°C), précipitations (mm).
DIJON = {"nom": "Dijon-Longvic (Côte-d'Or)", "court": "Dijon",
         "t": [2.7, 3.8, 7.5, 10.7, 14.6, 18.5, 20.8, 20.4, 16.4, 11.8, 6.5, 3.4], "tan": 11.4,
         "p": [56.8, 42.9, 48.2, 57.5, 76.1, 65.8, 64.9, 62.0, 56.4, 73.6, 77.6, 61.6], "pan": 743.4}
MARIGNANE = {"nom": "Marignane, près de Marseille (Bouches-du-Rhône)", "court": "Marignane",
             "t": [7.7, 8.3, 11.4, 14.3, 18.4, 22.5, 25.2, 24.9, 20.9, 17.0, 11.7, 8.4], "tan": 15.9,
             "p": [47.1, 29.8, 29.5, 51.6, 37.7, 27.9, 10.8, 25.8, 82.0, 73.3, 75.9, 40.9], "pan": 532.3}
BREST = {"nom": "Brest-Guipavas (Finistère)", "court": "Brest",
         "t": [7.1, 7.1, 8.6, 10.1, 12.8, 15.3, 17.0, 17.1, 15.4, 12.8, 9.8, 7.7], "tan": 11.7,
         "p": [142.6, 118.7, 82.2, 91.8, 74.6, 64.6, 70.7, 75.3, 78.6, 129.4, 146.7, 154.6], "pan": 1229.8}


def virg(x):
    """Nombre au format français (virgule décimale)."""
    return (f"{x:.1f}" if isinstance(x, float) else str(x)).replace(".", ",")


def repere(x, y, n, couleur=BLEU):
    return (f"<circle cx='{x}' cy='{y}' r='14' fill='{couleur}' stroke='#fff' stroke-width='2'/>"
            f"<text x='{x}' y='{y + 5}' text-anchor='middle' font-size='14' font-weight='700' fill='#fff' {POLICE}>{n}</text>")


def txt(x, y, s, taille=12, coul=ENCRE, gras=False, ancre="middle"):
    return (f"<text x='{x}' y='{y}' text-anchor='{ancre}' font-size='{taille}'" + (" font-weight='700'" if gras else "")
            + f" fill='{coul}' {POLICE}>{s}</text>")


def cadre(titre, h=360, w=640):
    return [f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' role='img' aria-label=\"{titre}\" {STYLE}>",
            f"<rect width='{w}' height='{h}' rx='12' fill='{FOND}'/>", txt(w / 2, 24, titre, 15, gras=True)]


def fleche(x1, y1, x2, y2, coul=ENCRE, ep=3, tirets=""):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 11 * math.cos(a - 0.4), y2 - 11 * math.sin(a - 0.4))
    p2 = (x2 - 11 * math.cos(a + 0.4), y2 - 11 * math.sin(a + 0.4))
    d = f" stroke-dasharray='{tirets}'" if tirets else ""
    return (f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{coul}' stroke-width='{ep}'{d}/>"
            f"<polygon points='{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}' fill='{coul}'/>")


# ------------------------------------------------------------------ échelle de temps (salle 1)
def echelle(titre="Météo ou climat : une question de durée"):
    o = cadre(titre, 230, 680)
    o.append(fleche(40, 120, 650, 120, ENCRE, 4))
    for x, haut, bas in ((80, "quelques heures", "la météo"), (200, "quelques jours", "la météo"), (330, "une saison", "un été, un hiver"),
                         (450, "une année", "un an de mesures"), (590, "30 ans et plus", "le climat")):
        o.append(f"<line x1='{x}' y1='108' x2='{x}' y2='132' stroke='{ENCRE}' stroke-width='3'/>")
        o.append(txt(x, 96, haut, 12, gras=True))
        o.append(txt(x, 156, bas, 12, GRIS))
    o.append(f"<rect x='30' y='172' width='240' height='34' rx='8' fill='#fff' stroke='{BLEU}' stroke-width='2'/>")
    o.append(txt(150, 194, "MÉTÉO : le temps qu'il fait", 12, BLEU, True))
    o.append(f"<rect x='410' y='172' width='240' height='34' rx='8' fill='#fff' stroke='{VERT}' stroke-width='2' stroke-dasharray='6 3'/>")
    o.append(txt(530, 194, "CLIMAT : moyennes sur 30 ans", 12, VERT, True))
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------ climatogramme (salles 1 et 2)
def climatogramme(lieu, titre=None, valeurs=True, pmax=160, tmax=30):
    """Barres (précipitations, échelle de droite) et courbe à points carrés (température, échelle de gauche).
    valeurs=True : les valeurs sont écrites sous le graphique (tableau), pour une lecture sans ambiguïté."""
    titre = titre or f"Climatogramme de {lieu['nom']} — normales 1991-2020 (Météo-France)"
    h = 400 if valeurs else 330
    o = cadre(titre, h, 680)
    x0, y0, lg, ht = 70, 280, 540, 220          # origine du graphique, largeur, hauteur
    pas = lg / 12
    # graduations
    for k in range(0, tmax + 1, 5):
        y = y0 - k / tmax * ht
        o.append(f"<line x1='{x0}' y1='{y:.1f}' x2='{x0 + lg}' y2='{y:.1f}' stroke='#c9d6d2' stroke-width='1'/>")
        o.append(txt(x0 - 8, y + 4, f"{k}", 11, ORANGE, ancre="end"))
        o.append(txt(x0 + lg + 8, y + 4, f"{int(k / tmax * pmax)}", 11, BLEU, ancre="start"))
    o.append(txt(x0 - 30, 50, "°C", 12, ORANGE, True))
    o.append(txt(x0 + lg + 30, 50, "mm", 12, BLEU, True))
    for i in range(12):
        hb = lieu["p"][i] / pmax * ht
        x = x0 + i * pas + 8
        o.append(f"<rect x='{x:.1f}' y='{y0 - hb:.1f}' width='{pas - 16:.1f}' height='{hb:.1f}' fill='#9cc3e0' stroke='{BLEU}' stroke-width='1.5'/>")
        o.append(txt(x0 + i * pas + pas / 2, y0 + 18, MOIS[i], 12, gras=True))
    pts = [(x0 + i * pas + pas / 2, y0 - lieu["t"][i] / tmax * ht) for i in range(12)]
    o.append("<polyline points='" + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f"' fill='none' stroke='{ORANGE}' stroke-width='3'/>")
    for x, y in pts:
        o.append(f"<rect x='{x - 5:.1f}' y='{y - 5:.1f}' width='10' height='10' fill='#fff' stroke='{ORANGE}' stroke-width='2.5'/>")
    o.append(f"<line x1='{x0}' y1='{y0}' x2='{x0 + lg}' y2='{y0}' stroke='{ENCRE}' stroke-width='2'/>")
    # légende par la forme
    o.append(f"<rect x='{x0}' y='{y0 + 28}' width='18' height='12' fill='#9cc3e0' stroke='{BLEU}'/>")
    o.append(txt(x0 + 24, y0 + 39, "barres : précipitations moyennes (mm)", 11, ancre="start"))
    o.append(f"<rect x='{x0 + 300}' y='{y0 + 29}' width='10' height='10' fill='#fff' stroke='{ORANGE}' stroke-width='2.5'/>")
    o.append(txt(x0 + 318, y0 + 39, "courbe à points carrés : température moyenne (°C)", 11, ancre="start"))
    if valeurs:
        y = y0 + 64
        o.append(txt(x0 - 8, y, "°C", 11, gras=True, ancre="end"))
        o.append(txt(x0 - 8, y + 20, "mm", 11, gras=True, ancre="end"))
        for i in range(12):
            xc = x0 + i * pas + pas / 2
            o.append(txt(xc, y, virg(lieu["t"][i]), 10.5))
            o.append(txt(xc, y + 20, virg(lieu["p"][i]), 10.5))
        o.append(txt(340, y + 44, f"Année : {virg(lieu['tan'])} °C en moyenne ; {virg(lieu['pan'])} mm de précipitations.", 12, gras=True))
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------ effet de serre (salle 3)
ELEMENTS = ["le Soleil", "les gaz à effet de serre de l'atmosphère", "le sol et les océans qui chauffent",
            "la chaleur renvoyée vers le sol", "la chaleur qui s'échappe vers l'espace"]
POS = [(78, 78), (330, 120), (330, 318), (460, 230), (560, 66)]


def serre(n=5, titre="L'effet de serre (schéma simplifié)", avec_noms=False):
    o = cadre(titre, 380)
    o.append("<rect x='12' y='34' width='616' height='60' fill='#dbe7f3' rx='8'/>")             # espace
    o.append(f"<path d='M12,150 C200,120 440,120 628,150 L628,190 C440,160 200,160 12,190 z' fill='#cfe6d8' stroke='{VERT}' stroke-width='2' stroke-dasharray='6 4'/>")
    for x in range(60, 620, 70):                                                                    # molécules de gaz
        o.append(f"<circle cx='{x}' cy='{165 + (x % 3) * 4}' r='5' fill='#fff' stroke='{VERT}' stroke-width='2'/>")
    o.append(f"<path d='M12,300 C200,285 440,285 628,300 L628,368 L12,368 z' fill='#d9c39a' stroke='#8a6a3a' stroke-width='2'/>")  # sol
    o.append("<path d='M420,302 C500,292 580,294 628,300 L628,368 L420,368 z' fill='#8fbfe0'/>")                                  # océan
    o.append(f"<circle cx='78' cy='78' r='34' fill='#f6c945' stroke='{ORANGE}' stroke-width='3'/>")
    # lumière du Soleil (traits pleins) jusqu'au sol
    o.append(fleche(110, 100, 250, 290, ORANGE, 4))
    o.append(fleche(130, 90, 300, 290, ORANGE, 4))
    # chaleur (tirets) : une partie s'échappe, une partie est renvoyée
    o.append(fleche(360, 290, 540, 50, "#9a3a2a", 3, "8 5"))
    o.append(fleche(400, 290, 445, 185, "#9a3a2a", 3, "8 5"))
    o.append(fleche(455, 185, 500, 292, "#9a3a2a", 3, "8 5"))
    for i in range(n):
        x, y = POS[i]
        o.append(repere(x, y, i + 1))
        if avec_noms:
            o.append(txt(x + (22 if x < 500 else -22), y + 5, ELEMENTS[i], 12, gras=True, ancre="start" if x < 500 else "end"))
    o.append(txt(320, 376, "Traits pleins : lumière du Soleil. Tirets : chaleur renvoyée par la Terre.", 11, GRIS))
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------ chaîne des conséquences (salle 4)
def chaine(titre="Du réchauffement à la hausse du niveau de la mer"):
    o = cadre(titre, 230, 680)
    etapes = [("1. Plus de gaz", "à effet de serre"), ("2. La Terre", "se réchauffe"), ("3. La glace fond,", "l'océan se dilate"),
              ("4. Plus d'eau", "dans les océans"), ("5. Le niveau", "de la mer monte")]
    for i, (t, s) in enumerate(etapes):
        x = 20 + i * 132
        o.append(f"<rect x='{x}' y='70' width='112' height='90' rx='12' fill='#fff' stroke='{BLEU}' stroke-width='2'/>")
        o.append(txt(x + 56, 105, t, 12, gras=True))
        o.append(txt(x + 56, 128, s, 11, GRIS))
        if i < 4:
            o.append(fleche(x + 114, 115, x + 130, 115, BLEU))
    o.append(txt(340, 200, "Environ 20 cm de hausse du niveau moyen des mers entre 1901 et 2018 (GIEC, 2021).", 12))
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------ deux façons d'agir (salle 5)
def agir(titre="Deux façons d'agir face au changement climatique"):
    o = cadre(titre, 270, 680)
    for x, t, sous, exemples, coul, tir in ((30, "ATTÉNUER", "agir sur la cause", ["marcher, pédaler, prendre le bus", "ne pas gaspiller la nourriture", "baisser un peu le chauffage"], BLEU, ""),
                                            (360, "S'ADAPTER", "agir sur les conséquences", ["planter des arbres qui font de l'ombre", "économiser l'eau", "choisir des cultures résistantes"], VERT, "6 3")):
        d = f" stroke-dasharray='{tir}'" if tir else ""
        o.append(f"<rect x='{x}' y='50' width='290' height='200' rx='14' fill='#fff' stroke='{coul}' stroke-width='3'{d}/>")
        o.append(txt(x + 145, 82, t, 16, coul, True))
        o.append(txt(x + 145, 104, sous, 12, GRIS))
        for k, e in enumerate(exemples):
            o.append(txt(x + 20, 140 + k * 32, "– " + e, 12, ancre="start"))
    o.append("</svg>")
    return "".join(o)
