# -*- coding: utf-8 -*-
"""Construit (ou reconstruit) la version immersive de « Mission géographique » : immersifs/mission-geo/.

    python mission-geo/tests/donnees/construire-immersif.py
Enchaîne : gen_escales.py (données au format des salles) → migrer-jeu.py (moteur de « Vingt mille lieues », thème
theme-immersif.json) → appliquer-grades.py (5 grades) → appliquer-narration.py → finitions propres au jeu (carnet d'indices,
textes du coffre, reprise des parties) → embarquer-donnees.py → test-immersif.js → test-reprise.js.
Tout est régénérable : on ne modifie jamais immersifs/mission-geo/ à la main (sauf les médias, conservés d'une construction à l'autre).
Variable NODE_PATH : dossier qui contient jsdom (par défaut ~/node_modules).
"""
import json, os, re, shutil, subprocess, sys, time

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, "..", "..", ".."))
OUT = os.path.join(RACINE, "vingt-mille-lieues", "outils", "immersif")
SRC = os.path.join(OUT, "sources", "mission-geo")
DEST = os.path.join(RACINE, "immersifs", "mission-geo")
GARDER = ["assets/images/decors", "assets/images/personnages", "assets/videos", "assets/audio", "assets/medias-depart"]
env = dict(os.environ, PYTHONIOENCODING="utf-8", NODE_PATH=os.environ.get("NODE_PATH", os.path.join(os.path.expanduser("~"), "node_modules")))
py = sys.executable

# Indices du carnet de la version classique (mission-geo/js/donnees/sessions-p*.js), redonnés à la fin de chaque escale.
INDICES = {
    1: {"type": "nombre", "symbole": "etoile", "valeur": 5, "libelle": "Nombre de lettres de la ville de rendez-vous"},
    2: {"type": "nombre", "symbole": "cercle", "valeur": 7, "libelle": "Nombre de continents sur le planisphère"},
    3: {"type": "nombre", "symbole": "nuage", "valeur": 7, "libelle": "Total des trois densités calculées"},
    4: {"type": "fait", "texte": "Le pays recherché se trouve en Amérique latine.", "libelle": "Confidence d'une source à Besançon"},
    5: {"type": "fait", "texte": "Le pays recherché est situé dans l'hémisphère nord.", "libelle": "Remarque d'un skieur au refuge"},
    6: {"type": "nombre", "symbole": "pentagone", "valeur": 4, "libelle": "Nombre de lettres du premier mot de la définition"},
    7: {"type": "nombre", "symbole": "trapeze", "valeur": 15, "libelle": "Coefficient multiplicateur de la densité en été"},
    8: {"type": "fait", "texte": "Le drapeau du pays recherché comporte du vert et du blanc.", "libelle": "Photographie froissée récupérée à Dhaka"},
    9: {"type": "fait", "texte": "Le drapeau du pays recherché comporte aussi du rouge.", "libelle": "Précision d'une marchande de Bamako"},
    10: {"type": "nombre", "symbole": "goutte", "valeur": 5, "libelle": "Nombre de produits agricoles sur le plateau"},
    11: {"type": "fait", "texte": "Dans le pays recherché, on parle espagnol.", "libelle": "Radio entendue dans le vestiaire de l'usine"},
    12: {"type": "nombre", "symbole": "hexagone", "valeur": 4, "libelle": "Chiffre des unités des kilomètres alimentaires"},
    13: {"type": "nombre", "symbole": "losange", "valeur": 6, "libelle": "Nombre de grands massifs montagneux français"},
    14: {"type": "nombre", "symbole": "coeur", "valeur": 10, "libelle": "Nombre de mots du vocabulaire du cours d'eau étudiés"},
    15: {"type": "nombre", "symbole": "carre", "valeur": 24, "libelle": "Pourcentage de l'eau consommée pour l'usage domestique"},
    16: {"type": "fait", "texte": "Le pays recherché est bordé par l'océan Pacifique.", "libelle": "Carte marine abandonnée sur la berge"},
}
SYMBOLES = {"etoile": "l'étoile", "cercle": "le cercle", "nuage": "le nuage", "pentagone": "le pentagone", "trapeze": "le trapèze", "goutte": "la goutte", "hexagone": "l'hexagone", "losange": "le losange", "coeur": "le cœur", "carre": "le carré"}
PERIODES = {1: "Période 1", 2: "Période 1", 3: "Période 1", 4: "Période 1", 5: "Période 1", 6: "Période 2", 7: "Période 2", 8: "Période 2", 9: "Période 3", 10: "Période 3", 11: "Période 4", 12: "Période 4", 13: "Période 4", 14: "Période 5", 15: "Période 5", 16: "Période 5"}


def go(titre, cmd, cwd=RACINE, fin=4, obligatoire=True):
    print("==", titre, flush=True)
    r = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    sortie = (r.stdout + r.stderr).strip().splitlines()
    print("\n".join(sortie[-fin:]), flush=True)
    if r.returncode and obligatoire:
        sys.exit(f"✖ échec : {titre}")
    return r.returncode


def ecrire_texte(chemin, contenu):
    tmp = chemin + ".tmp"
    for essai in range(5):
        try:
            with open(tmp, "w", encoding="utf-8", newline="\n") as f:
                f.write(contenu)
            os.replace(tmp, chemin)
            return
        except OSError:
            if essai == 4:
                raise
            time.sleep(0.25)


def lire(n):
    with open(os.path.join(DEST, "assets", "data", n), encoding="utf-8") as f:
        return json.load(f)


def ecrire(n, o):
    ecrire_texte(os.path.join(DEST, "assets", "data", n), json.dumps(o, ensure_ascii=False, indent=1))


def texte_indice(n):
    i = INDICES[n]
    if i["type"] == "nombre":
        return f"Indice pour le carnet de mission : sous {SYMBOLES[i['symbole']]}, écrivez {i['valeur']} ({i['libelle'].lower()})."
    return f"Indice pour le carnet de mission : {i['texte']}"


def finitions():
    E, DL = lire("enigmes.json"), lire("dialogues.json")
    mots = []
    for s in E["escales"]:
        n = s["numero"]
        s["matiere"], s["periode_conseillee"] = "Géographie", PERIODES.get(n, "")
        s["mot_origine"] = f"Le mot-clé de la séance {n}, à recopier sur la fiche de mission."
        mots.append(s["mot"])
        for e in s["enigmes"]:
            e["episode_du_roman"] = f"Séance {n} du livret « Mission géographique » (Année A)"
        f = DL["fin_escale"][str(n)]
        f["texte"] = f"Notez le mot de cette séance, {s['mot']} : il servira à ouvrir le coffre. " + texte_indice(n)
    DL["accueil"]["texte"] = ("Bienvenue au bureau du Professeur Atlas. Une valise pleine d'informations secrètes a été volée. Séance après séance, vous allez suivre "
                              "sa trace à travers la France, puis le monde. Chaque séance réussie vous donne un mot pour le coffre et un indice pour votre carnet de mission.")
    DL["coffre"]["texte"] = ("Mon coffre ne s'ouvre qu'avec le mot de chaque séance, dans l'ordre. Ensemble, ils résument ce que vous avez appris : "
                             "votre COMMUNE fait partie de territoires EMBOÎTÉS ; la DENSITÉ distingue la campagne de la ville ; la ville vit surtout du secteur TERTIAIRE ; "
                             "la montagne vit du TOURISME ; la station BALNÉAIRE attire tant de visiteurs que le LITTORAL change de visage chaque été ; "
                             "dans le monde, de fortes INÉGALITÉS séparent les pays riches des pays pauvres ; les PRATIQUES alimentaires dépendent surtout des revenus ; "
                             "les produits TRANSFORMÉS sont fabriqués à partir de produits agricoles ; une CHAÎNE de production mène du pré à l'assiette ; "
                             "les KILOMÈTRES alimentaires mesurent la distance parcourue par un aliment ; la France a six MASSIFS qui nourrissent ses fleuves ; "
                             "le DÉBIT augmente de la source à la mer ; l'eau douce répond à plusieurs USAGES ; et en cas de sécheresse, l'eau potable reste la PRIORITÉ.")
    DL["cinematiques"]["fin"]["plans"][0]["texte"] = ("Le coffre est ouvert et la piste finale est résolue ! Les six indices du carnet désignent le Mexique ; "
                                                      "vos calculs désignent la case colonne 2, ligne 2 sur la côte ouest de la Corse, aux calanques de Piana ; "
                                                      "et le code 35 fait céder le cadenas de la valise. À l'intérieur : des relevés et des cartes sur la ressource la plus précieuse, "
                                                      "l'eau douce, et les moyens de la partager équitablement. Bravo, agents : mission accomplie !")
    ecrire("enigmes.json", E)
    ecrire("dialogues.json", DL)
    P = lire("personnages.json")
    P["personnages"]["atlas"]["court"] = "Professeur Atlas"
    ecrire("personnages.json", P)
    # reprise des parties : bloc placé avant « window.VML_JEU = » dans js/jeu-config.js
    esc = {s["numero"]: {"mot": s["mot"], "titre": s["titre"], "ids": [e["id"] for e in s["enigmes"]], "indice": INDICES.get(s["numero"])} for s in E["escales"]}
    cfg_p = os.path.join(DEST, "js", "jeu-config.js")
    with open(cfg_p, encoding="utf-8") as f:
        cfg = f.read()
    cle = json.loads(re.search(r"window\.VML_JEU = (\{[\s\S]*\});", cfg).group(1))["prefixeStockage"] + "_partie"
    with open(os.path.join(ICI, "reprise-immersif.js"), encoding="utf-8") as f:
        bloc = f.read().replace("__ESCALES__", json.dumps(esc, ensure_ascii=False)).replace("__CLE__", json.dumps(cle))
    i = cfg.index("window.VML_JEU =")
    ecrire_texte(cfg_p, cfg[:i] + bloc + "\n" + cfg[i:])
    with open(cfg_p, encoding="utf-8") as f:
        json.loads(re.search(r"window\.VML_JEU = (\{[\s\S]*\});", f.read()).group(1))   # l'objet reste lisible
    r = os.path.join(DEST, "MIGRATION-RAPPORT.md")
    with open(r, encoding="utf-8") as f:
        t = f.read()
    note = ("> **Construit par `mission-geo/tests/donnees/construire-immersif.py`** : les points 2, 3 et 5 ci-dessous sont faits (narration, phrases "
            "des personnages, 5 grades). Restent : zones des décors (après dépôt des images), médias (photos Wikimedia Commons pour les lieux réels), "
            "voix mp3. Ne pas modifier ce dossier à la main : relancer le script (voir mission-geo/REFONTE-IMMERSIVE.md, § 3).\n\n")
    t = t.replace("\n\n", "\n\n" + note, 1)
    ecrire_texte(r, t)
    print("finitions :", ", ".join(mots))


def main():
    go("données (gen_escales.py)", [py, os.path.join(ICI, "gen_escales.py"), os.path.join(SRC, "assets", "data")], fin=1)
    garde = DEST + ".medias-gardes"
    if os.path.isdir(DEST):
        for g in GARDER:
            if os.path.isdir(os.path.join(DEST, g)) and any(os.scandir(os.path.join(DEST, g))):
                shutil.copytree(os.path.join(DEST, g), os.path.join(garde, g), dirs_exist_ok=True)
    go("migration (migrer-jeu.py)", [py, os.path.join(OUT, "migrer-jeu.py"), SRC, "--vers", DEST, "--theme", os.path.join(ICI, "theme-immersif.json"), "--force"], fin=2)
    if os.path.isdir(garde):
        shutil.copytree(garde, DEST, dirs_exist_ok=True)
        shutil.rmtree(garde)
    go("grades (appliquer-grades.py)", [py, os.path.join(OUT, "appliquer-grades.py"), "mission-geo"], fin=30)
    go("narration (appliquer-narration.py)", [py, os.path.join(OUT, "appliquer-narration.py"), "mission-geo"], fin=1)
    finitions()
    go("données embarquées", [py, os.path.join(DEST, "outils", "embarquer-donnees.py")], fin=1)
    go("test immersif", ["node", os.path.join(DEST, "tests", "test-immersif.js")], fin=3)
    go("test de la reprise des parties", ["node", os.path.join(ICI, "test-reprise.js")], fin=8)


if __name__ == "__main__":
    main()
