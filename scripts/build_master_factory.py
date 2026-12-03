"""
DICV Module 3 - Master 80 x 50 x 12 m Factory Blockout (Phase 3)
Blender 4.5 Python (bpy) procedural & modular generator.

Dimensions: 80 m (X: -40..+40) x 50 m (Y: -25..+25) x 12 m ceiling height.
All 16 collections from Section 8 & all 12 mandatory 1920x1080 previews from Section 14.
"""

import math
import os
import bpy
from mathutils import Vector

REPO_ROOT = r"d:\Development\Projects\DICV-Module3-Scene-Setup"
BLEND_PATH = os.path.join(REPO_ROOT, "blender", "master", "DICV_M3_Master_Factory_Blockout.blend")
PREVIEW_DIR = os.path.join(REPO_ROOT, "renders", "previews", "v001")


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
        "msra_blue": make_material("Mat_MSRA_Blue", (0.18, 0.45, 0.85), roughness=0.40),
        "cab_orange": make_material("Mat_Cab_Orange", (0.90, 0.26, 0.04), roughness=0.28),
        "cab_yellow": make_material("Mat_Cab_Yellow", (0.92, 0.66, 0.04), roughness=0.28),
        "cab_white": make_material("Mat_Cab_White", (0.90, 0.92, 0.94), roughness=0.28),
        "tire_black": make_material("Mat_Tire_Black", (0.04, 0.04, 0.05), roughness=0.75),
        "equip_blue": make_material("Mat_Equip_Blue", (0.12, 0.35, 0.56), roughness=0.40, metallic=0.25),
        "crate_tan": make_material("Mat_Crate_Tan", (0.64, 0.48, 0.26), roughness=0.70),
        "panel_grey": make_material("Mat_Panel_LightGrey", (0.72, 0.74, 0.76), roughness=0.38, metallic=0.2),
        "press_white": make_material("Mat_Press_White", (0.86, 0.88, 0.90), roughness=0.32, metallic=0.2),
        "press_ram": make_material("Mat_Press_RamSteel", (0.42, 0.46, 0.52), roughness=0.20, metallic=0.80),
        "hazard_glow": make_material("Mat_Hazard_Glow", (1.0, 0.30, 0.05), roughness=0.20, emission_strength=4.0),
        "char_meister": make_material("Mat_Char_Meister", (0.20, 0.24, 0.30), roughness=0.50),
        "char_torq": make_material("Mat_Char_Torq", (0.10, 0.34, 0.76), roughness=0.50),
        "char_aura": make_material("Mat_Char_Aura", (0.06, 0.60, 0.72), roughness=0.40),
        "light_emissive": make_material("Mat_Light_Emissive", (0.96, 0.98, 1.0), roughness=0.20, emission_strength=6.5),
    }


# ---------------------------------------------------------------------------
# Geometry Primitives (with instancing support for repeated objects)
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


def create_instance(name, mesh_data, location, collection, rotation=(0, 0, 0)):
    obj = bpy.data.objects.new(name, mesh_data)
    obj.location = location
    obj.rotation_euler = rotation
    collection.objects.link(obj)
    return obj


def create_dashed_rect(name_prefix, x_min, x_max, y_min, y_max, z, stripe_w, dash_len, gap_len, collection, material):
    # Create one shared dash mesh for horizontal and one for vertical? Simple direct boxes keep each editable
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


# ---------------------------------------------------------------------------
# 1. Factory Structure (80 x 50 x 12 m)
# ---------------------------------------------------------------------------

def build_factory_structure(col, mats):
    # 80x50m floor slab + exterior West apron (X = -50..-40)
    create_box("Floor_Slab_80x50", (80.0, 50.0, 0.25), (0.0, 0.0, -0.125), col, mats["floor_grey"])
    create_box("Exterior_West_Apron", (10.0, 20.0, 0.25), (-45.0, 0.0, -0.125), col, mats["floor_grey"])

    # Perimeter Walls (12m high; South wall low 1.5m for clear isometric/overview visibility, or full with high cams)
    wall_h = 12.0
    create_box("Wall_North", (80.6, 0.35, wall_h), (0.0, 25.175, wall_h * 0.5), col, mats["wall_light"])
    create_box("Wall_South_Low", (80.6, 0.35, 1.5), (0.0, -25.175, 0.75), col, mats["wall_light"])
    create_box("Wall_East", (0.35, 50.0, wall_h), (40.175, 0.0, wall_h * 0.5), col, mats["wall_light"])

    # West Wall with SEPARATE Vehicle Entrance (Y: -3..+3) and Pedestrian Entrance (Y: -6.0..-3.6)
    create_box("Wall_West_North", (0.35, 22.0, wall_h), (-40.175, 14.0, wall_h * 0.5), col, mats["wall_light"])
    create_box("Wall_West_South", (0.35, 18.0, wall_h), (-40.175, -16.0, wall_h * 0.5), col, mats["wall_light"])
    create_box("Wall_West_Header_Veh", (0.35, 6.4, 6.8), (-40.175, 0.0, 8.6), col, mats["wall_light"])
    create_box("Wall_West_Header_Ped", (0.35, 3.6, 8.2), (-40.175, -5.2, 7.9), col, mats["wall_light"])
    # Vehicle Gate Frame (6.0m wide) & Pedestrian Door Frame (2.4m wide)
    create_box("Gate_Vehicle_Header", (0.50, 6.2, 0.45), (-40.15, 0.0, 5.2), col, mats["safety_yellow"])
    create_box("Gate_Pedestrian_Header", (0.50, 2.6, 0.40), (-40.15, -4.2, 3.8), col, mats["walkway_green"])

    # Instanced Blue Perimeter Structural Pillars (every 10m along X, 12m tall)
    pillar_proto = create_box("Pillar_Blue_Proto", (0.55, 0.55, wall_h), (-40.0, 24.7, wall_h * 0.5), col, mats["col_blue"])
    for x in [-30.0, -20.0, -10.0, 0.0, 10.0, 20.0, 30.0, 39.7]:
        create_instance(f"Pillar_Blue_N_{x:.0f}", pillar_proto.data, (x, 24.7, wall_h * 0.5), col)
    for x in [-40.0, -30.0, -20.0, -10.0, 0.0, 10.0, 20.0, 30.0, 39.7]:
        create_instance(f"Pillar_Blue_S_{x:.0f}", pillar_proto.data, (x, -24.7, wall_h * 0.5), col)

    # Open-top White Steel Roof Trusses at Z = 11.6m (unobstructed top-view)
    for x in [-40.0, -30.0, -20.0, -10.0, 0.0, 10.0, 20.0, 30.0, 40.0]:
        create_box(f"Roof_Truss_NS_{x:.0f}", (0.32, 50.0, 0.45), (x, 0.0, 11.7), col, mats["truss_white"])
    for y in [-24.7, -12.5, 0.0, 12.5, 24.7]:
        create_box(f"Roof_Beam_EW_{y:.0f}", (80.0, 0.28, 0.35), (0.0, y, 11.4), col, mats["truss_white"])


# ---------------------------------------------------------------------------
# 2. Logistics (Central 6m Route + Forklift) & 3. Pedestrian Infrastructure (2.4m Green Walkways)
# ---------------------------------------------------------------------------

def build_logistics(col, mats):
    # Central 6.0m wide Logistics Route (Y: -3.0..+3.0, X: -46..+40)
    create_box("Logistics_Route_Main", (86.0, 6.0, 0.012), (-3.0, 0.0, 0.006), col, mats["logistics_asphalt"])
    create_box("Logistics_Border_N", (86.0, 0.16, 0.015), (-3.0, 2.92, 0.008), col, mats["safety_yellow"])
    create_box("Logistics_Border_S", (86.0, 0.16, 0.015), (-3.0, -2.92, 0.008), col, mats["safety_yellow"])
    # Center dashed line
    for x in range(-44, 40, 4):
        create_box(f"Logistics_CenterDash_{x}", (2.0, 0.14, 0.015), (x + 1.0, 0.0, 0.008), col, mats["stripe_white"])

    # Forklift blockout on logistics route (X=-12.0, Y=-0.8)
    fx, fy = -12.0, -0.8
    create_box("Forklift_Body", (2.0, 1.25, 1.05), (fx, fy, 0.70), col, mats["safety_yellow"])
    create_box("Forklift_ROPS", (1.2, 1.15, 1.25), (fx, fy, 1.85), col, mats["steel_dark"])
    create_box("Forklift_Mast", (0.20, 0.95, 2.4), (fx + 1.1, fy, 1.35), col, mats["steel_dark"])
    create_box("Forklift_Load", (1.1, 1.1, 0.9), (fx + 1.75, fy, 0.65), col, mats["crate_tan"])


def build_pedestrian_infrastructure(col, mats):
    z = 0.007
    # 2.4m wide Green Pedestrian Walkways on BOTH sides of the 6m Logistics Route
    create_box("Walkway_North_240cm", (86.0, 2.4, 0.014), (-3.0, 4.2, z), col, mats["walkway_green"])
    create_box("Walkway_South_240cm", (86.0, 2.4, 0.014), (-3.0, -4.2, z), col, mats["walkway_green"])
    # White edge stripes
    for sy in [3.05, 5.35, -3.05, -5.35]:
        create_box(f"Walkway_Stripe_{sy:.2f}", (86.0, 0.10, 0.016), (-3.0, sy, z + 0.001), col, mats["stripe_white"])
    # Cross-factory North-South pedestrian walkways (2.4m wide, 2mm below logistics route to avoid Z-fighting)
    create_box("Walkway_Cross_West", (2.4, 50.0, 0.010), (-38.0, 0.0, z - 0.003), col, mats["walkway_green"])
    create_box("Walkway_Cross_East", (2.4, 50.0, 0.010), (20.0, 0.0, z - 0.003), col, mats["walkway_green"])
    # Exterior Zebra Crosswalk at Pedestrian Entrance
    for idx, cy in enumerate([-5.0, -4.6, -4.2, -3.8, -3.4]):
        create_box(f"Ped_Entry_Crosswalk_{idx}", (2.4, 0.22, 0.016), (-42.5, cy, z + 0.001), col, mats["stripe_white"])


# ---------------------------------------------------------------------------
# 4. Continuous Truck Assembly Line + 5. Overhead Crane System
# ---------------------------------------------------------------------------

def build_truck_assembly_and_crane(col_assembly, col_crane, mats):
    lane_y = 14.5
    # Continuous Assembly Conveyor Track from one end to the other (X: -36..+36)
    create_box("Assembly_Conveyor_Track", (72.0, 3.0, 0.04), (0.0, lane_y, 0.02), col_assembly, mats["steel_dark"])
    create_box("Assembly_Track_Border_S", (72.0, 0.25, 0.045), (0.0, lane_y - 1.62, 0.022), col_assembly, mats["track_blue"])
    create_box("Assembly_Track_Border_N", (72.0, 0.25, 0.045), (0.0, lane_y + 1.62, 0.022), col_assembly, mats["track_blue"])

    # 5 Truck Blockout Units along the continuous line
    truck_configs = [
        ("Truck_01", -28.0, mats["cab_yellow"]),
        ("Truck_02", -14.0, mats["cab_orange"]),
        ("Truck_03", 0.0, mats["cab_white"]),
        ("Truck_04", 14.0, mats["cab_yellow"]),
        ("Truck_05", 28.0, mats["cab_orange"]),
    ]
    for tname, tx, cab_mat in truck_configs:
        create_box(f"{tname}_Chassis", (7.6, 2.2, 0.55), (tx - 1.0, lane_y, 1.05), col_assembly, mats["steel_dark"])
        create_box(f"{tname}_Cab", (2.5, 2.4, 2.45), (tx + 3.2, lane_y, 1.85), col_assembly, cab_mat)
        for wx in [tx - 3.6, tx - 2.0, tx + 3.2]:
            for wy in [lane_y - 1.05, lane_y + 1.05]:
                create_cylinder(f"{tname}_Wheel_{wx:.0f}_{wy:.0f}", 0.52, 0.36, (wx, wy, 0.52), col_assembly, mats["tire_black"], 12, (math.radians(90), 0, 0))

    # Overhead Crane System: TWO parallel rows of pillars on either side (Y=10.5 and Y=18.5)
    crane_pillar_xs = [-36.0, -24.0, -12.0, 0.0, 12.0, 24.0, 36.0]
    crane_h = 9.5
    cp_proto = create_box("Crane_Pillar_Proto", (0.50, 0.50, crane_h), (-36.0, 10.5, crane_h * 0.5), col_crane, mats["col_blue"])
    create_instance("Crane_Pillar_N_-36", cp_proto.data, (-36.0, 18.5, crane_h * 0.5), col_crane)
    for x in crane_pillar_xs[1:]:
        create_instance(f"Crane_Pillar_S_{x:.0f}", cp_proto.data, (x, 10.5, crane_h * 0.5), col_crane)
        create_instance(f"Crane_Pillar_N_{x:.0f}", cp_proto.data, (x, 18.5, crane_h * 0.5), col_crane)

    # Overhead Crane Runway Beams aligned with assembly line
    create_box("Crane_Runway_S", (74.0, 0.45, 0.65), (0.0, 10.5, crane_h + 0.32), col_crane, mats["safety_yellow"])
    create_box("Crane_Runway_N", (74.0, 0.45, 0.65), (0.0, 18.5, crane_h + 0.32), col_crane, mats["safety_yellow"])
    # Bridge Crane Girder + Hoist spanning across assembly line
    create_box("Crane_Bridge_Girder", (0.85, 8.6, 0.70), (-6.0, lane_y, crane_h + 0.90), col_crane, mats["safety_yellow"])
    create_box("Crane_Hoist_Trolley", (1.2, 1.1, 0.65), (-6.0, lane_y, crane_h + 0.25), col_crane, mats["safety_red"])
    create_cylinder("Crane_Hoist_Cable", 0.04, 3.8, (-6.0, lane_y, crane_h - 1.9), col_crane, mats["steel_dark"], 10)
    create_box("Crane_Suspended_Load", (1.8, 1.2, 0.65), (-6.0, lane_y, crane_h - 4.0), col_crane, mats["safety_orange"])


# ---------------------------------------------------------------------------
# 6. Supporting Workstations (Connected along Assembly Line)
# ---------------------------------------------------------------------------

def build_supporting_workstations(col, mats):
    # Connected directly between North Walkway (Y=5.4) and Assembly Crane Pillars (Y=10.5)
    # Welding Workstation
    create_box("Workstation_Welding_Pad", (4.5, 3.2, 0.04), (-26.0, 7.8, 0.02), col, mats["safety_red"])
    create_box("Workstation_Welding_Table", (1.8, 1.1, 0.90), (-26.0, 7.8, 0.45), col, mats["steel_dark"])
    create_box("Workstation_Welding_Screen", (3.6, 0.12, 2.2), (-26.0, 9.3, 1.10), col, mats["safety_red"])

    # Storage Racks (2 racks)
    for rx in [-14.0, 10.0]:
        create_box(f"Storage_Rack_{rx:.0f}", (4.2, 1.6, 2.6), (rx, 7.8, 1.3), col, mats["equip_blue"])
        create_box(f"Storage_Pallet_{rx:.0f}", (1.4, 1.3, 0.9), (rx - 1.0, 7.8, 0.8), col, mats["crate_tan"])

    # Workbenches & Electrical Panel
    create_box("Workbench_Assembly_01", (3.2, 1.2, 0.95), (-4.0, 7.8, 0.475), col, mats["equip_blue"])
    create_box("Electrical_Panel_01", (1.4, 0.9, 2.1), (1.0, 7.8, 1.05), col, mats["panel_grey"])
    create_box("Tool_Trolley_Assembly", (2.2, 1.2, 1.0), (26.0, 7.8, 0.50), col, mats["equip_blue"])


# ---------------------------------------------------------------------------
# 7. Pressing Machine, Chemical Handling (Immediately Beside Press), LOTO, MSRA, PTW
# ---------------------------------------------------------------------------

def build_press_and_chemical(col_press, col_chem, col_loto, col_msra, mats):
    # Pressing Machine integrated on South side (X=+11.5, Y=-14.0, facing North +Y)
    px, py = 11.5, -14.0
    create_box("Press_Zone_Border", (8.0, 8.0, 0.02), (px, py, 0.01), col_press, mats["panel_grey"])
    create_box("Press_Base", (4.6, 3.8, 0.90), (px, py, 0.45), col_press, mats["press_white"])
    create_box("Press_Pillar_L", (0.75, 3.2, 4.4), (px - 1.8, py, 3.10), col_press, mats["press_white"])
    create_box("Press_Pillar_R", (0.75, 3.2, 4.4), (px + 1.8, py, 3.10), col_press, mats["press_white"])
    create_box("Press_Crown_Yellow", (4.8, 3.8, 1.20), (px, py, 5.90), col_press, mats["safety_yellow"])
    create_cylinder("Press_Hydraulic_Ram", 0.45, 2.4, (px, py, 3.9), col_press, mats["press_ram"], 16)
    create_box("Press_Fixed_Guard", (3.0, 0.14, 1.9), (px, py + 1.75, 2.2), col_press, mats["safety_yellow"])
    create_box("Press_TwoHand_Stand", (1.6, 0.85, 1.05), (px, py + 2.7, 0.525), col_press, mats["steel_dark"])
    create_cylinder("Press_Btn_L", 0.11, 0.08, (px - 0.4, py + 2.7, 1.08), col_press, mats["button_green"], 12)
    create_cylinder("Press_Btn_R", 0.11, 0.08, (px + 0.4, py + 2.7, 1.08), col_press, mats["button_green"], 12)

    # Chemical Trolley IMMEDIATELY BESIDE Pressing Machine (X=+4.5, Y=-14.0, ~3.5m clear separation)
    cx, cy = 4.5, -14.0
    create_box("Chemical_Zone_Pad", (3.8, 4.2, 0.02), (cx, cy, 0.01), col_chem, mats["safety_yellow"])
    create_box("Chemical_Trolley_Body", (2.4, 1.5, 0.90), (cx, cy, 0.45), col_chem, mats["equip_blue"])
    create_box("Chemical_Container_Main", (0.90, 0.80, 0.95), (cx - 0.4, cy, 1.38), col_chem, mats["cab_white"])
    create_cylinder("Chemical_Drum_Aux", 0.35, 0.90, (cx + 0.6, cy, 1.35), col_chem, mats["col_blue"], 14)

    # LOTO Station beside Press
    create_box("LOTO_Disconnect_Panel", (0.50, 0.90, 1.9), (px - 2.6, py, 0.95), col_loto, mats["safety_red"])
    # MSRA Extension beside Press
    create_dashed_rect("MSRA_Zone", 15.8, 18.8, -18.0, -10.0, 0.02, 0.14, 0.55, 0.35, col_msra, mats["msra_blue"])


def build_permit_to_work(col, mats):
    # Integrated South-East PTW Bays (Hot Work, Lifting, Height)
    for name, bx, mat_prop in [
        ("PTW_HotWork", 24.5, mats["safety_red"]),
        ("PTW_Lifting", 30.0, mats["safety_yellow"]),
        ("PTW_Height", 35.5, mats["equip_blue"]),
    ]:
        create_box(f"{name}_Pad", (4.4, 6.0, 0.03), (bx, -14.0, 0.015), col, mats["panel_grey"])
        create_box(f"{name}_Structure", (2.0, 1.6, 2.2), (bx, -14.0, 1.10), col, mat_prop)


# ---------------------------------------------------------------------------
# 8. Hazard Objects, Corrected Safety Conditions, & Characters
# ---------------------------------------------------------------------------

def build_hazards_and_safety(col_haz, col_safe, mats):
    # Toggleable Hazard Markers (Phase 3 blockout placeholders at key locations)
    hazards = [
        ("Hazard_Forklift_Path", (-10.0, -0.8, 0.05)),
        ("Hazard_Welding_Sparks", (-26.0, 7.8, 1.10)),
        ("Hazard_Suspended_Load", (-6.0, 14.5, 3.0)),
        ("Hazard_Exposed_Wiring", (-1.5, 6.2, 0.12)),
        ("Hazard_Open_Chem", (4.1, -14.0, 1.95)),
    ]
    for hname, hloc in hazards:
        create_box(hname, (0.55, 0.55, 0.55), hloc, col_haz, mats["hazard_glow"])

    # Corrected Safety Conditions (toggleable)
    create_box("Corrected_Cable_Cover", (4.0, 0.35, 0.08), (-1.5, 6.2, 0.04), col_safe, mats["safety_yellow"])
    create_box("Corrected_Chem_Label", (0.40, 0.05, 0.40), (4.1, -13.58, 1.40), col_safe, mats["safety_red"])


def build_characters(col, mats):
    # Briefing / Discussion Area (South-West: X=-20..-14, Y=-11.0)
    for cname, cx, cy, mat, cz in [
        ("Char_Meister", -20.0, -11.0, mats["char_meister"], 0.0),
        ("Char_Torq", -17.5, -11.0, mats["char_torq"], 0.0),
        ("Char_Aura", -15.0, -11.0, mats["char_aura"], 1.15),
    ]:
        if "Aura" in cname:
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.40, location=(cx, cy, cz))
            obj = bpy.context.active_object
            obj.name = cname
            obj.data.materials.append(mat)
            link_to_collection(obj, col)
        else:
            create_cylinder(f"{cname}_Body", 0.28, 1.35, (cx, cy, 0.675), col, mat, 14)
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.20, location=(cx, cy, 1.58))
            head = bpy.context.active_object
            head.name = f"{cname}_Head"
            head.data.materials.append(mat)
            link_to_collection(head, col)


# ---------------------------------------------------------------------------
# 9. Lighting & 12 Mandatory Cameras (Section 14)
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

    def add_cam(name, loc, target, lens=24.0, ortho_scale=None):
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

    add_cam("01_Master_Top_View", (0.0, 0.0, 55.0), None, ortho_scale=96.0)
    add_cam("02_Master_Isometric_View", (-48.0, -44.0, 34.0), (0.0, 0.0, 1.5), lens=26.0)
    add_cam("03_Factory_Entrance", (-46.5, -2.0, 2.2), (-15.0, -1.0, 1.8), lens=22.0)
    add_cam("04_Truck_Assembly_Line", (-35.0, 8.5, 3.6), (10.0, 14.5, 2.0), lens=24.0)
    add_cam("05_Central_Logistics_Route", (-36.0, 0.0, 2.6), (20.0, 0.0, 1.5), lens=24.0)
    add_cam("06_Pedestrian_Walkways", (-36.0, -4.2, 2.2), (20.0, -4.2, 1.4), lens=24.0)
    add_cam("07_Overhead_Crane", (-24.0, 5.5, 6.5), (-4.0, 14.5, 7.5), lens=24.0)
    add_cam("08_Pressing_Machine_Area", (6.5, -4.0, 2.8), (11.5, -14.0, 2.6), lens=26.0)
    add_cam("09_Chemical_Trolley_Area", (1.5, -6.5, 2.2), (6.5, -14.0, 1.4), lens=26.0)
    add_cam("10_Hazard_Placement", (-18.0, -6.0, 5.5), (-6.0, 8.0, 1.5), lens=22.0)
    add_cam("11_Character_Placement", (-17.5, -18.5, 2.0), (-17.5, -11.0, 1.2), lens=30.0)
    add_cam("12_Factory_Overview", (46.0, -38.0, 28.0), (-2.0, 0.0, 1.5), lens=24.0)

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

    # All 16 Section 8 Collections
    col_struct = get_or_create_collection("Factory structure")
    col_assembly = get_or_create_collection("Truck assembly")
    col_logistics = get_or_create_collection("Logistics")
    col_ped = get_or_create_collection("Pedestrian infrastructure")
    col_crane = get_or_create_collection("Overhead crane")
    col_press = get_or_create_collection("Pressing machine")
    col_chem = get_or_create_collection("Chemical handling")
    col_support = get_or_create_collection("Supporting workstations")
    col_haz = get_or_create_collection("Hazard objects")
    col_safe = get_or_create_collection("Corrected safety conditions")
    col_loto = get_or_create_collection("LOTO")
    col_msra = get_or_create_collection("MSRA")
    col_ptw = get_or_create_collection("Permit-to-work")
    col_chars = get_or_create_collection("Characters")
    col_cams = get_or_create_collection("Cameras")
    col_lights = get_or_create_collection("Lighting")

    build_factory_structure(col_struct, mats)
    build_logistics(col_logistics, mats)
    build_pedestrian_infrastructure(col_ped, mats)
    build_truck_assembly_and_crane(col_assembly, col_crane, mats)
    build_supporting_workstations(col_support, mats)
    build_press_and_chemical(col_press, col_chem, col_loto, col_msra, mats)
    build_permit_to_work(col_ptw, mats)
    build_hazards_and_safety(col_haz, col_safe, mats)
    build_characters(col_chars, mats)
    build_lighting(col_lights, mats)
    cams = build_cameras(col_cams)

    configure_render(scene)
    scene.camera = cams["02_Master_Isometric_View"]
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH)
    print(f"Saved Master Factory Blockout: {BLEND_PATH}")

    for cam_name, cam_obj in cams.items():
        scene.camera = cam_obj
        scene.render.filepath = os.path.join(PREVIEW_DIR, f"{cam_name}.png")
        bpy.ops.render.render(write_still=True)

    scene.camera = cams["02_Master_Isometric_View"]
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH)
    print("All 12 mandatory v001 previews rendered successfully.")


if __name__ == "__main__":
    main()
