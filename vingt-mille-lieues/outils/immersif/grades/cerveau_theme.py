"""Identité du jeu « Le Labo des illusions » : grades, palette, voix, portraits, direction artistique.
Grades = étapes d'un apprenti du laboratoire, du curieux au directeur de recherche (les élèves mènent cinq expériences
sur leur propre cerveau). Personnages inventés."""

NOMS = {
    "mousse":     {"nom": "Curieux du labo",          "icone": "🔎", "equivalent": "≈ CE2", "profil": "énigmes courtes, vocabulaire simple (tête, crâne, yeux, oreilles, se souvenir), aides renforcées (premier indice offert, fiche mise en évidence)"},
    "matelot":    {"nom": "Apprenti neuroscientifique", "icone": "🧪", "equivalent": "≈ CM1", "profil": "repères : le cerveau dans le crâne, ses fonctions, les cinq sens, les illusions, l'attention, des astuces pour retenir"},
    "timonier":   {"nom": "Assistant de recherche",   "icone": "🔬", "equivalent": "≈ CM2", "profil": "cœur de programme : récepteurs et message nerveux, tache aveugle, limites de l'attention, mémoire à court et à long terme, consolidation"},
    "lieutenant": {"nom": "Chercheur",                "icone": "📊", "equivalent": "≈ 6ᵉ",  "profil": "lecture de schémas, mesures, justification par la fiche, distinction perception et réalité"},
    "second":     {"nom": "Directeur de recherche",   "icone": "🧠", "equivalent": "≈ 5ᵉ",  "profil": "raisonnement en plusieurs étapes, protocoles d'expérience, mise en relation des cinq notions, justification"},
}

# Violet du cerveau, rose poudré, bois clair du laboratoire.
PALETTE = {
    "--ocean": "#4b3478", "--abysse": "#231838", "--laiton": "#d9a441", "--laiton-clair": "#f4e3bd", "--laiton-fonce": "#7a5618",
    "--acajou": "#7a5a3a", "--acajou-clair": "#9a7a58", "--vertdegris": "#4f6a6a", "--ambre": "#f6ecda", "--cyan": "#e4dcf0",
    "--papier": "#f7f3f8", "--encre": "#221c30", "--rouge": "#8a2f4a", "--vert": "#2f6046",
    "--panneau-haut": "#fbf8fc", "--panneau-bas": "#e9e2ef", "--accent": "#5b3f8c", "--accent-clair": "#ebe3f5",
    "--fond-carte": "#ffffff", "--fond-colonne": "#ece6f1", "--bord-doux": "#a296b0", "--bord-clair": "#d9cfe3", "--rivet": "#7a5618",
    "--plaque-haut": "rgba(34,26,48,.96)", "--plaque-bas": "rgba(20,14,30,.97)", "--cadre-haut": "rgba(75,52,120,.94)", "--cadre-bas": "rgba(35,24,56,.96)",
    "--laiton-profond": "#a87a24", "--ombre-bouton": "#3a2810", "--encre-bouton": "#1d1406", "--bareme-fond": "#4b3478",
}

VOIX = {
    "ines":  {"edge": "fr-FR-VivienneMultilingualNeural", "nom": "Vivienne", "rate": 1.03, "pitch": 1.0},   # chercheuse, rassurante
    "hugo":  {"edge": "fr-FR-HenriNeural",                "nom": "Henri",    "rate": 0.98, "pitch": 0.98},  # professeur, posé
    "nora":  {"edge": "fr-FR-DeniseNeural",               "nom": "Denise",   "rate": 1.05, "pitch": 1.0},   # ingénieure, vive
    "malik": {"edge": "fr-BE-GerardNeural",               "nom": "Gérard",   "rate": 1.04, "pitch": 1.0},   # médiateur, joueur
    "jade":  {"edge": "fr-BE-CharlineNeural",             "nom": "Charline", "rate": 0.98, "pitch": 1.0},   # psychologue, douce
    "tom":   {"edge": "fr-FR-RemyMultilingualNeural",     "nom": "Remy",     "rate": 1.05, "pitch": 1.15},  # élève de CM2, enthousiaste
}

GUIDES = {1: "hugo", 2: "nora", 3: "malik", 4: "jade", 5: "tom"}

PORTRAITS = {
    "ines":  {"genre": "femme", "coiffure": "longue", "cheveux": "#2a1c14", "peau": "#c99a7a", "habit": "#ffffff", "lunettes": True},
    "hugo":  {"genre": "homme", "coiffure": "courte", "cheveux": "#9a9a9a", "peau": "#e8c0a0", "habit": "#3a3f5a", "barbe": True, "lunettes": True},
    "nora":  {"genre": "femme", "coiffure": "courte", "cheveux": "#8a4a2a", "peau": "#f0cdb3", "habit": "#4b3478", "lunettes": False},
    "malik": {"genre": "homme", "coiffure": "courte", "cheveux": "#1e1410", "peau": "#a8785a", "habit": "#d9a441", "barbe": False, "lunettes": False},
    "jade":  {"genre": "femme", "coiffure": "longue", "cheveux": "#3a2a1c", "peau": "#e0b896", "habit": "#5f8a7a", "lunettes": False},
    "tom":   {"genre": "homme", "coiffure": "courte", "cheveux": "#b08a50", "peau": "#f0cdb3", "habit": "#3a6ea5", "barbe": False, "lunettes": False},
}

STYLE_VISUEL = ("Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au "
                "cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin.")
EPOQUE = ("De nos jours, un laboratoire de sciences du cerveau ouvert au public, le Labo des illusions : salle d'anatomie avec un modèle "
          "en plastique, labo des sens, galerie d'illusions, salle sombre du projecteur, salle des souvenirs. Aucun hôpital, aucune "
          "chirurgie, aucun vrai cerveau, aucune personne réelle, aucun enfant en danger.")
