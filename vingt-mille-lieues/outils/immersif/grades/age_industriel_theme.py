"""Identité du jeu « L'Exposition universelle » : grades, palette, voix, portraits, direction artistique.
Grades = étapes d'un jeune reporter de 1900, du crieur de journaux au rédacteur en chef (les élèves remplissent le pavillon du Travail).
Bilan nuancé de l'âge industriel ; personnages inventés ; les personnes réelles ne parlent jamais."""

NOMS = {
    "mousse":     {"nom": "Petit crieur de journaux", "icone": "📰", "equivalent": "≈ CE2", "profil": "énigmes courtes, vocabulaire simple (charbon, vapeur, mine, usine, magasin, train ; avant, après), aides renforcées (premier indice offert, fiche mise en évidence)"},
    "matelot":    {"nom": "Apprenti reporter",        "icone": "✏️", "equivalent": "≈ CM1", "profil": "repères : machine à vapeur, mine, usine et atelier, lois sur le travail des enfants, grands magasins, tour Eiffel, métro"},
    "timonier":   {"nom": "Reporter",                 "icone": "📷", "equivalent": "≈ CM2", "profil": "cœur de programme : dates exactes (1769, 1836, 1841, 1874, 1892, 1852, 1865, 1889, 1900), Le Creusot et Montceau, ville industrielle, bilan nuancé"},
    "lieutenant": {"nom": "Grand reporter",           "icone": "🗞️", "equivalent": "≈ 6ᵉ",  "profil": "lecture de schémas et de textes de loi, justification par la fiche, causes et conséquences enchaînées"},
    "second":     {"nom": "Rédacteur en chef",        "icone": "🖋️", "equivalent": "≈ 5ᵉ",  "profil": "raisonnement en plusieurs étapes, calculs de durées, nuances (progrès et revers), mise en relation des cinq témoignages, justification"},
}

# Fer, suie, laiton des machines, rouge brique des usines, papier de journal.
PALETTE = {
    "--ocean": "#2f4a6e", "--abysse": "#1b232c", "--laiton": "#c08a3e", "--laiton-clair": "#f0e0c0", "--laiton-fonce": "#6a4a20",
    "--acajou": "#7a3a2a", "--acajou-clair": "#9a5f4a", "--vertdegris": "#4f6a64", "--ambre": "#f2e1c0", "--cyan": "#d8e0e8",
    "--papier": "#f4efe4", "--encre": "#24262a", "--rouge": "#9a3a2a", "--vert": "#3f6a46",
    "--panneau-haut": "#faf7f0", "--panneau-bas": "#e7e0d0", "--accent": "#7a3a2a", "--accent-clair": "#f1e2dc",
    "--fond-carte": "#ffffff", "--fond-colonne": "#ece6da", "--bord-doux": "#a49a88", "--bord-clair": "#d8cfbe", "--rivet": "#7a5a2c",
    "--plaque-haut": "rgba(47,52,60,.96)", "--plaque-bas": "rgba(27,30,36,.97)", "--cadre-haut": "rgba(122,58,42,.94)", "--cadre-bas": "rgba(62,30,22,.96)",
    "--laiton-profond": "#a0702e", "--ombre-bouton": "#3a2810", "--encre-bouton": "#1d1406", "--bareme-fond": "#2f4a6e",
}

VOIX = {
    "emile":    {"edge": "fr-FR-HenriNeural",                "nom": "Henri",    "rate": 1.0,  "pitch": 1.0},   # ingénieur, passionné
    "joseph":   {"edge": "fr-BE-GerardNeural",               "nom": "Gérard",   "rate": 0.96, "pitch": 0.98},  # mineur, grave
    "marie":    {"edge": "fr-FR-DeniseNeural",               "nom": "Denise",   "rate": 1.02, "pitch": 1.0},   # ouvrière, déterminée
    "celeste":  {"edge": "fr-FR-VivienneMultilingualNeural", "nom": "Vivienne", "rate": 1.03, "pitch": 1.02},  # vendeuse, vive
    "augustin": {"edge": "fr-FR-RemyMultilingualNeural",     "nom": "Rémy",     "rate": 0.97, "pitch": 1.0},   # inspecteur, posé
}

GUIDES = {1: "emile", 2: "joseph", 3: "marie", 4: "celeste", 5: "augustin"}

PORTRAITS = {
    "emile":    {"genre": "homme", "coiffure": "courte", "cheveux": "#3a2416", "peau": "#e8c0a0", "habit": "#6a4a20", "barbe": True, "lunettes": False},
    "joseph":   {"genre": "homme", "coiffure": "courte", "cheveux": "#2a1c14", "peau": "#c99a7a", "habit": "#2f4a6e", "barbe": True, "lunettes": False},
    "marie":    {"genre": "femme", "coiffure": "longue", "cheveux": "#8a5a30", "peau": "#f0cdb3", "habit": "#8a8f94", "lunettes": False},
    "celeste":  {"genre": "femme", "coiffure": "longue", "cheveux": "#1e1410", "peau": "#d9a47e", "habit": "#24262a", "lunettes": False},
    "augustin": {"genre": "homme", "coiffure": "courte", "cheveux": "#9a9a9a", "peau": "#e0b896", "habit": "#24262a", "barbe": True, "lunettes": True},
}

STYLE_VISUEL = ("Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France industrielle de 1900, "
                "tons de fer, de suie et de laiton, lumière naturelle et lueurs de four, atmosphère de musée vivant, aucune inscription lisible, grain fin.")
EPOQUE = ("France de 1900 : la halle des forges du Creusot, le carreau d'une mine de Montceau-les-Mines, la salle d'une filature de laine, "
          "le hall d'un grand magasin parisien, un pavillon de l'Exposition universelle au pied de la tour Eiffel. Aucune personne réelle "
          "(jamais Gustave Eiffel ni les Schneider en personne), aucun accident, aucun enfant en danger.")
