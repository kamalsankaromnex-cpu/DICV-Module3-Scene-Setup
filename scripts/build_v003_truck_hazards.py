"""
DICV Module 3 - V003 Truck Assembly 12-Hazard Greybox Validation Scene
Blender 4.5 Python (bpy) script.

Opens V002 master factory (DICV_M3_Master_Factory_v2.blend) without modifying V001/V002,
saves to blender/scenes/DICV_M3_V003_TruckAssembly_Hazards.blend,
organizes all 12 refined hazards into modular collections:
  HAZARDS_H01_H12, HAZARD_WORKERS, HAZARD_EQUIPMENT, HAZARD_PROPS, HAZARD_CAMERAS
and renders:
  - 3 primary camera tests (22mm, 28mm, 35mm)
  - 5 orthographic views (Top, Front, Rear, Left, Right)
  - 4 isometric views (FL, FR, RL, RR)
  - Walkway eye-level view
  - 12 individual hazard close-ups (CAM_H01_Closeup .. CAM_H12_Closeup)
"""

import math
import os
import bpy
from mathutils import Vector

REPO_ROOT = r"d:\Development\Projects\DICV-Module3-Scene-Setup"
V2_BLEND = os.path.join(REPO_ROOT, "blender", "master", "DICV_M3_Master_Factory_v2.blend")
V3_BLEND = os.path.join(REPO_ROOT, "blender", "scenes", "DICV_M3_V003_TruckAssembly_Hazards.blend")
OUT_DIR = os.path.join(REPO_ROOT, "renders", "previews", "v003_hazards")


def get_or_create_collection(name, parent=None):
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    if parent is None:
        bpy.context.scene.collection.children.link(col)
    else:
        parent.children.link(col)
    return col


def link_to_collection(obj, col):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


def make_mat(name, color, roughness=0.6, metallic=0.0, emission=0.0):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
        if emission > 0.0:
            bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
            bsdf.inputs["Emission Strength"].default_value = emission
    return m


def create_box(name, size, loc, col, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat:
        o.data.materials.append(mat)
    link_to_collection(o, col)
    return o


def create_cyl(name, r, d, loc, col, mat, verts=14, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    if mat:
        o.data.materials.append(mat)
    link_to_collection(o, col)
    return o


def create_torus(name, r_maj, r_min, loc, col, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(
        major_segments=20, minor_segments=8, major_radius=r_maj, minor_radius=r_min, location=loc, rotation=rot
    )
    o = bpy.context.active_object
    o.name = name
    if mat:
        o.data.materials.append(mat)
    link_to_collection(o, col)
    return o


def create_worker(name_prefix, x, y, z, yaw_deg, col, mats, pose="standing", gloves=True, helmet=True, vest=True, tied_hair=False):
    yaw = math.radians(yaw_deg)
    dx, dy = math.cos(yaw), math.sin(yaw)
    torso_mat = mats["vest"] if vest else mats["shirt_grey"]
    hand_mat = mats["glove_black"] if gloves else mats["skin"]

    if pose == "seated":
        create_box(f"{name_prefix}_Legs", (0.45, 0.36, 0.24), (x, y, z + 0.22), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.40, 0.52), (x - dx * 0.08, y - dy * 0.08, z + 0.58), col, torso_mat, (0, 0, yaw))
        create_cyl(f"{name_prefix}_Head", 0.12, 0.22, (x - dx * 0.08, y - dy * 0.08, z + 0.96), col, mats["skin"], 12)
        if helmet:
            create_cyl(f"{name_prefix}_Helmet", 0.145, 0.10, (x - dx * 0.08, y - dy * 0.08, z + 1.07), col, mats["white"], 12)
    elif pose == "awkward_lift":
        # Straight legs + 55 deg forward bent torso
        create_box(f"{name_prefix}_Legs", (0.26, 0.34, 0.74), (x, y, z + 0.37), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.34, 0.36, 0.58), (x + dx * 0.24, y + dy * 0.24, z + 0.80), col, torso_mat, (0, math.radians(55), yaw))
        create_box(f"{name_prefix}_Arms", (0.14, 0.38, 0.48), (x + dx * 0.46, y + dy * 0.46, z + 0.52), col, mats["pants"], (0, math.radians(15), yaw))
        create_cyl(f"{name_prefix}_Head", 0.12, 0.22, (x + dx * 0.50, y + dy * 0.50, z + 0.92), col, mats["skin"], 12)
        if tied_hair:
            create_box(f"{name_prefix}_HairBun", (0.10, 0.10, 0.10), (x + dx * 0.36, y + dy * 0.36, z + 0.95), col, mats["hair"])
        if helmet:
            create_cyl(f"{name_prefix}_Helmet", 0.145, 0.10, (x + dx * 0.50, y + dy * 0.50, z + 1.02), col, mats["white"], 12)
    elif pose == "cab_descent_no3pt":
        # Facing outward/away from cab, one foot off step, hands off rail
        create_box(f"{name_prefix}_LegL", (0.15, 0.15, 0.72), (x - dy * 0.11, y + dx * 0.11, z + 0.38), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_LegR", (0.15, 0.15, 0.72), (x + dy * 0.14, y - dx * 0.14, z + 0.18), col, mats["pants"], (math.radians(22), 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.40, 0.58), (x, y, z + 1.02), col, torso_mat, (0, math.radians(12), yaw))
        create_box(f"{name_prefix}_ArmL", (0.30, 0.10, 0.10), (x + dx * 0.18 - dy * 0.26, y + dy * 0.18 + dx * 0.26, z + 1.10), col, mats["pants"], (0, math.radians(-25), yaw))
        create_box(f"{name_prefix}_ArmR", (0.30, 0.10, 0.10), (x + dx * 0.18 + dy * 0.26, y + dy * 0.18 - dx * 0.26, z + 1.10), col, mats["pants"], (0, math.radians(25), yaw))
        create_cyl(f"{name_prefix}_Head", 0.12, 0.22, (x, y, z + 1.44), col, mats["skin"], 12)
        if helmet:
            create_cyl(f"{name_prefix}_Helmet", 0.145, 0.10, (x, y, z + 1.55), col, mats["white"], 12)
    elif pose in ("arguing_aggressor", "arguing_defensive"):
        lean = 12 if pose == "arguing_aggressor" else -8
        create_box(f"{name_prefix}_Legs", (0.26, 0.36, 0.80), (x, y, z + 0.40), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.42, 0.60), (x, y, z + 1.10), col, torso_mat, (0, math.radians(lean), yaw))
        arm_pitch = -45 if pose == "arguing_aggressor" else -25
        create_box(f"{name_prefix}_ArmL", (0.34, 0.10, 0.10), (x + dx * 0.22 - dy * 0.24, y + dy * 0.22 + dx * 0.24, z + 1.32), col, mats["pants"], (0, math.radians(arm_pitch), yaw))
        create_box(f"{name_prefix}_ArmR", (0.30, 0.10, 0.10), (x + dx * 0.18 + dy * 0.24, y + dy * 0.18 - dx * 0.24, z + 1.24), col, mats["pants"], (0, math.radians(-20), yaw))
        create_cyl(f"{name_prefix}_Head", 0.12, 0.22, (x, y, z + 1.52), col, mats["skin"], 12)
        if helmet:
            create_cyl(f"{name_prefix}_Helmet", 0.145, 0.10, (x, y, z + 1.63), col, mats["white"], 12)
    else:
        create_box(f"{name_prefix}_Legs", (0.26, 0.34, 0.80), (x, y, z + 0.40), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.42, 0.60), (x, y, z + 1.10), col, torso_mat, (0, 0, yaw))
        create_box(f"{name_prefix}_ArmL", (0.28, 0.10, 0.10), (x + dx * 0.16 - dy * 0.24, y + dy * 0.16 + dx * 0.24, z + 1.16), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_ArmR", (0.28, 0.10, 0.10), (x + dx * 0.16 + dy * 0.24, y + dy * 0.16 - dx * 0.24, z + 1.16), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_HandL", (0.09, 0.08, 0.08), (x + dx * 0.31 - dy * 0.24, y + dy * 0.31 + dx * 0.24, z + 1.16), col, hand_mat, (0, 0, yaw))
        create_box(f"{name_prefix}_HandR", (0.09, 0.08, 0.08), (x + dx * 0.31 + dy * 0.24, y + dy * 0.31 - dx * 0.24, z + 1.16), col, hand_mat, (0, 0, yaw))
        create_cyl(f"{name_prefix}_Head", 0.12, 0.22, (x, y, z + 1.52), col, mats["skin"], 12)
        if tied_hair:
            create_box(f"{name_prefix}_HairCap", (0.24, 0.24, 0.12), (x, y, z + 1.60), col, mats["hair"])
            create_box(f"{name_prefix}_HairBun", (0.11, 0.11, 0.11), (x - dx * 0.14, y - dy * 0.14, z + 1.52), col, mats["hair"])
        if helmet:
            create_cyl(f"{name_prefix}_Helmet", 0.145, 0.10, (x, y, z + 1.63), col, mats["white"], 12)


def add_cam(name, loc, target, lens, col, ortho_scale=None):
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
    col.objects.link(co)
    return co


def main():
    os.makedirs(os.path.dirname(V3_BLEND), exist_ok=True)
    os.makedirs(OUT_DIR, exist_ok=True)

    bpy.ops.wm.open_mainfile(filepath=V2_BLEND)
    scene = bpy.context.scene

    # Hide V002 hazard/character placeholders & non-target state overlays
    for cname in ["HAZ_Unsafe_States", "HAZ_Corrected_States", "CHAR_Meister", "CHAR_Torq", "CHAR_Aura", "STATE_LOTO", "STATE_MSRA"]:
        if cname in bpy.data.collections:
            bpy.data.collections[cname].hide_render = True
            bpy.data.collections[cname].hide_viewport = True

    # Hide obstructing solid V002 rack & cabinet (replaced by open tubular rack & lower cabinet in HAZARD_EQUIPMENT)
    for oname in ["WS_Storage_Rack_01", "WS_Electrical_Cabinet"]:
        if oname in bpy.data.objects:
            bpy.data.objects[oname].hide_render = True
            bpy.data.objects[oname].hide_viewport = True

    # Move V002 crane bridge girder & hoist to X=-16.5 (open bay gap between Truck_01 and Truck_02)
    for oname in ["Crane_Bridge_Girder", "Crane_Hoist_Trolley"]:
        if oname in bpy.data.objects:
            bpy.data.objects[oname].location.x = -16.5

    # Create V003 Modular Collections
    col_haz = get_or_create_collection("HAZARDS_H01_H12")
    col_wrk = get_or_create_collection("HAZARD_WORKERS")
    col_eq = get_or_create_collection("HAZARD_EQUIPMENT")
    col_prp = get_or_create_collection("HAZARD_PROPS")
    col_cam = get_or_create_collection("HAZARD_CAMERAS")

    mats = {
        "pants": make_mat("V3H_Pants", (0.10, 0.15, 0.26)),
        "vest": make_mat("V3H_Vest", (0.84, 0.90, 0.12)),
        "shirt_grey": make_mat("V3H_ShirtGrey", (0.34, 0.38, 0.44)),
        "skin": make_mat("V3H_Skin", (0.76, 0.56, 0.42)),
        "hair": make_mat("V3H_Hair", (0.07, 0.05, 0.04)),
        "glove_black": make_mat("V3H_GloveBlack", (0.06, 0.06, 0.07)),
        "white": make_mat("V3H_White", (0.94, 0.95, 0.96)),
        "yellow": make_mat("V3H_Yellow", (0.92, 0.68, 0.05)),
        "red": make_mat("V3H_Red", (0.82, 0.10, 0.12)),
        "blue": make_mat("V3H_Blue", (0.12, 0.35, 0.56)),
        "dark": make_mat("V3H_Dark", (0.16, 0.18, 0.22)),
        "panel": make_mat("V3H_Panel", (0.70, 0.72, 0.75)),
        "tan": make_mat("V3H_Tan", (0.64, 0.48, 0.26)),
        "metal": make_mat("V3H_Metal", (0.72, 0.75, 0.80), metallic=0.7, roughness=0.25),
        "hot_copper": make_mat("V3H_HotCopper", (0.62, 0.22, 0.08), metallic=0.5, roughness=0.35),
        "spark": make_mat("V3H_Spark", (0.60, 0.85, 1.0), emission=6.0),
        "green": make_mat("V3H_Green", (0.10, 0.48, 0.22)),
        "purple": make_mat("V3H_Purple", (0.48, 0.15, 0.72)),
    }

    # Replacement open-frame tubular storage rack (-16.2, 7.8) + lower electrical cabinet (-13.6, 7.4)
    for dx in [-1.5, 1.5]:
        for dy in [-0.6, 0.6]:
            create_box(f"EQ_OpenRack_Post_{dx}_{dy}", (0.10, 0.10, 2.0), (-16.2 + dx, 7.8 + dy, 1.0), col_eq, mats["blue"])
    for sz in [0.25, 1.10, 1.95]:
        create_box(f"EQ_OpenRack_Shelf_{sz}", (3.1, 1.3, 0.06), (-16.2, 7.8, sz), col_eq, mats["blue"])
    create_box("EQ_OpenRack_Crate1", (0.8, 0.9, 0.55), (-16.9, 7.8, 0.55), col_prp, mats["tan"])
    create_box("EQ_OpenRack_Crate2", (0.8, 0.9, 0.55), (-15.5, 7.8, 0.55), col_prp, mats["tan"])
    create_box("EQ_Electrical_Cabinet", (1.0, 0.75, 1.55), (-13.6, 7.4, 0.775), col_eq, mats["panel"])

    # --- ALL 12 REFINED HAZARDS ---
    # H01: Workplace conflict (Two employees arguing — tense leaning/pointing vs defensive posture)
    create_worker("H01_Worker_A", -8.8, 12.2, 0.0, 15, col_wrk, mats, "arguing_aggressor")
    create_worker("H01_Worker_B", -7.8, 12.4, 0.0, 195, col_wrk, mats, "arguing_defensive")
    create_box("H01_Clipboard", (0.28, 0.22, 0.03), (-7.8, 12.2, 1.15), col_haz, mats["panel"])

    # H02: Excessive drilling noise (Worker operating drill + acoustic noise ring indicators)
    create_worker("H02_Worker", -12.8, 12.9, 0.0, 90, col_wrk, mats, "standing")
    create_box("H02_Drill", (0.45, 0.12, 0.16), (-12.8, 13.3, 1.18), col_haz, mats["blue"])
    create_torus("H02_NoiseRing_1", 0.35, 0.025, (-12.8, 13.4, 1.22), col_haz, mats["red"], (math.radians(90), 0, 0))
    create_torus("H02_NoiseRing_2", 0.58, 0.025, (-12.8, 13.4, 1.22), col_haz, mats["yellow"], (math.radians(90), 0, 0))

    # H03: Hot component (Realistic heat-tinted dark copper/steel exhaust manifold, no exaggerated glow)
    create_cyl("H03_Hot_Component", 0.16, 1.9, (-15.0, 13.4, 0.95), col_haz, mats["hot_copper"], 14, (0, math.radians(90), 0))
    for off in [-0.4, 0.0, 0.4]:
        create_box(f"H03_HeatShimmer_{off}", (0.04, 0.04, 0.35), (-15.0 + off, 13.3, 1.32), col_haz, mats["red"], (0, 0.25, 0))

    # H04: Forklift crossing pedestrian walkway (Perpendicular yaw = -90 deg crossing Y=4.2!)
    fx, fy = -20.2, 4.2
    create_box("H04_Forklift_Body", (1.8, 1.15, 0.95), (fx, fy, 0.65), col_haz, mats["yellow"], (0, 0, math.radians(90)))
    create_box("H04_Forklift_Mast", (0.95, 0.18, 2.3), (fx, fy + 1.0, 1.25), col_haz, mats["dark"])
    create_box("H04_Forklift_Pallet", (1.0, 1.0, 0.85), (fx, fy + 1.6, 0.65), col_haz, mats["tan"])
    create_worker("H04_Worker", fx, fy - 0.1, 0.90, 90, col_wrk, mats, "seated")

    # H05: Welding sparks near packaging
    create_worker("H05_Worker", -20.4, 7.8, 0.0, 0, col_wrk, mats, "standing")
    create_box("H05_Weld_Arc", (0.22, 0.22, 0.22), (-19.5, 7.8, 1.02), col_haz, mats["spark"])
    create_box("H05_Packaging_Box1", (0.60, 0.60, 0.50), (-18.6, 7.6, 0.25), col_prp, mats["tan"])
    create_box("H05_Packaging_Box2", (0.55, 0.55, 0.45), (-18.6, 8.2, 0.225), col_prp, mats["tan"])

    # H06: Suspended axle assembly + worker directly beneath (exact vertical alignment at X=-16.5, Y=13.2)
    create_cyl("H06_Crane_Cable", 0.03, 5.8, (-16.5, 13.2, 6.7), col_haz, mats["dark"], 10)
    create_box("H06_Crane_Hook", (0.30, 0.24, 0.30), (-16.5, 13.2, 3.85), col_haz, mats["yellow"])
    create_cyl("H06_Suspended_Axle", 0.16, 2.4, (-16.5, 13.2, 3.35), col_haz, mats["purple"], 12, (0, math.radians(90), 0))
    create_worker("H06_Worker", -16.5, 13.2, 0.0, -90, col_wrk, mats, "standing")

    # H07: Fall risk (Realistic cab descent without 3-point contact)
    create_box("H07_Cab_Step", (0.70, 0.26, 0.08), (-10.2, 13.2, 0.72), col_eq, mats["dark"])
    create_cyl("H07_Cab_GrabRail", 0.03, 0.90, (-9.85, 13.2, 1.55), col_eq, mats["yellow"], 10)
    create_worker("H07_Worker", -10.2, 12.6, 0.45, -75, col_wrk, mats, "cab_descent_no3pt")

    # H08: Overflowing waste bin
    create_box("H08_Waste_Bin", (1.1, 1.2, 1.05), (-7.0, 12.5, 0.525), col_haz, mats["green"])
    create_box("H08_Overflow_1", (0.65, 0.65, 0.45), (-7.0, 12.5, 1.22), col_prp, mats["tan"], (0.25, -0.2, 0.4))
    create_box("H08_Overflow_2", (0.55, 0.55, 0.40), (-6.7, 12.3, 1.30), col_prp, mats["white"], (-0.2, 0.3, 0.6))
    create_box("H08_Spill_Floor", (0.45, 0.45, 0.30), (-6.3, 12.1, 0.15), col_prp, mats["tan"], (0, 0, 0.5))

    # H09: Awkward lifting posture (bent torso, straight legs, tied-up hair)
    create_worker("H09_Worker", -15.0, 6.8, 0.0, 0, col_wrk, mats, "awkward_lift", tied_hair=True)
    create_box("H09_Floor_Box", (0.60, 0.50, 0.45), (-14.35, 6.8, 0.225), col_prp, mats["tan"])

    # H10: Exposed electrical wiring (stripped red/copper cable, NO exaggerated sparks)
    create_cyl("H10_Cable_Outer", 0.05, 1.8, (-12.3, 7.1, 0.05), col_haz, mats["dark"], 10, (0, math.radians(90), math.radians(-18)))
    create_cyl("H10_Cable_ExposedCore", 0.045, 0.75, (-11.7, 6.9, 0.05), col_haz, mats["red"], 10, (0, math.radians(90), math.radians(-18)))

    # H11: Sharp-edged components handled with bare hands (retains hard hat & hi-vis vest + tied-up hair)
    for idx, sx in enumerate([-10.6, -10.2, -9.8]):
        create_box(f"H11_Sharp_Bracket_{idx}", (0.16, 0.75, 0.38), (sx, 7.4, 1.10), col_haz, mats["metal"], (0, math.radians(25), 0))
    create_worker("H11_Worker", -10.2, 6.4, 0.0, 90, col_wrk, mats, "standing", gloves=False, helmet=True, vest=True, tied_hair=True)

    # H12: Open, unlabelled chemical container
    create_box("H12_Open_Chem_Container", (0.75, 0.65, 0.85), (-7.2, 7.4, 1.32), col_haz, mats["white"])
    create_cyl("H12_Open_Chem_Mouth", 0.10, 0.10, (-7.2, 7.4, 1.78), col_haz, mats["dark"], 12)
    create_cyl("H12_Chem_Cap_Off", 0.10, 0.06, (-6.7, 7.2, 0.93), col_prp, mats["red"], 12)

    # Reserve space for Meister, Torq, and Aura on North Green Walkway without adding them yet
    col_res = get_or_create_collection("HAZARD_CHARACTER_RESERVES")
    for rname, rloc in [
        ("RESERVE_Meister", (-12.5, 4.2, 0.0)),
        ("RESERVE_Aura", (-11.5, 4.2, 1.4)),
        ("RESERVE_Torq", (-10.5, 4.2, 0.0)),
    ]:
        emp = bpy.data.objects.new(rname, None)
        emp.empty_display_type = "PLAIN_AXES"
        emp.empty_display_size = 0.6
        emp.location = rloc
        link_to_collection(emp, col_res)

    # --- CAMERAS (Primary 35mm + Multi-View + 12 Close-Ups) ---
    cams = {}
    cams["01_TruckAssembly_Primary_Clean"] = add_cam("01_TruckAssembly_Primary_Clean", (-13.5, -9.2, 5.8), (-13.5, 10.0, 1.6), 35.0, col_cam)

    # Multi-View Validation Cameras
    cams["03_TruckAssembly_Top"] = add_cam("03_TruckAssembly_Top", (-13.5, 9.5, 30.0), None, 35.0, col_cam, ortho_scale=28.0)
    cams["04_TruckAssembly_Front"] = add_cam("04_TruckAssembly_Front", (-13.5, -15.0, 3.0), (-13.5, 10.0, 3.0), 35.0, col_cam, ortho_scale=24.0)
    cams["05_TruckAssembly_Rear"] = add_cam("05_TruckAssembly_Rear", (-13.5, 24.0, 3.0), (-13.5, 10.0, 3.0), 35.0, col_cam, ortho_scale=24.0)
    cams["06_TruckAssembly_Left"] = add_cam("06_TruckAssembly_Left", (-35.0, 9.5, 3.0), (-13.5, 9.5, 3.0), 35.0, col_cam, ortho_scale=20.0)
    cams["07_TruckAssembly_Right"] = add_cam("07_TruckAssembly_Right", (8.0, 9.5, 3.0), (-13.5, 9.5, 3.0), 35.0, col_cam, ortho_scale=20.0)

    cams["08_TruckAssembly_Isometric_FL"] = add_cam("08_TruckAssembly_Isometric_FL", (-30.0, -6.0, 14.0), (-13.5, 10.0, 1.5), 28.0, col_cam)
    cams["09_TruckAssembly_Isometric_FR"] = add_cam("09_TruckAssembly_Isometric_FR", (3.0, -6.0, 14.0), (-13.5, 10.0, 1.5), 28.0, col_cam)
    cams["10_TruckAssembly_Isometric_RL"] = add_cam("10_TruckAssembly_Isometric_RL", (-30.0, 23.0, 14.0), (-13.5, 10.0, 1.5), 28.0, col_cam)
    cams["11_TruckAssembly_Isometric_RR"] = add_cam("11_TruckAssembly_Isometric_RR", (3.0, 23.0, 14.0), (-13.5, 10.0, 1.5), 28.0, col_cam)
    # Unobstructed walkway eye-level view looking west-northwest along North Green Walkway
    cams["12_TruckAssembly_Walkway"] = add_cam("12_TruckAssembly_Walkway", (-4.5, 4.2, 1.65), (-16.0, 9.0, 1.4), 26.0, col_cam)

    # 12 Individual Hazard Close-Ups
    closeups = [
        ("H01_Closeup", (-8.3, 8.8, 1.9), (-8.3, 12.3, 1.1)),
        ("H02_Closeup", (-12.8, 9.6, 1.8), (-12.8, 13.2, 1.1)),
        ("H03_Closeup", (-15.0, 10.2, 1.6), (-15.0, 13.4, 1.0)),
        ("H04_Closeup", (-20.2, 0.5, 2.0), (-20.2, 4.2, 1.0)),
        ("H05_Closeup", (-19.2, 4.5, 1.9), (-19.4, 7.8, 0.8)),
        ("H06_Closeup", (-16.5, 8.2, 2.6), (-16.5, 13.2, 2.0)),
        ("H07_Closeup", (-10.2, 9.2, 1.8), (-10.2, 12.8, 1.2)),
        ("H08_Closeup", (-6.8, 9.2, 1.8), (-6.9, 12.4, 0.8)),
        ("H09_Closeup", (-14.7, 3.6, 1.5), (-14.7, 6.8, 0.7)),
        ("H10_Closeup", (-12.0, 4.2, 1.4), (-12.0, 7.0, 0.2)),
        ("H11_Closeup", (-10.2, 3.4, 1.7), (-10.2, 6.9, 1.1)),
        ("H12_Closeup", (-7.1, 4.2, 1.8), (-7.1, 7.4, 1.3)),
    ]
    for cname, loc, tgt in closeups:
        cams[cname] = add_cam(cname, loc, tgt, 35.0, col_cam)

    # Configure fast greybox validation render
    scene.cycles.samples = 12
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720

    scene.camera = cams["01_TruckAssembly_Primary_Clean"]
    bpy.ops.wm.save_as_mainfile(filepath=V3_BLEND)
    print(f"Saved V003 Greybox Validation Blend: {V3_BLEND}")

    for cname, cam_obj in cams.items():
        if cname in ("01_TruckAssembly_Primary_Clean", "12_TruckAssembly_Walkway"):
            scene.render.resolution_x = 1920
            scene.render.resolution_y = 1080
        else:
            scene.render.resolution_x = 1280
            scene.render.resolution_y = 720
        scene.camera = cam_obj
        scene.render.filepath = os.path.join(OUT_DIR, f"{cname}.png")
        bpy.ops.render.render(write_still=True)

    scene.camera = cams["01_TruckAssembly_Primary_Clean"]
    bpy.ops.wm.save_as_mainfile(filepath=V3_BLEND)
    print("All V003 Greybox validation renders completed.")


if __name__ == "__main__":
    main()
