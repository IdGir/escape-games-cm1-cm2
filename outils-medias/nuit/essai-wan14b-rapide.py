#!/usr/bin/env python3
"""Essai A/B (NON LANCÉ) : Wan 2.2 I2V-A14B + LoRA LightX2V 4 étapes, à comparer au relais actuel TI2V-5B.

Ce script n'appelle RIEN : ni Colab, ni Hugging Face, ni réseau. Il écrit seulement, dans un fichier
texte, les deux cellules Python à coller dans un carnet Colab (GPU A100 ou L4) pour mesurer :
  - le temps de chargement du modèle (une fois par lot) ;
  - le temps et la consommation d'unités par vidéo de 5 s ;
  - la qualité visuelle face à la même image de départ passée dans TI2V-5B (30 étapes).

    python outils-medias/nuit/essai-wan14b-rapide.py --image assets/medias-depart/decor-e1.jpg
    python outils-medias/nuit/essai-wan14b-rapide.py --sortie essai-a14b.txt --resolution 720p

Modèles (licences vérifiées le 24/12/2026, voir claude/rnd-medias-2026-12.md) :
  - Wan-AI/Wan2.2-I2V-A14B-Diffusers : Apache 2.0
  - lightx2v/Wan2.2-Distill-Loras (fichiers « 4step_1022 », I2V) : Apache 2.0
Aucune donnée d'élève : l'image de départ est un décor du jeu.
Si l'essai est concluant, la cellule 2 remplace generer_script_une_video() dans colab-videos.py.
"""
import argparse
import json
import os

LORA_REPO = "lightx2v/Wan2.2-Distill-Loras"
LORA_HAUT = "wan2.2_i2v_A14b_high_noise_lora_rank64_lightx2v_4step_1022.safetensors"
LORA_BAS = "wan2.2_i2v_A14b_low_noise_lora_rank64_lightx2v_4step_1022.safetensors"
MODELE = "Wan-AI/Wan2.2-I2V-A14B-Diffusers"

RESOLUTIONS = {"480p": (832, 480), "720p": (1280, 720)}

PROMPT = (
    "Slow smooth forward camera dolly across the scene. Subtle natural atmospheric motion, "
    "soft shifting light, gentle ambient movement. Steady cinematic camera, photorealistic, "
    "no people talking, no readable text."
)

CELLULE_CHARGEMENT = f'''# Cellule 1 : chargement (une seule fois par session)
# pip install -U diffusers transformers accelerate peft ftfy
import time, torch
from diffusers import WanImageToVideoPipeline
t0 = time.time()
pipe = WanImageToVideoPipeline.from_pretrained("{MODELE}", torch_dtype=torch.bfloat16)
pipe.load_lora_weights("{LORA_REPO}", weight_name="{LORA_HAUT}", adapter_name="rapide")
pipe.load_lora_weights("{LORA_REPO}", weight_name="{LORA_BAS}", adapter_name="rapide_2",
                       load_into_transformer_2=True)
# A100 80 Go : pipe.to("cuda") ; A100 40 Go ou L4 24 Go : déchargement CPU obligatoire.
pipe.enable_model_cpu_offload()
print(f"=== chargement {{time.time() - t0:.0f}} s ===")
'''


def cellule_generation(largeur, hauteur, image_colab):
    return f'''# Cellule 2 : une vidéo de 5 s (81 images à 16 i/s, cadence native A14B)
import time, torch
from PIL import Image
from diffusers.utils import export_to_video
t1 = time.time()
image = Image.open({json.dumps(image_colab)}).convert("RGB").resize(({largeur}, {hauteur}))
frames = pipe(
    image=image,
    prompt={json.dumps(PROMPT)},
    height={hauteur}, width={largeur},
    num_frames=81,
    num_inference_steps=4,      # distillation LightX2V : 4 étapes
    guidance_scale=1.0,         # pas de CFG (deux fois moins de calcul)
    guidance_scale_2=1.0,
    generator=torch.Generator("cuda").manual_seed(40),
).frames[0]
export_to_video(frames, "/content/essai-a14b.mp4", fps=16)
print(f"=== génération {{time.time() - t1:.0f}} s ===")
# Noter aussi le solde avant/après (menu Ressources de Colab) pour le coût réel en unités.
'''


def main():
    p = argparse.ArgumentParser(description="Prépare (sans rien lancer) un essai Wan 2.2 A14B + LightX2V")
    p.add_argument("--image", default="depart.jpg", help="image de départ (décor du jeu, jamais une photo d'élève)")
    p.add_argument("--resolution", choices=sorted(RESOLUTIONS), default="480p")
    p.add_argument("--sortie", default=None, help="fichier texte à écrire (défaut : affichage seul)")
    a = p.parse_args()
    largeur, hauteur = RESOLUTIONS[a.resolution]
    image_colab = "/content/" + os.path.basename(a.image)
    texte = (
        f"# Essai A14B + LightX2V, {a.resolution} — à téléverser d'abord : {a.image} -> {image_colab}\n\n"
        + CELLULE_CHARGEMENT + "\n" + cellule_generation(largeur, hauteur, image_colab)
    )
    if a.sortie:
        with open(a.sortie, "w", encoding="utf-8") as f:
            f.write(texte)
        print(f"Cellules écrites dans {a.sortie} (rien n'a été lancé).")
    else:
        print(texte)


if __name__ == "__main__":
    main()
