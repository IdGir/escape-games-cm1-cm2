# -*- coding: utf-8 -*-
"""Construit (ou reconstruit) la version immersive du « Tour du monde en 80 jours » : immersifs/tour-du-monde/.

    python vingt-mille-lieues/outils/immersif/sources/tour-du-monde/construire.py
Enchaîne : gen_donnees.py (données au format des salles) → migrer-jeu.py (moteur de « Vingt mille lieues », thème
theme-immersif.json) → appliquer-grades.py (5 grades : grades/tour_du_monde_s*.py) → appliquer-narration.py
(narration/tour-du-monde.json) → finitions propres au jeu (coffre, fin, ambiances, médias à produire, documents) →
embarquer-donnees.py → test-immersif.js.
Le jeu d'origine tour-du-monde/ n'est ni lu ni modifié. Tout est régénérable : on ne modifie jamais immersifs/tour-du-monde/
à la main (sauf les médias déposés, conservés d'une construction à l'autre). Les documents (A-VERIFIER.md, LISEZMOI.md)
sont écrits dans docs/ à côté de ce script et recopiés.
Variable NODE_PATH : dossier qui contient jsdom (par défaut ~/node_modules)."""
import csv, io, json, os, shutil, subprocess, sys, time

ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(ICI, "..", ".."))
RACINE = os.path.abspath(os.path.join(OUT, "..", "..", ".."))
DEST = os.path.join(RACINE, "immersifs", "tour-du-monde")
GARDER = ["assets/images/decors", "assets/images/personnages", "assets/videos", "assets/audio", "assets/medias-depart"]
env = dict(os.environ, PYTHONIOENCODING="utf-8", NODE_PATH=os.environ.get("NODE_PATH", os.path.join(os.path.expanduser("~"), "node_modules")))
py = sys.executable
sys.path.insert(0, ICI)
sys.path.insert(0, os.path.join(OUT, "grades"))

AMBIANCES = {"reform-club": ["crepitement", "horloge", "pluie"], "suez": ["brise", "murmure"], "inde": ["oiseaux", "brise"],
             "train-pacifique": ["atelier", "brise"], "greenwich": ["horloge", "piece"]}
COFFRE = ("Le coffre du carnet de route ne s'ouvre qu'avec le mot de chaque escale, dans l'ordre. Ensemble, ils résument le voyage : "
          "sur un planisphère, on situe les CONTINENTS et les océans ; un CANAL raccourcit les voyages ; les CLIMATS changent avec la latitude "
          "et l'altitude ; l'ÉCHELLE permet de calculer les distances ; et les FUSEAUX horaires expliquent le jour gagné de Phileas Fogg.")
FIN = ("Le coffre est ouvert : le carnet de route est complet. Ce soir, samedi 21 décembre 1872, à vingt heures quarante-cinq, "
       "monsieur Fogg pousse la porte du Reform Club, juste à temps. Le pari est gagné, grâce au jour qu'il avait gagné sans le savoir "
       "en allant toujours vers l'est. Bravo, voyageurs : vous avez fait le tour du monde !")
COURT = {"passepartout": "Passepartout", "fogg": "M. Fogg", "fix": "Fix", "aouda": "Aouda", "mabel": "Mabel"}

# Médias : lieux réels = photos Wikimedia Commons (recherche, jamais générées) ; transitions = zoom ffmpeg sur la photo ;
# portraits = personnages de roman ou inventés (jamais de personne réelle). AUCUNE génération n'est lancée par ce script.
COMMONS = {
    "reform-club": ("Reform Club London interior saloon", "Le grand salon (saloon) du Reform Club, Pall Mall, Londres : intérieur à colonnes et verrière, du XIXᵉ siècle, toujours en place."),
    "suez": ("Suez Canal 1869 photograph", "Photographie ancienne (domaine public) du canal de Suez vers 1869-1880 : la tranchée d'eau dans le désert, un navire à vapeur."),
    "inde": ("forest Madhya Pradesh India", "Forêt de l'Inde centrale (Madhya Pradesh, région traversée par la ligne de Bombay à Allahabad) : grands arbres, sous-bois, lumière chaude."),
    "train-pacifique": ("Central Pacific Railroad 1869 passenger car", "Gravure ou photographie ancienne (domaine public) d'une voiture de voyageurs du chemin de fer transcontinental vers 1869-1875."),
    "greenwich": ("Octagon Room Royal Observatory Greenwich", "La salle octogonale de l'observatoire royal de Greenwich (Flamsteed House), avec ses horloges et ses hautes fenêtres."),
}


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


def medias():
    import tour_du_monde_theme as T
    p = os.path.join(DEST, "medias.csv")
    with open(p, encoding="utf-8", newline="") as f:
        lignes = list(csv.DictReader(f, delimiter=";"))
        champs = list(lignes[0].keys())
    for l in lignes:
        if l["statut"].startswith("déposé"):
            continue
        ident = l["id"]
        if ident.startswith("decor-"):
            d = ident[len("decor-"):]
            rech, quoi = COMMONS[d]
            l["reference_ou_depart"] = f"Wikimedia Commons : recherche « {rech} »"
            l["prompt_fr"] = (f"PHOTO RÉELLE, à prendre sur Wikimedia Commons (licence libre ou domaine public, auteur et licence à créditer) ; "
                              f"NE PAS GÉNÉRER PAR IA. {quoi} Cadrage 16:9, espace dégagé en bas pour la plaque de dialogue.")
            l["prompt_en"] = ""
            l["statut"] = "à produire (photo Commons, non générée)"
        elif ident.startswith("video-transition-"):
            l["prompt_fr"] = ("Pas d'IA : zoom ffmpeg en boucle sur la photo du décor de l'escale (amplitude 0,12, 8 s, 25 i/s, "
                              "commande de la skill produire-escape-game § 4.2), crédit hérité de la photo. Aucun texte, aucune lettre.")
            l["statut"] = "à produire (zoom ffmpeg, non généré)"
        elif ident.startswith("portrait-"):
            pid = ident[len("portrait-"):]
            q = T.PORTRAITS[pid]
            l["prompt_fr"] = (f"Portrait en buste, 3:4, d'un personnage de fiction ({'une femme' if q['genre'] == 'femme' else 'un homme'}) : "
                              f"{lignes_perso(pid)}. {T.EPOQUE} {T.STYLE_VISUEL} Regard vers la caméra, fond flou, aucun texte. "
                              "Jamais le visage d'une personne réelle ni d'un acteur.")
            l["statut"] = "secours actif (portrait dessiné), image à produire sur accord de l'enseignant"
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=champs, delimiter=";", lineterminator="\n")
    w.writeheader()
    w.writerows(lignes)
    ecrire_texte(p, buf.getvalue())


def lignes_perso(pid):
    return {"passepartout": "Jean Passepartout, valet français d'une trentaine d'années, visage rond et jovial, cheveux châtains, veste rouge de domestique",
            "fogg": "Phileas Fogg, gentleman anglais d'une quarantaine d'années, calme et impassible, favoris blonds, redingote sombre et haut-de-forme",
            "fix": "l'inspecteur Fix, policier anglais d'âge mûr, petit, l'œil soupçonneux, favoris bruns, costume gris et chapeau melon",
            "aouda": "Mrs Aouda, jeune femme indienne d'environ vingt-cinq ans, longs cheveux noirs, sari bleu canard, expression douce et résolue",
            "mabel": "Mabel Thorne, jeune assistante d'observatoire d'une vingtaine d'années, cheveux roux attachés, lunettes rondes, robe vert-de-gris"}[pid]


def finitions():
    nar = json.load(open(os.path.join(OUT, "narration", "tour-du-monde.json"), encoding="utf-8"))["enigmes"]
    E, DL, P, FX = lire("enigmes.json"), lire("dialogues.json"), lire("personnages.json"), lire("decors-fx.json")
    mots = []
    for s in E["escales"]:
        s["matiere"] = "Géographie"
        mots.append(s["mot"])
        for e in s["enigmes"]:
            n = nar[e["id"]]
            e["episode_du_roman"] = "J. Verne, Le Tour du monde en quatre-vingts jours, " + n["episode"]
            e["pourquoi_ce_savoir_ici"] = n["pourquoi"]
            e["liberte_ou_anachronisme"] = n["liberte"]
        DL["fin_escale"][str(s["numero"])]["texte"] = f"Notez le mot de cette escale, {s['mot']} : il servira à ouvrir le coffre du carnet de route."
    DL["coffre"]["texte"] = COFFRE
    DL["cinematiques"]["fin"]["plans"][0]["texte"] = FIN
    DL["cinematiques"]["fin"]["titre"] = "Fin du voyage : le pari est gagné"
    for k, c in COURT.items():
        P["personnages"][k]["court"] = c
    for d, a in AMBIANCES.items():
        FX["decors"][d]["ambiance"] = a
    ecrire("enigmes.json", E); ecrire("dialogues.json", DL); ecrire("personnages.json", P); ecrire("decors-fx.json", FX)
    medias()
    for doc in os.listdir(os.path.join(ICI, "docs")):
        shutil.copyfile(os.path.join(ICI, "docs", doc), os.path.join(DEST, doc))
    r = os.path.join(DEST, "MIGRATION-RAPPORT.md")
    with open(r, encoding="utf-8") as f:
        t = f.read()
    note = ("> **Construit par `vingt-mille-lieues/outils/immersif/sources/tour-du-monde/construire.py`** : les points 2, 3 et 5 ci-dessous sont "
            "faits (narration, phrases des personnages, 5 grades). Restent : médias (photos Wikimedia Commons pour les lieux réels, zoom ffmpeg "
            "pour les transitions, portraits sur accord de l'enseignant), zones des décors (après dépôt des images), voix mp3. Ne pas modifier "
            "ce dossier à la main : relancer le script (voir LISEZMOI.md).\n\n")
    ecrire_texte(r, t.replace("\n\n", "\n\n" + note, 1))
    print("finitions :", ", ".join(mots))


def main():
    src = os.path.join(ICI, "assets", "data")
    go("données (gen_donnees.py)", [py, os.path.join(ICI, "gen_donnees.py"), src], fin=1)
    garde = DEST + ".medias-gardes"
    if os.path.isdir(DEST):
        for g in GARDER:
            if os.path.isdir(os.path.join(DEST, g)) and any(os.scandir(os.path.join(DEST, g))):
                shutil.copytree(os.path.join(DEST, g), os.path.join(garde, g), dirs_exist_ok=True)
    go("migration (migrer-jeu.py)", [py, os.path.join(OUT, "migrer-jeu.py"), ICI, "--vers", DEST, "--theme", os.path.join(ICI, "theme-immersif.json"), "--force"], fin=2)
    if os.path.isdir(garde):
        shutil.copytree(garde, DEST, dirs_exist_ok=True)
        shutil.rmtree(garde)
    go("grades (appliquer-grades.py)", [py, os.path.join(OUT, "appliquer-grades.py"), "tour-du-monde"], fin=30)
    go("narration (appliquer-narration.py)", [py, os.path.join(OUT, "appliquer-narration.py"), "tour-du-monde"], fin=1)
    finitions()
    go("données embarquées", [py, os.path.join(DEST, "outils", "embarquer-donnees.py")], fin=1)
    go("test immersif", ["node", os.path.join(DEST, "tests", "test-immersif.js")], fin=4)


if __name__ == "__main__":
    main()
