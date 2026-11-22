# Blender props for ECHO — 1980s classroom desk, Miami High 1989 (Nov 22, 2026)
#
# What this is: a Blender Python (bpy) script Hunter runs locally in
# Blender on his own computer. It builds a 1980s classroom desk with
# an attached chair — the Miami High 1989 classroom prop the free
# asset sites do not cover in this exact form (SchoolDesk_01 is the
# bare desk; this one has the chair, the book tray, and the scuffed
# 1980s silhouette) — and exports it as an FBX for Unreal.
#
# Run it headless (no Blender window needed):
#   blender --background --python classroom_desk_1989.py
#
# Output (default): Content/ECHO/Imported/Blender/classroom_desk_1989.fbx
# relative to the ECHO project folder. Override with an env var:
#   ECHO_BLENDER_OUT="C:/path/to/out" blender --background --python classroom_desk_1989.py
#
# Units: built in metres (Blender native). The FBX export uses
# global_scale=100 so 1 m becomes 100 cm in Unreal. If the desk lands
# 100x too big or too small on first import, the fix is the FBX
# import Uniform Scale in Unreal — the geometry itself is in metres.
#
# NOT tested in Blender on this VM: no Blender is installed here, so
# these scripts are syntax-checked only. Run one, import the FBX,
# and check the scale before running the rest.
#
# The desk top is 0.60 m wide x 0.45 m deep at 0.75 m high, with a
# modesty panel, a book tray under the top, and two leg panels. The
# chair sits behind it (front facing +Y): seat 0.40 m square at
# 0.45 m high, backrest, four legs. Origin: floor centre under the
# desk top.
import os

import bpy


OUT_DIR = os.environ.get(
    "ECHO_BLENDER_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "..", "Content", "ECHO", "Imported", "Blender"))
OUT_PATH = os.path.join(OUT_DIR, "classroom_desk_1989.fbx")

DESK_TOP_Z = 0.75
DESK_W = 0.60
DESK_D = 0.45
CHAIR_Y = -0.45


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


def build():
    # Desk top + modesty panel + book tray + leg panels.
    box("DeskTop", (0.0, 0.0, DESK_TOP_Z),
        (DESK_W, DESK_D, 0.04), bevel=0.005)
    box("DeskModesty", (0.0, DESK_D / 2.0 - 0.02, DESK_TOP_Z - 0.28),
        (DESK_W - 0.06, 0.02, 0.52), bevel=0.0)
    box("DeskBookTray", (0.0, 0.0, DESK_TOP_Z - 0.14),
        (DESK_W - 0.08, DESK_D - 0.08, 0.02), bevel=0.0)
    for sx in (-1, 1):
        box("DeskLeg", (sx * (DESK_W / 2.0 - 0.03), 0.0, DESK_TOP_Z / 2.0),
            (0.04, DESK_D - 0.06, DESK_TOP_Z), bevel=0.0)
        # Foot rail between the leg panels, front to back.
        box("DeskFootRail", (sx * (DESK_W / 2.0 - 0.03), 0.0, 0.10),
            (0.03, DESK_D - 0.06, 0.03), bevel=0.0)
    # Chair: seat, backrest, four legs.
    box("ChairSeat", (0.0, CHAIR_Y, 0.45), (0.40, 0.40, 0.04), bevel=0.005)
    box("ChairBack", (0.0, CHAIR_Y - 0.19, 0.72), (0.38, 0.04, 0.50),
        bevel=0.005)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box("ChairLeg", (sx * 0.17, CHAIR_Y + sy * 0.17, 0.225),
                (0.035, 0.035, 0.45), bevel=0.0)


def main():
    clear_scene()
    build()
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=OUT_PATH, global_scale=100.0, apply_unit_scale=True,
        use_selection=False, object_types={"MESH"},
        use_mesh_modifiers=True, axis_forward="-Z", axis_up="Y")
    print("DONE classroom_desk_1989 -> %s" % OUT_PATH)


if __name__ == "__main__":
    main()
