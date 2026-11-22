# Blender props for ECHO — Echo car dashboard and console (Nov 22, 2026)
#
# What this is: a Blender Python (bpy) script Hunter runs locally in
# Blender on his own computer. It builds the Echo car's dashboard and
# centre console — the hero interior prop no free asset covers — and
# exports it as an FBX for Unreal.
#
# Run it headless (no Blender window needed):
#   blender --background --python echo_dashboard.py
#
# Output (default): Content/ECHO/Imported/Blender/echo_dashboard.fbx
# relative to the ECHO project folder. Override with an env var:
#   ECHO_BLENDER_OUT="C:/path/to/out" blender --background --python echo_dashboard.py
#
# Units: built in metres (Blender native). The FBX export uses
# global_scale=100 so 1 m becomes 100 cm in Unreal. If the dash lands
# 100x too big or too small on first import, the fix is the FBX
# import Uniform Scale in Unreal — the geometry itself is in metres.
#
# NOT tested in Blender on this VM: no Blender is installed here, so
# these scripts are syntax-checked only. Run one, import the FBX,
# and check the scale before running the rest.
#
# The dash is 1.40 m wide (driver on the left, -X), 0.35 m deep,
# 0.25 m tall, sitting 0.75 m off the floor. The steering wheel is a
# torus with three spokes on a column, the centre console runs back
# from the dash, and two gauge cylinders sit on the cowl. Origin:
# floor centre under the dash, front facing +Y.
import math
import os

import bpy


OUT_DIR = os.environ.get(
    "ECHO_BLENDER_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "..", "Content", "ECHO", "Imported", "Blender"))
OUT_PATH = os.path.join(OUT_DIR, "echo_dashboard.fbx")


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for coll in (bpy.data.meshes, bpy.data.curves, bpy.data.cameras,
                 bpy.data.lights):
        for block in list(coll):
            coll.remove(block)


def box(name, loc, dims, bevel=0.0, rotation=(0.0, 0.0, 0.0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rotation)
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


def torus(name, loc, major, minor, rotation=(0.0, 0.0, 0.0)):
    bpy.ops.mesh.primitive_torus_add(location=loc, rotation=rotation,
                                     major_radius=major, minor_radius=minor)
    obj = bpy.context.active_object
    obj.name = name
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj


def build():
    dash_z = 0.75
    # Main dash slab + angled cowl on top.
    box("DashMain", (0.0, 0.0, dash_z), (1.40, 0.35, 0.25), bevel=0.02)
    box("DashCowl", (0.0, -0.02, dash_z + 0.14), (1.40, 0.30, 0.06),
        bevel=0.01, rotation=(0.35, 0.0, 0.0))
    # Gauge pods: two cylinders on the cowl, driver side.
    for gx in (-0.45, -0.28):
        cylinder("DashGauge", (gx, -0.05, dash_z + 0.17), 0.055, 0.05,
                 rotation=(1.5708, 0.0, 0.0))
    # Centre stack: vent + screen slab in the middle of the dash.
    box("DashCentreStack", (0.05, 0.10, dash_z + 0.02), (0.30, 0.04, 0.16),
        bevel=0.005)
    box("DashScreen", (0.05, 0.12, dash_z + 0.05), (0.22, 0.01, 0.12),
        bevel=0.0)
    # Centre console running back from the dash.
    box("ConsoleMain", (0.05, 0.35, 0.45), (0.30, 0.70, 0.14), bevel=0.015)
    box("ConsoleShifter", (0.05, 0.30, 0.55), (0.08, 0.10, 0.10), bevel=0.01)
    cylinder("ConsoleShifterKnob", (0.05, 0.30, 0.64), 0.035, 0.05)
    # Steering column + wheel (driver on the left, -X). The wheel lies
    # in a near-vertical plane tilted ~20 degrees from vertical toward
    # the driver: rotation X 1.22 rad. Spokes are full-diameter bars
    # through the hub at 120 degrees apart (reads as a six-spoke wheel).
    cylinder("SteeringColumn", (-0.36, 0.10, dash_z - 0.08), 0.03, 0.35,
             rotation=(1.10, 0.0, 0.0))
    torus("SteeringWheel", (-0.36, 0.22, dash_z - 0.02), 0.19, 0.018,
          rotation=(1.22, 0.0, 0.0))
    for ang in (math.pi / 2.0, math.pi / 2.0 + 2.094, math.pi / 2.0 - 2.094):
        box("SteeringSpoke", (-0.36, 0.22, dash_z - 0.02),
            (0.36, 0.03, 0.02), bevel=0.0,
            rotation=(1.22, 0.0, ang))
    cylinder("SteeringHub", (-0.36, 0.22, dash_z - 0.02), 0.05, 0.04,
             rotation=(1.22, 0.0, 0.0))


def main():
    clear_scene()
    build()
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=OUT_PATH, global_scale=100.0, apply_unit_scale=True,
        use_selection=False, object_types={"MESH"},
        use_mesh_modifiers=True, axis_forward="-Z", axis_up="Y")
    print("DONE echo_dashboard -> %s" % OUT_PATH)


if __name__ == "__main__":
    main()
