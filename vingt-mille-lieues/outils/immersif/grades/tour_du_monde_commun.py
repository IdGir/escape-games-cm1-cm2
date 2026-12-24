"""Outils communs aux grades du « Tour du monde en 80 jours » : accès aux fiches (fiches.py), aux cartes SVG (cartes.py,
tracées par script) et constructeur de l'énigme « plan » (repères numérotés à étiqueter)."""
import os, sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sources", "tour-du-monde")
if SRC not in sys.path:
    sys.path.insert(0, SRC)
import cartes as C          # noqa: E402
import fiches as F          # noqa: E402
from aide import _b         # noqa: E402

FICHES = {1: "« Le planisphère : continents et océans »", 2: "« Se déplacer dans le monde : itinéraire, canaux et détroits »",
          3: "« Les climats et les paysages du monde »", 4: "« Lire une carte : légende, échelle et transports »",
          5: "« Méridiens, parallèles et fuseaux horaires »"}


def plan(consigne, titre, colonnes, reponses, etiquettes, indices, j=None):
    """Énigme « plan » : repère i → reponses[i-1] ; etiquettes = réponses + leurres éventuels."""
    return _b("plan", consigne, indices, j, titre=titre, colonnes=colonnes,
              cases=[{"libelle": f"Repère {i + 1}", "reponse": r} for i, r in enumerate(reponses)], etiquettes=list(etiquettes))
