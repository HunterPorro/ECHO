# Blender props for ECHO — lunar module leg section (Nov 22, 2026)
#
# What this is: a Blender Python (bpy) script Hunter runs locally in
# Blender on his own computer. It builds one landing-leg section of
# the Apollo lunar module from H35 — the descent-stage corner with
# its gold-foil box, the angled leg, the footpad, and the ladder —
# and exports it as an FBX for Unreal.
#
# Run it headless (no Blender window needed):
#   blender --background --python lunar_module_leg.py
#
# Output (default): Content/ECHO/Imported/Blender/lunar_module_leg.fbx
# relative to the ECHO project folder. Override with an env var:
#   ECHO_BLENDER_OUT="C:/path/to/out" blender --background --python lunar_module_leg.py
#
# Units: built in metres (Blender native). The FBX export uses
# global_scale=100 so 1 m becomes 100 cm in Unreal. If the leg
# lands 100x too big or too small on first import, the fix is the FBX
# import Uniform Scale in Unreal — the geometry itself is in metres.
#
# NOT tested in Blender on this VM: no Blender is installed here, so
# these scripts are syntax-checked only. Run one, import the FBX,
# and check the scale before running the rest.
#
# The section is 2.20 m tall: a descent-stage corner box (the gold
# foil block the leg mounts to), the main leg strut angled down and
# out, a secondary strut, a round footpad disc on the regolith, and
# a ladder with four rungs on the box face. Origin: floor centre
# under the footpad, the box face (ladder side) facing +Y. It is NOT
# textured: assign a gold-foil material for the box, a silver metal
# material for the leg and ladder, and a dark grey material for the
# footpad in Unreal.
import math
import os

import bpy


OUT_DIR = os.environ.get(
    "ECHO_BLENDER_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "..", "Content", "ECHO", "Imported", "Blender"))
OUT_PATH = os.path.join(OUT_DIR, "lunar_module_leg.fbx")

BOX_W = 1.20
BOX_D = 0.90
BOX_H = 1.40
LEG_LEN = 1.60
LEG_ANGLE = 0.5236  # 30 degrees from vertical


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
    # Descent-stage corner box (gold foil block), base at 0.80 m so the
    # leg has room to splay out underneath it.
    box("LMDescentBox", (0.0, 0.0, 1.50), (BOX_W, BOX_D, BOX_H), bevel=0.02)
    # Main leg strut: angled 30 degrees from vertical, from the box
    # corner down and out to the footpad. Its centre sits halfway
    # along the angled line.
    leg_dx = math.sin(LEG_ANGLE) * LEG_LEN / 2.0
    leg_dz = math.cos(LEG_ANGLE) * LEG_LEN / 2.0
    cylinder("LMLegMain", (0.55 + leg_dx, 0.0, 1.45 - leg_dz), 0.07, LEG_LEN,
             rotation=(0.0, LEG_ANGLE, 0.0))
    # Secondary strut: shorter, from the box side to the leg midpoint.
    cylinder("LMLegSecondary", (0.75, 0.0, 1.05), 0.04, 0.80,
             rotation=(0.0, 0.7854, 0.0))
    # Footpad disc on the regolith, under the leg's lower end
    # (leg top z 1.45, so the lower end sits at 1.45 - cos30 * 1.60
    # = 0.064, the footpad centre).
    foot_x = 0.55 + math.sin(LEG_ANGLE) * LEG_LEN
    foot_z = 1.45 - math.cos(LEG_ANGLE) * LEG_LEN
    cylinder("LMFootpad", (foot_x, 0.0, 0.06), 0.48, 0.12)
    # Ladder on the box face (+Y side): two rails, four rungs.
    for x in (-0.25, 0.25):
        box("LMLadderRail_%s" % ("L" if x < 0 else "R"),
            (x, BOX_D / 2.0 + 0.03, 1.20), (0.05, 0.05, 1.60), bevel=0.01)
    for i, z in enumerate((0.60, 0.95, 1.30, 1.65)):
        box("LMLadderRung_%d" % (i + 1), (0.0, BOX_D / 2.0 + 0.03, z),
            (0.50, 0.04, 0.04), bevel=0.01)


def main():
    clear_scene()
    build()
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=OUT_PATH, global_scale=100.0, apply_unit_scale=True,
        use_selection=False, object_types={"MESH"},
        use_mesh_modifiers=True, axis_forward="-Z", axis_up="Y")
    print("DONE lunar_module_leg -> %s" % OUT_PATH)


if __name__ == "__main__":
    main()
