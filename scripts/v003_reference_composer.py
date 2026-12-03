"""
DICV Module 3 - V003 Reference Scene Composer (Proof of Concept: Hydraulic Press)
Blender 4.5 Python (bpy) script.

Production Workflow:
  Blender reference setup -> ChatGPT image generation -> Google Flow video generation

Does NOT modify any V002 source files. Retains the V002 80x50x12m factory layout,
uses clean flat/matte placeholders, attaches multi-view reference metadata to objects,
adds directional character placement markers (Meister, Torq, Aura), exports 5 Hydraulic
Press camera views (Slides 17-25), and exports 1 complete Reference Pack for
Slide 18 (Dialogue Shot: Engineering Controls in Action).
"""

import json
import math
import os
import shutil
import bpy
from mathutils import Vector

REPO_ROOT = r"d:\Development\Projects\DICV-Module3-Scene-Setup"
BLEND_PATH = os.path.join(REPO_ROOT, "blender", "master", "DICV_M3_Master_Reference_v003.blend")
V003_DIR = os.path.join(REPO_ROOT, "renders", "previews", "v003")
PRESS_CAMS_DIR = os.path.join(V003_DIR, "press_poc_cameras")
SHOT18_DIR = os.path.join(V003_DIR, "shots", "shot_18_press_dialogue")


# ---------------------------------------------------------------------------
# Scene & Collection Helpers
# ---------------------------------------------------------------------------

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 1.0
    return scene


def get_or_create_collection(name):
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    return col


def link_to_collection(obj, col):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


# ---------------------------------------------------------------------------
# Flat Non-Photorealistic Materials & Colour-ID Pass Materials
# ---------------------------------------------------------------------------

def make_flat_material(name, color, emission=0.0):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.85
        bsdf.inputs["Metallic"].default_value = 0.0
        if emission > 0.0:
            bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
            bsdf.inputs["Emission Strength"].default_value = emission
    return mat


def setup_materials():
    return {
        "floor": make_flat_material("V3_Floor_Grey", (0.34, 0.36, 0.39)),
        "wall": make_flat_material("V3_Wall_Grey", (0.55, 0.58, 0.62)),
        "col_blue": make_flat_material("V3_Column_Blue", (0.10, 0.28, 0.60)),
        "walkway_green": make_flat_material("V3_Walkway_Green", (0.12, 0.50, 0.24)),
        "logistics": make_flat_material("V3_Logistics_Dark", (0.22, 0.24, 0.27)),
        "yellow": make_flat_material("V3_Safety_Yellow", (0.94, 0.72, 0.06)),
        "red": make_flat_material("V3_Safety_Red", (0.85, 0.12, 0.14)),
        "green": make_flat_material("V3_Button_Green", (0.10, 0.75, 0.28)),
        "white": make_flat_material("V3_White", (0.90, 0.92, 0.94)),
        "press_body": make_flat_material("V3_Press_Body", (0.64, 0.67, 0.70)),
        "press_dark": make_flat_material("V3_Press_Dark", (0.20, 0.23, 0.28)),
        "blue_equip": make_flat_material("V3_Equip_Blue", (0.14, 0.38, 0.60)),
        "msra_blue": make_flat_material("V3_MSRA_Blue", (0.15, 0.55, 0.98), emission=1.0),
        "meister": make_flat_material("V3_Marker_Meister", (0.22, 0.26, 0.32)),
        "torq": make_flat_material("V3_Marker_Torq", (0.10, 0.36, 0.85)),
        "aura": make_flat_material("V3_Marker_Aura", (0.08, 0.75, 0.92)),
        # Colour-coded ID materials (flat emissive for crisp segmentation)
        "id_press_body": make_flat_material("ID_Press_Body", (0.45, 0.45, 0.90), emission=1.0),
        "id_guard": make_flat_material("ID_Guard_Yellow", (1.00, 0.85, 0.05), emission=1.0),
        "id_interlock": make_flat_material("ID_Interlock_Orange", (1.00, 0.42, 0.05), emission=1.0),
        "id_curtain": make_flat_material("ID_LightCurtain_Red", (0.95, 0.10, 0.15), emission=1.0),
        "id_twohand": make_flat_material("ID_TwoHand_Green", (0.10, 0.90, 0.30), emission=1.0),
        "id_chem": make_flat_material("ID_ChemTrolley_Cyan", (0.05, 0.85, 0.85), emission=1.0),
        "id_meister": make_flat_material("ID_Meister_Purple", (0.65, 0.20, 0.95), emission=1.0),
        "id_torq": make_flat_material("ID_Torq_Blue", (0.10, 0.45, 1.00), emission=1.0),
        "id_aura": make_flat_material("ID_Aura_Magenta", (1.00, 0.15, 0.75), emission=1.0),
    }


# ---------------------------------------------------------------------------
# Geometry & Metadata Helpers
# ---------------------------------------------------------------------------

def attach_ref_metadata(obj, role, color_id_name, ref_files):
    obj["role"] = role
    obj["color_id"] = color_id_name
    obj["ref_images"] = json.dumps(ref_files)


def create_box(name, size, location, col, mat, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat:
        obj.data.materials.append(mat)
    link_to_collection(obj, col)
    return obj


def create_cylinder(name, radius, depth, location, col, mat, vertices=14, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    if mat:
        obj.data.materials.append(mat)
    link_to_collection(obj, col)
    return obj


def create_dashed_rect(name_prefix, x_min, x_max, y_min, y_max, z, stripe_w, dash_len, gap_len, col, mat):
    x = x_min
    idx = 0
    while x < x_max:
        seg_end = min(x + dash_len, x_max)
        seg_len = seg_end - x
        if seg_len > 0.1:
            cx = x + seg_len * 0.5
            create_box(f"{name_prefix}_B_{idx}", (seg_len, stripe_w, 0.015), (cx, y_min, z), col, mat)
            create_box(f"{name_prefix}_T_{idx}", (seg_len, stripe_w, 0.015), (cx, y_max, z), col, mat)
        x += dash_len + gap_len
        idx += 1
    y = y_min
    idx = 0
    while y < y_max:
        seg_end = min(y + dash_len, y_max)
        seg_len = seg_end - y
        if seg_len > 0.1:
            cy = y + seg_len * 0.5
            create_box(f"{name_prefix}_L_{idx}", (stripe_w, seg_len, 0.015), (x_min, cy, z), col, mat)
            create_box(f"{name_prefix}_R_{idx}", (stripe_w, seg_len, 0.015), (x_max, cy, z), col, mat)
        y += dash_len + gap_len
        idx += 1


def create_character_marker(name, x, y, z, yaw_deg, height, col, mat, id_key, ref_file):
    """Directional character placement marker: base disc, forward arrow, and height silhouette."""
    yaw = math.radians(yaw_deg)
    dx, dy = math.cos(yaw), math.sin(yaw)
    base = create_cylinder(f"{name}_BaseDisc", 0.38, 0.03, (x, y, z + 0.015), col, mat, 18)
    attach_ref_metadata(base, name, id_key, [ref_file])
    arrow = create_box(f"{name}_FacingArrow", (0.42, 0.12, 0.035), (x + dx * 0.36, y + dy * 0.36, z + 0.02), col, mat, (0, 0, yaw))
    attach_ref_metadata(arrow, name, id_key, [ref_file])
    body = create_cylinder(f"{name}_Silhouette", 0.22, height * 0.78, (x, y, z + height * 0.39), col, mat, 14)
    attach_ref_metadata(body, name, id_key, [ref_file])
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.17, location=(x, y, z + height * 0.88))
    head = bpy.context.active_object
    head.name = f"{name}_Head"
    head.data.materials.append(mat)
    link_to_collection(head, col)
    attach_ref_metadata(head, name, id_key, [ref_file])
    return {"name": name, "location": [x, y, z], "yaw_deg": yaw_deg, "height_m": height}


# ---------------------------------------------------------------------------
# Build V003 Reference Master (Retaining Exact V002 80x50x12m Layout)
# ---------------------------------------------------------------------------

def build_v003_scene(mats):
    col_env = get_or_create_collection("V3_ENV_Factory_Shell")
    col_press = get_or_create_collection("V3_EQ_Hydraulic_Press")
    col_chem = get_or_create_collection("V3_EQ_Chemical_Trolley")
    col_loto = get_or_create_collection("V3_STATE_LOTO")
    col_msra = get_or_create_collection("V3_STATE_MSRA")
    col_chars = get_or_create_collection("V3_CHAR_Markers")
    col_cams = get_or_create_collection("V3_CAM_Presets")
    col_lights = get_or_create_collection("V3_LIGHT_Flat")

    # 1. Retained V002 80x50x12m Factory Layout (simplified flat placeholders)
    create_box("Floor_80x50", (80.0, 50.0, 0.25), (0.0, 0.0, -0.125), col_env, mats["floor"])
    create_box("Wall_North", (80.6, 0.35, 12.0), (0.0, 25.175, 6.0), col_env, mats["wall"])
    create_box("Wall_South_Low", (80.6, 0.35, 1.5), (0.0, -25.175, 0.75), col_env, mats["wall"])
    create_box("Wall_East", (0.35, 50.0, 12.0), (40.175, 0.0, 6.0), col_env, mats["wall"])
    create_box("Wall_West", (0.35, 50.0, 12.0), (-40.175, 0.0, 6.0), col_env, mats["wall"])
    for x in [-30, -20, -10, 0, 10, 20, 30]:
        create_box(f"Col_N_{x}", (0.55, 0.55, 12.0), (x, 24.7, 6.0), col_env, mats["col_blue"])
        create_box(f"Col_S_{x}", (0.55, 0.55, 12.0), (x, -24.7, 6.0), col_env, mats["col_blue"])

    # Logistics & Dual Green Walkways (exact V002 coordinates)
    create_box("Logistics_6m", (80.0, 6.0, 0.012), (0.0, 0.0, 0.006), col_env, mats["logistics"])
    create_box("Walkway_N_240cm", (80.0, 2.4, 0.014), (0.0, 4.2, 0.007), col_env, mats["walkway_green"])
    create_box("Walkway_S_240cm", (80.0, 2.4, 0.014), (0.0, -4.2, 0.007), col_env, mats["walkway_green"])
    create_box("Walkway_Cross_E", (2.4, 50.0, 0.010), (20.0, 0.0, 0.004), col_env, mats["walkway_green"])

    # Background Truck Assembly Line placeholder (Y=14.5)
    create_box("BG_Assembly_Track", (72.0, 3.0, 0.03), (0.0, 14.5, 0.015), col_env, mats["press_dark"])
    for tx in [-28, -14, 0, 14, 28]:
        create_box(f"BG_Truck_Placeholder_{tx}", (9.5, 2.4, 2.6), (tx, 14.5, 1.3), col_env, mats["press_body"])

    # 2. Reusable Hydraulic Press Workstation (Zone B inside Zone A: X=11.5, Y=-14.0, facing +Y)
    px, py = 11.5, -14.0
    press_refs = ["references/equipment/ref_1200t_press.jpg", "references/equipment/ref_press_anatomy.png"]
    create_dashed_rect("Press_Boundary", px - 3.8, px + 3.8, py - 3.8, py + 3.8, 0.015, 0.14, 0.55, 0.30, col_press, mats["yellow"])

    for name, sz, loc in [
        ("Press_Base", (4.6, 3.6, 0.85), (px, py, 0.425)),
        ("Press_Pillar_L", (0.72, 3.2, 4.2), (px - 1.85, py, 2.95)),
        ("Press_Pillar_R", (0.72, 3.2, 4.2), (px + 1.85, py, 2.95)),
        ("Press_Crown", (4.7, 3.7, 1.15), (px, py, 5.62)),
        ("Press_Die_Bolster", (2.4, 2.0, 0.45), (px, py, 1.075)),
    ]:
        o = create_box(name, sz, loc, col_press, mats["press_body"])
        attach_ref_metadata(o, "Hydraulic Press Frame", "id_press_body", press_refs)

    ram = create_cylinder("Press_Hydraulic_Ram", 0.40, 2.2, (px, py, 3.80), col_press, mats["press_dark"], 14)
    attach_ref_metadata(ram, "Hydraulic Ram", "id_press_body", press_refs)
    cyl = create_cylinder("Press_Hydraulic_Cylinder", 0.62, 1.4, (px, py, 6.90), col_press, mats["press_dark"], 14)
    attach_ref_metadata(cyl, "Hydraulic Cylinder", "id_press_body", press_refs)
    cab = create_box("Press_Electrical_Cabinet", (0.65, 1.1, 1.8), (px - 2.65, py - 0.4, 0.90), col_press, mats["white"])
    attach_ref_metadata(cab, "Electrical Cabinet", "id_press_body", press_refs)

    # Safety Controls (each individually toggleable & colour-coded!)
    fg_f = create_box("Press_Fixed_Guard_Front", (2.9, 0.12, 2.1), (px, py + 1.65, 2.05), col_press, mats["yellow"])
    attach_ref_metadata(fg_f, "Fixed Mesh Guard", "id_guard", press_refs)
    fg_r = create_box("Press_Fixed_Guard_Right", (0.12, 3.1, 2.1), (px + 2.25, py, 2.05), col_press, mats["yellow"])
    attach_ref_metadata(fg_r, "Fixed Mesh Guard", "id_guard", press_refs)

    il_door = create_box("Press_Interlocked_Door", (1.3, 0.14, 2.1), (px - 1.65, py + 1.75, 2.05), col_press, mats["yellow"])
    attach_ref_metadata(il_door, "Interlocked Guard", "id_interlock", press_refs)
    il_sw = create_box("Press_Interlock_Switch", (0.24, 0.24, 0.45), (px - 0.95, py + 1.80, 2.45), col_press, mats["red"])
    attach_ref_metadata(il_sw, "Interlock Switch", "id_interlock", press_refs)

    lc_l = create_box("Press_Light_Curtain_L", (0.16, 0.16, 2.3), (px - 1.55, py + 2.05, 2.1), col_press, mats["red"])
    attach_ref_metadata(lc_l, "Light Curtain", "id_curtain", press_refs)
    lc_r = create_box("Press_Light_Curtain_R", (0.16, 0.16, 2.3), (px + 1.55, py + 2.05, 2.1), col_press, mats["red"])
    attach_ref_metadata(lc_r, "Light Curtain", "id_curtain", press_refs)

    th_ped = create_box("Press_TwoHand_Pedestal", (1.6, 0.85, 1.00), (px, py + 2.75, 0.50), col_press, mats["press_dark"])
    attach_ref_metadata(th_ped, "Two-Hand Control Pedestal", "id_twohand", press_refs)
    th_bl = create_cylinder("Press_TwoHand_Btn_L", 0.11, 0.08, (px - 0.42, py + 2.75, 1.04), col_press, mats["green"], 12)
    attach_ref_metadata(th_bl, "Two-Hand Button L", "id_twohand", press_refs)
    th_br = create_cylinder("Press_TwoHand_Btn_R", 0.11, 0.08, (px + 0.42, py + 2.75, 1.04), col_press, mats["green"], 12)
    attach_ref_metadata(th_br, "Two-Hand Button R", "id_twohand", press_refs)
    estop = create_cylinder("Press_Emergency_Stop", 0.12, 0.10, (px, py + 3.10, 0.95), col_press, mats["red"], 12)
    attach_ref_metadata(estop, "Emergency Stop", "id_curtain", press_refs)

    # 3. Chemical Trolley beside Press (X=4.5, Y=-14.0)
    cx, cy = 4.5, -14.0
    create_dashed_rect("Chem_Boundary", cx - 1.9, cx + 1.9, cy - 2.1, cy + 2.1, 0.015, 0.12, 0.45, 0.25, col_chem, mats["yellow"])
    ct = create_box("Chemical_Trolley", (2.2, 1.4, 0.88), (cx, cy, 0.44), col_chem, mats["blue_equip"])
    attach_ref_metadata(ct, "Chemical Trolley", "id_chem", ["references/environments/ref_zoneA_hira_clean.jpg"])
    cc = create_box("Chemical_Container", (0.85, 0.75, 0.92), (cx - 0.4, cy, 1.34), col_chem, mats["white"])
    attach_ref_metadata(cc, "Chemical Container", "id_chem", ["references/environments/ref_zoneA_hira_clean.jpg"])

    # 4. State Overlays (LOTO & MSRA Proposed Blue Dashed Extension)
    loto = create_box("LOTO_Lock_Tag", (0.18, 0.14, 0.34), (8.75, -14.4, 1.25), col_loto, mats["red"])
    attach_ref_metadata(loto, "LOTO Isolation", "id_interlock", press_refs)

    mx0, mx1, my0, my1, mz_top = 14.8, 18.6, -16.8, -11.2, 2.4
    create_dashed_rect("MSRA_Floor_Dash", mx0, mx1, my0, my1, 0.02, 0.12, 0.50, 0.30, col_msra, mats["msra_blue"])
    create_dashed_rect("MSRA_Top_Dash", mx0, mx1, my0, my1, mz_top, 0.08, 0.45, 0.35, col_msra, mats["msra_blue"])
    for px_c in [mx0, mx1]:
        for py_c in [my0, my1]:
            for pz in [0.4, 1.2, 2.0]:
                create_box(f"MSRA_Post_{px_c:.1f}_{py_c:.1f}_{pz:.1f}", (0.08, 0.08, 0.45), (px_c, py_c, pz), col_msra, mats["msra_blue"])

    # 5. Character Placement Markers (Slide 18 Dialogue Composition at Press)
    char_info = [
        create_character_marker("Marker_Meister", 7.8, -9.2, 0.0, -45, 1.78, col_chars, mats["meister"], "id_meister", "references/characters/ref_meister_human.jpg"),
        create_character_marker("Marker_Torq", 9.6, -8.8, 0.0, -65, 1.62, col_chars, mats["torq"], "id_torq", "references/characters/ref_torq_fox.jpg"),
        create_character_marker("Marker_Aura", 14.2, -9.0, 0.65, -125, 0.85, col_chars, mats["aura"], "id_aura", "references/characters/ref_aura_drone.jpg"),
    ]

    # 6. Flat Overhead Lighting (Fast, shadow-clean)
    for x in [-20, 0, 12, 25]:
        for y in [-14, 0, 14]:
            ld = bpy.data.lights.new(name=f"FlatArea_{x}_{y}", type='AREA')
            ld.size = 6.0
            ld.energy = 2600.0
            lo = bpy.data.objects.new(name=f"FlatArea_{x}_{y}", object_data=ld)
            lo.location = (x, y, 11.0)
            col_lights.objects.link(lo)
    sd = bpy.data.lights.new(name="FlatSun", type='SUN')
    sd.energy = 1.6
    so = bpy.data.objects.new(name="FlatSun", object_data=sd)
    so.rotation_euler = (math.radians(35), math.radians(-20), math.radians(25))
    col_lights.objects.link(so)

    # 7. Reusable Camera Presets (5 Press PoC Views + Dialogue Shot + Top View)
    def add_cam(name, loc, target, lens=30.0, ortho_scale=None):
        cd = bpy.data.cameras.new(name)
        if ortho_scale is not None:
            cd.type = 'ORTHO'
            cd.ortho_scale = ortho_scale
        else:
            cd.lens = lens
        co = bpy.data.objects.new(name, cd)
        co.location = loc
        if target is not None:
            direction = Vector(target) - co.location
            co.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
        col_cams.objects.link(co)
        return co

    cams = {
        "01_Press_Front": add_cam("01_Press_Front", (11.5, -5.5, 2.4), (11.5, -14.0, 2.4), 32.0),
        "02_Press_ThreeQuarter": add_cam("02_Press_ThreeQuarter", (17.5, -6.0, 2.9), (11.5, -14.0, 2.3), 30.0),
        "03_Press_EngineeringControls_Closeup": add_cam("03_Press_EngineeringControls_Closeup", (9.2, -9.2, 2.0), (11.5, -12.8, 1.8), 35.0),
        "04_Press_LOTO_Side": add_cam("04_Press_LOTO_Side", (5.2, -10.5, 2.1), (9.5, -14.0, 1.5), 32.0),
        "05_Press_MSRA_Extension": add_cam("05_Press_MSRA_Extension", (21.5, -7.0, 3.1), (14.5, -14.0, 1.8), 28.0),
        "Shot18_Dialogue": add_cam("Shot18_Dialogue", (11.2, -4.5, 2.2), (11.0, -12.5, 1.9), 28.0),
        "Shot18_TopView": add_cam("Shot18_TopView", (10.5, -12.0, 20.0), None, ortho_scale=19.0),
    }

    return {
        "cols": {
            "chars": col_chars,
            "loto": col_loto,
            "msra": col_msra,
        },
        "cams": cams,
        "char_info": char_info,
    }


def apply_color_id_pass(mats):
    """Swap materials on tagged objects to flat emissive ID colours, returning originals."""
    saved = {}
    for obj in bpy.data.objects:
        if obj.type == 'MESH' and "color_id" in obj:
            id_key = obj["color_id"]
            if id_key in mats and obj.data.materials:
                saved[obj.name] = obj.data.materials[0]
                obj.data.materials[0] = mats[id_key]
    return saved


def restore_materials(saved):
    for name, mat in saved.items():
        if name in bpy.data.objects and bpy.data.objects[name].data.materials:
            bpy.data.objects[name].data.materials[0] = mat


def export_shot_pack(scene, state, mats):
    os.makedirs(SHOT18_DIR, exist_ok=True)
    ref_out = os.path.join(SHOT18_DIR, "references")
    os.makedirs(ref_out, exist_ok=True)

    # Ensure Slide 18 state: Characters ON, LOTO OFF, MSRA OFF
    state["cols"]["chars"].hide_render = False
    state["cols"]["loto"].hide_render = True
    state["cols"]["msra"].hide_render = True

    # 1. Camera perspective
    scene.camera = state["cams"]["Shot18_Dialogue"]
    scene.render.filepath = os.path.join(SHOT18_DIR, "01_camera_perspective.png")
    bpy.ops.render.render(write_still=True)

    # 2. Top-view layout
    scene.camera = state["cams"]["Shot18_TopView"]
    scene.render.filepath = os.path.join(SHOT18_DIR, "02_top_view_layout.png")
    bpy.ops.render.render(write_still=True)

    # 3. Colour-coded object placement image (exact same dialogue camera)
    saved = apply_color_id_pass(mats)
    scene.camera = state["cams"]["Shot18_Dialogue"]
    scene.render.filepath = os.path.join(SHOT18_DIR, "03_color_coded_placement.png")
    bpy.ops.render.render(write_still=True)
    restore_materials(saved)

    # 4. Copy relevant reference images
    needed_refs = [
        "references/equipment/ref_1200t_press.jpg",
        "references/equipment/ref_press_anatomy.png",
        "references/equipment/ref_press_zoneB_concept.jpg",
        "references/characters/ref_meister_human.jpg",
        "references/characters/ref_torq_fox.jpg",
        "references/characters/ref_aura_drone.jpg",
    ]
    copied_refs = []
    for rel in needed_refs:
        src = os.path.join(REPO_ROOT, rel.replace("/", os.sep))
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(ref_out, os.path.basename(src)))
            copied_refs.append(os.path.basename(src))

    # 5. JSON metadata + ChatGPT-ready prompt brief
    cam = state["cams"]["Shot18_Dialogue"]
    meta = {
        "shot_id": "shot_18_press_dialogue",
        "storyboard_slide": 18,
        "title": "Engineering Controls in Action",
        "factory_layout": "80x50x12m Master Factory (Zone B inside Zone A)",
        "camera": {
            "name": cam.name,
            "location": [round(v, 3) for v in cam.location],
            "lens_mm": cam.data.lens,
            "resolution": [1920, 1080],
        },
        "characters": state["char_info"],
        "equipment": {
            "hydraulic_press_center": [11.5, -14.0, 0.0],
            "chemical_trolley_center": [4.5, -14.0, 0.0],
        },
        "reference_images": copied_refs,
    }
    with open(os.path.join(SHOT18_DIR, "shot_metadata.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)

    brief = f"""# Shot Reference Pack: `shot_18_press_dialogue` (Slide 18 — Engineering Controls in Action)

## 1. Scene Description
Inside the DICV 80 × 50 × 12 m automotive manufacturing shopfloor (Zone B Hydraulic Press workstation inside Zone A). **Meister**, **Torq** (with head bandage & left-leg brace), and **Aura** (hovering spherical drone) stand in front of the hydraulic press discussing its four engineering controls (Fixed Guard, Interlocked Guard, Light Curtain, Two-Hand Controls). The Chemical Trolley sits to the left of the press with clear working separation.

## 2. Camera Information
- **Camera:** `Shot18_Dialogue` | **Location:** `{meta['camera']['location']}` | **Focal Length:** `{meta['camera']['lens_mm']} mm` | **Resolution:** `1920 × 1080`

## 3. Character Positions & Orientations
- **Meister (Purple ID):** `(7.8, -9.2, 0.0)`, facing `-45°` (toward press/group), height `1.78 m` (`ref_meister_human.jpg`)
- **Torq (Blue ID):** `(9.6, -8.8, 0.0)`, facing `-65°` (impatient pose, bandage + leg brace), height `1.62 m` (`ref_torq_fox.jpg`)
- **Aura (Magenta ID):** `(14.2, -9.0, 0.65)`, hovering, facing `-125°` (cheerful gesture), height `0.85 m` (`ref_aura_drone.jpg`)

## 4. Object Placement & Colour-Code Legend (`03_color_coded_placement.png`)
- **Periwinkle Blue:** Hydraulic Press main grey frame & electrical cabinet (`11.5, -14.0`)
- **Yellow:** Fixed mesh guards
- **Orange:** Interlocked access door & switch
- **Red:** Presence-sensing light curtain & E-stop
- **Green:** Two-hand control pedestal & green pushbuttons
- **Cyan:** Chemical Trolley (`4.5, -14.0`)

## 5. ChatGPT-Ready Image Generation Prompt
> Generate a clean, stylized 3D industrial eLearning scene (16:9, 1920×1080) matching the exact spatial layout of `01_camera_perspective.png`, `02_top_view_layout.png`, and the colour-coded segmentation in `03_color_coded_placement.png`.
> - Place **Meister** (human safety engineer in white Daimler Truck hard hat, glasses, beard, dark charcoal/yellow jumpsuit — see `ref_meister_human.jpg`) at the Purple marker on the left, **Torq** (blue-and-white fox in charcoal/yellow jumpsuit with head bandage and left-leg brace — see `ref_torq_fox.jpg`) at the Blue marker beside him, and **Aura** (hovering spherical white drone with orange top rotor and cyan happy eyes — see `ref_aura_drone.jpg`) at the Magenta marker on the right.
> - In the center-background, render the industrial **Hydraulic Press** (`ref_1200t_press.jpg`, `ref_press_anatomy.png`) with grey steel frame, yellow fixed mesh guards, orange/red interlocked access door, red light curtain bars, and front dark-grey two-hand green control pedestal. Place the blue **Chemical Trolley** to the left (`Cyan` marker).
> - Keep the polished grey shopfloor, yellow safety boundary lines, green pedestrian walkway in the foreground/sides, and bright overhead industrial LED lighting consistent with DICV Module 3. Do NOT include any speech bubbles, UI buttons, or text overlays.
"""
    with open(os.path.join(SHOT18_DIR, "README_shot_brief.md"), "w", encoding="utf-8") as f:
        f.write(brief)


def configure_render(scene):
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = 16
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'

    world = bpy.data.worlds.new("V3_World")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.16, 0.18, 0.21, 1.0)
        bg.inputs["Strength"].default_value = 0.7


def main():
    os.makedirs(os.path.dirname(BLEND_PATH), exist_ok=True)
    os.makedirs(PRESS_CAMS_DIR, exist_ok=True)

    scene = clear_scene()
    mats = setup_materials()
    state = build_v003_scene(mats)
    configure_render(scene)

    scene.camera = state["cams"]["02_Press_ThreeQuarter"]
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH)
    print(f"Saved V003 Reference Composer blend: {BLEND_PATH}")

    # Export 5 Hydraulic Press PoC camera views (toggle LOTO/MSRA states cleanly)
    press_views = [
        ("01_Press_Front", False, False, False),
        ("02_Press_ThreeQuarter", False, False, False),
        ("03_Press_EngineeringControls_Closeup", False, False, False),
        ("04_Press_LOTO_Side", False, True, False),
        ("05_Press_MSRA_Extension", False, False, True),
    ]
    for cam_name, show_chars, show_loto, show_msra in press_views:
        state["cols"]["chars"].hide_render = not show_chars
        state["cols"]["loto"].hide_render = not show_loto
        state["cols"]["msra"].hide_render = not show_msra
        scene.camera = state["cams"][cam_name]
        scene.render.filepath = os.path.join(PRESS_CAMS_DIR, f"{cam_name}.png")
        bpy.ops.render.render(write_still=True)

    # Export 1 complete Dialogue Shot Reference Pack (Slide 18)
    export_shot_pack(scene, state, mats)

    # Restore default clean state & save
    state["cols"]["chars"].hide_render = False
    state["cols"]["loto"].hide_render = True
    state["cols"]["msra"].hide_render = True
    scene.camera = state["cams"]["02_Press_ThreeQuarter"]
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH)
    print("V003 PoC: 5 Press camera views + Shot 18 Reference Pack exported successfully.")


if __name__ == "__main__":
    main()
