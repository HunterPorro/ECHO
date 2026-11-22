# Blender props for ECHO — 1876 telephone box (Nov 22, 2026)
#
# What this is: a Blender Python (bpy) script Hunter runs locally in
# Blender on his own computer. It builds the 1876 telephone box —
# Bell's wall telephone from H31, the wooden box with the receiver,
# mouthpiece, crank, and twin bells — and exports it as an FBX for
# Unreal.
#
# Run it headless (no Blender window needed):
#   blender --background --python telephone_box.py
#
# Output (default): Content/ECHO/Imported/Blender/telephone_box.fbx
# relative to the ECHO project folder. Override with an env var:
#   ECHO_BLENDER_OUT="C:/path/to/out" blender --background --python telephone_box.py
#
# Units: built in metres (Blender native). The FBX export uses
# global_scale=100 so 1 m becomes 100 cm in Unreal. If the box
# lands 100x too big or too small on first import, the fix is the FBX
# import Uniform Scale in Unreal — the geometry itself is in metres.
#
# NOT tested in Blender on this VM: no Blender is installed here, so
# these scripts are syntax-checked only. Run one, import the FBX,
# and check the scale before running the rest.
#
# The box is 0.50 m wide x 0.28 m deep x 0.75 m tall, wall-mounted:
# wooden case, front door panel, receiver hanging on the left hook,
# mouthpiece funnel on the front, hand crank on the right side, and
# two bell domes on top. Origin: centre of the case back (the wall
# face), front facing +Y. It is NOT textured: assign a dark walnut
# material for the case and a brass material for the bells and crank
# in Unreal.
import os

import bpy


OUT_DIR = os.environ.get(
    "ECHO_BLENDER_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "..", "Content", "ECHO", "Imported", "Blender"))
OUT_PATH = os.path.join(OUT_DIR, "telephone_box.fbx")

BOX_W = 0.50
BOX_D = 0.28
BOX_H = 0.75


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


def sphere(name, loc, radius):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, radius=radius)
    obj = bpy.context.active_object
    obj.name = name
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj


def build():
    # Wooden case and front door panel.
    box("PhoneCase", (0.0, 0.0, BOX_H / 2.0), (BOX_W, BOX_D, BOX_H), bevel=0.01)
    box("PhoneDoor", (0.0, BOX_D / 2.0 + 0.01, BOX_H / 2.0),
        (BOX_W - 0.06, 0.02, BOX_H - 0.10), bevel=0.005)
    # Receiver: a slim bar hanging on the left hook, earpiece up.
    box("PhoneReceiver", (-BOX_W / 2.0 - 0.03, 0.05, 0.48),
        (0.06, 0.10, 0.30), bevel=0.01)
    cylinder("PhoneEarpiece", (-BOX_W / 2.0 - 0.03, 0.05, 0.64), 0.05, 0.04,
             rotation=(1.5708, 0.0, 0.0))
    # Mouthpiece funnel on the front, centre-low.
    cylinder("PhoneMouthpiece", (0.0, BOX_D / 2.0 + 0.06, 0.30), 0.06, 0.10,
             rotation=(1.5708, 0.0, 0.0))
    # Hand crank on the right side: axle + handle bar + grip.
    cylinder("PhoneCrankAxle", (BOX_W / 2.0 + 0.03, 0.0, 0.45), 0.02, 0.10,
             rotation=(0.0, 1.5708, 0.0))
    box("PhoneCrankArm", (BOX_W / 2.0 + 0.09, 0.0, 0.52),
        (0.02, 0.02, 0.14), bevel=0.005)
    cylinder("PhoneCrankGrip", (BOX_W / 2.0 + 0.09, 0.0, 0.60), 0.02, 0.08,
             rotation=(0.0, 1.5708, 0.0))
    # Twin bell domes on top.
    for x in (-0.12, 0.12):
        sphere("PhoneBell_%s" % ("L" if x < 0 else "R"), (x, 0.0, BOX_H + 0.03), 0.07)
    # Small striker bar between the bells.
    box("PhoneStriker", (0.0, 0.0, BOX_H + 0.05), (0.20, 0.02, 0.02), bevel=0.005)


def main():
    clear_scene()
    build()
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=OUT_PATH, global_scale=100.0, apply_unit_scale=True,
        use_selection=False, object_types={"MESH"},
        use_mesh_modifiers=True, axis_forward="-Z", axis_up="Y")
    print("DONE telephone_box -> %s" % OUT_PATH)


if __name__ == "__main__":
    main()
