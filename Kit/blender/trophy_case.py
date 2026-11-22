# Blender props for ECHO — Miami High 1989 trophy case (Nov 22, 2026)
#
# What this is: a Blender Python (bpy) script Hunter runs locally in
# Blender on his own computer. It builds the Miami High 1989 hallway
# trophy case — a glass-front display cabinet with three shelves of
# trophies — and exports it as an FBX for Unreal.
#
# Run it headless (no Blender window needed):
#   blender --background --python trophy_case.py
#
# Output (default): Content/ECHO/Imported/Blender/trophy_case.fbx
# relative to the ECHO project folder. Override with an env var:
#   ECHO_BLENDER_OUT="C:/path/to/out" blender --background --python trophy_case.py
#
# Units: built in metres (Blender native). The FBX export uses
# global_scale=100 so 1 m becomes 100 cm in Unreal. If the case lands
# 100x too big or too small on first import, the fix is the FBX
# import Uniform Scale in Unreal — the geometry itself is in metres.
#
# NOT tested in Blender on this VM: no Blender is installed here, so
# these scripts are syntax-checked only. Run one, import the FBX,
# and check the scale before running the rest.
#
# The case is 1.80 m wide x 0.50 m deep x 2.00 m tall: plinth, wood
# frame (two sides, top, back panel), a glass front slab, three
# shelves, and nine trophies (cup + stem + base). The glass is a
# plain slab — assign the glass material in Unreal
# (MI_Glass_Frosted is the catalogue key for it). Origin: floor
# centre of the case, front facing +Y (Unreal forward after import
# is -X; rotate the actor 90 degrees on Z in the editor if the glass
# faces the wrong way).
import os

import bpy


OUT_DIR = os.environ.get(
    "ECHO_BLENDER_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "..", "Content", "ECHO", "Imported", "Blender"))
OUT_PATH = os.path.join(OUT_DIR, "trophy_case.fbx")

CASE_W = 1.80
CASE_D = 0.50
CASE_H = 2.00
PLINTH_H = 0.10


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


def trophy(name, loc, scale=1.0):
    # Cup: a short wide cylinder; stem: a thin tall one; base: a box.
    cylinder(name + "_Cup", (loc[0], loc[1], loc[2] + 0.16 * scale),
             0.06 * scale, 0.10 * scale)
    cylinder(name + "_Stem", (loc[0], loc[1], loc[2] + 0.07 * scale),
             0.012 * scale, 0.10 * scale)
    box(name + "_Base", (loc[0], loc[1], loc[2] + 0.015 * scale),
        (0.09 * scale, 0.09 * scale, 0.03 * scale), bevel=0.003)


def build():
    # Plinth and frame.
    box("TrophyPlinth", (0.0, 0.0, PLINTH_H / 2.0),
        (CASE_W, CASE_D, PLINTH_H), bevel=0.005)
    box("TrophyTop", (0.0, 0.0, PLINTH_H + CASE_H),
        (CASE_W, CASE_D, 0.06), bevel=0.005)
    for side in (-1, 1):
        box("TrophySide_%s" % ("L" if side < 0 else "R"),
            (side * (CASE_W / 2.0 - 0.03), 0.0, PLINTH_H + CASE_H / 2.0),
            (0.06, CASE_D, CASE_H), bevel=0.005)
    box("TrophyBack", (0.0, -CASE_D / 2.0 + 0.02, PLINTH_H + CASE_H / 2.0),
        (CASE_W, 0.04, CASE_H), bevel=0.0)
    # Glass front slab (assign glass in Unreal).
    box("TrophyGlass", (0.0, CASE_D / 2.0 - 0.01, PLINTH_H + CASE_H / 2.0),
        (CASE_W - 0.12, 0.01, CASE_H - 0.06), bevel=0.0)
    # Three shelves, three trophies each, middle one tallest.
    for s in range(3):
        z = PLINTH_H + 0.45 + s * 0.55
        box("TrophyShelf_%d" % (s + 1), (0.0, 0.0, z),
            (CASE_W - 0.12, CASE_D - 0.10, 0.04), bevel=0.004)
        for i, x in enumerate((-0.55, 0.0, 0.55)):
            trophy("Trophy_%d_%d" % (s + 1, i + 1), (x, 0.0, z + 0.02),
                   scale=1.25 if (s == 1 and i == 1) else 1.0)


def main():
    clear_scene()
    build()
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=OUT_PATH, global_scale=100.0, apply_unit_scale=True,
        use_selection=False, object_types={"MESH"},
        use_mesh_modifiers=True, axis_forward="-Z", axis_up="Y")
    print("DONE trophy_case -> %s" % OUT_PATH)


if __name__ == "__main__":
    main()
