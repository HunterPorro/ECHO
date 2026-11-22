# Blender props for ECHO — Echo car exterior body panels + wheels (Nov 22, 2026)
#
# What this is: a Blender Python (bpy) script Hunter runs locally in
# Blender on his own computer. It builds the Echo car exterior — the
# AI car Dr. Rivers unveils at the gala — as simple body panels with
# four wheels, and exports it as an FBX for Unreal.
#
# Run it headless (no Blender window needed):
#   blender --background --python echo_car_body.py
#
# Output (default): Content/ECHO/Imported/Blender/echo_car_body.fbx
# relative to the ECHO project folder. Override with an env var:
#   ECHO_BLENDER_OUT="C:/path/to/out" blender --background --python echo_car_body.py
#
# Units: built in metres (Blender native). The FBX export uses
# global_scale=100 so 1 m becomes 100 cm in Unreal. If the car lands
# 100x too big or too small on first import, the fix is the FBX
# import Uniform Scale in Unreal — the geometry itself is in metres.
#
# NOT tested in Blender on this VM: no Blender is installed here, so
# these scripts are syntax-checked only. Run one, import the FBX,
# and check the scale before running the rest.
#
# The car is 4.60 m long x 1.90 m wide x 1.35 m tall, a low sleek
# coupe: floor pan, main body slab with a bevelled nose and tail,
# glasshouse cabin, hood and trunk lids, front and rear light bars,
# side skirts, and four wheels. Origin: floor centre under the car,
# front facing +Y (Unreal forward after import is -X; rotate the
# actor 90 degrees on Z in the editor if the nose faces the wrong
# way). It is NOT textured: assign the car-paint material in Unreal
# (MI_CarPaint_Pearl is the catalogue key for it).
import os

import bpy


OUT_DIR = os.environ.get(
    "ECHO_BLENDER_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "..", "Content", "ECHO", "Imported", "Blender"))
OUT_PATH = os.path.join(OUT_DIR, "echo_car_body.fbx")

BODY_L = 4.60
BODY_W = 1.90
BODY_H = 0.62
WHEEL_R = 0.34
WHEEL_W = 0.24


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
    # Floor pan and main body slab (bevelled nose and tail).
    box("EchoFloorPan", (0.0, 0.0, 0.28), (BODY_W - 0.10, BODY_L, 0.10),
        bevel=0.02)
    box("EchoBody", (0.0, 0.0, 0.62), (BODY_W, BODY_L - 0.10, BODY_H),
        bevel=0.06)
    # Glasshouse cabin, set back from the nose.
    box("EchoCabin", (0.0, -0.25, 1.08), (1.60, 2.10, 0.42), bevel=0.08)
    # Hood and trunk lids, proud of the body by a hair so they read.
    box("EchoHood", (0.0, 1.55, 0.94), (1.70, 1.10, 0.04), bevel=0.01)
    box("EchoTrunk", (0.0, -1.75, 0.94), (1.70, 0.70, 0.04), bevel=0.01)
    # Front and rear light bars.
    box("EchoFrontLightBar", (0.0, BODY_L / 2.0 - 0.02, 0.72),
        (1.70, 0.04, 0.08), bevel=0.01)
    box("EchoRearLightBar", (0.0, -BODY_L / 2.0 + 0.02, 0.72),
        (1.70, 0.04, 0.08), bevel=0.01)
    # Side skirts.
    for side in (-1, 1):
        box("EchoSkirt_%s" % ("L" if side < 0 else "R"),
            (side * (BODY_W / 2.0 - 0.03), 0.0, 0.22),
            (0.06, BODY_L - 0.60, 0.16), bevel=0.01)
    # Four wheels: cylinders with the axis along X (left-right).
    for x in (-0.82, 0.82):
        for y in (1.45, -1.45):
            cylinder("EchoWheel_%s%s" % ("L" if x < 0 else "R",
                                         "F" if y > 0 else "R"),
                     (x, y, WHEEL_R), WHEEL_R, WHEEL_W,
                     rotation=(0.0, 1.5708, 0.0))
            # Hub cap: a smaller cylinder on the outer face.
            cylinder("EchoHub_%s%s" % ("L" if x < 0 else "R",
                                       "F" if y > 0 else "R"),
                     (x + (0.13 if x > 0 else -0.13), y, WHEEL_R),
                     0.16, 0.02, rotation=(0.0, 1.5708, 0.0))


def main():
    clear_scene()
    build()
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=OUT_PATH, global_scale=100.0, apply_unit_scale=True,
        use_selection=False, object_types={"MESH"},
        use_mesh_modifiers=True, axis_forward="-Z", axis_up="Y")
    print("DONE echo_car_body -> %s" % OUT_PATH)


if __name__ == "__main__":
    main()
