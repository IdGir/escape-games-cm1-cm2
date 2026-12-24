# -*- coding: utf-8 -*-
"""Phrases des fiches (leçons CM2) du jeu « Mission Climat » (le climat local et le changement climatique, jeu n°26).
Utilisées mot pour mot : (1) dans lecons.json (gen_lecons.py), (2) dans les justifications des grades (climat_s*.py).
Ne modifier une phrase qu'ici. Chaque valeur chiffrée est sourcée et datée dans A-VERIFIER.md.
Sources : programme de sciences et technologie du cycle 3 (BO n° 24 du 11 juin 2026, annexe 2, CM2, « Le climat local ») ;
Météo-France (fiches climatologiques 1991-2020 de Dijon-Longvic, Marignane et Brest-Guipavas ; normales climatiques) ;
GIEC, AR6, groupe I (2021) ; SDES, Chiffres clés du climat, édition 2026 ; ministère de la Transition écologique (causes et
effets du changement climatique, TRACC, PNACC-3) ; Copernicus C3S (2025) ; ADEME ; série des vendanges de Beaune (Labbé et al., 2019)."""

# ---------------------------------------------------------------- Leçon 1 : météo ou climat ?
M_METEO = "La météo, c'est le temps qu'il fait à un endroit pendant quelques heures ou quelques jours : la température, la pluie, le vent, les nuages."
M_INSTRUMENTS = "On mesure la météo avec des instruments : le thermomètre pour la température, le pluviomètre pour les précipitations et l'anémomètre pour la vitesse du vent."
M_CLIMAT = "Le climat local, c'est l'ensemble des conditions météorologiques d'une région pendant de nombreuses années."
M_TRENTE = "Pour décrire un climat, Météo-France calcule des moyennes sur trente ans, appelées normales climatiques."
M_PERIODE = "Les normales utilisées aujourd'hui sont calculées sur la période de 1991 à 2020."
M_MOYENNES = "On décrit un climat surtout par la température moyenne et les précipitations moyennes de chaque mois."
M_UNJOUR = "Une journée froide ou un été pluvieux ne suffisent pas à dire que le climat change : il faut comparer des moyennes sur plusieurs décennies."
LECON_METEO = [("Le temps qu'il fait", [M_METEO, M_INSTRUMENTS]),
               ("Le climat, sur de longues années", [M_CLIMAT, M_TRENTE, M_PERIODE, M_MOYENNES]),
               ("Ne pas confondre", [M_UNJOUR])]

# ---------------------------------------------------------------- Leçon 2 : le climat de chez nous
C_CLIMATOGRAMME = "Un climatogramme est un graphique qui montre, pour chaque mois, la température moyenne par une courbe et les précipitations moyennes par des barres."
C_DIJON = "À Dijon, la température moyenne de l'année est de 11,4 °C et il tombe en moyenne 743 millimètres de pluie par an (Météo-France, 1991-2020)."
C_SAISONS = "À Dijon, l'hiver est frais, avec 2,7 °C en moyenne en janvier, et l'été est chaud, avec 20,8 °C en moyenne en juillet."
C_PLUIE = "À Dijon, il pleut tous les mois, sans saison vraiment sèche."
C_MARIGNANE = "Près de Marseille, à Marignane, il fait plus chaud toute l'année (15,9 °C en moyenne) et il pleut moins (532 millimètres par an), avec un été très sec."
C_BREST = "À Brest, au bord de l'océan, les hivers sont doux, les étés frais et il pleut beaucoup plus (1 230 millimètres par an), surtout en automne et en hiver."
C_COMPARER = "Pour comparer deux climats, on compare les mêmes mesures, calculées sur la même période."
LECON_CHEZNOUS = [("Lire un climatogramme", [C_CLIMATOGRAMME]),
                  ("Le climat de Dijon", [C_DIJON, C_SAISONS, C_PLUIE]),
                  ("Comparer avec d'autres lieux", [C_MARIGNANE, C_BREST, C_COMPARER])]

# ---------------------------------------------------------------- Leçon 3 : l'effet de serre
S_SOLEIL = "Le Soleil chauffe la surface de la Terre, et la Terre renvoie une partie de cette chaleur vers l'espace."
S_GAZ = "Certains gaz de l'atmosphère retiennent une partie de cette chaleur, un peu comme la vitre d'une serre : c'est l'effet de serre."
S_NATUREL = "L'effet de serre est naturel et utile : sans lui, la température moyenne de la Terre serait d'environ -18 °C au lieu d'environ 14 °C."
S_LISTE = "Les principaux gaz à effet de serre sont la vapeur d'eau, le dioxyde de carbone, le méthane et le protoxyde d'azote."
S_COMBUSTION = "En brûlant du charbon, du pétrole et du gaz pour se déplacer, se chauffer et produire de l'énergie, les êtres humains rejettent beaucoup de dioxyde de carbone."
S_AUTRES = "La déforestation rejette aussi du dioxyde de carbone, l'élevage des vaches produit du méthane et les engrais produisent du protoxyde d'azote."
S_RENFORCE = "Ces gaz renforcent l'effet de serre : la Terre garde plus de chaleur et se réchauffe."
S_GIEC = "Les scientifiques du GIEC concluent qu'il est sans équivoque que les activités humaines ont réchauffé le climat."
LECON_SERRE = [("Un effet naturel", [S_SOLEIL, S_GAZ, S_NATUREL, S_LISTE]),
               ("Les activités humaines", [S_COMBUSTION, S_AUTRES, S_RENFORCE]),
               ("Ce que disent les scientifiques", [S_GIEC])]

# ---------------------------------------------------------------- Leçon 4 : quelques conséquences
Q_MONDE = "Dans le monde, la décennie 2016-2025 a été plus chaude de 1,26 °C que la période 1850-1900."
Q_FRANCE = "En France métropolitaine, le réchauffement est plus fort : 2,2 °C sur la période 2016-2025 par rapport au début du XXe siècle."
Q_CHALEUR = "Les vagues de chaleur deviennent plus fréquentes : le record de Dijon, 39,5 °C, date du 24 juillet 2019."
Q_GLACIERS = "Les glaciers des Alpes et des Pyrénées fondent et reculent : le glacier d'Ossoue a perdu près de 50 mètres d'épaisseur entre 2001 et 2025."
Q_MER = "Le niveau moyen des mers a monté d'environ 20 centimètres entre 1901 et 2018, car la glace fond et l'eau de mer se dilate en se réchauffant."
Q_EAU = "Les sécheresses plus sévères et les pluies plus intenses changent la ressource en eau pour les rivières, les cultures et les villes."
Q_VENDANGES = "À Beaune, en Bourgogne, les vendanges ont lieu en moyenne treize jours plus tôt depuis 1988 qu'au cours des six siècles précédents."
Q_VIVANT = "Le calendrier du vivant se décale : certaines plantes fleurissent plus tôt et certains animaux migrent à d'autres dates ou vers le nord."
Q_INCERTITUDE = "Les scientifiques donnent leurs résultats avec des marges d'incertitude, mais toutes les mesures montrent le même réchauffement."
LECON_CONSEQUENCES = [("Il fait plus chaud", [Q_MONDE, Q_FRANCE, Q_CHALEUR]),
                      ("La glace et l'eau", [Q_GLACIERS, Q_MER, Q_EAU]),
                      ("Le vivant", [Q_VENDANGES, Q_VIVANT, Q_INCERTITUDE])]

# ---------------------------------------------------------------- Leçon 5 : atténuer ou s'adapter
A_ATTENUER = "Atténuer, c'est agir sur la cause : réduire les émissions de gaz à effet de serre pour limiter le réchauffement."
A_ADAPTER = "S'adapter, c'est agir sur les conséquences : se préparer à vivre avec un climat plus chaud."
A_POSTES = "Selon l'ADEME, l'empreinte carbone d'un Français vient surtout des transports, de l'alimentation et du logement."
A_GESTES = "Pour atténuer, on peut marcher, pédaler ou prendre le bus, éviter de gaspiller la nourriture, manger de saison, baisser un peu le chauffage et réparer ses objets."
A_ARBRES = "Pour s'adapter, on plante des arbres qui font de l'ombre, on végétalise les cours d'école et on économise l'eau."
A_CULTURES = "Les agriculteurs s'adaptent en choisissant des cultures et des variétés qui résistent mieux à la chaleur et à la sécheresse."
A_TRACC = "La France prépare son adaptation à un réchauffement de référence de 4 °C en 2100 sur son territoire métropolitain."
A_ENSEMBLE = "Les deux sont nécessaires et se décident ensemble : les gestes de chacun, les choix de l'école, de la commune et du pays."
LECON_AGIR = [("Deux façons d'agir", [A_ATTENUER, A_ADAPTER]),
              ("Atténuer", [A_POSTES, A_GESTES]),
              ("S'adapter", [A_ARBRES, A_CULTURES, A_TRACC, A_ENSEMBLE])]


def html(sections):
    return "".join(f"<h4>{h}</h4><p>{' '.join(ps)}</p>" for h, ps in sections)
