"""Identité du jeu « Le Traité perdu de Rome » : grades, palette, voix, portraits, direction artistique.
Grades = étapes d'un jeune stagiaire de l'Union européenne, du stagiaire au commissaire (les élèves reconstituent l'histoire
de l'Europe et retrouvent le Traité de Rome). Personnages inventés ; les personnes réelles ne parlent jamais."""

NOMS = {
    "mousse":     {"nom": "Jeune stagiaire",        "icone": "🌱", "equivalent": "≈ CE2", "profil": "énigmes courtes, vocabulaire simple (paix, charbon, acier, euro, drapeau ; avant, après), aides renforcées (premier indice offert, fiche mise en évidence)"},
    "matelot":    {"nom": "Stagiaire",              "icone": "📋", "equivalent": "≈ CM1", "profil": "repères : reconstruction, CECA, marché commun, institutions, symboles de l'Europe"},
    "timonier":   {"nom": "Rédacteur",              "icone": "📰", "equivalent": "≈ CM2", "profil": "cœur de programme : dates exactes (1945, 9 mai 1950, 1951, 1957, 1973, 1986, 1993, 2004, 2013, 1999, 2002, 2020), institutions, devise"},
    "lieutenant": {"nom": "Fonctionnaire européen", "icone": "🗂️", "equivalent": "≈ 6ᵉ",  "profil": "lecture de cartes et de frises, justification par la fiche, enchaînement des causes et des conséquences"},
    "second":     {"nom": "Commissaire",            "icone": "⭐", "equivalent": "≈ 5ᵉ",  "profil": "raisonnement en plusieurs étapes, dates exactes, mise en relation des cinq principes, justification"},
}

# Bleu européen, or du drapeau, bois des archives.
PALETTE = {
    "--ocean": "#1f4e79", "--abysse": "#0f2440", "--laiton": "#c9a227", "--laiton-clair": "#f0e2b6", "--laiton-fonce": "#7a5c10",
    "--acajou": "#7a5420", "--acajou-clair": "#9a7440", "--vertdegris": "#3f5f5a", "--ambre": "#f4ead0", "--cyan": "#d6e2ec",
    "--papier": "#f4f1ea", "--encre": "#1f2430", "--rouge": "#8a2f2a", "--vert": "#2f5f3a",
    "--panneau-haut": "#faf7f0", "--panneau-bas": "#e5e0d2", "--accent": "#1f4e79", "--accent-clair": "#dfe8f2",
    "--fond-carte": "#ffffff", "--fond-colonne": "#eae6da", "--bord-doux": "#a49a88", "--bord-clair": "#d8cfbe", "--rivet": "#7a5c10",
    "--plaque-haut": "rgba(31,40,48,.96)", "--plaque-bas": "rgba(15,20,28,.97)", "--cadre-haut": "rgba(31,78,121,.94)", "--cadre-bas": "rgba(15,36,64,.96)",
    "--laiton-profond": "#a07e1e", "--ombre-bouton": "#3a2a10", "--encre-bouton": "#1d1406", "--bareme-fond": "#1f4e79",
}

VOIX = {
    "lena":    {"edge": "fr-FR-VivienneMultilingualNeural", "nom": "Vivienne", "rate": 1.03, "pitch": 1.0},   # traductrice, chaleureuse
    "paul":    {"edge": "fr-FR-MauriceNeural",              "nom": "Maurice",  "rate": 0.92, "pitch": 0.98},   # grand-père, ému
    "theo":    {"edge": "fr-BE-GerardNeural",               "nom": "Gérard",   "rate": 0.96, "pitch": 0.98},   # mineur, grave
    "camille": {"edge": "fr-FR-DeniseNeural",               "nom": "Denise",   "rate": 1.02, "pitch": 1.0},   # archiviste, précise
    "marc":    {"edge": "fr-FR-HenriNeural",                "nom": "Henri",    "rate": 1.0,  "pitch": 1.0},   # guide, enthousiaste
    "sofia":   {"edge": "fr-FR-EloiseNeural",               "nom": "Éloise",   "rate": 1.04, "pitch": 1.02},  # étudiante, joyeuse
}

GUIDES = {1: "paul", 2: "theo", 3: "camille", 4: "marc", 5: "sofia"}

PORTRAITS = {
    "lena":    {"genre": "femme", "coiffure": "longue", "cheveux": "#5a4a30", "peau": "#e8c0a0", "habit": "#1f3a5f", "lunettes": False},
    "paul":    {"genre": "homme", "coiffure": "courte", "cheveux": "#d8d8d8", "peau": "#e0b896", "habit": "#6a6a6a", "barbe": False, "lunettes": True},
    "theo":    {"genre": "homme", "coiffure": "courte", "cheveux": "#3a2a1c", "peau": "#c99a7a", "habit": "#2f4a6e", "barbe": True, "lunettes": False},
    "camille": {"genre": "femme", "coiffure": "longue", "cheveux": "#1e1410", "peau": "#f0cdb3", "habit": "#8a8f94", "lunettes": True},
    "marc":    {"genre": "homme", "coiffure": "courte", "cheveux": "#6a5a44", "peau": "#e0b896", "habit": "#24262a", "barbe": False, "lunettes": False},
    "sofia":   {"genre": "femme", "coiffure": "longue", "cheveux": "#8a5a30", "peau": "#d9a47e", "habit": "#1f4e79", "lunettes": False},
}

STYLE_VISUEL = ("Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution soignée d'une salle d'archives et du Parlement "
                "européen à Bruxelles, tons de bleu, d'or et de bois, lumière douce et solennelle, aucune inscription lisible, grain fin.")
EPOQUE = ("Bruxelles, de nos jours : les archives de l'Union européenne et le Parlement européen. Les salles évoquent l'Europe de 1945 "
          "à aujourd'hui (photos d'archives, carte de la CECA, traités, hémicycle, symboles). Aucune personne réelle (jamais Robert "
          "Schuman ni Jean Monnet en personne), aucun enfant en danger.")
