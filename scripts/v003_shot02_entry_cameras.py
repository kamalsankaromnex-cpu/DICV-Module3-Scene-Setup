"""
DICV Module 3 - V003 Slide 02 Shot 01: Shopfloor Entry Camera Reference Previews
Blender 4.5 Python (bpy) script.

Uses the existing V003 master factory layout (DICV_M3_Master_Reference_v003.blend),
maintains identical factory geometry, character positions, walkway alignment, and
equipment placement across all 4 camera variations:
1. Wide shot - rear view, full characters, entrance and factory depth
2. Medium-wide shot - rear three-quarter view, all three characters visible
3. Mid shot - side three-quarter view, characters entering the shopfloor
4. Reverse wide shot - camera inside the factory facing the entrance
Plus a top-view camera placement diagram and combined contact sheet.
"""

import math
import os
import bpy
from mathutils import Vector

REPO_ROOT = r"d:\Development\Projects\DICV-Module3-Scene-Setup"
V3_BLEND = os.path.join(REPO_ROOT, "blender", "master", "DICV_M3_Master_Reference_v003.blend")
OUT_DIR = os.path.join(REPO_ROOT, "renders", "previews", "v003", "shots", "shot_02_shopfloor_entry")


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


def create_box(name, size, loc, col, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat:
        obj.data.materials.append(mat)
    link_to_collection(obj, col)
    return obj


def create_cylinder(name, r, d, loc, col, mat, verts=14, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    if mat:
        obj.data.materials.append(mat)
    link_to_collection(obj, col)
    return obj


def create_char_marker(name, x, y, z, yaw_deg, height, col, mat):
    yaw = math.radians(yaw_deg)
    dx, dy = math.cos(yaw), math.sin(yaw)
    create_cylinder(f"{name}_Base", 0.36, 0.03, (x, y, z + 0.015), col, mat, 18)
    create_box(f"{name}_Arrow", (0.40, 0.11, 0.035), (x + dx * 0.34, y + dy * 0.34, z + 0.02), col, mat, (0, 0, yaw))
    create_cylinder(f"{name}_Body", 0.22, height * 0.78, (x, y, z + height * 0.39), col, mat, 14)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.17, location=(x, y, z + height * 0.88))
    h = bpy.context.active_object
    h.name = f"{name}_Head"
    h.data.materials.append(mat)
    link_to_collection(h, col)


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
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.wm.open_mainfile(filepath=V3_BLEND)
    scene = bpy.context.scene

    # Keep original V003 Press markers hidden/separate; add Shot 02 entry markers in own collection
    if "V3_CHAR_Markers" in bpy.data.collections:
        bpy.data.collections["V3_CHAR_Markers"].hide_render = True
    if "V3_STATE_LOTO" in bpy.data.collections:
        bpy.data.collections["V3_STATE_LOTO"].hide_render = True
    if "V3_STATE_MSRA" in bpy.data.collections:
        bpy.data.collections["V3_STATE_MSRA"].hide_render = True

    col_env = bpy.data.collections["V3_ENV_Factory_Shell"]
    col_entry = get_or_create_collection("V3_SHOT02_Entry_Setup")
    col_cam_viz = get_or_create_collection("V3_SHOT02_CamViz")

    # Open West Wall doorway cleanly (Pedestrian Y=-5.6..-3.0, Vehicle Y=-3.0..+3.0) + exterior apron
    if "Wall_West" in bpy.data.objects:
        bpy.data.objects["Wall_West"].hide_render = True
        bpy.data.objects["Wall_West"].hide_viewport = True

    mat_wall = bpy.data.materials.get("V3_Wall_Grey")
    mat_floor = bpy.data.materials.get("V3_Floor_Grey")
    mat_dark = bpy.data.materials.get("V3_Press_Dark")
    mat_yellow = bpy.data.materials.get("V3_Safety_Yellow")
    mat_green = bpy.data.materials.get("V3_Walkway_Green")
    mat_white = bpy.data.materials.get("V3_White")

    create_box("Entry_West_Apron", (12.0, 22.0, 0.25), (-46.0, 0.0, -0.125), col_entry, mat_floor)
    create_box("Entry_Walkway_Ext", (12.0, 2.4, 0.014), (-46.0, -4.2, 0.007), col_entry, mat_green)
    for idx, cy in enumerate([-5.0, -4.6, -4.2, -3.8, -3.4]):
        create_box(f"Entry_Crosswalk_{idx}", (2.2, 0.20, 0.016), (-42.2, cy, 0.009), col_entry, mat_white)

    create_box("Wall_West_N", (0.35, 22.0, 12.0), (-40.175, 14.0, 6.0), col_entry, mat_wall)
    create_box("Wall_West_S", (0.35, 19.4, 12.0), (-40.175, -15.3, 6.0), col_entry, mat_wall)
    create_box("Wall_West_Header", (0.35, 9.0, 6.4), (-40.175, -1.3, 8.8), col_entry, mat_wall)
    create_box("Entry_Gate_Veh_Header", (0.48, 6.2, 0.45), (-40.15, 0.0, 5.55), col_entry, mat_yellow)
    create_box("Entry_Gate_Ped_Header", (0.48, 2.7, 0.40), (-40.15, -4.3, 4.2), col_entry, mat_green)
    create_box("Entry_Gate_Divider", (0.45, 0.28, 5.6), (-40.15, -3.05, 2.8), col_entry, mat_dark)
    create_box("Entry_Gate_PedPost_S", (0.45, 0.28, 4.3), (-40.15, -5.6, 2.15), col_entry, mat_dark)

    # Characters inside South Green Walkway (Y = -5.4..-3.0), facing +X (yaw = 0)
    # Meister on left (Y = -3.45), Aura hovering center (Y = -4.20, Z = 0.70), Torq on right (Y = -4.95)
    mat_m = bpy.data.materials.get("V3_Marker_Meister")
    mat_t = bpy.data.materials.get("V3_Marker_Torq")
    mat_a = bpy.data.materials.get("V3_Marker_Aura")
    create_char_marker("S02_Meister", -39.2, -3.45, 0.0, 0, 1.78, col_entry, mat_m)
    create_char_marker("S02_Aura", -38.4, -4.20, 0.70, 0, 0.85, col_entry, mat_a)
    create_char_marker("S02_Torq", -39.2, -4.95, 0.0, 0, 1.62, col_entry, mat_t)

    # 4 Required Camera Variations (16:9, 1920x1080)
    cam_specs = [
        ("01_Wide_Rear_View", (-45.5, -4.2, 2.1), (-12.0, -3.4, 1.5), 24.0, (0.95, 0.20, 0.20)),
        ("02_Medium_Wide_Rear_ThreeQuarter", (-43.5, -5.2, 1.95), (-35.0, -3.8, 1.25), 24.0, (0.15, 0.65, 0.95)),
        ("03_Mid_Side_ThreeQuarter", (-35.2, -8.5, 1.75), (-39.0, -4.2, 1.15), 32.0, (0.95, 0.75, 0.10)),
        ("04_Reverse_Wide_Inside_Facing_Entrance", (-30.5, -2.6, 2.1), (-40.5, -4.3, 1.4), 24.0, (0.70, 0.20, 0.95)),
    ]

    cams = {}
    for cname, loc, tgt, lens, viz_col in cam_specs:
        cams[cname] = add_cam(cname, loc, tgt, lens, col_entry)
        # Camera marker + sightline bar for the top-view diagram
        m_viz = make_flat_material(f"CamViz_{cname}", viz_col, emission=0.8)
        create_box(f"Viz_{cname}_CamBox", (0.65, 0.65, 0.65), (loc[0], loc[1], 0.35), col_cam_viz, m_viz)
        vec = Vector((tgt[0] - loc[0], tgt[1] - loc[1], 0.0))
        length = min(vec.length, 6.0)
        ang = math.atan2(vec.y, vec.x)
        mid = (loc[0] + math.cos(ang) * length * 0.5, loc[1] + math.sin(ang) * length * 0.5, 0.20)
        create_box(f"Viz_{cname}_Ray", (length, 0.14, 0.10), mid, col_cam_viz, m_viz, (0, 0, ang))

    cam_top = add_cam("05_TopView_Camera_Placement", (-38.5, -4.2, 26.0), None, 35.0, col_entry, ortho_scale=28.0)

    # Render 4 variations WITHOUT camera viz markers
    col_cam_viz.hide_render = True
    for cname in ["01_Wide_Rear_View", "02_Medium_Wide_Rear_ThreeQuarter", "03_Mid_Side_ThreeQuarter", "04_Reverse_Wide_Inside_Facing_Entrance"]:
        scene.camera = cams[cname]
        scene.render.filepath = os.path.join(OUT_DIR, f"{cname}.png")
        bpy.ops.render.render(write_still=True)

    # Render Top-View Camera Placement Diagram WITH camera viz markers
    col_cam_viz.hide_render = False
    scene.camera = cam_top
    scene.render.filepath = os.path.join(OUT_DIR, "05_TopView_Camera_Placement.png")
    bpy.ops.render.render(write_still=True)

    print("Shot 02 Shopfloor Entry: 4 camera views + top-view diagram rendered successfully.")


if __name__ == "__main__":
    main()
