#!/usr/bin/env python3
"""Relais vidéo automatique sur Google Colab Pro (GPU L4 + Wan 2.2 TI2V-5B, Apache 2.0).

Appelé automatiquement par nuit-medias.py lorsque Agnes échoue (délai dépassé, HTTP 503)
ou directement à la main pour un jeu :

    python outils-medias/nuit/colab-videos.py --jeu age-industriel --essai
    python outils-medias/nuit/colab-videos.py --jeu age-industriel --max-videos 5

Sécurités intégrées :
  1. Vérifie `colab status` : si une session existe déjà (ex. Tahqiq), n'ouvre rien et sort proprement.
  2. Vérifie `colab usage` : exige un solde >= --solde-min (défaut 5.0 unités de calcul).
  3. Ouvre UNE seule session L4 pour tout le lot (le modèle n'est téléchargé qu'une fois).
  4. Télécharge chaque vidéo produite, l'importe dans le jeu avec ses crédits, et ferme
     TOUJOURS la session L4 dans un bloc finally.
"""
import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
IMM = os.path.join(RACINE, "immersifs")
ENV = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")

SOURCE_CREDIT = "Wan 2.2 TI2V-5B (Colab L4, génération de nuit)"
LICENCE_VIDEO = "Vidéo générée par IA (Apache 2.0)"

PROMPT_DEFAUT_EN = (
    "Slow smooth forward camera dolly across the scene. Subtle natural atmospheric motion, "
    "soft shifting light, gentle ambient movement. Steady cinematic camera, photorealistic, "
    "no people talking, no readable text."
)

NEGATIVE_PROMPT_EN = (
    "blurry, distorted, readable text, letters, numbers, watermark, logo, people talking, "
    "deformed faces, deformed hands, explosion, accident, cartoon, anime, shaky camera, "
    "fast cuts, artifacts, overexposed, static, low quality"
)


def run_colab(args, timeout=120):
    exe = shutil.which("colab")
    if not exe:
        return 127, "colab CLI introuvable dans le PATH"
    try:
        r = subprocess.run(
            [exe, *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            env=ENV,
        )
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired:
        return 99, "délai dépassé"


def verifier_colab(solde_min):
    """Retourne (ok, message, solde_float)."""
    rc, out = run_colab(["status"], timeout=60)
    if rc == 127:
        return False, "colab CLI non installé", None
    if "No active sessions" not in out and rc == 0 and out.strip():
        return False, "GPU Colab occupé par une autre session (ex. Tahqiq) — relais reporté", None

    rc, out = run_colab(["usage"], timeout=60)
    if rc != 0:
        return False, f"impossible de lire le solde Colab ({out.strip()[-120:]})", None
    m = re.search(r"Current balance:\s*([0-9]+(?:\.[0-9]+)?)", out)
    if not m:
        return False, "solde Colab illisible", None
    solde = float(m.group(1))
    if solde < solde_min:
        return False, f"solde Colab insuffisant ({solde:.2f} < {solde_min:.2f} unités)", solde
    return True, f"Colab libre (solde : {solde:.2f} unités)", solde


def construire_prompt_wan(ligne):
    """Construit un prompt propre pour Wan 2.2 à partir de la ligne medias.csv."""
    brut = (ligne.get("prompt") or "").strip()
    if not brut:
        return PROMPT_DEFAUT_EN
    # Retire le préfixe « Image de départ : ... . » qui décrit l'image déjà fournie en entrée
    brut = re.sub(r"^Image de départ\s*:[^.]*\.\s*", "", brut, flags=re.IGNORECASE)
    brut = re.sub(r"\b\d+\s*secondes?\.?\s*$", "", brut, flags=re.IGNORECASE).strip()
    return (
        f"Slow smooth cinematic camera movement matching the starting frame. {brut} "
        "Photorealistic, steady camera, subtle atmospheric motion, no people talking, no readable text."
    )


def generer_script_init():
    """Charge Wan 2.2 TI2V-5B UNE seule fois dans le kernel persistant de la session L4."""
    return """import gc, os, sys, time, subprocess

t0 = time.time()
print("=== 1. GPU ===", flush=True)
gpu_info = subprocess.check_output(
    ["nvidia-smi", "--query-gpu=name,memory.total,memory.free", "--format=csv,noheader"]
).decode().strip()
print(gpu_info, flush=True)
vram_mib = int(gpu_info.split(",")[1].strip().split()[0])

print("=== 2. Dépendances ===", flush=True)
subprocess.check_call([
    sys.executable, "-m", "pip", "install", "-q", "-U",
    "diffusers", "transformers", "accelerate", "ftfy", "imageio", "imageio-ffmpeg", "sentencepiece", "protobuf"
])

import torch
from PIL import Image
from diffusers import WanImageToVideoPipeline, AutoencoderKLWan
from diffusers.utils import export_to_video

print(f"=== 3. Chargement unique Wan2.2-TI2V-5B-Diffusers ({time.time() - t0:.1f}s) ===", flush=True)
_WAN_MODEL_ID = "Wan-AI/Wan2.2-TI2V-5B-Diffusers"
_wan_vae = AutoencoderKLWan.from_pretrained(_WAN_MODEL_ID, subfolder="vae", torch_dtype=torch.float32)
_WAN_PIPE = WanImageToVideoPipeline.from_pretrained(_WAN_MODEL_ID, vae=_wan_vae, torch_dtype=torch.bfloat16)
if vram_mib >= 38000:
    _WAN_PIPE.to("cuda")
else:
    _WAN_PIPE.enable_model_cpu_offload()
if hasattr(_WAN_PIPE.vae, "enable_tiling"):
    _WAN_PIPE.vae.enable_tiling()
print(f"=== MODÈLE PRÊT en {time.time() - t0:.1f}s ===", flush=True)
"""


def preparer_depart_si_besoin(jeu, ligne, decors_par_escale, essai=False):
    """Si l'image de départ manque mais que le décor existe, l'extrait automatiquement."""
    dossier_jeu = os.path.join(IMM, jeu)
    dep_rel = ligne.get("reference_ou_depart") or ""
    dep_abs = os.path.join(dossier_jeu, dep_rel) if dep_rel else ""
    if dep_rel and os.path.isfile(dep_abs):
        return dep_abs
    d = decors_par_escale.get(ligne.get("escale"))
    if not d:
        return None
    dec_abs = os.path.join(dossier_jeu, d["fichier"])
    if not os.path.isfile(dec_abs):
        return None
    if dep_rel.startswith("assets/medias-depart/"):
        if essai:
            return dec_abs
        importer = os.path.join(dossier_jeu, "outils", "medias", "importer-image.py")
        nom_dep = os.path.splitext(os.path.basename(dep_rel))[0]
        subprocess.run(
            [sys.executable, importer, dec_abs, "--depart", nom_dep,
             "--source", "Décor du jeu", "--licence", "Décor existant"],
            cwd=dossier_jeu, env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120
        )
        if os.path.isfile(dep_abs):
            return dep_abs
    return dec_abs


def collecter_jobs_jeu(jeu, ids_cibles=None, max_videos=5, essai=False):
    dossier_jeu = os.path.join(IMM, jeu)
    csv_path = os.path.join(dossier_jeu, "medias.csv")
    if not os.path.isfile(csv_path):
        return []
    with open(csv_path, encoding="utf-8", newline="") as f:
        lignes = list(csv.DictReader(f, delimiter=";"))
    decors = {r["escale"]: r for r in lignes if r["id"].startswith("decor-")}
    jobs = []
    for l in lignes:
        if not l["type"].startswith("vid"):
            continue
        if ids_cibles is not None and l["id"] not in ids_cibles:
            continue
        cible = os.path.join(dossier_jeu, l["fichier"])
        if os.path.isfile(cible):
            continue
        dep_abs = preparer_depart_si_besoin(jeu, l, decors, essai=essai)
        if not dep_abs:
            continue
        nom = os.path.splitext(os.path.basename(l["fichier"]))[0]
        jobs.append({
            "jeu": jeu,
            "id": l["id"],
            "nom": nom,
            "cle_distante": f"{re.sub(r'[^a-z0-9-]', '-', jeu.lower())}_{nom}",
            "depart": dep_abs,
            "prompt": construire_prompt_wan(l),
        })
        if len(jobs) >= max_videos:
            break
    return jobs


def generer_script_une_video(job, idx, steps=30):
    """Génère UNE vidéo en réutilisant _WAN_PIPE déjà chargé en mémoire."""
    cle = job.get("cle_distante") or job["nom"]
    prompt_json = json.dumps(job["prompt"], ensure_ascii=False)
    neg_json = json.dumps(NEGATIVE_PROMPT_EN, ensure_ascii=False)
    return f"""import gc, os, time, torch
from PIL import Image
from diffusers.utils import export_to_video

t_gen = time.time()
img_path = "/content/{cle}.jpg"
out_path = "/content/{cle}-wan.mp4"
image = Image.open(img_path).convert("RGB").resize((1280, 704), Image.LANCZOS)
generator = torch.Generator(device="cuda").manual_seed({40 + idx})
output = _WAN_PIPE(
    image=image,
    prompt={prompt_json},
    negative_prompt={neg_json},
    height=704,
    width=1280,
    num_frames=121,
    num_inference_steps={steps},
    guidance_scale=5.0,
    generator=generator,
).frames[0]
export_to_video(output, out_path, fps=24)
size_mb = os.path.getsize(out_path) / (1024 * 1024)
print(f"=== OK {cle} ({{size_mb:.2f}} Mo, {{time.time() - t_gen:.1f}}s) ===", flush=True)
del output
gc.collect()
torch.cuda.empty_cache()
"""


def produire_lot_jobs(jobs, session_nom="eg-colab-lot", solde_min=5.0, steps=30, essai=False, logger=print):
    """Exécute un lot multi-jeux sur UNE seule session Colab L4, avec import immédiat après chaque vidéo."""
    res = {"reussies": [], "erreurs": [], "solde_avant": None, "solde_apres": None}
    if not jobs:
        return res

    if essai:
        par_jeu = {}
        for j in jobs:
            par_jeu.setdefault(j["jeu"], []).append(j["id"])
        resume = " ; ".join(f"{k}: {', '.join(v)}" for k, v in par_jeu.items())
        logger(f"   (essai Colab L4) {len(jobs)} vidéo(s) en un lot ({resume})")
        return res

    ok, msg, solde_avant = verifier_colab(solde_min)
    res["solde_avant"] = solde_avant
    if not ok:
        logger(f"   ⚠ Colab sauté : {msg}")
        res["erreurs"].append(msg)
        return res

    logger(f"   ▶ Relais Colab L4 ({msg}) : {len(jobs)} vidéo(s) à produire")
    # Google refuse souvent un GPU par manque de capacité (HTTP 503) : on réessaie, L4 puis A100,
    # toutes les 10 min pendant 1 h au plus (variable COLAB_ESSAIS_ALLOC pour changer le nombre de tours).
    essais = int(os.environ.get("COLAB_ESSAIS_ALLOC", "6"))
    rc, out = 1, ""
    for tour in range(1, essais + 1):
        for gpu in ("L4", "A100"):
            rc, out = run_colab(["new", "-s", session_nom, "--gpu", gpu], timeout=180)
            if rc == 0:
                logger(f"   ✔ GPU {gpu} obtenu (tour {tour})")
                break
        if rc == 0:
            break
        if tour < essais:
            logger(f"   … aucun GPU disponible (tour {tour}/{essais}), nouvel essai dans 10 min")
            time.sleep(600)
    if rc != 0:
        err = f"échec allocation Colab L4 : {out.strip()[-200:]}"
        logger(f"   ✖ {err}")
        res["erreurs"].append(err)
        return res

    tmp_dir = tempfile.mkdtemp(prefix="eg_colab_")
    jeux_modifies = set()
    try:
        time.sleep(5)
        for j in jobs:
            cle = j["cle_distante"]
            rc, out = run_colab(["upload", "-s", session_nom, j["depart"], f"/content/{cle}.jpg"], timeout=120)
            if rc != 0:
                raise RuntimeError(f"échec upload {cle}.jpg : {out.strip()[-150:]}")

        # 1. Chargement unique du modèle dans le kernel persistant
        init_path = os.path.join(tmp_dir, "init_wan.py")
        with open(init_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(generer_script_init())
        init_ok = False
        last_out = ""
        for essai_num in (1, 2):
            rc, last_out = run_colab(["exec", "-s", session_nom, "-f", init_path, "--timeout", "600"], timeout=900)
            if rc == 0:
                init_ok = True
                break
            logger(f"   ⚠ Colab init tentative {essai_num} échouée (code {rc})")
            time.sleep(5)
        if not init_ok:
            raise RuntimeError(f"échec chargement modèle Wan : {last_out.strip()[-200:]}")

        # 2. Génération + téléchargement + import IMMÉDIAT vidéo par vidéo (zéro perte en cas de coupure)
        for idx, j in enumerate(jobs, start=1):
            jeu = j["jeu"]
            cle = j["cle_distante"]
            dossier_jeu = os.path.join(IMM, jeu)
            importer = os.path.join(dossier_jeu, "outils", "medias", "importer-image.py")
            logger(f"   [{idx}/{len(jobs)}] Génération {jeu}/{j['id']}...")
            vid_script = os.path.join(tmp_dir, f"gen_{cle}.py")
            with open(vid_script, "w", encoding="utf-8", newline="\n") as f:
                f.write(generer_script_une_video(j, idx, steps=steps))
            rc, out_v = run_colab(["exec", "-s", session_nom, "-f", vid_script, "--timeout", "1800"], timeout=2100)
            if rc != 0:
                res["erreurs"].append(f"{jeu}/{j['id']} (Colab) : {out_v.strip()[-180:]}")
                logger(f"   ✖ {jeu}/{j['id']} (Colab) échoué")
                continue
            local_mp4 = os.path.join(tmp_dir, f"{cle}-wan.mp4")
            rc_dl, _ = run_colab(["download", "-s", session_nom, f"/content/{cle}-wan.mp4", local_mp4], timeout=180)
            if rc_dl != 0 or not os.path.isfile(local_mp4):
                res["erreurs"].append(f"{jeu}/{j['id']} (Colab) : téléchargement échoué")
                continue
            r_imp = subprocess.run(
                [sys.executable, importer, local_mp4, "--video", j["nom"],
                 "--source", SOURCE_CREDIT, "--licence", LICENCE_VIDEO],
                cwd=dossier_jeu, env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120
            )
            if r_imp.returncode == 0:
                res["reussies"].append(f"{jeu}/{j['id']}")
                jeux_modifies.add(jeu)
                # Met à jour donnees-embarquees.js tout de suite pour ce jeu
                emb = os.path.join(dossier_jeu, "outils", "embarquer-donnees.py")
                if os.path.isfile(emb):
                    subprocess.run([sys.executable, emb], cwd=dossier_jeu, env=ENV, capture_output=True, timeout=120)
                logger(f"   ✔ {jeu}/{j['id']} importé et embarqué")
            else:
                res["erreurs"].append(f"import {jeu}/{j['id']} : {(r_imp.stderr or r_imp.stdout).strip()[-180:]}")
    except Exception as e:
        res["erreurs"].append(f"Colab : {e}")
        logger(f"   ✖ {e}")
    finally:
        run_colab(["stop", "-s", session_nom], timeout=60)
        shutil.rmtree(tmp_dir, ignore_errors=True)
        _, _, solde_apres = verifier_colab(0.0)
        res["solde_apres"] = solde_apres
        if solde_avant is not None and solde_apres is not None:
            logger(f"   Colab arrêté (coût du lot : {solde_avant - solde_apres:.2f} unités, reste : {solde_apres:.2f})")

    return res


def produire_lot_jeu(jeu, ids_cibles=None, max_videos=5, solde_min=5.0, steps=30, essai=False, logger=print):
    """Produit en un seul lot sur Colab L4 les vidéos manquantes d'un jeu."""
    jobs = collecter_jobs_jeu(jeu, ids_cibles=ids_cibles, max_videos=max_videos, essai=essai)
    session = f"eg-nuit-{re.sub(r'[^a-z0-9-]', '-', jeu.lower())[:20]}"
    res = produire_lot_jobs(jobs, session_nom=session, solde_min=solde_min, steps=steps, essai=essai, logger=logger)
    # Compatibilité nuit-medias.py : renvoie les ids sans le préfixe jeu/
    res["reussies"] = [x.split("/", 1)[1] if "/" in x else x for x in res["reussies"]]
    return res


def ordre_jeux():
    """Lit la liste FILE de nuit-medias.py pour respecter l'ordre de la classe."""
    p = os.path.join(ICI, "nuit-medias.py")
    presents = sorted(d for d in os.listdir(IMM) if os.path.isfile(os.path.join(IMM, d, "medias.csv")))
    if os.path.isfile(p):
        txt = open(p, encoding="utf-8").read()
        m = re.search(r"FILE\s*=\s*\[(.*?)\]", txt, flags=re.S)
        if m:
            ordre = re.findall(r'"([^"]+)"', m.group(1))
            return [j for j in ordre if j in presents] + [j for j in presents if j not in ordre]
    return presents


def main():
    p = argparse.ArgumentParser(description="Relais vidéo Colab Pro L4 (Wan 2.2 TI2V-5B)")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--jeu", help="Un jeu précis (ex. age-industriel)")
    g.add_argument("--tous", action="store_true", help="Rattrape les vidéos prêtes sur tous les jeux dans l'ordre FILE")
    p.add_argument("--max-videos", type=int, default=10, help="Nombre maximal de vidéos pour ce lot (défaut : 10)")
    p.add_argument("--solde-min", type=float, default=5.0)
    p.add_argument("--steps", type=int, default=30)
    p.add_argument("--essai", action="store_true")
    o = p.parse_args()
    if o.jeu:
        r = produire_lot_jeu(o.jeu, max_videos=o.max_videos, solde_min=o.solde_min, steps=o.steps, essai=o.essai)
    else:
        jobs = []
        for jeu in ordre_jeux():
            reste = o.max_videos - len(jobs)
            if reste <= 0:
                break
            jobs.extend(collecter_jobs_jeu(jeu, max_videos=reste, essai=o.essai))
        r = produire_lot_jobs(jobs, session_nom="eg-rattrapage-l4", solde_min=o.solde_min, steps=o.steps, essai=o.essai)
    print(json.dumps(r, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
