# -*- coding: utf-8 -*-
"""Simulateur et schémas SVG du jeu « Le Robot de l'atelier » (programmation, cycle 3), tracés par script (jamais par IA).
Quadrillage : colonnes A, B, C… de gauche à droite ; lignes 1, 2, 3… de haut en bas (comme une bataille navale).
Langage du jeu (le même partout) : « avancer » (une case tout droit), « tourner à droite », « tourner à gauche » (un quart de tour
sur place), « ramasser », « déposer », « répéter N fois [ … ] », « si … alors … sinon … ». Toutes les arrivées citées dans les
énigmes sont CALCULÉES par executer() : ne jamais les recopier à la main."""

POLICE = "font-family='Atkinson Hyperlegible,Arial,sans-serif'"
STYLE = "style='max-width:100%;height:auto;display:block;margin:10px auto'"
FOND, ENCRE, BLEU, ORANGE, VERT, GRIS = "#eef2f4", "#22303a", "#2b6c8f", "#e07a2e", "#3f7d4e", "#9aa7b0"
DIRS = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "O": (-1, 0)}
DROITE = {"N": "E", "E": "S", "S": "O", "O": "N"}
GAUCHE = {v: k for k, v in DROITE.items()}
NOM_DIR = {"N": "vers le haut", "E": "vers la droite", "S": "vers le bas", "O": "vers la gauche"}


def case(c):
    """'B3' -> (1, 2) (x, y en partant de 0)."""
    return ord(c[0]) - 65, int(c[1:]) - 1


def nom(x, y):
    return f"{chr(65 + x)}{y + 1}"


def deplier(prog):
    """prog : liste d'instructions ; ('répéter', n, [sous-programme]) pour une boucle."""
    out = []
    for i in prog:
        if isinstance(i, tuple) and i[0] == "répéter":
            for _ in range(i[1]):
                out += deplier(i[2])
        else:
            out.append(i)
    return out


def executer(prog, depart, direction, colonnes=6, lignes=5, obstacles=()):
    """Renvoie (case d'arrivée, direction finale, chemin, erreur). erreur : None, 'mur' ou 'obstacle' (le robot s'arrête)."""
    x, y = case(depart)
    d = direction
    chemin = [(x, y)]
    obs = {case(o) for o in obstacles}
    for i in deplier(prog):
        if i == "avancer":
            dx, dy = DIRS[d]
            nx, ny = x + dx, y + dy
            if not (0 <= nx < colonnes and 0 <= ny < lignes):
                return nom(x, y), d, chemin, "mur"
            if (nx, ny) in obs:
                return nom(x, y), d, chemin, "obstacle"
            x, y = nx, ny
            chemin.append((x, y))
        elif i == "tourner à droite":
            d = DROITE[d]
        elif i == "tourner à gauche":
            d = GAUCHE[d]
        elif i in ("ramasser", "déposer"):
            pass
        else:
            raise ValueError("instruction inconnue : " + str(i))
    return nom(x, y), d, chemin, None


def texte_prog(prog, sep=", "):
    """Programme écrit en ligne : « avancer, avancer, tourner à droite » ; une boucle : « répéter 3 fois [avancer] »."""
    out = []
    for i in prog:
        if isinstance(i, tuple):
            out.append(f"répéter {i[1]} fois [{texte_prog(i[2])}]")
        else:
            out.append(i)
    return sep.join(out)


def compact(prog):
    """Écrit les répétitions d'« avancer » sous la forme « avancer ×3 » (affichage des documents)."""
    out, i = [], 0
    p = list(prog)
    while i < len(p):
        if p[i] == "avancer":
            j = i
            while j < len(p) and p[j] == "avancer":
                j += 1
            out.append("avancer" if j - i == 1 else f"avancer ×{j - i}")
            i = j
        else:
            out.append(texte_prog([p[i]]))
            i += 1
    return ", ".join(out)


def carte_prog(titre, prog, coul=BLEU):
    """Encadré HTML d'un programme, une instruction par ligne, boucles indentées."""
    def lignes(p, ind=0):
        r = []
        for i in p:
            if isinstance(i, tuple):
                r.append(("&nbsp;" * 4 * ind) + f"répéter {i[1]} fois")
                r += lignes(i[2], ind + 1)
            else:
                r.append(("&nbsp;" * 4 * ind) + i)
        return r
    li = "".join(f"<li>{x}</li>" for x in lignes(prog))
    return (f"<div class='doc-carnet' style='display:inline-block;vertical-align:top;margin:4px 8px;min-width:150px;border-left:5px solid {coul}'>"
            f"<b>{titre}</b><ol style='margin:4px 0 0 18px;padding:0'>{li}</ol></div>")


def _txt(x, y, s, taille=12, coul=ENCRE, gras=False, ancre="middle", halo=False):
    return (f"<text x='{x}' y='{y}' text-anchor='{ancre}' font-size='{taille}'" + (" font-weight='700'" if gras else "")
            + (" stroke='#fff' stroke-width='3' paint-order='stroke'" if halo else "") + f" fill='{coul}' {POLICE}>{s}</text>")


def repere(x, y, n, couleur=ORANGE):
    return (f"<circle cx='{x}' cy='{y}' r='12' fill='{couleur}' stroke='#fff' stroke-width='2'/>"
            f"<text x='{x}' y='{y + 5}' text-anchor='middle' font-size='13' font-weight='700' fill='#fff' {POLICE}>{n}</text>")


def robot_svg(cx, cy, d, t=17, coul=BLEU):
    """Le robot : un carré arrondi avec une flèche qui montre sa direction."""
    rot = {"N": 0, "E": 90, "S": 180, "O": 270}[d]
    return (f"<g transform='translate({cx},{cy}) rotate({rot})'><rect x='{-t}' y='{-t}' width='{2 * t}' height='{2 * t}' rx='7' fill='{coul}' stroke='#fff' stroke-width='2'/>"
            f"<circle cx='-6' cy='-4' r='3' fill='#fff'/><circle cx='6' cy='-4' r='3' fill='#fff'/>"
            f"<polygon points='0,{-t - 12} -8,{-t - 2} 8,{-t - 2}' fill='{coul}'/></g>")


def grille(titre, depart, direction, colonnes=6, lignes=5, obstacles=(), reperes=(), noms=None, cible=None, sortie=None, chemin=None, c=56):
    """Quadrillage SVG. reperes : liste de cases (repères numérotés 1, 2, 3…) ; noms : textes affichés sous les repères (leçons) ;
    cible : case marquée d'une étoile ; sortie : case de sortie (porte) ; chemin : liste de cases à relier (corrigés)."""
    x0, y0 = 48, 48
    w, h = x0 + colonnes * c + 24, y0 + lignes * c + 22
    o = [f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' role='img' aria-label=\"{titre}\" {STYLE}>",
         f"<rect width='{w}' height='{h}' rx='12' fill='{FOND}'/>", _txt(w / 2, 22, titre, 14, gras=True)]
    for i in range(colonnes):
        o.append(_txt(x0 + i * c + c / 2, y0 - 8, chr(65 + i), 13, gras=True))
    for j in range(lignes):
        o.append(_txt(x0 - 14, y0 + j * c + c / 2 + 5, str(j + 1), 13, gras=True))
    for i in range(colonnes):
        for j in range(lignes):
            o.append(f"<rect x='{x0 + i * c}' y='{y0 + j * c}' width='{c}' height='{c}' fill='#fff' stroke='{GRIS}'/>")
    centre = lambda cc: (x0 + case(cc)[0] * c + c / 2, y0 + case(cc)[1] * c + c / 2)
    for ob in obstacles:
        x, y = centre(ob)
        o.append(f"<rect x='{x - c / 2 + 6}' y='{y - c / 2 + 6}' width='{c - 12}' height='{c - 12}' fill='#b98a52' stroke='#6e4f2b' stroke-width='2'/>"
                 f"<line x1='{x - c / 2 + 6}' y1='{y - c / 2 + 6}' x2='{x + c / 2 - 6}' y2='{y + c / 2 - 6}' stroke='#6e4f2b' stroke-width='2'/>"
                 f"<line x1='{x + c / 2 - 6}' y1='{y - c / 2 + 6}' x2='{x - c / 2 + 6}' y2='{y + c / 2 - 6}' stroke='#6e4f2b' stroke-width='2'/>")
    if sortie:
        x, y = centre(sortie)
        o.append(f"<rect x='{x - c / 2 + 3}' y='{y - c / 2 + 3}' width='{c - 6}' height='{c - 6}' fill='#d7ecd9' stroke='{VERT}' stroke-width='3' stroke-dasharray='6 4'/>"
                 + _txt(x, y + 5, "SORTIE", 10, VERT, gras=True))
    if cible:
        x, y = centre(cible)
        o.append(f"<polygon points='{x},{y - 15} {x + 5},{y - 5} {x + 15},{y - 4} {x + 7},{y + 4} {x + 9},{y + 15} {x},{y + 9} {x - 9},{y + 15} {x - 7},{y + 4} {x - 15},{y - 4} {x - 5},{y - 5}' fill='#f2c230' stroke='#8a6a10'/>")
    if chemin and len(chemin) > 1:
        pts = " ".join(f"{x0 + a * c + c / 2:.0f},{y0 + b * c + c / 2:.0f}" for a, b in chemin)
        o.append(f"<polyline points='{pts}' fill='none' stroke='{ORANGE}' stroke-width='4' stroke-dasharray='8 5'/>")
    x, y = centre(depart)
    o.append(robot_svg(x, y, direction))
    for n, r in enumerate(reperes, 1):
        x, y = centre(r)
        o.append(repere(x + c / 2 - 13, y - c / 2 + 13, n))
        if noms:
            o.append(_txt(x, y + c / 2 - 6, noms[n - 1], 9, gras=True, halo=True))
    return "".join(o) + "</svg>"


def capteurs(n=4, titre="Des objets qui réagissent grâce à un capteur", avec_noms=False):
    """Schéma : 1 aspirateur robot, 2 portail automatique, 3 lampadaire, 4 porte automatique, 5 feu tricolore à bouton."""
    NOMS = ["aspirateur robot", "portail automatique", "éclairage de rue", "porte automatique", "feu à bouton-poussoir"]
    w, h = 640, 250
    o = [f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' role='img' aria-label=\"{titre}\" {STYLE}>",
         f"<rect width='{w}' height='{h}' rx='12' fill='{FOND}'/>", _txt(w / 2, 24, titre, 14, gras=True),
         f"<rect x='10' y='205' width='620' height='35' fill='#d5dbe0'/>"]
    # 1 aspirateur
    o.append(f"<ellipse cx='70' cy='192' rx='42' ry='13' fill='#5a6670'/><ellipse cx='70' cy='185' rx='42' ry='13' fill='#8a98a3'/><circle cx='70' cy='182' r='6' fill='{ORANGE}'/>")
    # 2 portail
    o.append(f"<rect x='150' y='120' width='8' height='85' fill='#555'/><rect x='250' y='120' width='8' height='85' fill='#555'/>"
             + "".join(f"<line x1='{x}' y1='135' x2='{x}' y2='200' stroke='#555' stroke-width='3'/>" for x in range(165, 250, 12))
             + "<line x1='158' y1='135' x2='250' y2='135' stroke='#555' stroke-width='4'/><circle cx='154' cy='112' r='5' fill='#e33'/>")
    # 3 lampadaire
    o.append(f"<rect x='338' y='70' width='6' height='135' fill='#4a5560'/><path d='M341 72 q30 -12 45 8' fill='none' stroke='#4a5560' stroke-width='5'/>"
             f"<polygon points='378,78 396,78 392,92 382,92' fill='#f2c230'/><circle cx='341' cy='100' r='5' fill='{VERT}'/>")
    # 4 porte automatique
    o.append(f"<rect x='430' y='95' width='90' height='110' fill='#c9d6df' stroke='#555'/><line x1='475' y1='95' x2='475' y2='205' stroke='#555' stroke-width='3'/>"
             f"<rect x='455' y='82' width='40' height='10' fill='#555'/><circle cx='475' cy='87' r='3' fill='#e33'/>")
    # 5 feu
    o.append(f"<rect x='575' y='80' width='26' height='62' rx='5' fill='#333'/><circle cx='588' cy='92' r='7' fill='#c33'/><circle cx='588' cy='111' r='7' fill='#a80'/><circle cx='588' cy='130' r='7' fill='#3a3'/>"
             f"<rect x='585' y='142' width='6' height='63' fill='#555'/><rect x='592' y='160' width='12' height='16' rx='3' fill='#f2c230'/>")
    pos = [(70, 150), (205, 100), (360, 55), (475, 65), (600, 60)]
    for i in range(n):
        x, y = pos[i]
        o.append(repere(x, y, i + 1))
        if avec_noms:
            o.append(_txt(x, 228, NOMS[i], 10, gras=True, halo=True))
    return "".join(o) + "</svg>"


def demarche(titre="Déboguer : la démarche par essai et erreur"):
    """Cycle : écrire, tester, observer, trouver l'erreur, corriger (retour à tester)."""
    w, h = 640, 200
    et = ["écrire le programme", "le tester", "observer le robot", "trouver l'erreur", "corriger"]
    o = [f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' role='img' aria-label=\"{titre}\" {STYLE}>",
         f"<rect width='{w}' height='{h}' rx='12' fill='{FOND}'/>", _txt(w / 2, 24, titre, 14, gras=True)]
    for i, e in enumerate(et):
        x = 70 + i * 125
        o.append(f"<rect x='{x - 55}' y='70' width='110' height='50' rx='10' fill='#fff' stroke='{BLEU}' stroke-width='2'/>" + _txt(x, 100, e, 11, gras=True))
        if i < 4:
            o.append(f"<line x1='{x + 56}' y1='95' x2='{x + 68}' y2='95' stroke='{ENCRE}' stroke-width='2'/><polygon points='{x + 70},95 {x + 63},90 {x + 63},100' fill='{ENCRE}'/>")
    o.append(f"<path d='M570 122 C 560 175, 200 175, 195 124' fill='none' stroke='{ORANGE}' stroke-width='3' stroke-dasharray='7 4'/>"
             f"<polygon points='195,121 189,132 201,132' fill='{ORANGE}'/>" + _txt(380, 178, "on recommence jusqu'à ce que le robot réussisse", 11, ORANGE, gras=True))
    return "".join(o) + "</svg>"
