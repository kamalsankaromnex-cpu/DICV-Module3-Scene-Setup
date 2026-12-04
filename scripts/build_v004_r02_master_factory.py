"""
DICV Module 3 - V004 Final Master Factory Scene Refinement (V004_R02)
Blender 4.5 Python (bpy) script.

Builds V004_R02 from V002 master without overwriting V001/V002/V003/V004,
saves to blender/master/DICV_M3_Master_Factory_v004_R02.blend,
and renders:
  - renders/v004_r02/master_views/ (8 master views)
  - renders/v004_r02/hazard_closeups/ (12 hazard close-ups H01-H12)
"""

import math
import os
import bpy
from mathutils import Vector

REPO_ROOT = r"d:\Development\Projects\DICV-Module3-Scene-Setup"
V2_BLEND = os.path.join(REPO_ROOT, "blender", "master", "DICV_M3_Master_Factory_v2.blend")
V4_R2_BLEND = os.path.join(REPO_ROOT, "blender", "master", "DICV_M3_Master_Factory_v004_R02.blend")
OUT_MASTER = os.path.join(REPO_ROOT, "renders", "v004_r02", "master_views")
OUT_CLOSEUPS = os.path.join(REPO_ROOT, "renders", "v004_r02", "hazard_closeups")
OUT_COMP = os.path.join(REPO_ROOT, "renders", "v004_r02", "comparisons")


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


def make_mat(name, color, roughness=0.55, metallic=0.0, emission=0.0):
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


def create_sphere(name, r, loc, col, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=r, location=loc)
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


def add_head_features(name_prefix, hx, hy, hz, dx, dy, yaw, col, mats, helmet=True, tied_hair=False, show_ears=False):
    create_cyl(f"{name_prefix}_Head", 0.12, 0.22, (hx, hy, hz), col, mats["skin"], 12)
    create_box(f"{name_prefix}_Nose", (0.04, 0.03, 0.05), (hx + dx * 0.12, hy + dy * 0.12, hz), col, mats["skin"], (0, 0, yaw))
    if show_ears:
        create_box(f"{name_prefix}_EarL", (0.05, 0.04, 0.08), (hx - dy * 0.13, hy + dx * 0.13, hz), col, mats["skin"], (0, 0, yaw))
        create_box(f"{name_prefix}_EarR", (0.05, 0.04, 0.08), (hx + dy * 0.13, hy - dx * 0.13, hz), col, mats["skin"], (0, 0, yaw))
    if tied_hair:
        create_box(f"{name_prefix}_HairCap", (0.24, 0.24, 0.12), (hx, hy, hz + 0.08), col, mats["hair"])
        create_box(f"{name_prefix}_HairBun", (0.11, 0.11, 0.11), (hx - dx * 0.14, hy - dy * 0.14, hz), col, mats["hair"])
    if helmet:
        create_cyl(f"{name_prefix}_Helmet", 0.145, 0.10, (hx, hy, hz + 0.11), col, mats["white"], 12)


def create_worker(
    name_prefix, x, y, z, yaw_deg, col, mats,
    pose="standing", gloves=True, helmet=True, vest=True, tied_hair=False, show_ears=False
):
    yaw = math.radians(yaw_deg)
    dx, dy = math.cos(yaw), math.sin(yaw)
    torso_mat = mats["vest"] if vest else mats["shirt_grey"]
    hand_mat = mats["glove_black"] if gloves else mats["skin"]

    if pose == "seated":
        create_box(f"{name_prefix}_Legs", (0.45, 0.36, 0.24), (x, y, z + 0.22), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.40, 0.52), (x - dx * 0.08, y - dy * 0.08, z + 0.58), col, torso_mat, (0, 0, yaw))
        create_box(f"{name_prefix}_ArmL", (0.30, 0.09, 0.09), (x + dx * 0.10 - dy * 0.20, y + dy * 0.10 + dx * 0.20, z + 0.64), col, mats["pants"], (0, math.radians(15), yaw))
        create_box(f"{name_prefix}_ArmR", (0.30, 0.09, 0.09), (x + dx * 0.10 + dy * 0.20, y + dy * 0.10 - dx * 0.20, z + 0.64), col, mats["pants"], (0, math.radians(15), yaw))
        add_head_features(name_prefix, x - dx * 0.08, y - dy * 0.08, z + 0.96, dx, dy, yaw, col, mats, helmet=helmet)

    elif pose == "awkward_lift":
        create_box(f"{name_prefix}_Legs", (0.26, 0.34, 0.74), (x, y, z + 0.37), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.34, 0.36, 0.58), (x + dx * 0.24, y + dy * 0.24, z + 0.80), col, torso_mat, (0, math.radians(55), yaw))
        create_box(f"{name_prefix}_ArmL", (0.12, 0.10, 0.46), (x + dx * 0.46 - dy * 0.18, y + dy * 0.46 + dx * 0.18, z + 0.52), col, mats["pants"], (0, math.radians(15), yaw))
        create_box(f"{name_prefix}_ArmR", (0.12, 0.10, 0.46), (x + dx * 0.46 + dy * 0.18, y + dy * 0.46 - dx * 0.18, z + 0.52), col, mats["pants"], (0, math.radians(15), yaw))
        create_box(f"{name_prefix}_HandL", (0.09, 0.08, 0.08), (x + dx * 0.50 - dy * 0.18, y + dy * 0.50 + dx * 0.18, z + 0.30), col, hand_mat, (0, 0, yaw))
        create_box(f"{name_prefix}_HandR", (0.09, 0.08, 0.08), (x + dx * 0.50 + dy * 0.18, y + dy * 0.50 - dx * 0.18, z + 0.30), col, hand_mat, (0, 0, yaw))
        add_head_features(name_prefix, x + dx * 0.50, y + dy * 0.50, z + 0.92, dx, dy, yaw, col, mats, helmet=helmet, tied_hair=tied_hair)

    elif pose == "cab_climbing_no3pt":
        # Left foot planted on step (z+0.36 -> foot bottom at z+0.0 = step top), right leg dangling off step
        create_box(f"{name_prefix}_LegL", (0.15, 0.15, 0.72), (x - dy * 0.11, y + dx * 0.11, z + 0.36), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_LegR", (0.15, 0.15, 0.72), (x + dy * 0.14, y - dx * 0.14, z + 0.16), col, mats["pants"], (math.radians(28), 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.40, 0.58), (x, y, z + 0.98), col, torso_mat, (0, math.radians(10), yaw))
        # Right hand gripping grab rail, left arm unsupported/off rail
        create_box(f"{name_prefix}_ArmR", (0.36, 0.10, 0.10), (x + dx * 0.18 + dy * 0.24, y + dy * 0.18 - dx * 0.24, z + 1.22), col, mats["pants"], (0, math.radians(-28), yaw))
        create_box(f"{name_prefix}_ArmL", (0.32, 0.10, 0.10), (x + dx * 0.05 - dy * 0.28, y + dy * 0.05 + dx * 0.28, z + 1.00), col, mats["pants"], (0, math.radians(30), yaw))
        create_box(f"{name_prefix}_HandR", (0.08, 0.08, 0.08), (x + dx * 0.34 + dy * 0.24, y + dy * 0.34 - dx * 0.24, z + 1.32), col, hand_mat, (0, 0, yaw))
        create_box(f"{name_prefix}_HandL", (0.08, 0.08, 0.08), (x + dx * 0.14 - dy * 0.28, y + dy * 0.14 + dx * 0.28, z + 0.88), col, hand_mat, (0, 0, yaw))
        add_head_features(name_prefix, x, y, z + 1.40, dx, dy, yaw, col, mats, helmet=helmet)

    elif pose in ("arguing_aggressor", "arguing_defensive"):
        lean = 14 if pose == "arguing_aggressor" else -10
        create_box(f"{name_prefix}_Legs", (0.26, 0.36, 0.80), (x, y, z + 0.40), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.42, 0.60), (x, y, z + 1.10), col, torso_mat, (0, math.radians(lean), yaw))
        if pose == "arguing_aggressor":
            create_box(f"{name_prefix}_ArmL", (0.42, 0.10, 0.10), (x + dx * 0.28 - dy * 0.22, y + dy * 0.28 + dx * 0.22, z + 1.34), col, mats["pants"], (0, math.radians(-22), yaw))
            create_box(f"{name_prefix}_ArmR", (0.26, 0.10, 0.10), (x + dx * 0.12 + dy * 0.24, y + dy * 0.12 - dx * 0.24, z + 1.12), col, mats["pants"], (0, math.radians(25), yaw))
        else:
            create_box(f"{name_prefix}_ArmL", (0.30, 0.10, 0.10), (x + dx * 0.20 - dy * 0.22, y + dy * 0.20 + dx * 0.22, z + 1.24), col, mats["pants"], (0, math.radians(-35), yaw))
            create_box(f"{name_prefix}_ArmR", (0.30, 0.10, 0.10), (x + dx * 0.20 + dy * 0.22, y + dy * 0.20 - dx * 0.22, z + 1.24), col, mats["pants"], (0, math.radians(-35), yaw))
        add_head_features(name_prefix, x + dx * 0.04, y + dy * 0.04, z + 1.52, dx, dy, yaw, col, mats, helmet=helmet)

    elif pose == "sharp_handling":
        create_box(f"{name_prefix}_Legs", (0.26, 0.36, 0.80), (x, y, z + 0.40), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.42, 0.58), (x + dx * 0.04, y + dy * 0.04, z + 1.09), col, torso_mat, (0, math.radians(10), yaw))
        create_box(f"{name_prefix}_ArmL", (0.38, 0.10, 0.10), (x + dx * 0.26 - dy * 0.22, y + dy * 0.26 + dx * 0.22, z + 1.04), col, mats["pants"], (0, math.radians(22), yaw))
        create_box(f"{name_prefix}_ArmR", (0.38, 0.10, 0.10), (x + dx * 0.26 + dy * 0.22, y + dy * 0.26 - dx * 0.22, z + 1.04), col, mats["pants"], (0, math.radians(22), yaw))
        create_box(f"{name_prefix}_HandL", (0.10, 0.09, 0.09), (x + dx * 0.45 - dy * 0.22, y + dy * 0.45 + dx * 0.22, z + 0.94), col, hand_mat, (0, 0, yaw))
        create_box(f"{name_prefix}_HandR", (0.10, 0.09, 0.09), (x + dx * 0.45 + dy * 0.22, y + dy * 0.45 - dx * 0.22, z + 0.94), col, hand_mat, (0, 0, yaw))
        add_head_features(name_prefix, x + dx * 0.06, y + dy * 0.06, z + 1.50, dx, dy, yaw, col, mats, helmet=helmet, tied_hair=tied_hair)

    elif pose == "drilling":
        create_box(f"{name_prefix}_Legs", (0.26, 0.36, 0.80), (x, y, z + 0.40), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.42, 0.60), (x + dx * 0.04, y + dy * 0.04, z + 1.10), col, torso_mat, (0, math.radians(8), yaw))
        create_box(f"{name_prefix}_ArmL", (0.36, 0.10, 0.10), (x + dx * 0.24 - dy * 0.16, y + dy * 0.24 + dx * 0.16, z + 1.16), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_ArmR", (0.36, 0.10, 0.10), (x + dx * 0.24 + dy * 0.16, y + dy * 0.24 - dx * 0.16, z + 1.16), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_HandL", (0.09, 0.08, 0.08), (x + dx * 0.44 - dy * 0.10, y + dy * 0.44 + dx * 0.10, z + 1.16), col, hand_mat, (0, 0, yaw))
        create_box(f"{name_prefix}_HandR", (0.09, 0.08, 0.08), (x + dx * 0.44 + dy * 0.10, y + dy * 0.44 - dx * 0.10, z + 1.16), col, hand_mat, (0, 0, yaw))
        add_head_features(name_prefix, x + dx * 0.06, y + dy * 0.06, z + 1.52, dx, dy, yaw, col, mats, helmet=helmet, show_ears=True)

    else:
        create_box(f"{name_prefix}_Legs", (0.26, 0.34, 0.80), (x, y, z + 0.40), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.42, 0.60), (x, y, z + 1.10), col, torso_mat, (0, 0, yaw))
        create_box(f"{name_prefix}_ArmL", (0.28, 0.10, 0.10), (x + dx * 0.16 - dy * 0.24, y + dy * 0.16 + dx * 0.24, z + 1.16), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_ArmR", (0.28, 0.10, 0.10), (x + dx * 0.16 + dy * 0.24, y + dy * 0.16 - dx * 0.24, z + 1.16), col, mats["pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_HandL", (0.09, 0.08, 0.08), (x + dx * 0.31 - dy * 0.24, y + dy * 0.31 + dx * 0.24, z + 1.16), col, hand_mat, (0, 0, yaw))
        create_box(f"{name_prefix}_HandR", (0.09, 0.08, 0.08), (x + dx * 0.31 + dy * 0.24, y + dy * 0.31 - dx * 0.24, z + 1.16), col, hand_mat, (0, 0, yaw))
        add_head_features(name_prefix, x, y, z + 1.52, dx, dy, yaw, col, mats, helmet=helmet, tied_hair=tied_hair, show_ears=show_ears)


def build_ladder_frame(prefix, center_x, col, mat_rail, mat_cross):
    # Two longitudinal C-channel rails + 5 crossmembers (replacing solid rectangular chassis slab)
    for side, dy in [("S", -0.58), ("N", 0.58)]:
        create_box(f"{prefix}_Rail_{side}", (7.6, 0.16, 0.32), (center_x, 14.5 + dy, 1.02), col, mat_rail)
    for idx, ox in enumerate([-3.4, -1.7, 0.0, 1.7, 3.4]):
        create_box(f"{prefix}_Cross_{idx}", (0.18, 1.16, 0.24), (center_x + ox, 14.5, 1.02), col, mat_cross)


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
    os.makedirs(os.path.dirname(V4_R2_BLEND), exist_ok=True)
    os.makedirs(OUT_MASTER, exist_ok=True)
    os.makedirs(OUT_CLOSEUPS, exist_ok=True)
    os.makedirs(OUT_COMP, exist_ok=True)

    bpy.ops.wm.open_mainfile(filepath=V2_BLEND)
    scene = bpy.context.scene

    # --- SECTION 2: MANDATORY REMOVAL OF CENTRAL OBSTRUCTING PILLAR ---
    if "Crane_Pillar_S_-12" in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects["Crane_Pillar_S_-12"], do_unlink=True)
        print("Removed central obstructing pillar: Crane_Pillar_S_-12")

    for cname in ["HAZ_Unsafe_States", "HAZ_Corrected_States", "CHAR_Meister", "CHAR_Torq", "CHAR_Aura", "STATE_LOTO", "STATE_MSRA"]:
        if cname in bpy.data.collections:
            bpy.data.collections[cname].hide_render = True
            bpy.data.collections[cname].hide_viewport = True

    for oname in [
        "WS_Storage_Rack_01",
        "WS_Electrical_Cabinet",
        "WS_Tool_Trolley",
        "WS_Chem_Trolley_ZoneA",
        "WS_Welding_Screen",
        "WS_Welding_Table",
        "Truck_01_Cab",
        "Truck_03_Cab",
        "Truck_04_Cab",
        "Truck_01_Chassis",
        "Truck_02_Chassis",
        "Truck_03_Chassis",
        "Truck_04_Chassis",
        "Truck_05_Chassis",
    ]:
        if oname in bpy.data.objects:
            bpy.data.objects[oname].hide_render = True
            bpy.data.objects[oname].hide_viewport = True

    for oname in ["Crane_Bridge_Girder", "Crane_Hoist_Trolley"]:
        if oname in bpy.data.objects:
            bpy.data.objects[oname].location.x = -16.5

    col_trk = get_or_create_collection("TRUCK_ASSEMBLY_DETAILS")
    col_haz = get_or_create_collection("HAZARDS_H01_H12")
    col_wrk = get_or_create_collection("HAZARD_WORKERS")
    col_eq = get_or_create_collection("HAZARD_EQUIPMENT")
    col_prp = get_or_create_collection("HAZARD_PROPS")
    col_res = get_or_create_collection("HAZARD_CHARACTER_RESERVES")
    col_cam = get_or_create_collection("HAZARD_CAMERAS")

    mats = {
        "pants": make_mat("V4R2_Pants", (0.10, 0.15, 0.26)),
        "vest": make_mat("V4R2_Vest", (0.84, 0.90, 0.12)),
        "shirt_grey": make_mat("V4R2_ShirtGrey", (0.34, 0.38, 0.44)),
        "skin": make_mat("V4R2_Skin", (0.76, 0.56, 0.42)),
        "hair": make_mat("V4R2_Hair", (0.07, 0.05, 0.04)),
        "glove_black": make_mat("V4R2_GloveBlack", (0.06, 0.06, 0.07)),
        "white": make_mat("V4R2_White", (0.94, 0.95, 0.96)),
        "yellow": make_mat("V4R2_Yellow", (0.92, 0.68, 0.05)),
        "red": make_mat("V4R2_Red", (0.82, 0.10, 0.12)),
        "blue": make_mat("V4R2_Blue", (0.12, 0.35, 0.56)),
        "dark": make_mat("V4R2_Dark", (0.16, 0.18, 0.22)),
        "panel": make_mat("V4R2_Panel", (0.70, 0.72, 0.75)),
        "tan": make_mat("V4R2_Tan", (0.64, 0.48, 0.26)),
        "metal": make_mat("V4R2_Metal", (0.76, 0.79, 0.84), metallic=0.80, roughness=0.20),
        "hot_copper": make_mat("V4R2_HotCopper", (0.62, 0.22, 0.08), metallic=0.5, roughness=0.35),
        "copper_wire": make_mat("V4R2_CopperWire", (0.85, 0.32, 0.08), metallic=0.8, roughness=0.25),
        "spark": make_mat("V4R2_Spark", (0.65, 0.88, 1.0), emission=7.0),
        "green": make_mat("V4R2_Green", (0.10, 0.48, 0.22)),
        "purple": make_mat("V4R2_Purple", (0.48, 0.15, 0.72)),
    }

    # --- SECTION 3: LADDER-FRAME CHASSIS FOR ALL 5 TRUCKS ---
    for tname, tx in [("T01", -29.0), ("T02", -15.0), ("T03", -1.0), ("T04", 13.0), ("T05", 27.0)]:
        build_ladder_frame(tname, tx, col_trk, mats["panel"], mats["dark"])

    # Truck 01: Partial components (fuel tank + air tank)
    create_box("T01_FuelTank_Partial", (1.2, 0.55, 0.45), (-27.8, 13.4, 0.90), col_trk, mats["metal"])

    # Truck 03: Axles and suspension (no cabin)
    for ax in [-3.6, -2.0, 3.2]:
        create_cyl(f"T03_Axle_{ax}", 0.12, 2.2, (ax, 14.5, 0.52), col_trk, mats["dark"], 12, (math.radians(90), 0, 0))
        create_box(f"T03_Suspension_{ax}", (0.85, 1.7, 0.28), (ax, 14.5, 0.76), col_trk, mats["blue"])

    # Truck 04: Engine, transmission and wheels (no cabin)
    create_box("T04_Engine_Block", (1.8, 1.15, 1.05), (17.0, 14.5, 1.45), col_trk, mats["metal"])
    create_box("T04_Transmission", (1.1, 0.65, 0.65), (15.4, 14.5, 1.15), col_trk, mats["dark"])
    create_box("T04_Radiator", (0.22, 1.25, 1.10), (18.1, 14.5, 1.48), col_trk, mats["dark"])

    # Truck 05: Cabin installed + final deck & side guard
    create_box("T05_Final_Deck", (5.2, 2.35, 0.35), (26.2, 14.5, 1.38), col_trk, mats["blue"])
    create_box("T05_SideGuard", (4.8, 0.12, 0.45), (26.2, 13.28, 1.08), col_trk, mats["panel"])

    # --- SECTION 10: COMPACT FOREGROUND STORAGE ---
    create_box("EQ_Compact_Trolley_Top", (1.85, 0.95, 0.08), (-16.2, 7.8, 0.76), col_eq, mats["blue"])
    for tx in [-0.84, 0.84]:
        for ty in [-0.40, 0.40]:
            create_box(f"EQ_Compact_Trolley_Leg_{tx}_{ty}", (0.07, 0.07, 0.72), (-16.2 + tx, 7.8 + ty, 0.36), col_eq, mats["dark"])
    create_box("EQ_Compact_Trolley_Tray", (0.85, 0.65, 0.24), (-16.3, 7.8, 0.92), col_prp, mats["tan"])
    create_box("EQ_Electrical_Cabinet", (0.95, 0.70, 1.25), (-13.6, 7.5, 0.625), col_eq, mats["panel"])

    # --- ALL 12 REFINED HAZARDS ---
    # H01: Workplace harassment (contrasting aggressive pointing vs defensive recoil)
    create_worker("H01_Worker_A", -8.9, 11.95, 0.0, -15, col_wrk, mats, "arguing_aggressor")
    create_worker("H01_Worker_B", -7.65, 12.25, 0.0, 200, col_wrk, mats, "arguing_defensive")
    create_box("H01_Clipboard", (0.28, 0.22, 0.03), (-7.85, 11.95, 1.05), col_haz, mats["panel"])

    # H02 (Section 5 Mandatory): Drilling on camera-facing side, 3/4 left-facing so drill, bit, workpiece, hands & ears are 100% visible
    create_worker("H02_Worker", -13.10, 12.45, 0.0, 132, col_wrk, mats, "drilling", show_ears=True)
    create_box("H02_Workpiece_Bracket", (0.36, 0.24, 0.30), (-13.65, 13.05, 1.15), col_haz, mats["metal"])
    create_box("H02_Drill_Body", (0.34, 0.11, 0.14), (-13.40, 12.82, 1.18), col_haz, mats["blue"], (0, 0, math.radians(132)))
    create_cyl("H02_Drill_Bit", 0.025, 0.24, (-13.55, 12.95, 1.18), col_haz, mats["metal"], 10, (0, math.radians(90), math.radians(132)))
    create_torus("H02_NoiseRing_1", 0.32, 0.02, (-13.45, 12.90, 1.24), col_haz, mats["red"], (math.radians(90), 0, math.radians(132)))
    create_torus("H02_NoiseRing_2", 0.52, 0.02, (-13.45, 12.90, 1.24), col_haz, mats["yellow"], (math.radians(90), 0, math.radians(132)))

    # H03: Hot component (recognizable exhaust manifold + heat-shimmer bars, clear of H02)
    create_cyl("H03_Hot_Component", 0.15, 1.8, (-15.4, 13.45, 0.96), col_haz, mats["hot_copper"], 14, (0, math.radians(90), 0))
    create_cyl("H03_Manifold_Flange_L", 0.21, 0.10, (-16.3, 13.45, 0.96), col_haz, mats["dark"], 12, (0, math.radians(90), 0))
    create_cyl("H03_Manifold_Flange_R", 0.21, 0.10, (-14.5, 13.45, 0.96), col_haz, mats["dark"], 12, (0, math.radians(90), 0))
    for off in [-0.4, 0.0, 0.4]:
        create_box(f"H03_HeatShimmer_{off}", (0.04, 0.04, 0.32), (-15.4 + off, 13.35, 1.30), col_haz, mats["red"], (0, 0.25, 0))

    # H04 (Section 6): Forklift with 4 wheels, ROPS cage, mast, 2 forks, pallet, seated driver, angled 3/4 across walkway
    fx, fy = -19.2, 4.2
    fyaw = math.radians(-22)  # Angled 3/4 across walkway (traveling +Y/+X)
    cd, sd = math.cos(fyaw), math.sin(fyaw)
    create_box("H04_Forklift_Body", (1.10, 1.65, 0.72), (fx, fy - 0.10, 0.58), col_haz, mats["yellow"], (0, 0, fyaw))
    create_box("H04_Forklift_Counterweight", (1.08, 0.42, 0.65), (fx + sd * 0.85, fy - 0.10 - cd * 0.85, 0.54), col_haz, mats["dark"], (0, 0, fyaw))
    # 4 wheels touching floor (Z=0.22)
    for wx, wy in [(-0.56, -0.65), (0.56, -0.65), (-0.56, 0.55), (0.56, 0.55)]:
        rx = fx + cd * wx - sd * wy
        ry = fy - 0.10 + sd * wx + cd * wy
        create_cyl(f"H04_Wheel_{wx}_{wy}", 0.22, 0.18, (rx, ry, 0.22), col_haz, mats["dark"], 14, (0, math.radians(90), fyaw))
    # Open ROPS operator protection cage
    for px, py in [(-0.46, -0.55), (0.46, -0.55), (-0.46, 0.35), (0.46, 0.35)]:
        rx = fx + cd * px - sd * py
        ry = fy - 0.10 + sd * px + cd * py
        create_box(f"H04_ROPS_Post_{px}_{py}", (0.06, 0.06, 1.15), (rx, ry, 1.50), col_haz, mats["dark"], (0, 0, fyaw))
    create_box("H04_ROPS_Roof", (0.98, 0.96, 0.06), (fx + sd * 0.10, fy - 0.20, 2.08), col_haz, mats["dark"], (0, 0, fyaw))
    # Mast, 2 forks & pallet
    mx, my = fx - sd * 0.92, fy - 0.10 + cd * 0.92
    create_box("H04_Forklift_Mast", (0.92, 0.16, 2.10), (mx, my, 1.12), col_haz, mats["dark"], (0, 0, fyaw))
    for fx_off in [-0.26, 0.26]:
        rx = mx + cd * fx_off - sd * 0.58
        ry = my + sd * fx_off + cd * 0.58
        create_box(f"H04_Fork_{fx_off}", (0.11, 1.05, 0.05), (rx, ry, 0.18), col_haz, mats["metal"], (0, 0, fyaw))
    create_box("H04_Forklift_Pallet", (0.98, 0.92, 0.68), (mx - sd * 0.62, my + cd * 0.62, 0.56), col_haz, mats["tan"], (0, 0, fyaw))
    create_worker("H04_Worker", fx, fy - 0.15, 0.86, 90 - 22, col_wrk, mats, "seated")

    # H05: Welding sparks near packaging (torch + multiple spark bits arcing toward boxes)
    create_box("EQ_Weld_Screen_Back", (2.6, 0.12, 2.0), (-19.6, 8.9, 1.0), col_eq, mats["red"])
    create_box("EQ_Weld_Table", (1.3, 1.1, 0.82), (-19.4, 7.8, 0.41), col_eq, mats["dark"])
    create_worker("H05_Worker", -20.3, 7.7, 0.0, 0, col_wrk, mats, "standing")
    create_box("H05_Weld_Arc", (0.20, 0.20, 0.20), (-19.4, 7.8, 0.94), col_haz, mats["spark"])
    for idx, (sx, sy, sz) in enumerate([(-19.1, 7.7, 0.90), (-18.9, 7.6, 0.72), (-18.75, 7.55, 0.55), (-19.0, 7.9, 0.82)]):
        create_box(f"H05_Spark_{idx}", (0.07, 0.07, 0.07), (sx, sy, sz), col_haz, mats["spark"])
    create_box("H05_Packaging_Box1", (0.60, 0.60, 0.50), (-18.45, 7.5, 0.25), col_prp, mats["tan"])
    create_box("H05_Packaging_Box2", (0.55, 0.55, 0.45), (-18.45, 8.1, 0.225), col_prp, mats["tan"])

    # H06: Unsecured suspended axle assembly (differential + hub flanges + asymmetric/unlatched V-slings + worker below)
    create_cyl("H06_Crane_Cable", 0.03, 5.1, (-16.5, 13.2, 6.85), col_haz, mats["dark"], 10)
    create_box("H06_Crane_Hook", (0.26, 0.22, 0.28), (-16.5, 13.2, 4.25), col_haz, mats["yellow"])
    create_cyl("H06_Sling_L", 0.025, 1.18, (-16.9, 13.2, 3.78), col_haz, mats["red"], 8, (0, math.radians(42), 0))
    create_cyl("H06_Sling_R", 0.025, 1.18, (-16.1, 13.2, 3.78), col_haz, mats["red"], 8, (0, math.radians(-42), 0))
    # Slight tilt on suspended axle to communicate unsecured/unbalanced load
    create_cyl("H06_Axle_Tube", 0.11, 2.35, (-16.5, 13.2, 3.35), col_haz, mats["purple"], 14, (0, math.radians(86), 0))
    create_sphere("H06_Axle_Diff", 0.26, (-16.5, 13.2, 3.35), col_haz, mats["purple"])
    create_cyl("H06_Axle_Hub_L", 0.22, 0.14, (-17.65, 13.2, 3.43), col_haz, mats["dark"], 14, (0, math.radians(86), 0))
    create_cyl("H06_Axle_Hub_R", 0.22, 0.14, (-15.35, 13.2, 3.27), col_haz, mats["dark"], 14, (0, math.radians(86), 0))
    create_worker("H06_Worker", -16.5, 13.2, 0.0, -90, col_wrk, mats, "standing")

    # H07 (Section 4): Worker actively climbing camera-facing side of Truck 02 (no roof worker!)
    create_box("H07_Cab_Step", (0.75, 0.28, 0.08), (-10.2, 13.15, 0.72), col_eq, mats["dark"])
    create_cyl("H07_Cab_GrabRail", 0.035, 0.95, (-9.75, 13.15, 1.55), col_eq, mats["yellow"], 10)
    create_worker("H07_Worker", -10.25, 12.65, 0.45, 70, col_wrk, mats, "cab_climbing_no3pt")

    # H08: Overflowing waste bin
    create_box("H08_Waste_Bin", (1.05, 1.1, 0.95), (-6.6, 12.1, 0.475), col_haz, mats["green"])
    create_box("H08_Overflow_1", (0.60, 0.60, 0.42), (-6.6, 12.1, 1.12), col_prp, mats["tan"], (0.25, -0.2, 0.4))
    create_box("H08_Overflow_2", (0.52, 0.52, 0.38), (-6.35, 11.9, 1.20), col_prp, mats["white"], (-0.2, 0.3, 0.6))
    create_box("H08_Spill_Floor", (0.45, 0.45, 0.28), (-6.0, 11.7, 0.14), col_prp, mats["tan"], (0, 0, 0.5))

    # H09: Awkward lifting posture
    create_worker("H09_Worker", -15.2, 6.45, 0.0, 18, col_wrk, mats, "awkward_lift", tied_hair=True)
    create_box("H09_Floor_Box", (0.58, 0.48, 0.44), (-14.45, 6.65, 0.22), col_prp, mats["tan"])

    # H10: Exposed electrical wiring (outer sheath + 3 exposed internal copper/red/blue strands)
    create_cyl("H10_Cable_Outer", 0.055, 1.9, (-12.5, 6.95, 0.055), col_haz, mats["dark"], 10, (0, math.radians(90), math.radians(-26)))
    for sy, smat in [(-0.03, "copper_wire"), (0.0, "red"), (0.03, "blue")]:
        create_cyl(f"H10_Strand_{smat}", 0.018, 0.65, (-11.72, 6.58 + sy, 0.055), col_haz, mats[smat], 8, (0, math.radians(90), math.radians(-26)))

    # H11: Sharp-edge handling (800mm open-leg trolley, 3/4 camera-facing worker, bare hands on L-plate)
    create_box("EQ_Sharp_Trolley_Top", (1.65, 1.05, 0.08), (-10.0, 7.15, 0.76), col_eq, mats["blue"])
    for tx in [-0.75, 0.75]:
        for ty in [-0.45, 0.45]:
            create_box(f"EQ_Sharp_Trolley_Leg_{tx}_{ty}", (0.07, 0.07, 0.72), (-10.0 + tx, 7.15 + ty, 0.36), col_eq, mats["dark"])
    create_box("H11_Sharp_Plate_Base", (0.46, 0.52, 0.025), (-10.30, 6.62, 0.94), col_haz, mats["metal"], (math.radians(-14), math.radians(10), math.radians(-12)))
    create_box("H11_Sharp_Plate_Flange", (0.03, 0.52, 0.16), (-10.08, 6.67, 1.00), col_haz, mats["metal"], (math.radians(-14), math.radians(10), math.radians(-12)))
    create_box("H11_Sharp_Plate_Spare", (0.42, 0.55, 0.025), (-9.55, 7.25, 0.815), col_haz, mats["metal"], (0, 0, math.radians(10)))
    create_worker("H11_Worker", -10.90, 6.42, 0.0, -12, col_wrk, mats, "sharp_handling", gloves=False, helmet=True, vest=True, tied_hair=True)

    # H12: Open chemical container (800mm trolley + wide dark open mouth + detached red cap)
    create_box("EQ_Chem_Trolley_Top", (1.50, 1.05, 0.08), (-7.2, 7.2, 0.76), col_eq, mats["blue"])
    for tx in [-0.68, 0.68]:
        for ty in [-0.45, 0.45]:
            create_box(f"EQ_Chem_Trolley_Leg_{tx}_{ty}", (0.07, 0.07, 0.72), (-7.2 + tx, 7.2 + ty, 0.36), col_eq, mats["dark"])
    create_box("H12_Open_Chem_Container", (0.65, 0.58, 0.54), (-7.2, 7.2, 1.07), col_haz, mats["white"])
    create_cyl("H12_Open_Chem_Mouth", 0.14, 0.08, (-7.2, 7.15, 1.36), col_haz, mats["dark"], 16)
    create_cyl("H12_Chem_Cap_Off", 0.11, 0.05, (-6.70, 7.05, 0.825), col_prp, mats["red"], 12)

    # Reserve markers (not rendered)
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

    # --- SECTION 14: MASTER VIEWS & 12 HAZARD CLOSE-UPS ---
    master_cams = {
        "01_Master_Learner_Perspective": add_cam("01_Master_Learner_Perspective", (-21.0, -8.5, 7.2), (-12.8, 9.6, 1.2), 34.0, col_cam),
        "02_Front_Perspective": add_cam("02_Front_Perspective", (-13.5, -14.0, 3.2), (-13.5, 10.0, 2.2), 28.0, col_cam),
        "03_Rear_Perspective": add_cam("03_Rear_Perspective", (-13.5, 24.0, 4.2), (-13.5, 10.0, 2.0), 28.0, col_cam),
        "04_Left_Side_Perspective": add_cam("04_Left_Side_Perspective", (-34.0, 9.5, 4.5), (-13.5, 9.5, 2.0), 28.0, col_cam),
        "05_Right_Side_Perspective": add_cam("05_Right_Side_Perspective", (7.0, 9.5, 4.5), (-13.5, 9.5, 2.0), 28.0, col_cam),
        "06_Elevated_Perspective": add_cam("06_Elevated_Perspective", (-30.0, -6.0, 14.0), (-13.5, 10.0, 1.5), 28.0, col_cam),
        "07_Top_View": add_cam("07_Top_View", (-13.5, 9.5, 30.0), None, 35.0, col_cam, ortho_scale=28.0),
        "08_Truck02_Workstation_Perspective": add_cam("08_Truck02_Workstation_Perspective", (-13.0, 1.5, 3.4), (-12.5, 12.0, 1.8), 28.0, col_cam),
    }

    closeup_cams = {}
    closeups = [
        ("H01_Closeup", (-8.3, 8.8, 1.9), (-8.25, 12.1, 1.15)),
        ("H02_Closeup", (-15.0, 9.6, 1.85), (-13.3, 12.8, 1.2)),
        ("H03_Closeup", (-15.4, 10.2, 1.6), (-15.4, 13.45, 1.0)),
        ("H04_Closeup", (-20.2, -0.5, 2.2), (-19.2, 4.2, 0.9)),
        ("H05_Closeup", (-17.6, 5.5, 2.0), (-19.4, 7.8, 0.85)),
        ("H06_Closeup", (-16.5, 8.0, 2.6), (-16.5, 13.2, 2.1)),
        ("H07_Closeup", (-10.2, 9.0, 1.8), (-10.2, 12.8, 1.2)),
        ("H08_Closeup", (-6.4, 8.8, 1.8), (-6.5, 12.0, 0.75)),
        ("H09_Closeup", (-14.7, 3.4, 1.5), (-14.8, 6.5, 0.65)),
        ("H10_Closeup", (-12.1, 4.0, 1.4), (-12.1, 6.8, 0.15)),
        ("H11_Closeup", (-10.3, 3.6, 1.55), (-10.3, 6.8, 0.95)),
        ("H12_Closeup", (-7.1, 4.0, 1.85), (-7.1, 7.2, 1.05)),
    ]
    for cname, loc, tgt in closeups:
        closeup_cams[cname] = add_cam(cname, loc, tgt, 35.0, col_cam)

    scene.cycles.samples = 12
    scene.cycles.use_denoising = True
    scene.camera = master_cams["01_Master_Learner_Perspective"]
    bpy.ops.wm.save_as_mainfile(filepath=V4_R2_BLEND)
    print(f"Saved V004_R02 Blend: {V4_R2_BLEND}")

    for cname, cam_obj in master_cams.items():
        if cname in ("01_Master_Learner_Perspective", "08_Truck02_Workstation_Perspective"):
            scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
        else:
            scene.render.resolution_x, scene.render.resolution_y = 1280, 720
        scene.camera = cam_obj
        scene.render.filepath = os.path.join(OUT_MASTER, f"{cname}.png")
        bpy.ops.render.render(write_still=True)

    scene.render.resolution_x, scene.render.resolution_y = 1280, 720
    for cname, cam_obj in closeup_cams.items():
        scene.camera = cam_obj
        scene.render.filepath = os.path.join(OUT_CLOSEUPS, f"{cname}.png")
        bpy.ops.render.render(write_still=True)

    scene.camera = master_cams["01_Master_Learner_Perspective"]
    bpy.ops.wm.save_as_mainfile(filepath=V4_R2_BLEND)
    print("All V004_R02 Master & Hazard Close-up renders completed.")


if __name__ == "__main__":
    main()
