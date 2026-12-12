"""
Générateur Blender 5.2 — Maquette 3D « Coupe de volcan » pour Terre active.
Exporte :
  - volcan-coupe.blend (fichier source Blender)
  - volcan-coupe.glb   (modèle 3D interactif léger pour le navigateur)
  - volcan-coupe.png   (image fixe 1280x720)
  - volcan-coupe.mp4   (boucle vidéo tournante 4s, 960x540, H.264)
"""

import math
import os
import random
import bpy
import bmesh
from mathutils import Vector, Euler

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
random.seed(42)


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_material(name, base_color, roughness=0.75, metallic=0.0, emission_color=None, emission_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*base_color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic

    if emission_color is not None and emission_strength > 0.0:
        if "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = (*emission_color, 1.0)
            bsdf.inputs["Emission Strength"].default_value = emission_strength
        elif "Emission" in bsdf.inputs:
            bsdf.inputs["Emission"].default_value = (*emission_color, 1.0)
            bsdf.inputs["Emission Strength"].default_value = emission_strength

    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def create_revolved_cutaway(
    name,
    profile_rz,
    segments=48,
    start_angle=0.0,
    end_angle=1.5 * math.pi,
    mat_outer=None,
    mat_cut=None,
    noise_amp=0.0,
    parent=None,
):
    """
    Crée un solide de révolution ouvert (par défaut 270°, quadrant avant-droit ouvert)
    à partir d'un profil fermé [(r0, z0), (r1, z1), ...] dans le plan (r >= 0, z).
    """
    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    if parent:
        obj.parent = parent

    if mat_outer:
        obj.data.materials.append(mat_outer)
    if mat_cut and mat_cut != mat_outer:
        obj.data.materials.append(mat_cut)
        cut_mat_idx = 1
    else:
        cut_mat_idx = 0

    bm = bmesh.new()
    n_pts = len(profile_rz)
    rings = []

    for s in range(segments + 1):
        t = s / segments
        angle = start_angle + t * (end_angle - start_angle)
        ca, sa = math.cos(angle), math.sin(angle)
        is_cut_edge = (s == 0 or s == segments)

        ring = []
        for idx, (r, z) in enumerate(profile_rz):
            rr = r
            zz = z
            if noise_amp > 0.0 and not is_cut_edge and r > 0.35:
                # Relief organique doux sur les flancs extérieurs uniquement
                n = (
                    math.sin(angle * 5.0 + z * 2.7) * 0.55
                    + math.cos(angle * 9.0 - z * 4.1) * 0.30
                    + math.sin(angle * 13.0 + r * 3.0) * 0.15
                )
                fade = math.sin(t * math.pi)  # s'annule proprement sur les faces coupées
                rr = max(0.02, r + n * noise_amp * fade)
            v = bm.verts.new((rr * ca, rr * sa, zz))
            ring.append(v)
        rings.append(ring)

    bm.verts.ensure_lookup_table()

    # Faces latérales de révolution
    for s in range(segments):
        r1 = rings[s]
        r2 = rings[s + 1]
        for i in range(n_pts):
            j = (i + 1) % n_pts
            verts = [r1[i], r1[j], r2[j], r2[i]]
            try:
                f = bm.faces.new(verts)
                f.material_index = 0
                f.smooth = True
            except ValueError:
                pass

    # Faces planes des deux plans de coupe (début et fin)
    try:
        f_start = bm.faces.new(list(reversed(rings[0])))
        f_start.material_index = cut_mat_idx
        f_start.smooth = False
    except ValueError:
        pass

    try:
        f_end = bm.faces.new(rings[-1])
        f_end.material_index = cut_mat_idx
        f_end.smooth = False
    except ValueError:
        pass

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()

    return obj


def create_tube_along_points(name, points_radii, segments=16, mat=None, parent=None):
    """Crée un tube lisse le long d'une suite de (Vector, radius)."""
    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    if parent:
        obj.parent = parent
    if mat:
        obj.data.materials.append(mat)

    bm = bmesh.new()
    rings = []
    n = len(points_radii)

    for idx, (pt, rad) in enumerate(points_radii):
        if idx == 0:
            tangent = (points_radii[1][0] - pt).normalized()
        elif idx == n - 1:
            tangent = (pt - points_radii[idx - 1][0]).normalized()
        else:
            tangent = (points_radii[idx + 1][0] - points_radii[idx - 1][0]).normalized()

        up = Vector((0, 0, 1)) if abs(tangent.z) < 0.92 else Vector((1, 0, 0))
        side1 = tangent.cross(up).normalized()
        side2 = tangent.cross(side1).normalized()

        ring = []
        for s in range(segments):
            a = 2.0 * math.pi * s / segments
            offset = (side1 * math.cos(a) + side2 * math.sin(a)) * rad
            ring.append(bm.verts.new(pt + offset))
        rings.append(ring)

    for i in range(n - 1):
        for s in range(segments):
            sn = (s + 1) % segments
            f = bm.faces.new([rings[i][s], rings[i][sn], rings[i + 1][sn], rings[i + 1][s]])
            f.smooth = True

    # Fermeture aux extrémités
    bm.faces.new(list(reversed(rings[0]))).smooth = False
    bm.faces.new(rings[-1]).smooth = False

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    return obj


def add_lowpoly_tree(name, location, scale, mat_trunk, mat_leaves, parent):
    # Tronc
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.035 * scale, depth=0.16 * scale, location=(location[0], location[1], location[2] + 0.08 * scale))
    trunk = bpy.context.active_object
    trunk.name = f"{name}_tronc"
    trunk.data.materials.append(mat_trunk)
    trunk.parent = parent

    # Feuillage stylisé
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.13 * scale, location=(location[0], location[1], location[2] + 0.21 * scale))
    leaves = bpy.context.active_object
    leaves.name = f"{name}_feuillage"
    leaves.scale = (1.0, 1.0, 1.15)
    leaves.data.materials.append(mat_leaves)
    leaves.parent = parent


def build_volcano():
    root = bpy.data.objects.new("Volcan_Maquette", None)
    bpy.context.collection.objects.link(root)

    # Palette inspirée de La Réunion + charte pédagogique claire
    mat_manteau = make_material("Manteau_Profond", (0.36, 0.14, 0.09), roughness=0.88)
    mat_manteau_coupe = make_material("Manteau_Coupe", (0.48, 0.17, 0.10), roughness=0.80)

    mat_croute = make_material("Croute_Basalte", (0.28, 0.23, 0.20), roughness=0.88)
    mat_croute_coupe = make_material("Croute_Coupe", (0.42, 0.34, 0.27), roughness=0.82)

    mat_cone = make_material("Cone_Volcanique", (0.22, 0.19, 0.18), roughness=0.90)
    mat_cone_coupe = make_material("Cone_Coupe", (0.33, 0.27, 0.24), roughness=0.84)

    mat_strate = make_material("Strate_Cendre", (0.46, 0.39, 0.33), roughness=0.85)
    mat_herbe = make_material("Vegetation_Hauts", (0.19, 0.40, 0.16), roughness=0.86)
    mat_feuilles = make_material("Feuillage", (0.14, 0.34, 0.12), roughness=0.82)
    mat_tronc = make_material("Tronc", (0.26, 0.16, 0.09), roughness=0.90)

    mat_magma = make_material(
        "Magma_Incandescent",
        base_color=(0.95, 0.16, 0.01),
        roughness=0.35,
        emission_color=(0.95, 0.14, 0.01),
        emission_strength=1.15,
    )
    mat_lave = make_material(
        "Coulee_Lave",
        base_color=(0.88, 0.10, 0.01),
        roughness=0.40,
        emission_color=(0.88, 0.10, 0.01),
        emission_strength=0.95,
    )
    mat_panache = make_material("Panache_Gaz", (0.76, 0.75, 0.74), roughness=0.95)

    # 1. Socle profond (manteau supérieur) : z = -1.15 à -0.52
    create_revolved_cutaway(
        "Couche_Manteau",
        [(0.02, -1.15), (3.15, -1.15), (3.15, -0.52), (0.02, -0.52)],
        segments=48,
        mat_outer=mat_manteau,
        mat_cut=mat_manteau_coupe,
        parent=root,
    )

    # 2. Croûte terrestre : z = -0.52 à 0.0
    create_revolved_cutaway(
        "Couche_Croute",
        [(0.02, -0.52), (3.15, -0.52), (3.15, 0.0), (0.02, 0.0)],
        segments=48,
        mat_outer=mat_croute,
        mat_cut=mat_croute_coupe,
        parent=root,
    )

    # 3. Plateau vert de base (végétation au pied du volcan)
    create_revolved_cutaway(
        "Plateau_Vegetation",
        [(2.05, -0.01), (3.14, -0.01), (3.14, 0.07), (2.45, 0.14), (2.05, 0.32)],
        segments=48,
        mat_outer=mat_herbe,
        mat_cut=mat_herbe,
        noise_amp=0.03,
        parent=root,
    )

    # 4. Cône volcanique principal (avec cratère creusé au sommet)
    cone_profile = [
        (0.02, 0.0),
        (2.55, 0.0),
        (2.15, 0.38),
        (1.68, 0.92),
        (1.22, 1.50),
        (0.82, 2.02),
        (0.58, 2.28),   # bord externe du cratère
        (0.46, 2.30),   # crête du cratère
        (0.32, 2.04),   # paroi interne du cratère
        (0.02, 2.00),
    ]
    create_revolved_cutaway(
        "Cone_Volcanique",
        cone_profile,
        segments=56,
        mat_outer=mat_cone,
        mat_cut=mat_cone_coupe,
        noise_amp=0.06,
        parent=root,
    )

    # 5. Strates internes visibles sur la coupe (couches de cendres/laves refroidies)
    strate1 = [
        (0.24, 0.45),
        (1.88, 0.45),
        (1.74, 0.62),
        (0.24, 0.62),
    ]
    create_revolved_cutaway(
        "Strate_Volcanique_1",
        strate1,
        segments=48,
        mat_outer=mat_strate,
        mat_cut=mat_strate,
        parent=root,
    )
    strate2 = [
        (0.24, 1.10),
        (1.36, 1.10),
        (1.24, 1.24),
        (0.24, 1.24),
    ]
    create_revolved_cutaway(
        "Strate_Volcanique_2",
        strate2,
        segments=48,
        mat_outer=mat_strate,
        mat_cut=mat_strate,
        parent=root,
    )

    # 6. Chambre magmatique (bulbe incandescent au cœur de la coupe)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=1.0, location=(0.06, -0.06, -0.68))
    chambre = bpy.context.active_object
    chambre.name = "Chambre_Magmatique"
    chambre.scale = (0.95, 0.95, 0.44)
    bpy.ops.object.shade_smooth()
    chambre.data.materials.append(mat_magma)
    chambre.parent = root

    # 7. Cheminée principale (de la chambre magmatique jusqu'au cratère)
    cheminee_pts = [
        (Vector((0.04, -0.04, -0.55)), 0.24),
        (Vector((0.03, -0.03, 0.20)), 0.16),
        (Vector((0.02, -0.02, 1.10)), 0.14),
        (Vector((0.02, -0.02, 1.85)), 0.17),
        (Vector((0.02, -0.02, 2.08)), 0.30),
    ]
    create_tube_along_points("Cheminee_Principale", cheminee_pts, segments=18, mat=mat_magma, parent=root)

    # 8. Cheminée secondaire (branche latérale le long de la coupe +X)
    cheminee_sec_pts = [
        (Vector((0.06, -0.02, 0.55)), 0.10),
        (Vector((0.55, -0.01, 0.72)), 0.085),
        (Vector((1.05, -0.01, 0.92)), 0.075),
        (Vector((1.52, -0.01, 1.12)), 0.07),
    ]
    create_tube_along_points("Cheminee_Secondaire", cheminee_sec_pts, segments=14, mat=mat_magma, parent=root)

    # Petit cône adventif au débouché de la cheminée secondaire
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.26, radius2=0.07, depth=0.26, location=(1.50, 0.14, 1.08))
    cone_adv = bpy.context.active_object
    cone_adv.name = "Cone_Adventif"
    cone_adv.rotation_euler = Euler((0.0, 0.42, 0.0), "XYZ")
    bpy.ops.object.shade_smooth()
    cone_adv.data.materials.append(mat_cone)
    cone_adv.parent = root

    # 9. Lac de lave dans le cratère
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.33, depth=0.08, location=(0.0, 0.0, 2.08))
    lac = bpy.context.active_object
    lac.name = "Cratere_Lave"
    bpy.ops.object.shade_smooth()
    lac.data.materials.append(mat_magma)
    lac.parent = root

    # 10. Coulée de lave le long du flanc extérieur (côté avant-gauche, bien visible)
    angle_coulee = math.radians(240.0)
    coulee_pts = []
    steps = [
        (0.46, 2.28, 0.07),
        (0.64, 2.15, 0.08),
        (0.95, 1.82, 0.09),
        (1.28, 1.42, 0.10),
        (1.62, 0.98, 0.11),
        (1.98, 0.56, 0.12),
        (2.38, 0.22, 0.13),
        (2.75, 0.08, 0.11),
    ]
    for i, (r, z, rad) in enumerate(steps):
        wiggle = math.sin(i * 1.1) * 0.10
        a = angle_coulee + wiggle
        coulee_pts.append((Vector((r * math.cos(a), r * math.sin(a), z)), rad))
    create_tube_along_points("Coulee_de_Lave", coulee_pts, segments=12, mat=mat_lave, parent=root)

    # 11. Petits arbres stylisés sur les flancs verts (donnent l'échelle)
    tree_angles = [25, 55, 95, 130, 165, 200, 222]
    for idx, deg in enumerate(tree_angles):
        a = math.radians(deg)
        r = 2.55 + (idx % 3) * 0.18
        add_lowpoly_tree(
            f"Arbre_{idx+1}",
            (r * math.cos(a), r * math.sin(a), 0.07),
            scale=0.85 + (idx % 3) * 0.18,
            mat_trunk=mat_tronc,
            mat_leaves=mat_feuilles,
            parent=root,
        )

    # 12. Panache de gaz et cendres au-dessus du cratère
    panache_group = bpy.data.objects.new("Panache_Groupe", None)
    bpy.context.collection.objects.link(panache_group)
    panache_group.parent = root

    puffs = [
        ((0.00, 0.00, 2.52), 0.22),
        ((0.12, 0.08, 2.78), 0.30),
        ((-0.14, 0.15, 3.05), 0.36),
        ((0.18, 0.22, 3.30), 0.42),
        ((-0.05, 0.34, 3.56), 0.48),
        ((0.24, 0.46, 3.78), 0.40),
    ]
    for idx, (pos, rad) in enumerate(puffs):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=rad, location=pos)
        puff = bpy.context.active_object
        puff.name = f"Panache_{idx+1}"
        bpy.ops.object.shade_smooth()
        puff.data.materials.append(mat_panache)
        puff.parent = panache_group

    return root, panache_group


def setup_studio():
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    if hasattr(scene, "eevee") and hasattr(scene.eevee, "taa_render_samples"):
        scene.eevee.taa_render_samples = 16

    # Ciel clair matinal (observatoire scientifique)
    world = bpy.data.worlds.new("Observatoire_World")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    bg = nt.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.78, 0.85, 0.94, 1.0)
        bg.inputs["Strength"].default_value = 0.45

    # Lumière principale (soleil du matin)
    sun_data = bpy.data.lights.new("Soleil_Matin", type="SUN")
    sun_data.energy = 2.6
    sun_data.color = (1.0, 0.96, 0.88)
    sun = bpy.data.objects.new("Soleil_Matin", sun_data)
    bpy.context.collection.objects.link(sun)
    sun.rotation_euler = Euler((math.radians(48), math.radians(15), math.radians(-35)), "XYZ")

    # Lumière de débouchage douce côté coupe
    fill_data = bpy.data.lights.new("Debouchage", type="AREA")
    fill_data.energy = 110.0
    fill_data.size = 5.0
    fill_data.color = (0.86, 0.92, 1.0)
    fill = bpy.data.objects.new("Debouchage", fill_data)
    bpy.context.collection.objects.link(fill)
    fill.location = (5.5, -5.0, 3.0)
    direction = Vector((0.0, 0.0, 0.8)) - fill.location
    fill.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

    # Lueur chaude au niveau de la chambre magmatique
    glow_data = bpy.data.lights.new("Lueur_Magma", type="POINT")
    glow_data.energy = 35.0
    glow_data.color = (1.0, 0.25, 0.02)
    glow = bpy.data.objects.new("Lueur_Magma", glow_data)
    bpy.context.collection.objects.link(glow)
    glow.location = (1.0, -1.0, -0.45)

    # Caméra cadrée largement sur toute la maquette + panache
    cam_data = bpy.data.cameras.new("Camera_Principale")
    cam_data.lens = 38.0
    cam = bpy.data.objects.new("Camera_Principale", cam_data)
    bpy.context.collection.objects.link(cam)
    cam.location = (7.4, -7.4, 4.4)
    target = Vector((0.0, 0.0, 1.05))
    cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.camera = cam

    # Couleurs propres (AgX ou Standard)
    scene.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in scene.view_settings.bl_rna.properties["view_transform"].enum_items] else "Standard"
    scene.view_settings.exposure = 0.0


def export_glb(filepath):
    bpy.ops.export_scene.gltf(
        filepath=filepath,
        export_format="GLB",
        export_draco_mesh_compression_enable=False,
        export_cameras=False,
        export_lights=False,
        export_animations=False,
    )


def render_still(filepath):
    scene = bpy.context.scene
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.image_settings.media_type = "IMAGE"
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.compression = 90
    scene.render.filepath = filepath
    bpy.ops.render.render(write_still=True)


def render_turntable_video(root, panache_group, filepath):
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = 48  # 3 secondes à 16 ips (boucle légère et fluide)
    scene.render.fps = 16
    scene.render.resolution_x = 854
    scene.render.resolution_y = 480
    scene.render.resolution_percentage = 100

    # Animation fluide 360° en boucle linéaire
    root.rotation_mode = "XYZ"
    root.rotation_euler = (0.0, 0.0, 0.0)
    root.keyframe_insert(data_path="rotation_euler", frame=1)
    root.rotation_euler = (0.0, 0.0, 2.0 * math.pi)
    root.keyframe_insert(data_path="rotation_euler", frame=49)

    # Légère respiration du panache
    panache_group.scale = (1.0, 1.0, 1.0)
    panache_group.keyframe_insert(data_path="scale", frame=1)
    panache_group.scale = (1.06, 1.06, 1.08)
    panache_group.keyframe_insert(data_path="scale", frame=25)
    panache_group.scale = (1.0, 1.0, 1.0)
    panache_group.keyframe_insert(data_path="scale", frame=49)

    # Interpolation linéaire pour la rotation (boucle sans à-coup)
    if root.animation_data and root.animation_data.action:
        action = root.animation_data.action
        # Compatible Blender 4.x et 5.x (layered actions)
        if hasattr(action, "fcurves"):
            for fc in action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"
        elif hasattr(action, "layers"):
            for layer in action.layers:
                for strip in layer.strips:
                    for bag in strip.channelbags:
                        for fc in bag.fcurves:
                            for kp in fc.keyframe_points:
                                kp.interpolation = "LINEAR"

    scene.render.image_settings.media_type = "VIDEO"
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
    scene.render.ffmpeg.ffmpeg_preset = "GOOD"
    scene.render.filepath = filepath

    bpy.ops.render.render(animation=True)


def main():
    clear_scene()
    root, panache = build_volcano()
    setup_studio()

    blend_path = os.path.join(OUT_DIR, "volcan-coupe.blend")
    glb_path = os.path.join(OUT_DIR, "volcan-coupe.glb")
    png_path = os.path.join(OUT_DIR, "volcan-coupe.png")
    mp4_path = os.path.join(OUT_DIR, "volcan-coupe.mp4")

    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    export_glb(glb_path)
    render_still(png_path)
    render_turntable_video(root, panache, mp4_path)

    print("=== EXPORT TERMINE ===")
    for p in (blend_path, glb_path, png_path, mp4_path):
        if os.path.exists(p):
            size_kb = os.path.getsize(p) / 1024.0
            print(f"{os.path.basename(p)} : {size_kb:.1f} Ko")


if __name__ == "__main__":
    main()
