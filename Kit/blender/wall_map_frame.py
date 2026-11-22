# Blender props for ECHO — Rivers office wall-map frame (Nov 22, 2026)
#
# What this is: a Blender Python (bpy) script Hunter runs locally in
# Blender on his own computer. It builds the wall map in Rivers's
# office — the big framed map Josh reads in Timeline Sight in the
# Rivers interludes (RV1B.2, RV5B.2, RV6B.2, RV7B.2) — and exports
# it as an FBX for Unreal.
#
# Run it headless (no Blender window needed):
#   blender --background --python wall_map_frame.py
#
# Output (default): Content/ECHO/Imported/Blender/wall_map_frame.fbx
# relative to the ECHO project folder. Override with an env var:
#   ECHO_BLENDER_OUT="C:/path/to/out" blender --background --python wall_map_frame.py
#
# Units: built in metres (Blender native). The FBX export uses
# global_scale=100 so 1 m becomes 100 cm in Unreal. If the frame lands
# 100x too big or too small on first import, the fix is the FBX
# import Uniform Scale in Unreal — the geometry itself is in metres.
#
# NOT tested in Blender on this VM: no Blender is installed here, so
# these scripts are syntax-checked only. Run one, import the FBX,
# and check the scale before running the rest.
#
# The frame is 2.40 m wide x 1.60 m tall: a back board, four frame
# rails, a map panel proud of the board, eight pins (small spheres)
# marking the Squad's posts, and a legend plate at the lower right.
# Origin: centre of the frame, wall plane at z = 0, front facing +Z
# (mount it on the office wall with the front facing into the room).
import os

import bpy


OUT_DIR = os.environ.get(
    "ECHO_BLENDER_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "..", "Content", "ECHO", "Imported", "Blender"))
OUT_PATH = os.path.join(OUT_DIR, "wall_map_frame.fbx")

MAP_W = 2.40
MAP_H = 1.60
RAIL = 0.08

# Pin positions (x, y) on the map face, metres from the frame centre.
# They mark the Squad's posts: Riverside, Downtown, Harbor, Campus,
# FAR barn, Trial 2 tenement, Trial 5 courthouse, Miami High.
PINS = [(-0.85, 0.45), (-0.30, 0.55), (0.45, 0.50), (0.85, 0.30),
        (-0.60, -0.35), (0.10, -0.45), (0.70, -0.55), (-0.05, 0.05)]


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for coll in (bpy.data.meshes, bpy.data.curves, bpy.data.cameras,
                 bpy.data.lights):
        for block in list(coll):
            coll.remove(block)


def box(name, loc, dims, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    obj = bpy.context.active_object
    obj.name = name
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel > 0.0:
        mod = obj.modifiers.new(name="Bevel", type="BEVEL")
        mod.width = bevel
        mod.segments = 2
    return obj


def sphere(name, loc, radius):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, radius=radius)
    obj = bpy.context.active_object
    obj.name = name
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj


def build():
    # Back board, then the four frame rails around it.
    box("MapBack", (0.0, 0.0, -0.015), (MAP_W, MAP_H, 0.03), bevel=0.0)
    box("MapRailTop", (0.0, MAP_H / 2.0 - RAIL / 2.0, 0.01),
        (MAP_W, RAIL, 0.05), bevel=0.005)
    box("MapRailBottom", (0.0, -MAP_H / 2.0 + RAIL / 2.0, 0.01),
        (MAP_W, RAIL, 0.05), bevel=0.005)
    box("MapRailLeft", (-MAP_W / 2.0 + RAIL / 2.0, 0.0, 0.01),
        (RAIL, MAP_H - 2 * RAIL, 0.05), bevel=0.005)
    box("MapRailRight", (MAP_W / 2.0 - RAIL / 2.0, 0.0, 0.01),
        (RAIL, MAP_H - 2 * RAIL, 0.05), bevel=0.005)
    # Map panel, proud of the back board, inside the rails.
    box("MapPanel", (0.0, 0.0, 0.005),
        (MAP_W - 2 * RAIL, MAP_H - 2 * RAIL, 0.02), bevel=0.0)
    # Pins: small spheres on the map face.
    for i, (px, py) in enumerate(PINS):
        sphere("MapPin_%02d" % (i + 1), (px, py, 0.035), 0.02)
    # Legend plate, lower right, inside the rails.
    box("MapLegend", (MAP_W / 2.0 - RAIL - 0.22,
                      -MAP_H / 2.0 + RAIL + 0.12, 0.02),
        (0.36, 0.16, 0.01), bevel=0.0)


def main():
    clear_scene()
    build()
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=OUT_PATH, global_scale=100.0, apply_unit_scale=True,
        use_selection=False, object_types={"MESH"},
        use_mesh_modifiers=True, axis_forward="-Z", axis_up="Y")
    print("DONE wall_map_frame -> %s" % OUT_PATH)


if __name__ == "__main__":
    main()
