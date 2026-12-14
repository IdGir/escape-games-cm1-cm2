# -*- coding: utf-8 -*-
"""
rendre-objets.py : rend en lot les objets d'énigmes (coffre, cadenas, livre, clé...)
en PNG transparents, avec Blender en mode sans fenêtre.

USAGE (le script tourne DANS Blender, pas avec python seul) :
    blender -b -P rendre-objets.py -- --liste objets-exemple.json --sortie sortie-objets
Options après "--" :
    --liste   fichier JSON des objets (défaut : objets-exemple.json)
    --sortie  dossier des PNG (défaut : sortie-objets)
    --taille  côté en pixels (défaut : 1024)
    --moteur  eevee | cycles (défaut : eevee ; cycles = plus lent mais marche sans GPU)
    --samples échantillons (défaut : 32)

FORMAT DU JSON : [{"id": "coffre-tresor", "type": "coffre", "couleur": [0.45, 0.25, 0.1], "echelle": 1.0}, ...]
Types : coffre, cadenas, livre, cle, boite, parchemin.
Fichier produit : objet-<id>.png (fond transparent, éclairage identique pour tous les jeux).

------------------------------------------------------------------
CONTEXTE (conversation du 12/12/2026, projet Escape games CM1/CM2)
------------------------------------------------------------------
Question : que pourrait apporter Blender (ou une appli du même genre) au projet ?
Constats : médias aujourd'hui par Google Flow (Google AI Plus, 50 crédits/jour, 5 clips
Veo 3.1 Lite/jour, pas d'API, ~135 vidéos à venir) et Agnes (API images). Règle du projet :
aucune invention, sources officielles (IGN...). Matériel : HP Z400 (Xeon, 12 Go, petite
carte graphique) ; élèves sur Chromebooks (ne lancent pas Blender, ils reçoivent PNG/MP4/glTF).
Apports forts : vidéos et animations rendues en local sans quota ; objets d'énigmes (4 zones
objet par scène) en PNG transparents homogènes ; reliefs/cartes depuis données IGN
(BlenderGIS). Moyens : schémas animés de sciences ; export glTF affiché dans la page HTML.
Faible : scènes historiques réalistes (Versailles, Renaissance) : garder Flow.
Alternatives : Three.js/model-viewer (3D dans le HTML, sans installation), Manim (animations
maths/sciences en Python), Remotion (vidéo depuis HTML/JSON), Spline, Marble (déjà en veille).
Test proposé : un coffre en PNG transparent, puis ce script pour tout un jeu en un lot.
Détail complet : LISEZ-MOI-blender.md (même dossier).
"""
import sys
import json
import os
import math

import bpy


def lire_arguments():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = {"liste": "objets-exemple.json", "sortie": "sortie-objets",
         "taille": 1024, "moteur": "eevee", "samples": 32}
    i = 0
    while i < len(argv):
        cle = argv[i].lstrip("-")
        if cle in p and i + 1 < len(argv):
            p[cle] = type(p[cle])(argv[i + 1])
            i += 2
        else:
            i += 1
    return p


def vider_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete()
    for bloc in (bpy.data.meshes, bpy.data.materials):
        for item in list(bloc):
            bloc.remove(item)


def materiau(nom, couleur, metal=0.0, rugosite=0.5):
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    n = m.node_tree.nodes.get("Principled BSDF")
    n.inputs["Base Color"].default_value = (couleur[0], couleur[1], couleur[2], 1)
    n.inputs["Metallic"].default_value = metal
    n.inputs["Roughness"].default_value = rugosite
    return m


def pave(nom, taille, pos, mat):
    bpy.ops.mesh.primitive_cube_add(location=pos)
    o = bpy.context.object
    o.name = nom
    o.scale = (taille[0] / 2, taille[1] / 2, taille[2] / 2)
    o.data.materials.append(mat)
    return o


def cylindre(nom, rayon, hauteur, pos, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=rayon, depth=hauteur, location=pos, rotation=rot)
    o = bpy.context.object
    o.name = nom
    o.data.materials.append(mat)
    return o


def tore(nom, grand, petit, pos, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=grand, minor_radius=petit, location=pos, rotation=rot)
    o = bpy.context.object
    o.name = nom
    o.data.materials.append(mat)
    return o


def construire(type_, c):
    bois = materiau("bois", c, 0.0, 0.7)
    fer = materiau("fer", (0.35, 0.35, 0.38), 0.9, 0.35)
    papier = materiau("papier", (0.93, 0.87, 0.7), 0.0, 0.9)
    if type_ == "coffre":
        pave("corps", (1.4, 0.9, 0.6), (0, 0, 0.3), bois)
        cylindre("couvercle", 0.45, 1.4, (0, 0, 0.6), bois, rot=(0, math.pi / 2, 0))
        pave("serrure", (0.16, 0.05, 0.22), (0, -0.46, 0.45), fer)
        for x in (-0.45, 0.45):
            pave("bande", (0.1, 0.96, 1.0), (x, 0, 0.5), fer)
    elif type_ == "cadenas":
        pave("corps", (0.7, 0.3, 0.6), (0, 0, 0.3), fer)
        tore("anse", 0.25, 0.06, (0, 0, 0.75), fer, rot=(math.pi / 2, 0, 0))
    elif type_ == "livre":
        pave("pages", (0.8, 1.1, 0.22), (0, 0, 0.11), papier)
        pave("couverture", (0.86, 1.14, 0.24), (0, 0, 0.12), bois)
        pave("pages2", (0.76, 1.06, 0.2), (0.03, 0, 0.12), papier)
    elif type_ == "cle":
        tore("tete", 0.22, 0.07, (-0.5, 0, 0.1), fer, rot=(math.pi / 2, 0, 0))
        cylindre("tige", 0.05, 1.0, (0.1, 0, 0.1), fer, rot=(0, math.pi / 2, 0))
        pave("dent", (0.1, 0.06, 0.22), (0.5, 0, 0.0), fer)
    elif type_ == "parchemin":
        cylindre("rouleau", 0.12, 1.1, (0, 0, 0.12), papier, rot=(math.pi / 2, 0, 0))
        pave("feuille", (0.9, 1.0, 0.02), (0, 0, 0.02), papier)
    else:
        pave("boite", (0.9, 0.9, 0.7), (0, 0, 0.35), bois)
        pave("fermoir", (0.12, 0.04, 0.12), (0, -0.46, 0.5), fer)


def preparer_rendu(taille, moteur, samples):
    sc = bpy.context.scene
    sc.render.resolution_x = taille
    sc.render.resolution_y = taille
    sc.render.film_transparent = True
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    if moteur == "cycles":
        sc.render.engine = "CYCLES"
        sc.cycles.samples = samples
        sc.cycles.device = "CPU"
    else:
        for nom in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
            try:
                sc.render.engine = nom
                break
            except TypeError:
                continue
        try:
            sc.eevee.taa_render_samples = samples
        except AttributeError:
            pass
    bpy.ops.object.camera_add(location=(2.6, -3.2, 2.2))
    cam = bpy.context.object
    cam.rotation_euler = (math.radians(65), 0, math.radians(38))
    sc.camera = cam
    bpy.ops.object.light_add(type="AREA", location=(2, -2, 4))
    bpy.context.object.data.energy = 400
    bpy.context.object.data.size = 3
    bpy.ops.object.light_add(type="AREA", location=(-3, -1, 2))
    bpy.context.object.data.energy = 150
    bpy.context.object.data.size = 3
    sc.world = sc.world or bpy.data.worlds.new("monde")
    sc.world.use_nodes = True
    fond = sc.world.node_tree.nodes.get("Background")
    if fond:
        fond.inputs["Color"].default_value = (0.8, 0.8, 0.85, 1)
        fond.inputs["Strength"].default_value = 0.6


def main():
    p = lire_arguments()
    if not os.path.exists(p["liste"]):
        print("ERREUR : fichier introuvable : " + p["liste"])
        sys.exit(1)
    with open(p["liste"], encoding="utf-8") as f:
        objets = json.load(f)
    os.makedirs(p["sortie"], exist_ok=True)
    erreurs = []
    for k, obj in enumerate(objets, 1):
        ident = str(obj.get("id", "sans-nom"))
        try:
            vider_scene()
            preparer_rendu(p["taille"], p["moteur"], p["samples"])
            construire(obj.get("type", "boite"), obj.get("couleur", [0.45, 0.25, 0.1]))
            e = float(obj.get("echelle", 1.0))
            for o in bpy.context.scene.objects:
                if o.type == "MESH":
                    o.scale = tuple(s * e for s in o.scale)
                    o.location = tuple(l * e for l in o.location)
            chemin = os.path.abspath(os.path.join(p["sortie"], "objet-" + ident + ".png"))
            bpy.context.scene.render.filepath = chemin
            bpy.ops.render.render(write_still=True)
            print("[%d/%d] OK %s" % (k, len(objets), chemin))
        except Exception as ex:
            erreurs.append((ident, str(ex)))
            print("[%d/%d] ECHEC %s : %s" % (k, len(objets), ident, ex))
    print("Terminé : %d objets, %d échec(s)." % (len(objets), len(erreurs)))
    if erreurs:
        sys.exit(2)


main()
