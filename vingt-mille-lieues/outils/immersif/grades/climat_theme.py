"""Identité du jeu « Mission Climat » : grades, palette, voix, portraits, direction artistique.
Grades = étapes d'un jeune climatologue, de l'apprenti observateur au responsable du rapport (les élèves rassemblent le rapport
du Centre Climat, centre de recherche imaginaire près de Dijon). Personnages inventés."""

NOMS = {
    "mousse":     {"nom": "Apprenti observateur",     "icone": "🌦️", "equivalent": "≈ CE2", "profil": "énigmes courtes, vocabulaire simple (temps qu'il fait, chaud, froid, pluie, glace, arbres), aides renforcées (premier indice offert, fiche mise en évidence)"},
    "matelot":    {"nom": "Jeune climatologue",       "icone": "🌡️", "equivalent": "≈ CM1", "profil": "repères : météo et climat, lire un climatogramme, l'effet de serre naturel, quelques conséquences, atténuer ou s'adapter"},
    "timonier":   {"nom": "Climatologue de terrain",  "icone": "📈", "equivalent": "≈ CM2", "profil": "cœur de programme : normales 1991-2020, trois climats comparés, gaz à effet de serre nommés, valeurs datées et sourcées, plan d'action"},
    "lieutenant": {"nom": "Chercheur du climat",      "icone": "🔬", "equivalent": "≈ 6ᵉ",  "profil": "lecture fine de graphiques et de documents, calculs d'écarts, justification par la fiche, distinction météo, climat et changement climatique"},
    "second":     {"nom": "Responsable du rapport",   "icone": "🌍", "equivalent": "≈ 5ᵉ",  "profil": "raisonnement en plusieurs étapes, faits sourcés et incertitudes, esprit critique face aux fausses informations, actions à plusieurs échelles"},
}

# Vert sauge, bleu ciel, ocre des champs de Bourgogne.
PALETTE = {
    "--ocean": "#2f6b5a", "--abysse": "#16332c", "--laiton": "#e0a43a", "--laiton-clair": "#f6e5bd", "--laiton-fonce": "#7a5418",
    "--acajou": "#7a5a3a", "--acajou-clair": "#9a7a58", "--vertdegris": "#4f6a6a", "--ambre": "#f3eedc", "--cyan": "#dcefe9",
    "--papier": "#f5f8f4", "--encre": "#1d2a26", "--rouge": "#9a3a2a", "--vert": "#2f6046",
    "--panneau-haut": "#fbfdfa", "--panneau-bas": "#e3eee8", "--accent": "#2f6f9f", "--accent-clair": "#e1edf6",
    "--fond-carte": "#ffffff", "--fond-colonne": "#e8f0ec", "--bord-doux": "#93aca2", "--bord-clair": "#cfe0d8", "--rivet": "#7a5418",
    "--plaque-haut": "rgba(20,40,34,.96)", "--plaque-bas": "rgba(12,28,24,.97)", "--cadre-haut": "rgba(47,107,90,.94)", "--cadre-bas": "rgba(22,51,44,.96)",
    "--laiton-profond": "#a87a24", "--ombre-bouton": "#3a2810", "--encre-bouton": "#1d1406", "--bareme-fond": "#2f6b5a",
}

VOIX = {
    "amina":  {"edge": "fr-FR-VivienneMultilingualNeural", "nom": "Vivienne", "rate": 1.02, "pitch": 1.0},   # climatologue, chaleureuse
    "lucas":  {"edge": "fr-FR-HenriNeural",                "nom": "Henri",    "rate": 1.03, "pitch": 1.0},   # technicien, concret
    "margot": {"edge": "fr-FR-DeniseNeural",               "nom": "Denise",   "rate": 1.0,  "pitch": 1.0},   # agricultrice, posée
    "samir":  {"edge": "fr-BE-GerardNeural",               "nom": "Gérard",   "rate": 1.0,  "pitch": 0.98},  # physicien, pédagogue
    "chloe":  {"edge": "fr-CH-ArianeNeural",               "nom": "Ariane",   "rate": 1.02, "pitch": 1.0},   # écologue, calme
    "lena":   {"edge": "fr-FR-EloiseNeural",               "nom": "Eloise",   "rate": 1.05, "pitch": 1.05},  # élève de CM2, enthousiaste
}

GUIDES = {1: "lucas", 2: "margot", 3: "samir", 4: "chloe", 5: "lena"}

PORTRAITS = {
    "amina":  {"genre": "femme", "coiffure": "longue", "cheveux": "#1e1410", "peau": "#8a5a3c", "habit": "#2f6b5a", "lunettes": True},
    "lucas":  {"genre": "homme", "coiffure": "courte", "cheveux": "#6a4a2a", "peau": "#f0cdb3", "habit": "#2f6f9f", "barbe": True, "lunettes": False},
    "margot": {"genre": "femme", "coiffure": "longue", "cheveux": "#b07a40", "peau": "#e8c0a0", "habit": "#7a5a3a", "lunettes": False},
    "samir":  {"genre": "homme", "coiffure": "courte", "cheveux": "#2a1c14", "peau": "#c99a7a", "habit": "#ffffff", "barbe": False, "lunettes": True},
    "chloe":  {"genre": "femme", "coiffure": "courte", "cheveux": "#3a2a1c", "peau": "#f0cdb3", "habit": "#5f8a7a", "lunettes": False},
    "lena":   {"genre": "femme", "coiffure": "longue", "cheveux": "#2a1c14", "peau": "#e0b896", "habit": "#e0a43a", "lunettes": False},
}

STYLE_VISUEL = ("Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, "
                "tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin.")
EPOQUE = ("De nos jours, le Centre Climat, centre de recherche imaginaire près de Dijon : station météo dans un pré, ferme et grange, "
          "laboratoire de l'atmosphère, salle des observations, salle du plan d'action. Aucune catastrophe, aucun incendie, aucune "
          "inondation dramatique, aucune personne réelle, aucun enfant en danger.")
