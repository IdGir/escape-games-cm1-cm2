# -*- coding: utf-8 -*-
"""Schémas SVG de « Le Secret de la Déclaration », tracés par script (jamais par IA) :
la pyramide de la société d'ordres (énigme « plan », repères numérotés) et la frise de l'année 1789 (leçons)."""

POLICE = "font-family='Atkinson Hyperlegible,Arial,sans-serif'"
STYLE = "style='max-width:100%;height:auto;display:block;margin:10px auto'"
FOND, ENCRE, BLEU, ROUGE, OR = "#f4efe2", "#26221c", "#1d3a8a", "#b22222", "#c9a227"


def repere(x, y, n, couleur=BLEU):
    return (f"<circle cx='{x}' cy='{y}' r='14' fill='{couleur}' stroke='#fff' stroke-width='2'/>"
            f"<text x='{x}' y='{y + 5}' text-anchor='middle' font-size='14' font-weight='700' fill='#fff' {POLICE}>{n}</text>")


def txt(x, y, s, taille=13, coul=ENCRE, gras=False, ancre="middle"):
    return (f"<text x='{x}' y='{y}' text-anchor='{ancre}' font-size='{taille}'" + (" font-weight='700'" if gras else "")
            + f" fill='{coul}' {POLICE}>{s}</text>")


def pyramide(roi_numerote=False, titre="La société d'ordres en 1789 (schéma simplifié)"):
    """Pyramide : le roi en haut, puis le clergé, la noblesse et, tout en bas, le tiers état (la bande la plus large).
    roi_numerote=False : le roi est écrit, repères 1 clergé, 2 noblesse, 3 tiers état.
    roi_numerote=True  : repères 1 roi, 2 clergé, 3 noblesse, 4 tiers état."""
    w, h = 640, 380
    o = [f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' role='img' aria-label=\"{titre}\" {STYLE}>",
         f"<rect width='{w}' height='{h}' rx='12' fill='{FOND}'/>", txt(w / 2, 26, titre, 15, gras=True)]
    cx = 330
    # bandes : (haut, bas, demi-largeur en haut, demi-largeur en bas, couleur)
    bandes = [(45, 105, 0, 45, OR), (105, 160, 45, 85, "#8a6fb0"), (160, 215, 85, 125, "#6f8fc9"), (215, 350, 125, 250, "#c98a5a")]
    for k, (y1, y2, l1, l2, c) in enumerate(bandes):
        o.append(f"<path d='M{cx - l1},{y1} L{cx + l1},{y1} L{cx + l2},{y2} L{cx - l2},{y2} z' fill='{c}' stroke='#fff' stroke-width='3'/>")
    if not roi_numerote:
        o.append(txt(cx, 92, "le roi", 13, "#fff", gras=True))
    # petites silhouettes dans la bande du tiers état : la foule (immense majorité)
    for i in range(14):
        x = cx - 210 + i * 32
        o.append(f"<circle cx='{x}' cy='300' r='7' fill='#7a4a28'/><rect x='{x - 7}' y='308' width='14' height='18' rx='5' fill='#7a4a28'/>")
    nums = [(78, "1"), (133, "2"), (188, "3"), (270, "4")] if roi_numerote else [(133, "1"), (188, "2"), (270, "3")]
    for y, n in nums:
        o.append(repere(60, y, n))
        o.append(f"<line x1='76' y1='{y}' x2='{cx - 60}' y2='{y}' stroke='{BLEU}' stroke-width='1.5' stroke-dasharray='4 4'/>")
    o.append(txt(w / 2, 372, "La largeur d'une bande donne une idée du nombre de personnes : en bas, l'immense majorité.", 12))
    o.append("</svg>")
    return "".join(o)


EVTS_1789 = [("printemps", "cahiers de doléances"), ("5 mai", "États généraux"), ("20 juin", "serment du Jeu de paume"),
             ("14 juillet", "prise de la Bastille"), ("4 août", "abolition des privilèges"),
             ("26 août", "Déclaration des droits"), ("5-6 octobre", "marche des femmes")]


def frise_1789(titre="L'année 1789, une année révolutionnaire"):
    w, h = 700, 220
    o = [f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' role='img' aria-label=\"{titre}\" {STYLE}>",
         f"<rect width='{w}' height='{h}' rx='12' fill='{FOND}'/>", txt(w / 2, 26, titre, 15, gras=True),
         f"<line x1='30' y1='110' x2='{w - 30}' y2='110' stroke='{BLEU}' stroke-width='5'/>"]
    pas = (w - 100) / (len(EVTS_1789) - 1)
    for i, (d, e) in enumerate(EVTS_1789):
        x = 50 + i * pas
        haut = i % 2 == 0
        o.append(f"<circle cx='{x}' cy='110' r='8' fill='{ROUGE}' stroke='#fff' stroke-width='2'/>")
        o.append(txt(x, 80 if haut else 145, d, 12, BLEU, gras=True))
        o.append(txt(x, 64 if haut else 162, e, 11))
    o.append("</svg>")
    return "".join(o)
