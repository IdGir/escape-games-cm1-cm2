"""Identité du jeu « Le Tour du monde en 80 jours » (version immersive) : grades, palette, voix, portraits, direction artistique.
Grades = étapes d'un voyageur, de l'apprenti voyageur au grand voyageur (les élèves accompagnent Phileas Fogg et reconstituent
son carnet de route). Personnages du roman de Jules Verne (domaine public) et une assistante inventée ; aucune personne réelle ne parle."""

NOMS = {
    "mousse":     {"nom": "Apprenti voyageur", "icone": "🎒", "equivalent": "≈ CE2", "profil": "énigmes courtes, vocabulaire simple (continent, océan, canal, chaud, froid, carte, heure), aides renforcées (premier indice offert, fiche mise en évidence)"},
    "matelot":    {"nom": "Voyageur",          "icone": "🧳", "equivalent": "≈ CM1", "profil": "repères : continents et océans, itinéraire vers l'est, grandes zones climatiques, échelle simple (1 cm = 100 km), heure dans un fuseau voisin"},
    "timonier":   {"nom": "Navigateur",        "icone": "🧭", "equivalent": "≈ CM2", "profil": "cœur de programme : équateur et hémisphères, canaux et détroits (1869, 1914), calcul avec l'altitude et l'échelle, fuseaux vers l'est et l'ouest, jour gagné"},
    "lieutenant": {"nom": "Explorateur",       "icone": "🔭", "equivalent": "≈ 6ᵉ",  "profil": "lecture de cartes et de schémas, calcul inverse avec l'échelle, justification par une phrase de la fiche"},
    "second":     {"nom": "Grand voyageur",    "icone": "🌍", "equivalent": "≈ 5ᵉ",  "profil": "raisonnement en plusieurs étapes, cartes du monde entier, calculs d'heures et d'altitude, justification"},
}

# Bleu canard des cartes marines, cuivre des instruments, papier des vieux atlas (couleurs du catalogue : #0f4c5c, #c08a3e).
PALETTE = {
    "--ocean": "#0f4c5c", "--abysse": "#082a33", "--laiton": "#c08a3e", "--laiton-clair": "#f1dfbf", "--laiton-fonce": "#7a5320",
    "--acajou": "#6e3b22", "--acajou-clair": "#93583a", "--vertdegris": "#3d6b63", "--ambre": "#f6ead2", "--cyan": "#d3e6ea",
    "--papier": "#f6efe0", "--encre": "#1d2a33", "--rouge": "#7a1f2b", "--vert": "#2f5f3a",
    "--panneau-haut": "#fbf6ec", "--panneau-bas": "#e9dfca", "--accent": "#0f4c5c", "--accent-clair": "#dcecef",
    "--fond-carte": "#ffffff", "--fond-colonne": "#ede4d2", "--bord-doux": "#a8987a", "--bord-clair": "#dccdb0", "--rivet": "#7a5320",
    "--plaque-haut": "rgba(20,34,40,.96)", "--plaque-bas": "rgba(8,20,26,.97)", "--cadre-haut": "rgba(15,76,92,.94)", "--cadre-bas": "rgba(8,42,51,.96)",
    "--laiton-profond": "#9a6a2a", "--ombre-bouton": "#3a2410", "--encre-bouton": "#1d1206", "--bareme-fond": "#0f4c5c",
}

VOIX = {
    "passepartout": {"edge": "fr-FR-RemyMultilingualNeural",    "nom": "Rémy",     "rate": 1.04, "pitch": 1.0},   # valet français, enjoué
    "fogg":         {"edge": "fr-FR-HenriNeural",               "nom": "Henri",    "rate": 0.94, "pitch": 0.98},  # gentleman flegmatique
    "fix":          {"edge": "fr-BE-GerardNeural",              "nom": "Gérard",   "rate": 0.98, "pitch": 0.96},  # policier soupçonneux
    "aouda":        {"edge": "fr-FR-DeniseNeural",              "nom": "Denise",   "rate": 0.98, "pitch": 1.0},   # jeune femme posée
    "mabel":        {"edge": "fr-FR-VivienneMultilingualNeural", "nom": "Vivienne", "rate": 1.05, "pitch": 1.02},  # assistante vive
}

GUIDES = {1: "fogg", 2: "fix", 3: "aouda", 4: "passepartout", 5: "mabel"}

PORTRAITS = {
    "passepartout": {"genre": "homme", "coiffure": "courte", "cheveux": "#5a3a22", "peau": "#efc9a8", "habit": "#7a1f2b", "barbe": False, "lunettes": False},
    "fogg":         {"genre": "homme", "coiffure": "courte", "cheveux": "#b9a27a", "peau": "#f0d2b6", "habit": "#1d2a33", "barbe": True, "lunettes": False},
    "fix":          {"genre": "homme", "coiffure": "courte", "cheveux": "#2a2018", "peau": "#e8c2a2", "habit": "#4a4a42", "barbe": True, "lunettes": False},
    "aouda":        {"genre": "femme", "coiffure": "longue", "cheveux": "#1a120c", "peau": "#b98058", "habit": "#0f4c5c", "lunettes": False},
    "mabel":        {"genre": "femme", "coiffure": "longue", "cheveux": "#8a4a22", "peau": "#f2d3bb", "habit": "#3d6b63", "lunettes": True},
}

STYLE_VISUEL = ("Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution soignée de l'année 1872 (époque victorienne), "
                "tons de bleu canard, de cuivre et de vieux papier, lumière naturelle chaude, aucune inscription lisible, grain fin.")
EPOQUE = ("Octobre à décembre 1872 : Londres, Suez, l'Inde, les États-Unis, Greenwich. Machines à vapeur, paquebots, trains, "
          "vêtements victoriens. Aucune personne réelle, aucun avion ni automobile, aucune violence.")
