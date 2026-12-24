# -*- coding: utf-8 -*-
"""Cartes et schémas SVG de la version immersive du « Tour du monde en 80 jours », tracés par script (jamais par IA).

- Le fond du planisphère est celui de mission-geo/js/cartes.js (projection équirectangulaire 1000 × 500 :
  x = (longitude + 180) / 360 × 1000, y = (90 − latitude) / 180 × 500), lu par Node à travers mission-geo/tests/donnees/schemas.py
  (lecture seule) ; les villes et les zones sont placées à partir de leurs vraies coordonnées.
- Les autres schémas (canal de Suez, voie ferrée des États-Unis, globe, fuseaux horaires, éléments d'une carte) sont dessinés ici.
Les repères numérotés servent aux énigmes « plan » ; aucune information n'est portée par la seule couleur."""
import importlib.util, math, os

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, "..", "..", "..", "..", ".."))
_spec = importlib.util.spec_from_file_location("schemas_mission_geo", os.path.join(RACINE, "mission-geo", "tests", "donnees", "schemas.py"))
MG = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MG)

POLICE = "font-family='Atkinson Hyperlegible,Arial,sans-serif'"
STYLE = "style='max-width:100%;height:auto;display:block;margin:10px auto;border-radius:10px'"
FOND, ENCRE, MER, TERRE, CUIVRE, GRIS, ROUGE = "#f6efe0", "#1d2a33", "#bfe0f2", "#e7dfc6", "#b0702a", "#6f6a5e", "#7a1f2b"


def xy(lon, lat):
    """Coordonnées du planisphère (1000 × 500) à partir de la longitude et de la latitude."""
    return (lon + 180) / 360 * 1000, (90 - lat) / 180 * 500


def pct(lon, lat):
    x, y = xy(lon, lat)
    return x / 10, y / 5


def repere(x, y, n, r=14, couleur=ROUGE):
    return (f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r}' fill='{couleur}' stroke='#fff' stroke-width='3'/>"
            f"<text x='{x:.0f}' y='{y + 5:.0f}' text-anchor='middle' font-size='{r + 2}' font-weight='700' fill='#fff' {POLICE}>{n}</text>")


def txt(x, y, s, taille=13, coul=ENCRE, gras=False, ancre="middle", halo=False):
    h = " stroke='#fff' stroke-width='4' paint-order='stroke'" if halo else ""
    return (f"<text x='{x:.0f}' y='{y:.0f}' text-anchor='{ancre}' font-size='{taille}'" + (" font-weight='700'" if gras else "")
            + f" fill='{coul}'{h} {POLICE}>{s}</text>")


def cadre(titre, w, h):
    return [f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' role='img' aria-label=\"{titre}\" {STYLE}>",
            f"<rect width='{w}' height='{h}' rx='12' fill='{FOND}'/>", txt(w / 2, 24, titre, 16, gras=True)]


def fleche(x1, y1, x2, y2, coul=ENCRE, ep=3):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 11 * math.cos(a - 0.4), y2 - 11 * math.sin(a - 0.4))
    p2 = (x2 - 11 * math.cos(a + 0.4), y2 - 11 * math.sin(a + 0.4))
    return (f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='{coul}' stroke-width='{ep}'/>"
            f"<polygon points='{x2:.0f},{y2:.0f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}' fill='{coul}'/>")


def nord(x, y):
    return (f"<polygon points='{x},{y - 22} {x - 9},{y + 6} {x},{y} {x + 9},{y + 6}' fill='{ENCRE}'/>" + txt(x, y - 27, "N", 14, gras=True))


# ---------------------------------------------------------------- planisphère (escales 1, 2, 3)
CONTINENTS = [("l'Amérique du Nord", 18, 26), ("l'Amérique du Sud", 33, 63), ("l'Europe", 54, 20), ("l'Afrique", 54.5, 53),
              ("l'Asie", 80, 28), ("l'Océanie", 86.5, 64), ("l'Antarctique", 50, 94)]
OCEANS = [("l'océan Pacifique", 8, 55), ("l'océan Atlantique", 40, 38), ("l'océan Indien", 70, 62), ("l'océan Arctique", 50, 5),
          ("l'océan Austral", 50, 84)]
VILLES = {"Londres": (-0.13, 51.51), "Paris": (2.35, 48.86), "Brindisi": (17.94, 40.63), "Suez": (32.55, 29.97), "Aden": (45.03, 12.8),
          "Bombay": (72.84, 18.94), "Calcutta": (88.36, 22.57), "Hong Kong": (114.17, 22.32), "Yokohama": (139.64, 35.44),
          "San Francisco": (-122.42, 37.77), "New York": (-74.0, 40.71), "Singapour": (103.82, 1.35)}


def planisphere(idx, titre="Le planisphère du Reform Club"):
    """Repères numérotés sur les continents (indices dans CONTINENTS)."""
    return MG.avec_reperes("planisphere-muet", [(CONTINENTS[i][1], CONTINENTS[i][2]) for i in idx], titre)


def planisphere_oceans(idx, titre="Les océans du planisphère"):
    return MG.avec_reperes("planisphere-muet", [(OCEANS[i][1], OCEANS[i][2]) for i in idx], titre)


def planisphere_lieux(lieux, titre):
    """Repères numérotés posés à de vraies coordonnées : lieux = [(longitude, latitude), …]."""
    return MG.avec_reperes("planisphere-muet", [pct(lo, la) for lo, la in lieux], titre)


# Grands passages maritimes (coordonnées approchées du milieu du passage) et lieux des climats (escale 3, grade second).
PASSAGES = [("le canal de Suez", 32.4, 30.6), ("le canal de Panama", -79.7, 9.1), ("le détroit de Gibraltar", -5.6, 35.95), ("le détroit de Malacca", 100.0, 3.8)]
CLIMATS_LIEUX = [("le climat aride", 12.0, 23.0), ("le climat équatorial", -62.0, -4.0), ("le climat montagnard", 84.0, 29.5),
                 ("le climat océanique", -1.5, 52.5), ("le climat polaire", 45.0, -78.0)]


def _surcouche(svg, contenu):
    return svg.replace("</svg>", contenu + "</svg>")


def planisphere_noms(titre="Le planisphère : continents et océans"):
    """Schéma de la leçon 1 : continents nommés (fond) et océans écrits en italique."""
    s = MG.fond("planisphere").replace('style="width:100%;height:auto;background:#dceaf6"', STYLE + f' aria-label="{titre}"', 1)
    o = [f"<text x='{x * 10:.0f}' y='{y * 5:.0f}' text-anchor='middle' font-size='16' font-style='italic' font-weight='700' fill='#1f4e79' "
         f"stroke='#fff' stroke-width='4' paint-order='stroke' {POLICE}>{n[2:].replace('océan ', 'Océan ')}</text>" for n, x, y in OCEANS]
    return _surcouche(s, "".join(o))


DECALE = {"Londres": (-34, -10), "Paris": (30, 22), "Calcutta": (10, -12), "Bombay": (-22, 22), "Aden": (0, 24)}   # étiquettes qui se chevaucheraient


def itineraire(etapes=("Londres", "Suez", "Bombay", "Calcutta", "Hong Kong", "Yokohama", "San Francisco", "New York"), titre="Le voyage de Phileas Fogg, toujours vers l'est",
               numeros=False, fleches=True):
    """Le trajet de Fogg sur le planisphère (flèches d'une ville à la suivante, retour à Londres par l'ouest de la carte).
    fleches=False : seulement les villes (pour une énigme « ordre » : l'élève lit la carte d'ouest en est)."""
    s = MG.fond("planisphere-muet").replace('style="width:100%;height:auto;background:#dceaf6"', STYLE + f' aria-label="{titre}"', 1)
    o = []
    pts = [xy(*VILLES[v]) for v in etapes]
    if not fleches:
        for v, (x, y) in zip(etapes, pts):
            dx, dy = DECALE.get(v, (0, -10))
            o.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='6' fill='{ROUGE}' stroke='#fff' stroke-width='2'/>" + txt(x + dx, y + dy, v, 14, gras=True, halo=True))
        return _surcouche(s, "".join(o))
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        if x2 < x1:   # Yokohama → San Francisco : on sort à droite de la carte et on rentre à gauche
            o.append(fleche(x1, y1, 995, y1 + 5, CUIVRE, 2.5) + fleche(5, y2 - 5, x2, y2, CUIVRE, 2.5))
        else:
            o.append(fleche(x1, y1, x2, y2, CUIVRE, 2.5))
    x0, y0 = pts[-1]
    xl, yl = pts[0]
    o.append(fleche(x0, y0, xl, yl, CUIVRE, 2.5))
    for i, (v, (x, y)) in enumerate(zip(etapes, pts), 1):
        o.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='6' fill='{ROUGE}' stroke='#fff' stroke-width='2'/>")
        dx, dy = DECALE.get(v, (0, -10))
        o.append(txt(x + dx, y + dy, f"{i}. {v}" if numeros else v, 13, gras=True, halo=True))
    return _surcouche(s, "".join(o))


ZONES = [("une zone froide (nord)", 0, 65), ("une zone tempérée (nord)", 65, 185), ("la zone chaude", 185, 315),
         ("une zone tempérée (sud)", 315, 435), ("une zone froide (sud)", 435, 500)]
COUL_ZONES = ["#cfe3f5", "#cfe8c8", "#f6d7a0", "#cfe8c8", "#cfe3f5"]


def zones_climat(idx=None, titre="Les grandes zones climatiques", noms=False):
    """Bandes de latitude (tropiques à 23° 26′, cercles polaires à 66° 34′) sur le planisphère ; repères numérotés (indices de ZONES)."""
    s = MG.fond("planisphere-muet").replace('style="width:100%;height:auto;background:#dceaf6"', STYLE + f' aria-label="{titre}"', 1)
    o = []
    for (n, y1, y2), c in zip(ZONES, COUL_ZONES):
        o.append(f"<rect x='0' y='{y1}' width='1000' height='{y2 - y1}' fill='{c}' opacity='.45'/>")
    for lat, nom in ((66.56, "cercle polaire arctique"), (23.44, "tropique du Cancer"), (0, "équateur"), (-23.44, "tropique du Capricorne"), (-66.56, "cercle polaire antarctique")):
        y = xy(0, lat)[1]
        o.append(f"<line x1='0' y1='{y:.0f}' x2='1000' y2='{y:.0f}' stroke='#4a6b8c' stroke-dasharray='6 5' stroke-width='1.5'/>")
        if noms:
            o.append(txt(12, y - 5, nom, 12, "#2a4a6a", ancre="start", halo=True))
    if noms:
        for (n, y1, y2) in ZONES:
            o.append(txt(940, (y1 + y2) / 2 + 5, n[0].upper() + n[1:], 14, gras=True, ancre="end", halo=True))
    for k, i in enumerate(idx or []):
        n, y1, y2 = ZONES[i]
        o.append(repere(960, (y1 + y2) / 2, k + 1, r=16))
    return _surcouche(s, "".join(o))


# ---------------------------------------------------------------- canal de Suez (escale 2)
SUEZ = ["la mer Méditerranée", "la mer Rouge", "le canal de Suez", "l'Afrique (l'Égypte)", "l'Asie (le Sinaï)", "Port-Saïd"]
_POS_SUEZ = [(320, 78), (470, 352), (328, 210), (170, 250), (500, 210), (300, 118)]


def suez(n=4, titre="Le canal de Suez (schéma)", noms=False):
    o = cadre(titre, 640, 400)
    o.append("<rect x='12' y='36' width='616' height='70' fill='#9fcbe6'/>")                                # Méditerranée
    o.append("<rect x='12' y='106' width='616' height='286' fill='#e9d9a8'/>")                              # terres (sous le canal)
    o.append("<path d='M12,106 L300,106 C305,150 312,190 316,240 C320,280 330,300 356,320 L380,392 L12,392 Z' fill='#e9d9a8' stroke='#b39a5a' stroke-width='2'/>")  # Afrique
    o.append("<path d='M628,106 L346,106 C342,150 338,190 336,240 C334,270 345,285 372,300 L430,330 L520,392 L628,392 Z' fill='#e3cfa0' stroke='#b39a5a' stroke-width='2'/>")  # Sinaï
    o.append("<path d='M356,320 C340,300 333,282 334,262 L372,300 L430,330 L520,392 L380,392 Z' fill='#9fcbe6'/>")  # golfe de Suez et mer Rouge
    o.append("<path d='M314,106 C318,150 322,200 326,240 C328,262 333,280 344,300' fill='none' stroke='#2b86cd' stroke-width='9'/>")  # canal
    o.append("<ellipse cx='318' cy='196' rx='22' ry='11' fill='#9fcbe6'/>")                                   # lacs (simplifiés)
    o.append(nord(590, 150))
    o.append(txt(320, 386, "Schéma simplifié, sans échelle : le canal mesure aujourd'hui environ 193 km.", 11, GRIS))
    for i in range(n):
        x, y = _POS_SUEZ[i]
        o.append(repere(x, y, i + 1))
        if noms:
            o.append(txt(x + 20, y + 5, SUEZ[i], 13, gras=True, ancre="start", halo=True))
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------- voie ferrée des États-Unis (escale 4)
def train_cm1(titre="Le journal de bord : d'Omaha à New York"):
    """Deux trajets dessinés à l'échelle 1 cm pour 100 km (les centimètres sont écrits : l'écran ne respecte pas les vrais cm)."""
    o = cadre(titre, 640, 250)
    u = 26          # unités SVG par « centimètre » de la carte
    x0, y = 70, 130
    villes = [("Omaha", 0), ("Chicago", 7), ("New York", 18)]
    o.append(f"<line x1='{x0}' y1='{y}' x2='{x0 + 18 * u}' y2='{y}' stroke='{ENCRE}' stroke-width='5' stroke-dasharray='14 6'/>")
    for (a, ca), (b, cb) in zip(villes, villes[1:]):
        o.append(txt(x0 + (ca + cb) / 2 * u, y - 18, f"{cb - ca} cm", 15, ROUGE, gras=True))
    for v, c in villes:
        o.append(f"<circle cx='{x0 + c * u}' cy='{y}' r='9' fill='{ROUGE}' stroke='#fff' stroke-width='3'/>" + txt(x0 + c * u, y + 30, v, 14, gras=True))
    o.append(f"<line x1='70' y1='210' x2='{70 + u}' y2='210' stroke='{ENCRE}' stroke-width='4'/>" + txt(70 + u + 8, 215, "1 cm sur la carte = 100 km en réalité", 13, ancre="start"))
    o.append(nord(600, 80))
    o.append("</svg>")
    return "".join(o)


def train_cm2(titre="Le journal de bord : de Yokohama à New York"):
    o = cadre(titre, 640, 270)
    u = 22
    x0, y = 40, 140
    villes = [("Yokohama", 0), ("San Francisco", 16.5), ("New York", 24.5)]
    o.append(f"<line x1='{x0}' y1='{y}' x2='{x0 + 16.5 * u:.0f}' y2='{y}' stroke='#2b86cd' stroke-width='5' stroke-dasharray='4 6'/>")
    o.append(f"<line x1='{x0 + 16.5 * u:.0f}' y1='{y}' x2='{x0 + 24.5 * u:.0f}' y2='{y}' stroke='{ENCRE}' stroke-width='5' stroke-dasharray='14 6'/>")
    o.append(txt(x0 + 8.25 * u, y - 18, "16,5 cm (paquebot)", 14, ROUGE, gras=True))
    o.append(txt(x0 + 20.5 * u, y - 18, "8 cm (train)", 14, ROUGE, gras=True))
    for v, c in villes:
        o.append(f"<circle cx='{x0 + c * u:.0f}' cy='{y}' r='9' fill='{ROUGE}' stroke='#fff' stroke-width='3'/>" + txt(x0 + c * u, y + 30, v, 14, gras=True))
    o.append(f"<line x1='40' y1='225' x2='{40 + u}' y2='225' stroke='{ENCRE}' stroke-width='4'/>" + txt(40 + u + 8, 230, "1 cm sur la carte = 500 km en réalité", 13, ancre="start"))
    o.append(txt(320, 258, "Distances à vol d'oiseau, arrondies.", 11, GRIS))
    o.append(nord(600, 80))
    o.append("</svg>")
    return "".join(o)


def elements_carte(titre="Les quatre éléments d'une carte", noms=True):
    """Schéma de la leçon 4 : une petite carte avec titre, légende, orientation et échelle, chacun signalé.
    noms=False : repères numérotés sans nom (énigme « plan »)."""
    o = cadre(titre, 640, 330)
    o.append("<rect x='40' y='50' width='400' height='250' fill='#dceaf6' stroke='#8a7f5f' stroke-width='2'/>")
    o.append("<path d='M40,170 C120,150 180,190 260,160 C330,135 380,170 440,150 L440,300 L40,300 Z' fill='#e7dfc6' stroke='#8a7f5f'/>")
    o.append("<line x1='90' y1='240' x2='380' y2='215' stroke='#1d2a33' stroke-width='4' stroke-dasharray='12 5'/>")
    o.append("<circle cx='90' cy='240' r='7' fill='#7a1f2b'/><circle cx='380' cy='215' r='7' fill='#7a1f2b'/>")
    o.append(txt(240, 72, "La traversée des États-Unis", 14, gras=True))
    o.append(nord(405, 110))
    o.append("<rect x='55' y='262' width='150' height='30' fill='#fff' stroke='#8a7f5f'/>"
             "<line x1='62' y1='277' x2='90' y2='277' stroke='#1d2a33' stroke-width='4' stroke-dasharray='8 3'/>" + txt(96, 282, "voie ferrée", 11, ancre="start"))
    o.append("<line x1='300' y1='280' x2='350' y2='280' stroke='#1d2a33' stroke-width='4'/>" + txt(355, 285, "1 cm = 500 km", 11, ancre="start"))
    for (x, y), (lx, ly), t in (((240, 72), (470, 70), "1. le titre"), ((130, 270), (470, 150), "2. la légende"), ((405, 100), (470, 110), "3. l'orientation (le nord)"),
                                ((325, 280), (470, 270), "4. l'échelle")):
        o.append(f"<line x1='{lx - 6}' y1='{ly - 4}' x2='{x + 20}' y2='{y}' stroke='{GRIS}' stroke-width='1.5' stroke-dasharray='4 3'/>")
        o.append(txt(lx, ly, t, 14, gras=True, ancre="start") if noms else repere(lx + 14, ly - 5, t[0]))
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------- globe et fuseaux (escale 5)
GLOBE = ["le pôle Nord", "l'équateur", "le méridien de Greenwich", "le pôle Sud", "le tropique du Cancer", "l'hémisphère sud"]
_POS_GLOBE = [(320, 60), (470, 200), (320, 262), (320, 340), (452, 150), (225, 300)]


def globe(n=4, titre="Le globe et ses lignes imaginaires", noms=False, idx=None):
    """Repères 1, 2, 3… sur les éléments GLOBE[i] (les n premiers, ou ceux de la liste idx)."""
    o = cadre(titre, 640, 380)
    cx, cy, r = 320, 200, 140
    o.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{MER}' stroke='#4a6b8c' stroke-width='2'/>")
    for lat in (-60, -30, 30, 60):                                             # parallèles
        yy = cy - r * math.sin(math.radians(lat))
        rx = r * math.cos(math.radians(lat))
        o.append(f"<ellipse cx='{cx}' cy='{yy:.0f}' rx='{rx:.0f}' ry='{rx * 0.12:.0f}' fill='none' stroke='#86a9c6' stroke-width='1'/>")
    yt = cy - r * math.sin(math.radians(23.44))
    rt = r * math.cos(math.radians(23.44))
    o.append(f"<ellipse cx='{cx}' cy='{yt:.0f}' rx='{rt:.0f}' ry='{rt * 0.12:.0f}' fill='none' stroke='{CUIVRE}' stroke-width='2' stroke-dasharray='6 4'/>")
    for k in (0.45, 0.85):                                                     # méridiens
        o.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{r * k:.0f}' ry='{r}' fill='none' stroke='#86a9c6' stroke-width='1'/>")
    o.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{r}' ry='{r * 0.12:.0f}' fill='none' stroke='{ROUGE}' stroke-width='3'/>")      # équateur
    o.append(f"<line x1='{cx}' y1='{cy - r}' x2='{cx}' y2='{cy + r}' stroke='{ENCRE}' stroke-width='3'/>")                   # Greenwich (de face)
    o.append(f"<circle cx='{cx}' cy='{cy - r}' r='5' fill='{ENCRE}'/><circle cx='{cx}' cy='{cy + r}' r='5' fill='{ENCRE}'/>")
    for k, i in enumerate(idx if idx is not None else range(n)):
        x, y = _POS_GLOBE[i]
        o.append(repere(x, y, k + 1))
        if noms:
            o.append(txt(x + 20, y + 5, GLOBE[i], 13, gras=True, ancre="start", halo=True))
    o.append(txt(320, 370, "Schéma : le globe vu de face, le méridien de Greenwich au milieu.", 11, GRIS))
    o.append("</svg>")
    return "".join(o)


FUSEAU = {"Londres": 0, "Paris": 1, "Le Caire": 2, "Hong Kong": 8, "Tokyo": 9, "New York": -5, "San Francisco": -8}


def fuseaux(villes, titre="Les fuseaux horaires, en hiver (schéma)", chiffres=False, heure="midi", reperes=False):
    """24 bandes de 15° ; Greenwich au milieu (heure donnée) ; chaque ville est posée dans son fuseau (heure légale d'hiver).
    reperes=True : les villes sont remplacées par des repères numérotés (énigme « plan »)."""
    w, h = 1000, 330
    o = cadre(titre, w, h)
    larg = 38
    x0 = (w - 24 * larg) / 2
    for k in range(24):
        dec = k - 11                     # de −11 à +12
        x = x0 + k * larg
        o.append(f"<rect x='{x:.0f}' y='50' width='{larg}' height='220' fill='{'#e5eef6' if k % 2 else '#f7f2e6'}' stroke='#c9c0a8' stroke-width='.8'/>")
        if chiffres:
            o.append(txt(x + larg / 2, 288, f"{dec:+d}" if dec else "0", 12, GRIS))
    xg = x0 + 11 * larg + larg / 2
    o.append(f"<line x1='{xg:.0f}' y1='46' x2='{xg:.0f}' y2='274' stroke='{ROUGE}' stroke-width='3'/>")
    o.append(txt(xg, 44, f"Greenwich : {heure}", 13, ROUGE, gras=True))
    for i, v in enumerate(villes):
        d = FUSEAU[v]
        x = x0 + (d + 11) * larg + larg / 2
        y = 90 + (i % 4) * 46
        o.append(repere(x, y, i + 1, r=13) if reperes else f"<circle cx='{x:.0f}' cy='{y}' r='7' fill='{ENCRE}'/>" + txt(x, y - 12, v, 13, gras=True, halo=True))
    o.append(txt(x0, 312, "← vers l'ouest : on retire une heure par fuseau", 13, ancre="start"))
    o.append(txt(w - x0, 312, "vers l'est : on ajoute une heure par fuseau →", 13, ancre="end"))
    o.append("</svg>")
    return "".join(o)
