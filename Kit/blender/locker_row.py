# Blender props for ECHO — Miami High locker row (Nov 22, 2026)
#
# What this is: a Blender Python (bpy) script Hunter runs locally in
# Blender on his own computer. It builds a row of six 1980s school
# lockers — the Miami High 1989 hallway prop the free asset sites do
# not cover — and exports it as an FBX for Unreal.
#
# Run it headless (no Blender window needed):
#   blender --background --python locker_row.py
#
# Output (default): Content/ECHO/Imported/Blender/locker_row.fbx
# relative to the ECHO project folder. Override with an env var:
#   ECHO_BLENDER_OUT="C:/path/to/out" blender --background --python locker_row.py
#
# Units: built in metres (Blender native). The FBX export uses
# global_scale=100 so 1 m becomes 100 cm in Unreal. If the row lands
# 100x too big or too small on first import, the fix is the FBX
# import Uniform Scale in Unreal — the geometry itself is in metres.
#
# NOT tested in Blender on this VM: no Blender is installed here, so
# these scripts are syntax-checked only. Run one, import the FBX,
# and check the scale before running the rest.
#
# The locker row is 6 lockers, each 0.40 m wide x 0.50 m deep x 1.80 m
# tall, on a shared plinth. Each door is a proud slab with three vent
# slits and a small handle. Origin: floor centre of the row, front
# facing +Y (Unreal forward after import is -X; rotate the actor
# 90 degrees on Z in the editor if the doors face the wrong way).
import os

import bpy


OUT_DIR = os.environ.get(
    "ECHO_BLENDER_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "..", "Content", "ECHO", "Imported", "Blender"))
OUT_PATH = os.path.join(OUT_DIR, "locker_row.fbx")

LOCKERS = 6
LOCKER_W = 0.40
LOCKER_D = 0.50
LOCKER_H = 1.80
PLINTH_H = 0.06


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


def cylinder(name, loc, radius, depth, rotation=(0.0, 0.0, 0.0)):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, rotation=rotation,
                                        radius=radius, depth=depth)
    obj = bpy.context.active_object
    obj.name = name
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj


def build():
    total_w = LOCKERS * LOCKER_W
    x0 = -total_w / 2.0
    # Shared plinth and top rail.
    box("LockerPlinth", (0.0, 0.0, PLINTH_H / 2.0),
        (total_w, LOCKER_D, PLINTH_H), bevel=0.005)
    box("LockerTopRail", (0.0, 0.0, PLINTH_H + LOCKER_H + 0.03),
        (total_w, LOCKER_D, 0.06), bevel=0.005)
    # Carcass: one back + two sides, doors carry the detail.
    box("LockerBack", (0.0, -LOCKER_D / 2.0 + 0.01,
                       PLINTH_H + LOCKER_H / 2.0),
        (total_w, 0.02, LOCKER_H), bevel=0.0)
    for i in range(LOCKERS):
        cx = x0 + LOCKER_W * (i + 0.5)
        # Door slab, proud of the carcass front.
        box("LockerDoor_%02d" % (i + 1),
            (cx, LOCKER_D / 2.0 + 0.005, PLINTH_H + LOCKER_H / 2.0),
            (LOCKER_W - 0.02, 0.02, LOCKER_H - 0.02), bevel=0.004)
        # Three vent slits near the top of the door.
        for v in range(3):
            box("LockerVent_%02d_%d" % (i + 1, v + 1),
                (cx, LOCKER_D / 2.0 + 0.018,
                 PLINTH_H + LOCKER_H - 0.18 - v * 0.05),
                (0.22, 0.006, 0.02), bevel=0.0)
        # Handle: small horizontal cylinder, right side of the door.
        cylinder("LockerHandle_%02d" % (i + 1),
                 (cx + LOCKER_W / 2.0 - 0.07, LOCKER_D / 2.0 + 0.03,
                  PLINTH_H + LOCKER_H / 2.0),
                 0.015, 0.09, rotation=(0.0, 1.5708, 0.0))
        # Number plate: small raised box above the handle.
        box("LockerPlate_%02d" % (i + 1),
            (cx + LOCKER_W / 2.0 - 0.07, LOCKER_D / 2.0 + 0.018,
             PLINTH_H + LOCKER_H / 2.0 + 0.12),
            (0.06, 0.006, 0.09), bevel=0.0)


def main():
    clear_scene()
    build()
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=OUT_PATH, global_scale=100.0, apply_unit_scale=True,
        use_selection=False, object_types={"MESH"},
        use_mesh_modifiers=True, axis_forward="-Z", axis_up="Y")
    print("DONE locker_row -> %s" % OUT_PATH)


if __name__ == "__main__":
    main()
