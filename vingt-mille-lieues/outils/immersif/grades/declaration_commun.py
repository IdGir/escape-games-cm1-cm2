"""Outils communs aux blocs de grade du « Secret de la Déclaration » (declaration_s1.py … _s5.py)."""
import copy, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sources", "declaration", "donnees"))


def herite(base, type_, consigne, indices, j):
    """Bloc lieutenant : les données du grade timonier (CM2), une consigne qui demande la justification, et la justification."""
    b = {k: copy.deepcopy(v) for k, v in base.items() if k not in ("dialogue", "consigne", "indices", "type", "justification")}
    return {"type": type_, **b, "consigne": consigne, "indices": list(indices), "justification": j}


def plan(titre, colonnes, cases, etiquettes, consigne, indices, j=None):
    b = {"type": "plan", "titre": titre, "colonnes": colonnes, "cases": [{"libelle": f"Repère {i + 1}", "reponse": r} for i, r in enumerate(cases)],
         "etiquettes": list(etiquettes), "consigne": consigne, "indices": list(indices)}
    if j:
        b["justification"] = j
    return b
