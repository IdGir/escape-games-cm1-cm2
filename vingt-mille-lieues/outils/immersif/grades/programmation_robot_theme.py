"""Identité du jeu « Le Robot de l'atelier » : grades, palette, voix, portraits, direction artistique.
Grades = étapes d'un jeune programmeur de l'atelier de robotique (les élèves réparent le programme de sortie de Boulon).
Personnages inventés ; Boulon est un robot d'atelier sur roues, amical, jamais menaçant."""

NOMS = {
    "mousse":     {"nom": "Apprenti de l'atelier", "icone": "🔧", "equivalent": "≈ CE2", "profil": "programmes de 2 à 4 instructions, vocabulaire simple (avancer, tourner, ramasser ; droite, gauche), aides renforcées (premier indice offert, fiche mise en évidence)"},
    "matelot":    {"nom": "Opérateur",             "icone": "🕹️", "equivalent": "≈ CM1", "profil": "lire et traduire un programme, l'exécuter sur un quadrillage, premières boucles et règles « si … alors »"},
    "timonier":   {"nom": "Programmeur",           "icone": "💻", "equivalent": "≈ CM2", "profil": "cœur de programme : programmes plus longs, boucles et conditions repérées, débogage par essai et erreur"},
    "lieutenant": {"nom": "Ingénieur",             "icone": "📐", "equivalent": "≈ 6ᵉ",  "profil": "lecture d'un algorithme, justification par la fiche, boucles dans des séquences, conditions avec « sinon »"},
    "second":     {"nom": "Expert en robotique",   "icone": "🤖", "equivalent": "≈ 5ᵉ",  "profil": "raisonnement en plusieurs étapes, comparaison de programmes, choix du plus court, justification"},
}

# Bleu atelier, orange de sécurité, gris métal, vert « programme validé », papier technique.
PALETTE = {
    "--ocean": "#2b6c8f", "--abysse": "#16303f", "--laiton": "#e07a2e", "--laiton-clair": "#fbe3cf", "--laiton-fonce": "#7a3c0e",
    "--acajou": "#3e4a54", "--acajou-clair": "#6b7883", "--vertdegris": "#3f7d4e", "--ambre": "#f7e7d4", "--cyan": "#d6ecf5",
    "--papier": "#f4f7f8", "--encre": "#1f2a33", "--rouge": "#b33a2b", "--vert": "#3f7d4e",
    "--panneau-haut": "#fbfcfd", "--panneau-bas": "#e3eaee", "--accent": "#2b6c8f", "--accent-clair": "#dcebf2",
    "--fond-carte": "#ffffff", "--fond-colonne": "#e8eef1", "--bord-doux": "#93a3ae", "--bord-clair": "#cdd7dd", "--rivet": "#7a8a95",
    "--plaque-haut": "rgba(43,108,143,.96)", "--plaque-bas": "rgba(22,48,63,.97)", "--cadre-haut": "rgba(62,74,84,.94)", "--cadre-bas": "rgba(31,42,51,.96)",
    "--laiton-profond": "#c4621c", "--ombre-bouton": "#4a2508", "--encre-bouton": "#221004", "--bareme-fond": "#2b6c8f",
}

VOIX = {
    "maelle": {"edge": "fr-FR-VivienneMultilingualNeural", "nom": "Vivienne", "rate": 1.0,  "pitch": 1.0},    # roboticienne, enthousiaste
    "karim":  {"edge": "fr-FR-HenriNeural",                "nom": "Henri",    "rate": 1.02, "pitch": 1.0},    # technicien, blagueur
    "lou":    {"edge": "fr-FR-EloiseNeural",               "nom": "Eloise",   "rate": 1.03, "pitch": 1.03},   # élève de CM2, spontanée
    "samuel": {"edge": "fr-FR-RemyMultilingualNeural",     "nom": "Rémy",     "rate": 0.97, "pitch": 1.0},    # ingénieur, calme
    "boulon": {"edge": "fr-BE-GerardNeural",               "nom": "Gérard",   "rate": 0.94, "pitch": 0.92},   # robot, phrases courtes
}

GUIDES = {1: "maelle", 2: "karim", 3: "lou", 4: "samuel", 5: "boulon"}

PORTRAITS = {
    "maelle": {"genre": "femme", "coiffure": "longue", "cheveux": "#6b3b22", "peau": "#f0cdb3", "habit": "#2b6c8f", "lunettes": True},
    "karim":  {"genre": "homme", "coiffure": "courte", "cheveux": "#1e1410", "peau": "#c98f68", "habit": "#e07a2e", "barbe": True, "lunettes": False},
    "lou":    {"genre": "femme", "coiffure": "courte", "cheveux": "#2a1c14", "peau": "#8d5a3b", "habit": "#3f7d4e", "lunettes": False},
    "samuel": {"genre": "homme", "coiffure": "courte", "cheveux": "#b08a5a", "peau": "#f2d2bd", "habit": "#3e4a54", "barbe": False, "lunettes": True},
    "boulon": {"genre": "homme", "coiffure": "courte", "cheveux": "#7a8a95", "peau": "#c9d3da", "habit": "#2b6c8f", "barbe": False, "lunettes": False},
}

STYLE_VISUEL = ("Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), "
                "lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin.")
EPOQUE = ("Aujourd'hui, dans un atelier de robotique : le tableau des consignes, l'entrepôt au sol quadrillé, le coin du club de code, le hall des capteurs "
          "et la porte de sortie. Boulon est un petit robot d'atelier sur roues, amical, jamais menaçant. Aucune personne réelle, aucune marque.")
