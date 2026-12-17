# -*- coding: utf-8 -*-
"""Schémas SVG du jeu « L'Exposition universelle » (l'âge industriel), tracés par script (jamais par IA) :
machine à vapeur, coupe d'une mine de charbon, plan d'une ville industrielle, frises (énergies, lois sur le travail
des enfants, inventions). Repères numérotés pour les énigmes « plan »."""

POLICE = "font-family='Atkinson Hyperlegible,Arial,sans-serif'"
STYLE = "style='max-width:100%;height:auto;display:block;margin:10px auto'"
FOND, ENCRE, BLEU, OR, ROUGE, GRIS, SUIE = "#f1ece2", "#262a2e", "#2f4a6e", "#b07a2e", "#9a3a2a", "#8a8f94", "#3a3530"


def repere(x, y, n, couleur=BLEU):
    return (f"<circle cx='{x}' cy='{y}' r='13' fill='{couleur}' stroke='#fff' stroke-width='2'/>"
            f"<text x='{x}' y='{y + 5}' text-anchor='middle' font-size='14' font-weight='700' fill='#fff' {POLICE}>{n}</text>")


def txt(x, y, s, taille=12, coul=ENCRE, gras=False, ancre="middle", halo=False):
    return (f"<text x='{x}' y='{y}' text-anchor='{ancre}' font-size='{taille}'" + (" font-weight='700'" if gras else "")
            + (" stroke='#fff' stroke-width='3' paint-order='stroke'" if halo else "") + f" fill='{coul}' {POLICE}>{s}</text>")


def cadre(titre, h=360, w=640):
    return [f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' role='img' aria-label=\"{titre}\" {STYLE}>",
            f"<rect width='{w}' height='{h}' rx='12' fill='{FOND}'/>", txt(w / 2, 24, titre, 15, gras=True)]


# ------------------------------------------------------------------ machine à vapeur (leçon 1)
def vapeur(titre="Comment marche une machine à vapeur (schéma simplifié)"):
    o = cadre(titre, 300)
    # foyer + chaudière
    o.append(f"<rect x='40' y='170' width='170' height='70' rx='6' fill='#5a4a3a' stroke='{ENCRE}'/>")
    for x in (70, 105, 140, 175):
        o.append(f"<path d='M{x},232 q8,-22 0,-40 q14,18 6,40 z' fill='#e8792a'/>")
    o.append(f"<rect x='40' y='95' width='170' height='75' rx='30' fill='#9aa3ab' stroke='{ENCRE}'/>")
    o.append(f"<path d='M60,150 q12,-10 24,0 q12,10 24,0 q12,-10 24,0 q12,10 24,0 q12,-10 24,0' fill='none' stroke='#3e6787' stroke-width='3'/>")
    # tuyau vers cylindre
    o.append(f"<path d='M210,120 L290,120' stroke='{ENCRE}' stroke-width='10'/><path d='M210,120 L290,120' stroke='#d8dde2' stroke-width='5'/>")
    o.append(f"<rect x='290' y='95' width='140' height='60' rx='4' fill='#c9ced3' stroke='{ENCRE}'/>")
    o.append(f"<rect x='330' y='100' width='18' height='50' fill='{OR}' stroke='{ENCRE}'/><line x1='348' y1='125' x2='470' y2='125' stroke='{ENCRE}' stroke-width='6'/>")
    # bielle et roue
    o.append(f"<line x1='470' y1='125' x2='530' y2='190' stroke='{ENCRE}' stroke-width='6'/>")
    o.append(f"<circle cx='540' cy='200' r='62' fill='none' stroke='{ENCRE}' stroke-width='8'/><circle cx='540' cy='200' r='8' fill='{ENCRE}'/>")
    for a in range(0, 360, 45):
        import math
        x2, y2 = 540 + 58 * math.cos(math.radians(a)), 200 + 58 * math.sin(math.radians(a))
        o.append(f"<line x1='540' y1='200' x2='{x2:.0f}' y2='{y2:.0f}' stroke='{ENCRE}' stroke-width='3'/>")
    etiq = [(125, 262, "1. le charbon brûle"), (125, 88, "2. l'eau devient vapeur"), (360, 85, "3. la vapeur pousse le piston"), (540, 285, "4. la roue tourne")]
    for x, y, t in etiq:
        o.append(txt(x, y, t, 12, gras=True, halo=True))
    return "".join(o) + "</svg>"


# ------------------------------------------------------------------ coupe d'une mine (salle 2)
MINE = ["le chevalement", "le puits et sa cage", "la galerie", "la taille", "l'écurie des chevaux"]


def mine(n=3, titre="Coupe d'une mine de charbon (schéma simplifié)", avec_noms=False):
    """Repères : 1 chevalement, 2 puits et cage, 3 galerie, 4 taille (front de charbon), 5 écurie."""
    o = cadre(titre)
    o.append("<rect x='12' y='34' width='616' height='70' fill='#cfe0ea'/>")
    o.append("<rect x='12' y='104' width='616' height='244' fill='#b59f82'/>")
    for y in (150, 200, 300):
        o.append(f"<path d='M12,{y} C200,{y - 8} 420,{y + 8} 628,{y}' fill='none' stroke='#9b8466' stroke-width='2'/>")
    o.append(f"<path d='M12,232 C200,226 420,240 628,232 L628,262 C420,270 200,256 12,262 z' fill='{SUIE}'/>")
    # bâtiments du jour
    o.append(f"<rect x='40' y='70' width='70' height='34' fill='#c9a98a' stroke='{ENCRE}'/><rect x='470' y='60' width='14' height='44' fill='#8a6a50'/>")
    o.append(f"<path d='M477,60 q10,-15 0,-25 q-10,-10 5,-20' fill='none' stroke='{GRIS}' stroke-width='5' opacity='.6'/>")
    # chevalement
    o.append(f"<path d='M140,104 L170,44 L200,104 M150,84 L190,84 M160,64 L180,64' fill='none' stroke='{ENCRE}' stroke-width='4'/>"
             f"<circle cx='170' cy='44' r='9' fill='none' stroke='{ENCRE}' stroke-width='3'/>")
    # puits
    o.append(f"<rect x='160' y='104' width='22' height='170' fill='#5d5248' stroke='{ENCRE}'/><rect x='163' y='180' width='16' height='22' fill='{OR}' stroke='{ENCRE}'/>"
             f"<line x1='171' y1='44' x2='171' y2='180' stroke='{ENCRE}' stroke-width='1.5'/>")
    # galerie horizontale
    o.append(f"<rect x='182' y='240' width='370' height='26' fill='#6e6258' stroke='{ENCRE}'/>")
    for x in (220, 300, 380, 460, 540):
        o.append(f"<path d='M{x},240 v26 M{x - 8},242 h16' stroke='#a07a4a' stroke-width='3'/>")
    o.append(f"<rect x='300' y='250' width='30' height='14' fill='#4a3f36' stroke='{ENCRE}'/><circle cx='305' cy='266' r='3' fill='{ENCRE}'/><circle cx='325' cy='266' r='3' fill='{ENCRE}'/>")
    # taille (front)
    o.append(f"<polygon points='552,236 600,228 604,272 552,268' fill='{SUIE}' stroke='{ENCRE}'/>")
    # écurie
    o.append(f"<rect x='190' y='286' width='70' height='34' fill='#7a6a5a' stroke='{ENCRE}'/><path d='M200,312 q10,-14 24,-8 l6,-8 l4,4 l-4,8 q6,10 0,16' fill='none' stroke='#e8dcc0' stroke-width='2'/>"
             f"<line x1='225' y1='266' x2='225' y2='286' stroke='{ENCRE}' stroke-width='4'/>")
    o.append(txt(560, 335, "Schéma sans échelle.", 10, "#3a3a3a"))
    pos = [(205, 52), (140, 190), (420, 228), (590, 210), (285, 303)]
    for i in range(n):
        x, y = pos[i]
        o.append(repere(x, y, i + 1))
        if avec_noms:
            o.append(txt(x, y + 28 if i != 2 else y - 17, MINE[i], 11, gras=True, halo=True))
    return "".join(o) + "</svg>"


# ------------------------------------------------------------------ plan d'une ville industrielle (salle 4)
VILLE = ["l'usine", "le quartier ouvrier", "la gare", "le grand magasin", "le beau quartier"]


def ville(n=3, titre="Plan d'une ville industrielle vers 1900 (schéma simplifié)", avec_noms=False):
    """Repères : 1 usine, 2 quartier ouvrier, 3 gare, 4 grand magasin, 5 beau quartier (larges avenues)."""
    o = cadre(titre)
    o.append("<path d='M12,300 C160,280 300,320 628,290' fill='none' stroke='#8fb3cf' stroke-width='22'/>")
    o.append(txt(560, 322, "la rivière", 11, "#3e6787", True))
    # voie ferrée
    o.append(f"<path d='M12,90 L628,120' stroke='{ENCRE}' stroke-width='4'/><path d='M12,90 L628,120' stroke='#fff' stroke-width='2' stroke-dasharray='6 6'/>")
    # usine (gauche) : bâtiments + cheminées
    o.append(f"<rect x='40' y='170' width='130' height='70' fill='#a7735a' stroke='{ENCRE}'/><path d='M40,170 l22,-18 l22,18 l22,-18 l22,18 l22,-18 l20,18' fill='#bf8a6e' stroke='{ENCRE}'/>")
    for x in (60, 150):
        o.append(f"<rect x='{x}' y='120' width='12' height='50' fill='#6e4a3a'/><path d='M{x + 6},120 q12,-14 0,-26 q-10,-10 8,-20' fill='none' stroke='{GRIS}' stroke-width='6' opacity='.6'/>")
    # quartier ouvrier : petites maisons serrées
    for i in range(6):
        for j in range(2):
            x, y = 200 + i * 20, 200 + j * 24
            o.append(f"<rect x='{x}' y='{y}' width='16' height='18' fill='#c9b49a' stroke='#6e5a46'/>")
    # gare (en haut, sur la voie)
    o.append(f"<rect x='300' y='110' width='90' height='40' fill='#d9d2c3' stroke='{ENCRE}'/><path d='M300,110 q45,-30 90,0' fill='#bcd0dc' stroke='{ENCRE}'/>")
    # grand magasin
    o.append(f"<rect x='420' y='160' width='80' height='60' fill='#efe2c8' stroke='{ENCRE}'/><path d='M445,160 q15,-24 30,0' fill='{OR}' stroke='{ENCRE}'/>")
    for x in (428, 452, 476):
        o.append(f"<rect x='{x}' y='196' width='16' height='20' fill='#bcd0dc'/>")
    # beau quartier : avenue + immeubles
    o.append(f"<path d='M520,150 L620,250' stroke='#e9e4da' stroke-width='16'/>")
    for k in range(4):
        o.append(f"<rect x='{528 + k * 22}' y='{176 + k * 22}' width='18' height='14' fill='#f2ead8' stroke='#8a7a60'/>")
        o.append(f"<circle cx='{548 + k * 22}' cy='{158 + k * 22}' r='5' fill='#7aa26a'/>")
    pos = [(105, 205), (250, 262), (345, 168), (460, 240), (572, 212)]
    for i in range(n):
        x, y = pos[i]
        o.append(repere(x, y, i + 1))
        if avec_noms:
            o.append(txt(x, y + 28, VILLE[i], 11, gras=True, halo=True))
    o.append(txt(320, 345, "Schéma sans échelle : une ville imaginaire.", 10, "#555"))
    return "".join(o) + "</svg>"


# ------------------------------------------------------------------ frise
def frise(evts, titre, debut=1760, fin=1910, pas=20, bande=None):
    """evts : (année décimale, texte court). bande : (début, fin, légende) facultative."""
    o = cadre(titre, 240)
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
        yt = y - 30 - (i % 4 // 2) * 24 if haut else y + 46 + (i % 4 // 2) * 24
        o.append(f"<line x1='{xa:.0f}' y1='{y}' x2='{xa:.0f}' y2='{yt + (6 if haut else -12)}' stroke='{BLEU}' stroke-width='1.5'/>")
        o.append(f"<circle cx='{xa:.0f}' cy='{y}' r='5' fill='{BLEU}'/>" + txt(round(xa), yt, t, 10, gras=True, halo=True))
    return "".join(o) + "</svg>"


FRISE_ENERGIES = lambda: frise([(1769, "machine de Watt"), (1827, "1re ligne de train"), (1836, "Schneider au Creusot"), (1840, "marteau-pilon"),
                                (1879, "lampe d'Edison"), (1900, "métro de Paris")], "Énergies et machines (1769-1900)")
FRISE_LOIS = lambda: frise([(1840, "enquête de Villermé"), (1841, "loi : 8 ans"), (1874, "loi : 12 ans, inspecteurs"), (1882, "école obligatoire"),
                            (1892, "loi : 13 ans, 10 h")], "Les lois sur le travail des enfants (1840-1892)", 1830, 1900, 10)
FRISE_PROGRES = lambda: frise([(1827, "train St-Étienne"), (1837, "Paris-St-Germain"), (1839, "daguerréotype"), (1879, "lampe d'Edison"),
                               (1889, "tour Eiffel"), (1900, "métro")], "Le progrès technique (1827-1900)", 1820, 1905, 10)
