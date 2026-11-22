# Blender props for ECHO — Death Squad convoy truck (Nov 22, 2026)
#
# What this is: a Blender Python (bpy) script Hunter runs locally in
# Blender on his own computer. It builds the Death Squad convoy truck
# — the boxy troop truck from the war-torn-streets mockup and the
# Code Red Convoy chase (ch. 10) — and exports it as an FBX for
# Unreal.
#
# Run it headless (no Blender window needed):
#   blender --background --python convoy_truck.py
#
# Output (default): Content/ECHO/Imported/Blender/convoy_truck.fbx
# relative to the ECHO project folder. Override with an env var:
#   ECHO_BLENDER_OUT="C:/path/to/out" blender --background --python convoy_truck.py
#
# Units: built in metres (Blender native). The FBX export uses
# global_scale=100 so 1 m becomes 100 cm in Unreal. If the truck
# lands 100x too big or too small on first import, the fix is the FBX
# import Uniform Scale in Unreal — the geometry itself is in metres.
#
# NOT tested in Blender on this VM: no Blender is installed here, so
# these scripts are syntax-checked only. Run one, import the FBX,
# and check the scale before running the rest.
#
# The truck is 7.00 m long x 2.50 m wide x 3.20 m tall: chassis, cab
# with windshield and grille, canvas-covered cargo box, six wheels,
# front bumper, and a roof light bar. Origin: floor centre under the
# truck, front facing +Y (Unreal forward after import is -X; rotate
# the actor 90 degrees on Z in the editor if the nose faces the
# wrong way). It is NOT textured: assign a dark olive drab material
# in Unreal for the Squad livery.
import os

import bpy


OUT_DIR = os.environ.get(
    "ECHO_BLENDER_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "..", "Content", "ECHO", "Imported", "Blender"))
OUT_PATH = os.path.join(OUT_DIR, "convoy_truck.fbx")

TRUCK_L = 7.00
TRUCK_W = 2.50
WHEEL_R = 0.48
WHEEL_W = 0.32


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
    # Chassis rail and cargo box (the long rear body).
    box("TruckChassis", (0.0, -0.50, 0.75), (1.80, 6.40, 0.30), bevel=0.02)
    box("TruckCargoBox", (0.0, -1.55, 1.95), (2.40, 4.20, 2.30), bevel=0.03)
    # Canvas cover: a slightly larger, shallower slab on top of the box.
    box("TruckCanvas", (0.0, -1.55, 3.12), (2.44, 4.24, 0.10), bevel=0.04)
    # Cab: lower block + windshield slab, at the front.
    box("TruckCab", (0.0, 2.45, 1.55), (2.40, 1.60, 1.60), bevel=0.04)
    box("TruckWindshield", (0.0, 3.22, 2.10), (2.10, 0.06, 0.70),
        bevel=0.01)
    # Grille and front bumper.
    box("TruckGrille", (0.0, 3.28, 1.10), (1.60, 0.08, 0.60), bevel=0.01)
    box("TruckBumper", (0.0, 3.35, 0.55), (2.40, 0.12, 0.25), bevel=0.01)
    # Roof light bar on the cab.
    box("TruckLightBar", (0.0, 2.45, 2.42), (1.20, 0.20, 0.10), bevel=0.01)
    # Six wheels: front axle + two rear axles, axis along X.
    for x in (-1.02, 1.02):
        for y, tag in ((2.45, "F"), (-1.20, "R1"), (-2.60, "R2")):
            cylinder("TruckWheel_%s%s" % ("L" if x < 0 else "R", tag),
                     (x, y, WHEEL_R), WHEEL_R, WHEEL_W,
                     rotation=(0.0, 1.5708, 0.0))


def main():
    clear_scene()
    build()
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=OUT_PATH, global_scale=100.0, apply_unit_scale=True,
        use_selection=False, object_types={"MESH"},
        use_mesh_modifiers=True, axis_forward="-Z", axis_up="Y")
    print("DONE convoy_truck -> %s" % OUT_PATH)


if __name__ == "__main__":
    main()
