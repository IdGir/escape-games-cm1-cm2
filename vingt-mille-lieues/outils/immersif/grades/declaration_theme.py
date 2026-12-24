"""Identité du jeu « Le Secret de la Déclaration » : grades, palette, voix, portraits, direction artistique.
Grades = étapes d'un métier de l'imprimé en 1789, du petit colporteur au député (les élèves aident Jeanne, maîtresse imprimeuse,
à ouvrir le coffre où attend la forme d'imprimerie de la Déclaration). Personnages inventés ; les personnes réelles ne parlent jamais."""

NOMS = {
    "mousse":     {"nom": "Petit colporteur",    "icone": "🗞️", "equivalent": "≈ CE2", "profil": "énigmes courtes, vocabulaire simple (roi, clergé, noblesse, tiers état, pain, Bastille, liberté, égalité ; avant, après), aides renforcées (premier indice offert, fiche mise en évidence)"},
    "matelot":    {"nom": "Apprenti imprimeur",  "icone": "🖋️", "equivalent": "≈ CM1", "profil": "repères du programme : société d'ordres, cahiers de doléances, États généraux, 14 juillet, nuit du 4 août, Déclaration, marche des femmes"},
    "timonier":   {"nom": "Compagnon imprimeur", "icone": "📜", "equivalent": "≈ CM2", "profil": "dates exactes (5 mai, 17 et 20 juin, 9 et 14 juillet, 4 et 26 août, 5-6 octobre 1789), philosophes des Lumières et leurs livres, articles de la Déclaration"},
    "lieutenant": {"nom": "Journaliste",         "icone": "📰", "equivalent": "≈ 6ᵉ",  "profil": "lecture de documents et de schémas, justification par une phrase de la fiche"},
    "second":     {"nom": "Député",              "icone": "🏛️", "equivalent": "≈ 5ᵉ",  "profil": "raisonnement en plusieurs étapes, causes et conséquences, pièges, justification par une phrase de la fiche"},
}

# Bleu et rouge de 1789, papier ancien, bois de la presse.
PALETTE = {
    "--ocean": "#1d3a8a", "--abysse": "#0f1d45", "--laiton": "#c9a227", "--laiton-clair": "#f0e2b6", "--laiton-fonce": "#7a5c10",
    "--acajou": "#6b4423", "--acajou-clair": "#8f6a43", "--vertdegris": "#4a5a52", "--ambre": "#f4ead0", "--cyan": "#dfe4ef",
    "--papier": "#f6f0e1", "--encre": "#22201c", "--rouge": "#b22222", "--vert": "#2f5f3a",
    "--panneau-haut": "#fbf7ee", "--panneau-bas": "#e8dfcc", "--accent": "#1d3a8a", "--accent-clair": "#e1e6f3",
    "--fond-carte": "#ffffff", "--fond-colonne": "#ece4d2", "--bord-doux": "#a8987c", "--bord-clair": "#dacfb8", "--rivet": "#7a5c10",
    "--plaque-haut": "rgba(34,30,26,.96)", "--plaque-bas": "rgba(20,18,16,.97)", "--cadre-haut": "rgba(29,58,138,.94)", "--cadre-bas": "rgba(15,29,69,.96)",
    "--laiton-profond": "#a07e1e", "--ombre-bouton": "#3a2a10", "--encre-bouton": "#1d1406", "--bareme-fond": "#1d3a8a",
}

VOIX = {
    "colette": {"edge": "fr-FR-EloiseNeural",              "nom": "Éloise",   "rate": 1.04, "pitch": 1.05},   # apprentie, vive
    "margot":  {"edge": "fr-FR-VivienneMultilingualNeural", "nom": "Vivienne", "rate": 1.0,  "pitch": 1.02},  # fille de paysans, franche
    "etienne": {"edge": "fr-FR-RemyMultilingualNeural",    "nom": "Rémy",     "rate": 1.02, "pitch": 1.0},    # jeune secrétaire, enthousiaste
    "rose":    {"edge": "fr-BE-CharlineNeural",            "nom": "Charline", "rate": 1.03, "pitch": 1.0},    # fille du faubourg, émue
    "basile":  {"edge": "fr-FR-HenriNeural",               "nom": "Henri",    "rate": 0.92, "pitch": 0.95},   # vieil huissier, posé
    "jeanne":  {"edge": "fr-FR-DeniseNeural",              "nom": "Denise",   "rate": 0.98, "pitch": 1.0},    # imprimeuse, déterminée
}

GUIDES = {1: "margot", 2: "etienne", 3: "rose", 4: "basile", 5: "jeanne"}

PORTRAITS = {
    "colette": {"genre": "femme", "coiffure": "longue", "cheveux": "#7a4a20", "peau": "#f0cdb3", "habit": "#8a5a3a", "lunettes": False},
    "margot":  {"genre": "femme", "coiffure": "longue", "cheveux": "#c8963c", "peau": "#e8c0a0", "habit": "#6f7a4a", "lunettes": False},
    "etienne": {"genre": "homme", "coiffure": "courte", "cheveux": "#3a2a1c", "peau": "#e0b896", "habit": "#1d3a8a", "barbe": False, "lunettes": False},
    "rose":    {"genre": "femme", "coiffure": "longue", "cheveux": "#2a1a10", "peau": "#c99a7a", "habit": "#b22222", "lunettes": False},
    "basile":  {"genre": "homme", "coiffure": "courte", "cheveux": "#d8d8d8", "peau": "#e0b896", "habit": "#24262a", "barbe": False, "lunettes": True},
    "jeanne":  {"genre": "femme", "coiffure": "longue", "cheveux": "#5a3a20", "peau": "#e8c0a0", "habit": "#4a4f5a", "lunettes": False},
}

STYLE_VISUEL = ("Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de "
                "bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin.")
EPOQUE = ("France, de mars à octobre 1789 : un village d'Île-de-France, Versailles (salle du Jeu de paume, salle des Menus-Plaisirs), "
          "le faubourg Saint-Antoine à Paris, une imprimerie de la rue Saint-Jacques. Aucune personne réelle (jamais Louis XVI, "
          "Marie-Antoinette, Mirabeau ni Robespierre en personne), aucune violence montrée.")
