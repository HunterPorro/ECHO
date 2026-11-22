# Blender props for ECHO — Wright Flyer biplane, simplified (Nov 22, 2026)
#
# What this is: a Blender Python (bpy) script Hunter runs locally in
# Blender on his own computer. It builds a simplified Wright Flyer —
# the 1903 Kitty Hawk biplane from H33 — and exports it as an FBX
# for Unreal.
#
# Run it headless (no Blender window needed):
#   blender --background --python wright_flyer.py
#
# Output (default): Content/ECHO/Imported/Blender/wright_flyer.fbx
# relative to the ECHO project folder. Override with an env var:
#   ECHO_BLENDER_OUT="C:/path/to/out" blender --background --python wright_flyer.py
#
# Units: built in metres (Blender native). The FBX export uses
# global_scale=100 so 1 m becomes 100 cm in Unreal. If the Flyer
# lands 100x too big or too small on first import, the fix is the FBX
# import Uniform Scale in Unreal — the geometry itself is in metres.
#
# NOT tested in Blender on this VM: no Blender is installed here, so
# these scripts are syntax-checked only. Run one, import the FBX,
# and check the scale before running the rest.
#
# The Flyer is SIMPLIFIED: 6.00 m span (the real 1903 Flyer spanned
# 12.3 m — this is a half-scale stand-in that fits the Kitty Hawk
# map's 1400 cm wing bay without clipping the dunes). Two wings
# (upper and lower, spruce spars and muslin in the real one), four
# struts a side, twin pusher propellers at the rear, skids, a front
# elevator (canard), and the pilot's hip cradle. Origin: floor
# centre under the lower wing, nose facing +Y (Unreal forward after
# import is -X; rotate the actor 90 degrees on Z in the editor if
# the nose faces the wrong way). It is NOT textured: assign a pale
# muslin material for the wings and a dark spruce material for the
# spars in Unreal.
import math
import os

import bpy


OUT_DIR = os.environ.get(
    "ECHO_BLENDER_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "..", "Content", "ECHO", "Imported", "Blender"))
OUT_PATH = os.path.join(OUT_DIR, "wright_flyer.fbx")

SPAN = 6.00
CHORD = 1.60
WING_T = 0.08
LOWER_Z = 0.90
UPPER_Z = 2.50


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


def propeller(name, x):
    # One pusher propeller at the rear: hub + two thin blades.
    cylinder(name + "_Hub", (x, -1.15, 1.70), 0.09, 0.12,
             rotation=(1.5708, 0.0, 0.0))
    box(name + "_BladeUp", (x, -1.18, 2.30), (0.10, 0.04, 1.10), bevel=0.01)
    box(name + "_BladeDown", (x, -1.18, 1.10), (0.10, 0.04, 1.10), bevel=0.01)


def build():
    # Lower wing and upper wing: thin slabs, span along X.
    box("FlyerWingLower", (0.0, 0.0, LOWER_Z), (SPAN, CHORD, WING_T), bevel=0.01)
    box("FlyerWingUpper", (0.0, 0.0, UPPER_Z), (SPAN, CHORD, WING_T), bevel=0.01)
    # Struts: four a side between the wings, slight outward lean.
    for x in (-2.60, -1.00, 1.00, 2.60):
        box("FlyerStrut_L%d" % int(abs(x) * 10), (x, 0.55, 1.70),
            (0.08, 0.08, UPPER_Z - LOWER_Z), bevel=0.01)
        box("FlyerStrut_R%d" % int(abs(x) * 10), (x, -0.55, 1.70),
            (0.08, 0.08, UPPER_Z - LOWER_Z), bevel=0.01)
    # Twin pusher propellers at the rear (y negative), either side.
    propeller("FlyerProp_L", -1.30)
    propeller("FlyerProp_R", 1.30)
    # Skids under the lower wing.
    for x in (-1.30, 1.30):
        box("FlyerSkid_%s" % ("L" if x < 0 else "R"), (x, 0.0, 0.10),
            (0.12, 2.40, 0.12), bevel=0.02)
    # Front elevator (canard): a small wing ahead of the main wings.
    box("FlyerElevator", (0.0, 2.20, 1.20), (2.40, 0.70, 0.06), bevel=0.01)
    # Outriggers from the main wings to the elevator.
    for x in (-1.00, 1.00):
        box("FlyerOutrigger_%s" % ("L" if x < 0 else "R"), (x, 1.30, 1.05),
            (0.08, 1.60, 0.08), bevel=0.01)
    # Pilot's hip cradle on the lower wing, left of centre.
    box("FlyerCradle", (-0.60, 0.0, 1.02), (0.50, 0.80, 0.16), bevel=0.02)


def main():
    clear_scene()
    build()
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=OUT_PATH, global_scale=100.0, apply_unit_scale=True,
        use_selection=False, object_types={"MESH"},
        use_mesh_modifiers=True, axis_forward="-Z", axis_up="Y")
    print("DONE wright_flyer -> %s" % OUT_PATH)


if __name__ == "__main__":
    main()
