#!/usr/bin/env python3
"""Construit immersifs/declaration/ (variante immersive à 5 grades du « Secret de la Déclaration ») de bout en bout.

    python vingt-mille-lieues/outils/immersif/sources/declaration/construire.py

Le jeu d'origine declaration/ (ancienne structure, énigmes écrites en dur dans js/enigmes.js) n'est NI lu NI modifié :
migrer-jeu.py ne le prend pas. Les données sources au format « salles » sont écrites ici par script (donnees/gen_*.py) puis :
  1. donnees/gen_enigmes.py, gen_dialogues.py, gen_lecons.py  → sources/declaration/assets/data/*.json
  2. migrer-jeu.py sources/declaration --vers immersifs/declaration --theme donnees/theme-immersif.json --force
  3. textes de fin et du coffre (dialogues.json)
  4. appliquer-grades.py declaration     (grades/declaration_s1.py … _s5.py, declaration_theme.py)
  5. appliquer-narration.py declaration  (narration/declaration.json)
  6. donnees/gen_medias.py               (prompts de medias.csv ; AUCUNE génération)
  7. embarquer-donnees.py, documents (docs/ → immersifs/declaration/), prompts Google Flow
Ensuite : node immersifs/declaration/tests/test-immersif.js
Ne lance aucune génération d'image, de vidéo ni de voix."""
import json, os, shutil, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__))
IMM_OUT = os.path.dirname(os.path.dirname(ICI))                      # vingt-mille-lieues/outils/immersif
RACINE = os.path.abspath(os.path.join(IMM_OUT, "..", "..", ".."))
DEST = os.path.join(RACINE, "immersifs", "declaration")
DATA_SRC = os.path.join(ICI, "assets", "data")
ENV = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
PY = sys.executable


def go(*cmd, cwd=RACINE):
    print("==", " ".join(os.path.relpath(c, RACINE) if os.path.isabs(c) else c for c in cmd[1:]), flush=True)
    r = subprocess.run(list(cmd), cwd=cwd, env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace")
    sortie = (r.stdout + r.stderr).strip()
    if sortie:
        print("\n".join(sortie.splitlines()[-25:]), flush=True)
    if r.returncode:
        sys.exit(f"✖ échec ({r.returncode})")


def main():
    don = os.path.join(ICI, "donnees")
    for g in ("gen_enigmes.py", "gen_dialogues.py", "gen_lecons.py"):
        go(PY, os.path.join(don, g), DATA_SRC, cwd=don)
    go(PY, os.path.join(IMM_OUT, "migrer-jeu.py"), ICI, "--vers", DEST, "--theme", os.path.join(don, "theme-immersif.json"), "--force")
    # textes de l'accueil du coffre et de la cinématique finale (le migrateur écrit un texte générique)
    p = os.path.join(DEST, "assets", "data", "dialogues.json")
    dl = json.load(open(p, encoding="utf-8"))
    dl["coffre"] = {"personnage": "colette", "texte": "Le coffre de l'imprimerie a cinq serrures. Il ne s'ouvre qu'avec les cinq mots des témoins, dans l'ordre de l'année 1789. Vous les avez notés dans votre carnet ?"}
    dl["cinematiques"]["fin"]["plans"][0].update(personnage="jeanne", texte=(
        "Le coffre est ouvert. Peuple, nation, liberté, égalité, droits : vous avez retrouvé toute l'année 1789. La presse peut tourner : "
        "demain matin, la Déclaration des droits de l'homme et du citoyen sera collée sur les murs de Paris. Merci, apprentis !"))
    dl.pop("_commentaire", None)
    json.dump(dl, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    go(PY, os.path.join(IMM_OUT, "appliquer-grades.py"), "declaration")
    go(PY, os.path.join(IMM_OUT, "appliquer-narration.py"), "declaration")
    go(PY, os.path.join(don, "gen_medias.py"))
    for f in os.listdir(os.path.join(ICI, "docs")):
        shutil.copy2(os.path.join(ICI, "docs", f), os.path.join(DEST, f))
    rap = os.path.join(DEST, "MIGRATION-RAPPORT.md")
    if os.path.isfile(os.path.join(ICI, "docs", "MIGRATION-RAPPORT.md")):
        shutil.copy2(os.path.join(ICI, "docs", "MIGRATION-RAPPORT.md"), rap)
    go(PY, os.path.join(DEST, "outils", "embarquer-donnees.py"))
    go(PY, os.path.join(IMM_OUT, "prompts-flow.py"), "declaration")
    print("✔ immersifs/declaration construit. Test : node immersifs/declaration/tests/test-immersif.js")


if __name__ == "__main__":
    main()
