# -*- coding: utf-8 -*-
"""Schémas SVG du jeu « Le Labo des illusions » (le cerveau), tracés par script (jamais par IA) :
tête de profil (crâne, cerveau, cervelet, moelle épinière, œil) avec repères numérotés pour l'énigme « plan »,
chaîne de la perception, illusion de Müller-Lyer avec règle graduée, projecteur de l'attention, chemin de la mémoire.
Aucune information n'est portée par la seule couleur (étiquettes et numéros)."""

POLICE = "font-family='Atkinson Hyperlegible,Arial,sans-serif'"
STYLE = "style='max-width:100%;height:auto;display:block;margin:10px auto'"
FOND, ENCRE, VIOLET, ROSE, BLEU, GRIS = "#f3f0f8", "#24203a", "#5b3f8c", "#e8b4c8", "#3a6ea5", "#8a8798"


def repere(x, y, n, couleur=VIOLET):
    return (f"<circle cx='{x}' cy='{y}' r='14' fill='{couleur}' stroke='#fff' stroke-width='2'/>"
            f"<text x='{x}' y='{y + 5}' text-anchor='middle' font-size='14' font-weight='700' fill='#fff' {POLICE}>{n}</text>")


def txt(x, y, s, taille=12, coul=ENCRE, gras=False, ancre="middle"):
    return (f"<text x='{x}' y='{y}' text-anchor='{ancre}' font-size='{taille}'" + (" font-weight='700'" if gras else "")
            + f" fill='{coul}' {POLICE}>{s}</text>")


def cadre(titre, h=360, w=640):
    return [f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' role='img' aria-label=\"{titre}\" {STYLE}>",
            f"<rect width='{w}' height='{h}' rx='12' fill='{FOND}'/>", txt(w / 2, 24, titre, 15, gras=True)]


def fleche(x1, y1, x2, y2, coul=ENCRE):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 10 * math.cos(a - 0.4), y2 - 10 * math.sin(a - 0.4))
    p2 = (x2 - 10 * math.cos(a + 0.4), y2 - 10 * math.sin(a + 0.4))
    return (f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{coul}' stroke-width='3'/>"
            f"<polygon points='{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}' fill='{coul}'/>")


# ------------------------------------------------------------------ tête de profil (salle 1)
PARTIES = ["le crâne", "le cerveau", "la moelle épinière", "l'œil", "le cervelet"]
# repères : 1 crâne (os), 2 cerveau, 3 moelle épinière, 4 œil, 5 cervelet
POS = [(250, 62), (300, 140), (372, 318), (188, 180), (392, 222)]


def tete(n=5, titre="La tête vue de profil (schéma simplifié)", avec_noms=False):
    o = cadre(titre, 380)
    # visage et cou (profil tourné vers la gauche)
    o.append("<path d='M200,70 C150,90 140,150 150,190 L130,215 L150,225 L148,250 C150,270 175,280 205,282 L230,300 L232,360 L420,360 L410,300 C470,260 480,170 450,110 C420,60 300,40 200,70 z' fill='#f2d6c0' stroke='#b08a6e' stroke-width='2'/>")
    # crâne (os)
    o.append("<path d='M190,150 C185,95 240,60 320,62 C400,64 455,110 450,180 C448,215 430,240 405,252 L380,252 C420,230 435,200 432,170 C430,110 380,82 320,82 C255,82 208,110 206,150 z' fill='#ece6d8' stroke='#8f8670' stroke-width='2'/>")
    # cerveau
    o.append("<path d='M212,160 C205,110 255,88 318,88 C385,88 425,120 425,170 C425,195 410,212 388,215 C360,218 330,212 300,214 C265,216 220,205 212,160 z' fill='#e8b4c8' stroke='#9a5d78' stroke-width='2'/>")
    for d in ("M250,120 C270,135 290,118 310,132", "M320,110 C340,128 360,112 380,130", "M240,170 C265,160 285,182 310,170", "M330,165 C350,180 375,160 400,175", "M280,195 C300,185 320,200 345,190"):
        o.append(f"<path d='{d}' fill='none' stroke='#9a5d78' stroke-width='2'/>")
    # cervelet
    o.append("<path d='M360,218 C385,214 412,218 418,236 C410,252 380,254 362,244 C352,236 352,224 360,218 z' fill='#d6a0b8' stroke='#9a5d78' stroke-width='2'/>")
    for y in (226, 234, 242):
        o.append(f"<line x1='366' y1='{y}' x2='410' y2='{y}' stroke='#9a5d78' stroke-width='1'/>")
    # moelle épinière
    o.append("<path d='M345,226 C350,260 355,300 352,358 L368,358 C370,300 366,258 360,222 z' fill='#e0c46a' stroke='#8a7520' stroke-width='2'/>")
    # œil
    o.append("<ellipse cx='176' cy='160' rx='14' ry='9' fill='#fff' stroke='#5a4a3a' stroke-width='2'/><circle cx='170' cy='160' r='5' fill='#3a6ea5'/>")
    o.append("<path d='M188,160 C205,158 220,152 232,150' fill='none' stroke='#8a7520' stroke-width='2' stroke-dasharray='4 3'/>")
    for i in range(n):
        x, y = POS[i]
        o.append(repere(x, y, i + 1))
        if avec_noms:
            o.append(txt(x + 22, y + 5, PARTIES[i], 13, gras=True, ancre="start"))
    o.append(txt(320, 374, "Les numéros repèrent les parties ; les couleurs ne sont pas nécessaires pour répondre.", 11, GRIS))
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------ chaîne de la perception (salle 2)
def chaine(titre="Du stimulus à la réponse : le chemin d'un message"):
    o = cadre(titre, 230, 680)
    etapes = [("1. Un stimulus", "la lumière, un son"), ("2. Un organe des sens", "l'œil, l'oreille"), ("3. Un nerf", "le message nerveux"),
              ("4. Le cerveau", "il perçoit, il décide"), ("5. Une réponse", "un mouvement")]
    for i, (t, s) in enumerate(etapes):
        x = 20 + i * 132
        o.append(f"<rect x='{x}' y='70' width='112' height='90' rx='12' fill='#fff' stroke='{VIOLET}' stroke-width='2'/>")
        o.append(txt(x + 56, 105, t, 12, gras=True))
        o.append(txt(x + 56, 130, s, 11, GRIS))
        if i < 4:
            o.append(fleche(x + 114, 115, x + 130, 115, VIOLET))
    o.append(txt(340, 200, "Le message va de l'organe des sens au cerveau par un nerf ; le cerveau commande la réponse.", 12))
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------ Müller-Lyer avec règle (salle 3)
CM = 40  # unités par centimètre


def muller(a=6, b=6, titre="Deux traits à mesurer", regle=True):
    o = cadre(titre, 300, 640)
    x0 = 120

    def trait(y, lon, dehors):
        x1, x2 = x0, x0 + lon * CM
        s = [f"<line x1='{x1}' y1='{y}' x2='{x2}' y2='{y}' stroke='{ENCRE}' stroke-width='4'/>"]
        d = -1 if dehors else 1
        for x, sens in ((x1, 1), (x2, -1)):
            s.append(f"<line x1='{x}' y1='{y}' x2='{x + sens * d * 22}' y2='{y - 18}' stroke='{ENCRE}' stroke-width='3'/>")
            s.append(f"<line x1='{x}' y1='{y}' x2='{x + sens * d * 22}' y2='{y + 18}' stroke='{ENCRE}' stroke-width='3'/>")
        return "".join(s)
    o.append(txt(60, 85, "Trait A", 13, gras=True))
    o.append(trait(80, a, True))
    o.append(txt(60, 185, "Trait B", 13, gras=True))
    o.append(trait(180, b, False))
    if regle:
        y = 240
        o.append(f"<rect x='{x0 - 10}' y='{y}' width='{8 * CM + 20}' height='36' fill='#f6e7b0' stroke='#8a7520'/>")
        for i in range(9):
            x = x0 + i * CM
            o.append(f"<line x1='{x}' y1='{y}' x2='{x}' y2='{y + 14}' stroke='{ENCRE}' stroke-width='2'/>")
            o.append(txt(x, y + 30, str(i), 12))
        o.append(txt(x0 + 8 * CM + 40, y + 24, "cm", 12))
        for yy in (80, 180):
            for x in (x0, x0 + max(a, b) * CM):
                pass
        o.append(f"<line x1='{x0}' y1='60' x2='{x0}' y2='240' stroke='{GRIS}' stroke-dasharray='4 4'/>")
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------ attention (salle 4)
def projecteur(titre="L'attention, comme un projecteur"):
    o = cadre(titre, 260, 640)
    o.append(f"<polygon points='90,130 330,60 330,200' fill='#fff3b0' stroke='#c9a227'/>")
    o.append(f"<rect x='40' y='110' width='60' height='40' rx='8' fill='{VIOLET}'/>")
    o.append(txt(70, 175, "l'attention", 12, gras=True))
    o.append(txt(330, 135, "la tâche choisie", 14, gras=True, ancre="end"))
    for i, (t, y) in enumerate((("un bruit", 60), ("un écran", 110), ("une notification", 160), ("un camarade qui parle", 210))):
        o.append(f"<rect x='420' y='{y - 20}' width='190' height='30' rx='8' fill='#fff' stroke='{GRIS}' stroke-dasharray='5 4'/>")
        o.append(txt(515, y, t, 12, GRIS))
    o.append(txt(320, 245, "Ce qui est dans le faisceau est bien traité ; le reste est laissé dans l'ombre.", 12))
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------ mémoire (salle 5)
def memoire(titre="Le chemin d'une information dans la mémoire"):
    o = cadre(titre, 250, 680)
    boites = [("une information", 20), ("l'attention", 160), ("la mémoire à court terme", 300), ("la mémoire à long terme", 500)]
    for t, x in boites:
        w = 160 if "mémoire" in t else 120
        o.append(f"<rect x='{x}' y='80' width='{w}' height='60' rx='12' fill='#fff' stroke='{VIOLET}' stroke-width='2'/>")
        o.append(txt(x + w / 2, 115, t, 12, gras=True))
    o.append(fleche(140, 110, 158, 110, VIOLET))
    o.append(fleche(280, 110, 298, 110, VIOLET))
    o.append(fleche(460, 110, 498, 110, VIOLET))
    o.append(txt(480, 170, "se tester, répéter en espaçant,", 12))
    o.append(txt(480, 188, "regrouper, associer, dormir", 12))
    o.append(txt(340, 230, "Sans attention, l'information ne va pas plus loin ; sans répétition, elle s'oublie vite.", 12))
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------ Stroop des nombres (salle 4, sans couleur)
def stroop(lignes, titre="Combien de mots sur chaque ligne ?"):
    """lignes : [(mot, nombre de fois)] ; on demande de COMPTER les mots, pas de les lire."""
    l = "".join(f"<div style='font-size:1.5em;letter-spacing:2px;margin:4px 0'><b>Ligne {i + 1} :</b> " + " ".join([m] * k) + "</div>"
                for i, (m, k) in enumerate(lignes))
    return f"<div class='doc-carnet' style='text-align:center'><b>{titre}</b>{l}</div>"
