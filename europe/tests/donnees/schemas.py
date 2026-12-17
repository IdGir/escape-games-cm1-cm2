# -*- coding: utf-8 -*-
"""Schémas SVG du jeu « Le Traité perdu de Rome » (la construction européenne), tracés par script (jamais par IA) :
carte simplifiée des six pays fondateurs de la CECA, frises chronologiques (construction 1945-1957, élargissements 1957-2020).
Repères numérotés pour l'énigme « plan » (carte à compléter)."""

POLICE = "font-family='Atkinson Hyperlegible,Arial,sans-serif'"
STYLE = "style='max-width:100%;height:auto;display:block;margin:10px auto'"
FOND, ENCRE, BLEU, OR, VERT, GRIS = "#eef3f7", "#22303f", "#2a4a7a", "#c9a227", "#3f6a46", "#8a94a0"


def repere(x, y, n, couleur=BLEU):
    return (f"<circle cx='{x}' cy='{y}' r='14' fill='{couleur}' stroke='#fff' stroke-width='2'/>"
            f"<text x='{x}' y='{y + 5}' text-anchor='middle' font-size='14' font-weight='700' fill='#fff' {POLICE}>{n}</text>")


def txt(x, y, s, taille=12, coul=ENCRE, gras=False, ancre="middle", halo=False):
    return (f"<text x='{x}' y='{y}' text-anchor='{ancre}' font-size='{taille}'" + (" font-weight='700'" if gras else "")
            + (" stroke='#fff' stroke-width='3' paint-order='stroke'" if halo else "") + f" fill='{coul}' {POLICE}>{s}</text>")


def cadre(titre, h=360, w=640):
    return [f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' role='img' aria-label=\"{titre}\" {STYLE}>",
            f"<rect width='{w}' height='{h}' rx='12' fill='{FOND}'/>", txt(w / 2, 24, titre, 15, gras=True)]


# ------------------------------------------------------------------ carte des six pays fondateurs (salle 2)
PAYS = ["la France", "l'Allemagne de l'Ouest", "l'Italie", "la Belgique", "les Pays-Bas", "le Luxembourg"]
# repères : 1 France, 2 RFA (Allemagne de l'Ouest), 3 Italie, 4 Belgique, 5 Pays-Bas, 6 Luxembourg
POS = [(185, 195), (445, 140), (395, 300), (318, 92), (333, 58), (368, 118)]


def carte_six(n=6, titre="Les six pays fondateurs de la CECA (carte simplifiée)", avec_noms=False):
    o = cadre(titre, 380)
    # océan
    o.append("<rect x='8' y='30' width='624' height='320' fill='#cfe0ec'/>")
    # terres (Europe de l'Ouest, très simplifiée)
    o.append("<path d='M40,290 C140,150 300,60 470,70 C580,78 620,120 610,180 C600,260 520,330 420,340 C320,348 220,340 120,340 C60,340 30,330 40,290 z' fill='#e8e2d2' stroke='#b7ac92'/>")
    # France (grande masse à gauche)
    o.append("<path d='M150,110 C110,150 95,200 120,270 C150,300 210,300 260,270 C300,240 290,170 250,130 C225,110 180,100 150,110 z' fill='#c8d4b4' stroke='#8fa06e'/>")
    # Allemagne de l'Ouest (à droite)
    o.append("<path d='M380,95 C420,85 500,90 540,130 C560,155 550,190 510,205 C470,215 410,200 385,165 C370,140 365,110 380,95 z' fill='#d6c39a' stroke='#a08c60'/>")
    # Italie (botte, en bas)
    o.append("<path d='M360,235 C400,230 425,260 430,300 C432,335 415,352 400,352 C388,352 378,330 375,300 C370,270 350,250 360,235 z' fill='#dcc9a8' stroke='#a08c60'/>")
    # Belgique (petite, en haut)
    o.append("<path d='M300,80 C320,70 340,78 348,92 C352,102 340,110 322,108 C306,106 296,94 300,80 z' fill='#c9b48a' stroke='#a08c60'/>")
    # Pays-Bas (petite, tout en haut)
    o.append("<path d='M320,48 C340,42 358,50 360,62 C358,70 342,72 328,68 C316,64 314,54 320,48 z' fill='#cdb8a0' stroke='#a08c60'/>")
    # Luxembourg (toute petite)
    o.append("<path d='M362,110 C372,104 380,110 380,118 C378,126 368,128 362,124 C356,120 356,114 362,110 z' fill='#c9b48a' stroke='#a08c60'/>")
    for i in range(n):
        x, y = POS[i]
        o.append(repere(x, y, i + 1))
        if avec_noms:
            o.append(txt(x, y + 30 if y < 320 else y - 24, PAYS[i], 11, gras=True, halo=True))
    o.append(txt(320, 366, "Carte simplifiée, sans échelle.", 10, "#555"))
    return "".join(o) + "</svg>"


# ------------------------------------------------------------------ frise
def frise(evts, titre, debut, fin, pas, bande=None):
    """evts : (année décimale, texte court). bande : (début, fin, légende) facultative."""
    o = cadre(titre, 250)
    x0, x1, y = 40, 600, 125
    ech = (x1 - x0) / (fin - debut)
    o.append(f"<line x1='{x0}' y1='{y}' x2='{x1}' y2='{y}' stroke='{ENCRE}' stroke-width='3'/>")
    if bande:
        o.append(f"<rect x='{x0 + (bande[0] - debut) * ech:.0f}' y='{y - 8}' width='{(bande[1] - bande[0]) * ech:.0f}' height='16' fill='{OR}' opacity='.35'/>")
        o.append(txt(round(x0 + ((bande[0] + bande[1]) / 2 - debut) * ech), 228, bande[2], 10, "#6e5420", True))
    a = debut - debut % pas + (pas if debut % pas else 0)
    while a <= fin:
        xa = x0 + (a - debut) * ech
        o.append(f"<line x1='{xa:.0f}' y1='{y - 5}' x2='{xa:.0f}' y2='{y + 5}' stroke='{ENCRE}'/>" + txt(round(xa), y + 20, str(a), 10, "#555"))
        a += pas
    for i, (an, t) in enumerate(evts):
        xa = x0 + (an - debut) * ech
        haut = i % 2 == 0
        yt = y - 30 - (i % 4 // 2) * 26 if haut else y + 46 + (i % 4 // 2) * 26
        o.append(f"<line x1='{xa:.0f}' y1='{y}' x2='{xa:.0f}' y2='{yt + (6 if haut else -12)}' stroke='{BLEU}' stroke-width='1.5'/>")
        o.append(f"<circle cx='{xa:.0f}' cy='{y}' r='5' fill='{BLEU}'/>" + txt(round(xa), yt, t, 10, gras=True, halo=True))
    return "".join(o) + "</svg>"


FRISE_CONSTRUCTION = lambda: frise([(1945, "fin de la guerre"), (1950, "déclaration Schuman, 9 mai"), (1951, "CECA, traité de Paris"),
                                    (1957, "traités de Rome")], "La construction européenne (1945-1957)", 1944, 1958, 2)
FRISE_ELARGISSEMENTS = lambda: frise([(1957, "les 6 pays fondateurs"), (1973, "Danemark, Irlande, Royaume-Uni"), (1981, "Grèce"),
                                      (1986, "Espagne, Portugal"), (1993, "Union européenne"), (1995, "Autriche, Finlande, Suède"),
                                      (2004, "10 nouveaux pays"), (2007, "Bulgarie, Roumanie"), (2013, "Croatie"), (2020, "le Royaume-Uni sort : Brexit")],
                                     "Les élargissements de l'Europe (1957-2020)", 1956, 2021, 4)


# ------------------------------------------------------------------ institutions (salle 4)
def institutions(titre="Les institutions de l'Union européenne (schéma)"):
    o = cadre(titre, 320)
    q = [("le Parlement européen", "les députés élus par les citoyens", "#2a4a7a"),
         ("la Commission européenne", "propose les lois", "#3f6a46"),
         ("le Conseil de l'UE", "réunit les ministres des États", "#8a5a20"),
         ("la Cour de justice", "veille au respect du droit", "#7a3a5a")]
    pos = [(40, 60), (340, 60), (40, 200), (340, 200)]
    for (nom, role, c), (x, y) in zip(q, pos):
        o.append(f"<rect x='{x}' y='{y}' width='260' height='95' rx='10' fill='#fff' stroke='{c}' stroke-width='2.5'/>")
        o.append(f"<rect x='{x}' y='{y}' width='260' height='30' rx='10' fill='{c}'/>")
        o.append(txt(x + 130, y + 20, nom, 13, "#fff", gras=True))
        o.append(txt(x + 130, y + 58, role, 12, ENCRE))
    o.append(txt(320, 345, "Schéma simplifié.", 10, "#555"))
    return "".join(o) + "</svg>"


# ------------------------------------------------------------------ symboles (salle 5)
def symboles(titre="Les symboles de l'Union européenne"):
    o = cadre(titre, 320)
    s = [("le drapeau", "douze étoiles d'or sur fond bleu", "#2a4a7a"),
         ("l'hymne", "l'« Ode à la joie » de Beethoven", "#3f6a46"),
         ("le 9 mai", "la Journée de l'Europe", "#8a5a20"),
         ("la devise", "« Unie dans la diversité »", "#7a3a5a")]
    for i, (nom, desc, c) in enumerate(s):
        y = 58 + i * 64
        o.append(f"<rect x='40' y='{y}' width='560' height='52' rx='10' fill='#fff' stroke='{c}' stroke-width='2'/>")
        o.append(f"<circle cx='72' cy='{y + 26}' r='14' fill='{c}'/><text x='72' y='{y + 31}' text-anchor='middle' font-size='14' font-weight='700' fill='#fff' {POLICE}>{i + 1}</text>")
        o.append(txt(105, y + 20, nom, 13, ancre="start", gras=True))
        o.append(txt(105, y + 40, desc, 12, ancre="start"))
    o.append(txt(320, 340, "Schéma simplifié.", 10, "#555"))
    return "".join(o) + "</svg>"
