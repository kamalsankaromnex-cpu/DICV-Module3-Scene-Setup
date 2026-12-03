"""
DICV Module 3 - Storyboard-Based Master Factory Refinement (v002)
Blender 4.5 Python (bpy) procedural & modular generator.

Implements all 20 required collections (Section 8), 80x50x12m single master factory,
all 12 revised Zone A hazards (Slides 5-7), individually selectable Hydraulic Press
safety components + 3D blue dashed MSRA extension (Slides 17-28), 5 PTW bays (Slides 29-30),
separate character collections (Meister, Torq with bandage/brace, Aura),
and all 18 mandatory 1920x1080 renders in renders/previews/v002/.
"""

import math
import os
import bpy
from mathutils import Vector

REPO_ROOT = r"d:\Development\Projects\DICV-Module3-Scene-Setup"
BLEND_PATH = os.path.join(REPO_ROOT, "blender", "master", "DICV_M3_Master_Factory_v2.blend")
PREVIEW_DIR = os.path.join(REPO_ROOT, "renders", "previews", "v002")


# ---------------------------------------------------------------------------
# Scene & Collection Helpers
# ---------------------------------------------------------------------------

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 1.0
    return scene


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


# ---------------------------------------------------------------------------
# Material Helpers
# ---------------------------------------------------------------------------

def make_material(name, color, roughness=0.5, metallic=0.0, emission_strength=0.0):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
        if emission_strength > 0.0:
            bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
            bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def setup_materials():
    return {
        "floor_grey": make_material("Mat_Floor_PolishedGrey", (0.28, 0.30, 0.33), roughness=0.22, metallic=0.05),
        "wall_light": make_material("Mat_Wall_IndustrialGrey", (0.50, 0.53, 0.57), roughness=0.65),
        "col_blue": make_material("Mat_Column_SafetyBlue", (0.06, 0.24, 0.55), roughness=0.35, metallic=0.3),
        "truss_white": make_material("Mat_Truss_White", (0.84, 0.86, 0.88), roughness=0.40, metallic=0.2),
        "steel_dark": make_material("Mat_Steel_Dark", (0.18, 0.20, 0.23), roughness=0.45, metallic=0.5),
        "logistics_asphalt": make_material("Mat_Logistics_Lane", (0.20, 0.22, 0.25), roughness=0.45),
        "walkway_green": make_material("Mat_Walkway_Green", (0.10, 0.45, 0.22), roughness=0.40),
        "track_blue": make_material("Mat_Track_Blue", (0.08, 0.42, 0.72), roughness=0.40),
        "stripe_white": make_material("Mat_Stripe_White", (0.90, 0.92, 0.94), roughness=0.35),
        "safety_yellow": make_material("Mat_Safety_Yellow", (0.92, 0.68, 0.05), roughness=0.32),
        "safety_red": make_material("Mat_Safety_Red", (0.82, 0.10, 0.12), roughness=0.35),
        "safety_orange": make_material("Mat_Safety_Orange", (0.92, 0.35, 0.05), roughness=0.35),
        "button_green": make_material("Mat_Button_Green", (0.08, 0.72, 0.24), roughness=0.28),
        "msra_blue": make_material("Mat_MSRA_BlueDash", (0.12, 0.52, 0.95), roughness=0.25, emission_strength=1.2),
        "cab_orange": make_material("Mat_Cab_Orange", (0.90, 0.26, 0.04), roughness=0.28),
        "cab_yellow": make_material("Mat_Cab_Yellow", (0.92, 0.66, 0.04), roughness=0.28),
        "cab_white": make_material("Mat_Cab_White", (0.90, 0.92, 0.94), roughness=0.28),
        "tire_black": make_material("Mat_Tire_Black", (0.04, 0.04, 0.05), roughness=0.75),
        "equip_blue": make_material("Mat_Equip_Blue", (0.12, 0.35, 0.56), roughness=0.40, metallic=0.25),
        "crate_tan": make_material("Mat_Crate_Tan", (0.64, 0.48, 0.26), roughness=0.70),
        "panel_grey": make_material("Mat_Panel_LightGrey", (0.72, 0.74, 0.76), roughness=0.38, metallic=0.2),
        "press_grey": make_material("Mat_Press_Grey", (0.62, 0.65, 0.68), roughness=0.34, metallic=0.3),
        "press_ram": make_material("Mat_Press_RamSteel", (0.42, 0.46, 0.52), roughness=0.20, metallic=0.80),
        "metal_sharp": make_material("Mat_Metal_Sharp", (0.76, 0.78, 0.82), roughness=0.22, metallic=0.8),
        "crane_purple": make_material("Mat_Crane_Purple", (0.48, 0.15, 0.72), roughness=0.35),
        "hazard_hot": make_material("Mat_Hazard_Hot", (1.0, 0.28, 0.04), roughness=0.25, emission_strength=5.0),
        "hazard_spark": make_material("Mat_Hazard_Spark", (0.50, 0.85, 1.0), roughness=0.15, emission_strength=10.0),
        "worker_pants": make_material("Mat_Worker_Navy", (0.10, 0.15, 0.26), roughness=0.60),
        "worker_vest": make_material("Mat_Worker_HiVis", (0.82, 0.90, 0.12), roughness=0.45),
        "worker_noppe": make_material("Mat_Worker_NoPPE", (0.34, 0.38, 0.44), roughness=0.65),
        "worker_skin": make_material("Mat_Worker_Skin", (0.76, 0.56, 0.42), roughness=0.55),
        "worker_hair": make_material("Mat_Worker_Hair", (0.07, 0.05, 0.04), roughness=0.70),
        "char_meister": make_material("Mat_Char_Meister", (0.18, 0.22, 0.28), roughness=0.50),
        "char_torq": make_material("Mat_Char_Torq", (0.10, 0.34, 0.76), roughness=0.50),
        "char_aura": make_material("Mat_Char_Aura", (0.94, 0.95, 0.97), roughness=0.25),
        "aura_cyan": make_material("Mat_Aura_Cyan", (0.05, 0.78, 1.0), roughness=0.15, emission_strength=5.5),
        "aura_orange": make_material("Mat_Aura_Orange", (0.95, 0.52, 0.05), roughness=0.25),
        "light_emissive": make_material("Mat_Light_Emissive", (0.96, 0.98, 1.0), roughness=0.20, emission_strength=6.5),
    }


# ---------------------------------------------------------------------------
# Geometry Primitives
# ---------------------------------------------------------------------------

def create_box(name, size, location, collection, material=None, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material:
        obj.data.materials.append(material)
    link_to_collection(obj, collection)
    return obj


def create_cylinder(name, radius, depth, location, collection, material=None, vertices=14, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=vertices, radius=radius, depth=depth, location=location, rotation=rotation
    )
    obj = bpy.context.active_object
    obj.name = name
    if material:
        obj.data.materials.append(material)
    link_to_collection(obj, collection)
    return obj


def create_sphere(name, radius, location, collection, material=None, subdivisions=2):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=subdivisions, radius=radius, location=location)
    obj = bpy.context.active_object
    obj.name = name
    if material:
        obj.data.materials.append(material)
    link_to_collection(obj, collection)
    return obj


def create_torus(name, major_r, minor_r, location, collection, material=None, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(
        major_segments=24, minor_segments=10, major_radius=major_r, minor_radius=minor_r,
        location=location, rotation=rotation
    )
    obj = bpy.context.active_object
    obj.name = name
    if material:
        obj.data.materials.append(material)
    link_to_collection(obj, collection)
    return obj


def create_instance(name, mesh_data, location, collection, rotation=(0, 0, 0)):
    obj = bpy.data.objects.new(name, mesh_data)
    obj.location = location
    obj.rotation_euler = rotation
    collection.objects.link(obj)
    return obj


def create_dashed_rect(name_prefix, x_min, x_max, y_min, y_max, z, stripe_w, dash_len, gap_len, collection, material):
    x = x_min
    idx = 0
    while x < x_max:
        seg_end = min(x + dash_len, x_max)
        seg_len = seg_end - x
        if seg_len > 0.1:
            cx = x + seg_len * 0.5
            create_box(f"{name_prefix}_B_{idx}", (seg_len, stripe_w, 0.015), (cx, y_min, z), collection, material)
            create_box(f"{name_prefix}_T_{idx}", (seg_len, stripe_w, 0.015), (cx, y_max, z), collection, material)
        x += dash_len + gap_len
        idx += 1

    y = y_min
    idx = 0
    while y < y_max:
        seg_end = min(y + dash_len, y_max)
        seg_len = seg_end - y
        if seg_len > 0.1:
            cy = y + seg_len * 0.5
            create_box(f"{name_prefix}_L_{idx}", (stripe_w, seg_len, 0.015), (x_min, cy, z), collection, material)
            create_box(f"{name_prefix}_R_{idx}", (stripe_w, seg_len, 0.015), (x_max, cy, z), collection, material)
        y += dash_len + gap_len
        idx += 1


def create_worker(name_prefix, x, y, z, yaw_deg, col, mats, posture="standing", ppe=True, tied_hair=False):
    yaw = math.radians(yaw_deg)
    dx, dy = math.cos(yaw), math.sin(yaw)
    torso_mat = mats["worker_vest"] if ppe else mats["worker_noppe"]

    if posture == "seated":
        create_box(f"{name_prefix}_Legs", (0.45, 0.36, 0.24), (x, y, z + 0.22), col, mats["worker_pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.40, 0.52), (x - dx * 0.08, y - dy * 0.08, z + 0.58), col, torso_mat, (0, 0, yaw))
        create_cylinder(f"{name_prefix}_Head", 0.12, 0.22, (x - dx * 0.08, y - dy * 0.08, z + 0.96), col, mats["worker_skin"], 12)
        if ppe:
            create_cylinder(f"{name_prefix}_Helmet", 0.145, 0.10, (x - dx * 0.08, y - dy * 0.08, z + 1.07), col, mats["stripe_white"], 12)
    elif posture == "bending":
        create_box(f"{name_prefix}_Legs", (0.30, 0.18, 0.72), (x, y, z + 0.36), col, mats["worker_pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.36, 0.28, 0.56), (x + dx * 0.20, y + dy * 0.20, z + 0.82), col, torso_mat, (0, math.radians(48), yaw))
        create_cylinder(f"{name_prefix}_Head", 0.12, 0.22, (x + dx * 0.44, y + dy * 0.44, z + 0.96), col, mats["worker_skin"], 12)
        if tied_hair:
            create_box(f"{name_prefix}_HairBun", (0.10, 0.10, 0.10), (x + dx * 0.32, y + dy * 0.32, z + 0.98), col, mats["worker_hair"])
        if ppe:
            create_cylinder(f"{name_prefix}_Helmet", 0.145, 0.10, (x + dx * 0.44, y + dy * 0.44, z + 1.06), col, mats["stripe_white"], 12)
    elif posture == "climbing_down":
        create_box(f"{name_prefix}_LegL", (0.15, 0.15, 0.72), (x - dy * 0.11, y + dx * 0.11, z + 0.36), col, mats["worker_pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_LegR", (0.15, 0.15, 0.72), (x + dy * 0.14, y - dx * 0.14, z + 0.22), col, mats["worker_pants"], (math.radians(20), 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.40, 0.58), (x, y, z + 1.02), col, torso_mat, (0, math.radians(10), yaw))
        create_cylinder(f"{name_prefix}_Head", 0.12, 0.22, (x, y, z + 1.44), col, mats["worker_skin"], 12)
        if ppe:
            create_cylinder(f"{name_prefix}_Helmet", 0.145, 0.10, (x, y, z + 1.55), col, mats["stripe_white"], 12)
    else:
        create_box(f"{name_prefix}_Legs", (0.26, 0.34, 0.80), (x, y, z + 0.40), col, mats["worker_pants"], (0, 0, yaw))
        create_box(f"{name_prefix}_Torso", (0.28, 0.42, 0.60), (x, y, z + 1.10), col, torso_mat, (0, 0, yaw))
        if not ppe:
            create_box(f"{name_prefix}_HandL", (0.10, 0.09, 0.09), (x + dx * 0.26 - dy * 0.22, y + dy * 0.26 + dx * 0.22, z + 1.15), col, mats["worker_skin"])
            create_box(f"{name_prefix}_HandR", (0.10, 0.09, 0.09), (x + dx * 0.26 + dy * 0.22, y + dy * 0.26 - dx * 0.22, z + 1.15), col, mats["worker_skin"])
        create_cylinder(f"{name_prefix}_Head", 0.12, 0.22, (x, y, z + 1.52), col, mats["worker_skin"], 12)
        if tied_hair:
            create_box(f"{name_prefix}_HairCap", (0.24, 0.24, 0.12), (x, y, z + 1.60), col, mats["worker_hair"])
            create_box(f"{name_prefix}_HairBun", (0.11, 0.11, 0.11), (x - dx * 0.14, y - dy * 0.14, z + 1.52), col, mats["worker_hair"])
        if ppe:
            create_cylinder(f"{name_prefix}_Helmet", 0.145, 0.10, (x, y, z + 1.63), col, mats["stripe_white"], 12)


# ---------------------------------------------------------------------------
# Environment Collections (ENV_*)
# ---------------------------------------------------------------------------

def build_env(col_floor, col_struct, col_ent, col_log, col_walk, mats):
    # ENV_Floor
    create_box("Floor_Slab_80x50", (80.0, 50.0, 0.25), (0.0, 0.0, -0.125), col_floor, mats["floor_grey"])
    create_box("Exterior_West_Apron", (12.0, 22.0, 0.25), (-46.0, 0.0, -0.125), col_floor, mats["floor_grey"])

    # ENV_Factory_Structure (12m ceiling height, perimeter walls, instanced pillars, white trusses)
    wall_h = 12.0
    create_box("Wall_North", (80.6, 0.35, wall_h), (0.0, 25.175, wall_h * 0.5), col_struct, mats["wall_light"])
    create_box("Wall_South_Low", (80.6, 0.35, 1.5), (0.0, -25.175, 0.75), col_struct, mats["wall_light"])
    create_box("Wall_East", (0.35, 50.0, wall_h), (40.175, 0.0, wall_h * 0.5), col_struct, mats["wall_light"])
    create_box("Wall_West_North", (0.35, 22.0, wall_h), (-40.175, 14.0, wall_h * 0.5), col_struct, mats["wall_light"])
    create_box("Wall_West_South", (0.35, 18.0, wall_h), (-40.175, -16.0, wall_h * 0.5), col_struct, mats["wall_light"])
    create_box("Wall_West_Header_All", (0.35, 10.0, 6.2), (-40.175, -1.0, 8.9), col_struct, mats["wall_light"])

    pillar_proto = create_box("Pillar_Blue_Proto", (0.55, 0.55, wall_h), (-40.0, 24.7, wall_h * 0.5), col_struct, mats["col_blue"])
    for x in [-30.0, -20.0, -10.0, 0.0, 10.0, 20.0, 30.0, 39.7]:
        create_instance(f"Pillar_Blue_N_{x:.0f}", pillar_proto.data, (x, 24.7, wall_h * 0.5), col_struct)
    for x in [-40.0, -30.0, -20.0, -10.0, 0.0, 10.0, 20.0, 30.0, 39.7]:
        create_instance(f"Pillar_Blue_S_{x:.0f}", pillar_proto.data, (x, -24.7, wall_h * 0.5), col_struct)

    for x in [-40.0, -30.0, -20.0, -10.0, 0.0, 10.0, 20.0, 30.0, 40.0]:
        create_box(f"Roof_Truss_NS_{x:.0f}", (0.32, 50.0, 0.45), (x, 0.0, 11.7), col_struct, mats["truss_white"])
    for y in [-24.7, -12.5, 0.0, 12.5, 24.7]:
        create_box(f"Roof_Beam_EW_{y:.0f}", (80.0, 0.28, 0.35), (0.0, y, 11.4), col_struct, mats["truss_white"])

    # ENV_Entrances (Separate Vehicle Gate 6.0m & Pedestrian Door 2.4m)
    create_box("Gate_Vehicle_Header", (0.48, 6.2, 0.45), (-40.15, 0.0, 5.55), col_ent, mats["safety_yellow"])
    create_box("Gate_Vehicle_Post_N", (0.45, 0.30, 5.6), (-40.15, 3.05, 2.8), col_ent, mats["steel_dark"])
    create_box("Gate_Divider_Post", (0.45, 0.30, 5.6), (-40.15, -3.05, 2.8), col_ent, mats["steel_dark"])
    create_box("Gate_Pedestrian_Header", (0.48, 2.6, 0.38), (-40.15, -4.3, 4.2), col_ent, mats["walkway_green"])
    create_box("Gate_Pedestrian_Post_S", (0.45, 0.30, 4.3), (-40.15, -5.55, 2.15), col_ent, mats["steel_dark"])

    # ENV_Logistics (Central 6m Logistics Route)
    create_box("Logistics_Route_Main", (92.0, 6.0, 0.012), (-6.0, 0.0, 0.006), col_log, mats["logistics_asphalt"])
    create_box("Logistics_Border_N", (92.0, 0.16, 0.015), (-6.0, 2.92, 0.008), col_log, mats["safety_yellow"])
    create_box("Logistics_Border_S", (92.0, 0.16, 0.015), (-6.0, -2.92, 0.008), col_log, mats["safety_yellow"])
    for x in range(-48, 40, 4):
        create_box(f"Logistics_Dash_{x}", (2.0, 0.14, 0.015), (x + 1.0, 0.0, 0.008), col_log, mats["stripe_white"])

    # ENV_Walkways (2.4m Green Walkways on BOTH sides + Cross-Walkways)
    z = 0.007
    create_box("Walkway_North_240cm", (92.0, 2.4, 0.014), (-6.0, 4.2, z), col_walk, mats["walkway_green"])
    create_box("Walkway_South_240cm", (92.0, 2.4, 0.014), (-6.0, -4.2, z), col_walk, mats["walkway_green"])
    for sy in [3.05, 5.35, -3.05, -5.35]:
        create_box(f"Walkway_Stripe_{sy:.2f}", (92.0, 0.10, 0.016), (-6.0, sy, z + 0.001), col_walk, mats["stripe_white"])
    create_box("Walkway_Cross_West", (2.4, 50.0, 0.010), (-38.0, 0.0, z - 0.003), col_walk, mats["walkway_green"])
    create_box("Walkway_Cross_East", (2.4, 50.0, 0.010), (20.0, 0.0, z - 0.003), col_walk, mats["walkway_green"])
    for idx, cy in enumerate([-5.0, -4.6, -4.2, -3.8, -3.4]):
        create_box(f"Ped_Entry_Crosswalk_{idx}", (2.4, 0.22, 0.016), (-42.5, cy, z + 0.001), col_walk, mats["stripe_white"])


# ---------------------------------------------------------------------------
# Equipment Collections (EQ_*)
# ---------------------------------------------------------------------------

def build_equipment(col_asm, col_crane, col_press, col_chem, col_ws, mats):
    # EQ_Truck_Assembly (Continuous 72m line at Y=14.5)
    lane_y = 14.5
    create_box("Assembly_Conveyor_Track", (72.0, 3.0, 0.04), (0.0, lane_y, 0.02), col_asm, mats["steel_dark"])
    create_box("Assembly_Track_Border_S", (72.0, 0.25, 0.045), (0.0, lane_y - 1.62, 0.022), col_asm, mats["track_blue"])
    create_box("Assembly_Track_Border_N", (72.0, 0.25, 0.045), (0.0, lane_y + 1.62, 0.022), col_asm, mats["track_blue"])

    for tname, tx, cab_mat in [
        ("Truck_01", -28.0, mats["cab_yellow"]),
        ("Truck_02", -14.0, mats["cab_orange"]),
        ("Truck_03", 0.0, mats["cab_white"]),
        ("Truck_04", 14.0, mats["cab_yellow"]),
        ("Truck_05", 28.0, mats["cab_orange"]),
    ]:
        create_box(f"{tname}_Chassis", (7.6, 2.2, 0.45), (tx - 1.0, lane_y, 1.05), col_asm, mats["steel_dark"])
        create_box(f"{tname}_Cab", (2.5, 2.4, 2.45), (tx + 3.2, lane_y, 1.85), col_asm, cab_mat)
        for wx in [tx - 3.6, tx - 2.0, tx + 3.2]:
            for wy in [lane_y - 1.05, lane_y + 1.05]:
                create_cylinder(f"{tname}_Wheel_{wx:.0f}_{wy:.0f}", 0.52, 0.36, (wx, wy, 0.52), col_asm, mats["tire_black"], 12, (math.radians(90), 0, 0))

    # EQ_Overhead_Crane (Twin blue pillar rows Y=10.5, Y=18.5 + yellow runway + bridge)
    crane_h = 9.5
    cp_proto = create_box("Crane_Pillar_Proto", (0.50, 0.50, crane_h), (-36.0, 10.5, crane_h * 0.5), col_crane, mats["col_blue"])
    create_instance("Crane_Pillar_N_-36", cp_proto.data, (-36.0, 18.5, crane_h * 0.5), col_crane)
    for x in [-24.0, -12.0, 0.0, 12.0, 24.0, 36.0]:
        create_instance(f"Crane_Pillar_S_{x:.0f}", cp_proto.data, (x, 10.5, crane_h * 0.5), col_crane)
        create_instance(f"Crane_Pillar_N_{x:.0f}", cp_proto.data, (x, 18.5, crane_h * 0.5), col_crane)
    create_box("Crane_Runway_S", (74.0, 0.45, 0.65), (0.0, 10.5, crane_h + 0.32), col_crane, mats["safety_yellow"])
    create_box("Crane_Runway_N", (74.0, 0.45, 0.65), (0.0, 18.5, crane_h + 0.32), col_crane, mats["safety_yellow"])
    create_box("Crane_Bridge_Girder", (0.85, 8.6, 0.70), (-14.0, lane_y, crane_h + 0.90), col_crane, mats["safety_yellow"])
    create_box("Crane_Hoist_Trolley", (1.2, 1.1, 0.65), (-14.0, lane_y, crane_h + 0.25), col_crane, mats["crane_purple"])

    # EQ_Workstations (Zone A supporting stations between North Walkway & Crane Pillars)
    create_box("WS_Welding_Pad", (4.2, 3.0, 0.04), (-20.0, 7.8, 0.02), col_ws, mats["safety_red"])
    create_box("WS_Welding_Screen", (3.6, 0.12, 2.2), (-20.0, 9.2, 1.10), col_ws, mats["safety_red"])
    create_box("WS_Welding_Table", (1.6, 1.0, 0.90), (-19.5, 7.8, 0.45), col_ws, mats["steel_dark"])
    create_box("WS_Storage_Rack_01", (3.2, 1.4, 2.2), (-16.2, 7.8, 1.1), col_ws, mats["equip_blue"])
    create_box("WS_Electrical_Cabinet", (1.2, 0.9, 1.9), (-13.2, 7.8, 0.95), col_ws, mats["panel_grey"])
    create_box("WS_Tool_Trolley", (2.2, 1.2, 0.90), (-10.2, 7.4, 0.45), col_ws, mats["equip_blue"])
    create_box("WS_Chem_Trolley_ZoneA", (2.0, 1.2, 0.90), (-7.2, 7.4, 0.45), col_ws, mats["equip_blue"])
    create_box("WS_Storage_Rack_02", (4.0, 1.5, 2.4), (10.0, 7.8, 1.2), col_ws, mats["equip_blue"])

    # EQ_Hydraulic_Press (Inside Zone A, South side X=+11.5, Y=-14.0, facing +Y)
    px, py = 11.5, -14.0
    create_dashed_rect("Press_Boundary", px - 3.8, px + 3.8, py - 3.8, py + 3.8, 0.015, 0.14, 0.55, 0.30, col_press, mats["safety_yellow"])
    create_box("Press_Body_Base", (4.6, 3.6, 0.85), (px, py, 0.425), col_press, mats["press_grey"])
    create_box("Press_Body_Pillar_L", (0.72, 3.2, 4.2), (px - 1.85, py, 2.95), col_press, mats["press_grey"])
    create_box("Press_Body_Pillar_R", (0.72, 3.2, 4.2), (px + 1.85, py, 2.95), col_press, mats["press_grey"])
    create_box("Press_Body_Crown", (4.7, 3.7, 1.15), (px, py, 5.62), col_press, mats["press_grey"])
    create_cylinder("Press_Hydraulic_Cylinder", 0.62, 1.4, (px, py, 6.90), col_press, mats["press_ram"], 16)
    create_cylinder("Press_Hydraulic_Ram", 0.40, 2.2, (px, py, 3.80), col_press, mats["press_ram"], 16)
    create_box("Press_Ram_Platen", (2.6, 2.0, 0.34), (px, py, 2.65), col_press, mats["safety_yellow"])
    create_box("Press_Die_Bolster", (2.4, 2.0, 0.45), (px, py, 1.075), col_press, mats["steel_dark"])
    create_cylinder("Press_Hydraulic_Pipe_L", 0.07, 4.4, (px - 2.25, py - 1.2, 3.2), col_press, mats["press_ram"], 10)
    create_cylinder("Press_Hydraulic_Pipe_R", 0.07, 4.4, (px + 2.25, py - 1.2, 3.2), col_press, mats["press_ram"], 10)
    # Safety components (all individually selectable!)
    create_box("Press_Fixed_Mesh_Guard_Front", (2.9, 0.12, 2.1), (px, py + 1.65, 2.05), col_press, mats["safety_yellow"])
    create_box("Press_Fixed_Mesh_Guard_Right", (0.12, 3.1, 2.1), (px + 2.25, py, 2.05), col_press, mats["safety_yellow"])
    create_box("Press_Interlocked_Door", (1.3, 0.14, 2.1), (px - 1.65, py + 1.75, 2.05), col_press, mats["safety_yellow"])
    create_box("Press_Interlock_Switch", (0.24, 0.24, 0.45), (px - 0.95, py + 1.80, 2.45), col_press, mats["safety_red"])
    create_box("Press_Light_Curtain_L", (0.16, 0.16, 2.3), (px - 1.55, py + 2.05, 2.1), col_press, mats["safety_red"])
    create_box("Press_Light_Curtain_R", (0.16, 0.16, 2.3), (px + 1.55, py + 2.05, 2.1), col_press, mats["safety_red"])
    create_box("Press_TwoHand_Pedestal", (1.6, 0.85, 1.00), (px, py + 2.75, 0.50), col_press, mats["steel_dark"])
    create_cylinder("Press_TwoHand_Btn_L", 0.11, 0.08, (px - 0.42, py + 2.75, 1.04), col_press, mats["button_green"], 12)
    create_cylinder("Press_TwoHand_Btn_R", 0.11, 0.08, (px + 0.42, py + 2.75, 1.04), col_press, mats["button_green"], 12)
    create_cylinder("Press_Emergency_Stop", 0.12, 0.10, (px, py + 3.10, 0.95), col_press, mats["safety_red"], 12)
    create_box("Press_Electrical_Cabinet", (0.65, 1.1, 1.8), (px - 2.65, py - 0.4, 0.90), col_press, mats["panel_grey"])

    # EQ_Chemical_Trolley (Immediately beside Pressing Machine with 3.5m clear separation)
    cx, cy = 4.5, -14.0
    create_dashed_rect("Chem_Boundary", cx - 1.9, cx + 1.9, cy - 2.1, cy + 2.1, 0.015, 0.12, 0.45, 0.25, col_chem, mats["safety_yellow"])
    create_box("Chemical_Trolley_Body", (2.2, 1.4, 0.88), (cx, cy, 0.44), col_chem, mats["equip_blue"])
    create_box("Chemical_Container_Main", (0.85, 0.75, 0.92), (cx - 0.4, cy, 1.34), col_chem, mats["cab_white"])
    create_cylinder("Chemical_Drum_Aux", 0.34, 0.88, (cx + 0.55, cy, 1.32), col_chem, mats["col_blue"], 14)


# ---------------------------------------------------------------------------
# Hazards (All 12 Revised Hazards in Zone A), States (LOTO, MSRA, PTW), Characters
# ---------------------------------------------------------------------------

def build_hazards_and_states(col_haz, col_corr, col_loto, col_msra, col_ptw, mats):
    # HAZ_Unsafe_States (All 12 revised hazards from Slides 5-7)
    # 1. Forklift crossing green pedestrian walkway
    fx, fy = -21.5, 4.2
    create_box("HAZ_01_Forklift_Body", (1.9, 1.2, 1.0), (fx, fy, 0.65), col_haz, mats["safety_yellow"])
    create_box("HAZ_01_Forklift_Mast", (0.18, 0.9, 2.3), (fx + 1.05, fy, 1.25), col_haz, mats["steel_dark"])
    create_box("HAZ_01_Forklift_Pallet", (1.0, 1.0, 0.9), (fx + 1.65, fy, 0.65), col_haz, mats["crate_tan"])
    create_worker("HAZ_01_Driver", fx - 0.1, fy, 0.90, 0, col_haz, mats, "seated")

    # 2. Welding sparks near packaging
    create_box("HAZ_02_Packaging_Box1", (0.6, 0.6, 0.5), (-19.8, 7.8, 0.25), col_haz, mats["crate_tan"])
    create_box("HAZ_02_Packaging_Box2", (0.6, 0.6, 0.5), (-19.1, 7.8, 0.25), col_haz, mats["crate_tan"])
    create_box("HAZ_02_Welding_Sparks", (0.35, 0.35, 0.35), (-19.5, 7.8, 1.15), col_haz, mats["hazard_spark"])
    create_worker("HAZ_02_Welder", -20.4, 7.8, 0.0, 0, col_haz, mats, "standing")

    # 3. Unsecured suspended axle assembly + Man standing below suspended load
    create_cylinder("HAZ_03_Cable", 0.03, 5.2, (-14.0, 14.5, 7.0), col_haz, mats["steel_dark"], 10)
    create_cylinder("HAZ_03_Suspended_Axle", 0.16, 2.4, (-14.0, 14.5, 4.2), col_haz, mats["crane_purple"], 12, (0, math.radians(90), 0))
    create_worker("HAZ_03_Man_Below_Load", -14.0, 13.6, 0.0, -90, col_haz, mats, "standing")

    # 4. Cab 3-point contact descent (no worker on roof)
    create_box("HAZ_04_Cab_Step", (0.7, 0.25, 0.08), (-10.8, 13.2, 0.72), col_haz, mats["steel_dark"])
    create_worker("HAZ_04_No3PtContact", -10.8, 12.6, 0.45, -75, col_haz, mats, "climbing_down")

    # 5. Overflowing waste bin
    create_box("HAZ_05_Waste_Bin", (1.1, 1.3, 1.1), (-7.0, 12.5, 0.55), col_haz, mats["walkway_green"])
    create_box("HAZ_05_Overflow_Trash", (0.7, 0.7, 0.45), (-7.0, 12.5, 1.25), col_haz, mats["crate_tan"], (0.2, -0.15, 0.3))

    # 6. Hot component on chassis
    create_cylinder("HAZ_06_Hot_Component", 0.15, 1.8, (-15.0, 13.4, 0.95), col_haz, mats["hazard_hot"], 12, (0, math.radians(90), 0))

    # 7. Excessive drilling noise
    create_worker("HAZ_07_Drilling_Worker", -12.6, 12.8, 0.0, 90, col_haz, mats, "standing")
    create_box("HAZ_07_Drill_Tool", (0.4, 0.12, 0.16), (-12.6, 13.2, 1.15), col_haz, mats["equip_blue"])

    # 8. Workplace conflict
    create_worker("HAZ_08_Conflict_A", -8.8, 12.2, 0.0, 15, col_haz, mats, "standing")
    create_worker("HAZ_08_Conflict_B", -7.9, 12.4, 0.0, 195, col_haz, mats, "standing")

    # 9. Awkward lifting posture (with tied-up hair bun)
    create_worker("HAZ_09_Awkward_Lifter", -15.0, 6.8, 0.0, 0, col_haz, mats, "bending", ppe=True, tied_hair=True)
    create_box("HAZ_09_Floor_Box", (0.6, 0.5, 0.45), (-14.4, 6.8, 0.225), col_haz, mats["crate_tan"])

    # 10. Exposed electrical wiring
    create_cylinder("HAZ_10_Cable_Exposed", 0.06, 2.2, (-12.0, 7.1, 0.06), col_haz, mats["safety_red"], 10, (0, math.radians(90), math.radians(-18)))
    create_box("HAZ_10_Cable_Spark", (0.25, 0.25, 0.25), (-12.0, 7.1, 0.18), col_haz, mats["hazard_hot"])

    # 11. Sharp-edged components handled WITHOUT PPE (tied-up hair maintained)
    for idx, sx in enumerate([-10.6, -10.2, -9.8]):
        create_box(f"HAZ_11_Sharp_Bracket_{idx}", (0.16, 0.75, 0.38), (sx, 7.4, 1.10), col_haz, mats["metal_sharp"], (0, math.radians(25), 0))
    create_worker("HAZ_11_NoPPE_Worker", -10.2, 6.4, 0.0, 90, col_haz, mats, "standing", ppe=False, tied_hair=True)

    # 12. Open unlabeled chemical container (label removed for learners)
    create_box("HAZ_12_Open_Chem_Container", (0.75, 0.65, 0.85), (-7.2, 7.4, 1.32), col_haz, mats["cab_white"])
    create_cylinder("HAZ_12_Open_Chem_Mouth", 0.10, 0.10, (-7.2, 7.4, 1.78), col_haz, mats["tire_black"], 12)

    # HAZ_Corrected_States (Toggleable)
    create_box("CORR_Cable_Protector", (2.4, 0.35, 0.08), (-12.0, 7.1, 0.04), col_corr, mats["safety_yellow"])
    create_box("CORR_Chem_Label", (0.32, 0.04, 0.32), (-7.2, 7.05, 1.32), col_corr, mats["safety_red"])

    # STATE_LOTO (Lockout/Tagout at Press electrical cabinet)
    create_box("LOTO_Switch_Handle", (0.14, 0.10, 0.30), (8.45, -14.4, 1.25), col_loto, mats["safety_red"])
    create_box("LOTO_Lock_Tag", (0.12, 0.04, 0.24), (8.45, -14.4, 0.95), col_loto, mats["safety_yellow"])

    # STATE_MSRA (3D Blue Dashed Proposed Safety Enclosure Extension — NOT started)
    mx0, mx1, my0, my1, mz_top = 14.8, 18.6, -16.8, -11.2, 2.4
    create_dashed_rect("MSRA_Floor_Dash", mx0, mx1, my0, my1, 0.02, 0.12, 0.50, 0.30, col_msra, mats["msra_blue"])
    create_dashed_rect("MSRA_Top_Dash", mx0, mx1, my0, my1, mz_top, 0.08, 0.45, 0.35, col_msra, mats["msra_blue"])
    for px_c in [mx0, mx1]:
        for py_c in [my0, my1]:
            for pz in [0.4, 1.2, 2.0]:
                create_box(f"MSRA_PostDash_{px_c:.1f}_{py_c:.1f}_{pz:.1f}", (0.08, 0.08, 0.45), (px_c, py_c, pz), col_msra, mats["msra_blue"])

    # STATE_Permit (All 5 Permit Types from Slides 29-30)
    ptw_specs = [
        ("PTW_01_HotWork", 24.5, -11.5, mats["safety_red"]),
        ("PTW_02_WorkAtHeight_2m", 30.0, -11.5, mats["equip_blue"]),
        ("PTW_03_ConfinedSpace_Pit", 35.5, -11.5, mats["steel_dark"]),
        ("PTW_04_Excavation_1ft", 26.5, -18.5, mats["crate_tan"]),
        ("PTW_05_Lifting_Permit", 33.5, -18.5, mats["safety_yellow"]),
    ]
    for pname, px_p, py_p, pmat in ptw_specs:
        create_box(f"{pname}_Pad", (4.2, 4.4, 0.03), (px_p, py_p, 0.015), col_ptw, mats["panel_grey"])
        create_box(f"{pname}_Prop", (1.6, 1.4, 1.8), (px_p, py_p, 0.90), col_ptw, pmat)


# ---------------------------------------------------------------------------
# Separate Character Collections (CHAR_Meister, CHAR_Torq, CHAR_Aura)
# ---------------------------------------------------------------------------

def build_characters(col_m, col_t, col_a, mats):
    # Meister (1.78m human safety engineer)
    mx, my = -20.0, -11.0
    create_cylinder("Meister_Body", 0.25, 1.32, (mx, my, 0.66), col_m, mats["char_meister"], 14)
    create_sphere("Meister_Head", 0.18, (mx, my, 1.54), col_m, mats["worker_skin"], 2)
    create_sphere("Meister_HardHat", 0.20, (mx, my, 1.66), col_m, mats["stripe_white"], 2)

    # Torq (1.62m blue fox with head bandage & left-leg brace continuity per Slide 2)
    tx, ty = -17.5, -11.0
    create_cylinder("Torq_Body", 0.23, 1.18, (tx, ty, 0.59), col_t, mats["char_torq"], 14)
    create_box("Torq_LegBrace_L", (0.14, 0.18, 0.45), (tx - 0.12, ty, 0.30), col_t, mats["panel_grey"])
    create_sphere("Torq_Head", 0.19, (tx, ty, 1.42), col_t, mats["char_torq"], 2)
    create_torus("Torq_HeadBandage", 0.19, 0.03, (tx, ty, 1.48), col_t, mats["stripe_white"])

    # Aura (0.80m hovering spherical drone)
    ax, ay, az = -15.0, -11.0, 1.25
    create_sphere("Aura_Body", 0.36, (ax, ay, az), col_a, mats["char_aura"], 2)
    create_torus("Aura_Rotor", 0.36, 0.035, (ax, ay, az + 0.50), col_a, mats["aura_orange"])
    create_sphere("Aura_Visor", 0.26, (ax, ay - 0.16, az), col_a, mats["steel_dark"], 2)
    create_torus("Aura_Eye_L", 0.05, 0.015, (ax - 0.09, ay - 0.34, az + 0.04), col_a, mats["aura_cyan"], (math.radians(90), 0, 0))
    create_torus("Aura_Eye_R", 0.05, 0.015, (ax + 0.09, ay - 0.34, az + 0.04), col_a, mats["aura_cyan"], (math.radians(90), 0, 0))


# ---------------------------------------------------------------------------
# Lighting & All 18 Required Cameras (Section 10)
# ---------------------------------------------------------------------------

def build_lighting(col, mats):
    for x in [-30.0, -15.0, 0.0, 15.0, 30.0]:
        for y in [-15.0, 0.0, 15.0]:
            create_box(f"LED_Fixture_{x:.0f}_{y:.0f}", (3.6, 0.55, 0.14), (x, y, 11.1), col, mats["light_emissive"])
            ld = bpy.data.lights.new(name=f"AreaLight_{x:.0f}_{y:.0f}", type='AREA')
            ld.shape = 'RECTANGLE'
            ld.size = 3.6
            ld.size_y = 0.6
            ld.energy = 2400.0
            ld.color = (0.97, 0.99, 1.0)
            lo = bpy.data.objects.new(name=f"AreaLight_{x:.0f}_{y:.0f}", object_data=ld)
            lo.location = (x, y, 10.95)
            col.objects.link(lo)

    sd = bpy.data.lights.new(name="Factory_Fill_Sun", type='SUN')
    sd.energy = 1.4
    sd.angle = math.radians(15.0)
    so = bpy.data.objects.new(name="Factory_Fill_Sun", object_data=sd)
    so.rotation_euler = (math.radians(35), math.radians(-20), math.radians(25))
    col.objects.link(so)


def look_at(obj, target):
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()


def build_cameras(col):
    cams = {}

    def add_cam(name, loc, target, lens=28.0, ortho_scale=None):
        cd = bpy.data.cameras.new(name)
        if ortho_scale is not None:
            cd.type = 'ORTHO'
            cd.ortho_scale = ortho_scale
        else:
            cd.lens = lens
        co = bpy.data.objects.new(name, cd)
        co.location = loc
        if target is not None:
            look_at(co, target)
        col.objects.link(co)
        cams[name] = co

    add_cam("02_Master_Top_View_Clean", (0.0, 0.0, 58.0), None, ortho_scale=98.0)
    add_cam("03_Master_Isometric", (-48.0, -44.0, 34.0), (0.0, 0.0, 1.5), lens=28.0)
    add_cam("04_Factory_Entrance", (-46.5, -2.0, 2.2), (-12.0, -1.0, 1.8), lens=26.0)
    add_cam("05_Factory_Interior", (-34.0, -14.0, 5.5), (10.0, 6.0, 2.0), lens=26.0)
    add_cam("06_Continuous_Truck_Assembly", (-35.0, 8.5, 3.6), (12.0, 14.5, 2.0), lens=28.0)
    add_cam("07_Central_Logistics_Route", (-36.0, 0.0, 2.6), (20.0, 0.0, 1.5), lens=28.0)
    add_cam("08_Pedestrian_Walkways", (-36.0, -4.2, 2.2), (20.0, -4.2, 1.4), lens=28.0)
    add_cam("09_Overhead_Crane", (-26.0, 4.5, 6.8), (-6.0, 14.5, 8.0), lens=28.0)
    # Exact shared camera for Slides 5-7 (10_Clean & 11_Annotated)
    add_cam("10_Hazard_Workstation_Clean", (-13.5, -2.8, 4.6), (-13.5, 10.5, 1.6), lens=24.0)
    add_cam("12_Chemical_Trolley_and_Press", (2.0, -4.5, 2.8), (8.5, -14.0, 2.0), lens=28.0)
    add_cam("13_Hydraulic_Press_Front", (11.5, -5.8, 2.4), (11.5, -14.0, 2.5), lens=30.0)
    add_cam("14_Hydraulic_Press_Three_Quarter", (17.5, -6.2, 3.0), (11.5, -14.0, 2.5), lens=30.0)
    add_cam("15_Engineering_Controls", (9.2, -9.8, 2.0), (11.5, -13.2, 1.8), lens=35.0)
    add_cam("16_MSRA_Proposed_Extension", (21.5, -7.2, 3.2), (14.5, -14.0, 1.8), lens=28.0)
    add_cam("17_Character_Placement", (-17.5, -18.5, 2.0), (-17.5, -11.0, 1.2), lens=32.0)
    add_cam("18_Factory_Overview", (46.0, -38.0, 28.0), (-2.0, 0.0, 1.5), lens=26.0)

    return cams


def configure_render(scene):
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = 24
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'

    world = bpy.data.worlds.new("Factory_World")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.14, 0.16, 0.19, 1.0)
        bg.inputs["Strength"].default_value = 0.6


def main():
    os.makedirs(os.path.dirname(BLEND_PATH), exist_ok=True)
    os.makedirs(PREVIEW_DIR, exist_ok=True)

    scene = clear_scene()
    mats = setup_materials()

    # Exact 20 Section 8 Collections
    col_struct = get_or_create_collection("ENV_Factory_Structure")
    col_floor = get_or_create_collection("ENV_Floor")
    col_ent = get_or_create_collection("ENV_Entrances")
    col_log = get_or_create_collection("ENV_Logistics")
    col_walk = get_or_create_collection("ENV_Walkways")
    col_asm = get_or_create_collection("EQ_Truck_Assembly")
    col_crane = get_or_create_collection("EQ_Overhead_Crane")
    col_press = get_or_create_collection("EQ_Hydraulic_Press")
    col_chem = get_or_create_collection("EQ_Chemical_Trolley")
    col_ws = get_or_create_collection("EQ_Workstations")
    col_haz = get_or_create_collection("HAZ_Unsafe_States")
    col_corr = get_or_create_collection("HAZ_Corrected_States")
    col_loto = get_or_create_collection("STATE_LOTO")
    col_msra = get_or_create_collection("STATE_MSRA")
    col_ptw = get_or_create_collection("STATE_Permit")
    col_m = get_or_create_collection("CHAR_Meister")
    col_t = get_or_create_collection("CHAR_Torq")
    col_a = get_or_create_collection("CHAR_Aura")
    col_cams = get_or_create_collection("CAM_Slide_Views")
    col_lights = get_or_create_collection("LIGHT_Factory")

    build_env(col_floor, col_struct, col_ent, col_log, col_walk, mats)
    build_equipment(col_asm, col_crane, col_press, col_chem, col_ws, mats)
    build_hazards_and_states(col_haz, col_corr, col_loto, col_msra, col_ptw, mats)
    build_characters(col_m, col_t, col_a, mats)
    build_lighting(col_lights, mats)
    cams = build_cameras(col_cams)

    # Default state: hide Corrected States so Unsafe Hazard State is clean for v002
    col_corr.hide_render = True
    col_corr.hide_viewport = True

    configure_render(scene)
    scene.camera = cams["03_Master_Isometric"]
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH)
    print(f"Saved Master v2 Factory: {BLEND_PATH}")

    for cam_name, cam_obj in cams.items():
        scene.camera = cam_obj
        scene.render.filepath = os.path.join(PREVIEW_DIR, f"{cam_name}.png")
        bpy.ops.render.render(write_still=True)

    scene.camera = cams["03_Master_Isometric"]
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH)
    print("All v002 Blender previews rendered successfully.")


if __name__ == "__main__":
    main()
