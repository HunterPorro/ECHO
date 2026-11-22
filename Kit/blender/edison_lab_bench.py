# Blender props for ECHO — Edison lab bench with bulb rig (Nov 22, 2026)
#
# What this is: a Blender Python (bpy) script Hunter runs locally in
# Blender on his own computer. It builds Edison's Menlo Park lab
# bench with the light-bulb rig from H32 — the bench, the bulb on
# its stand, the battery jars, and the wire runs — and exports it
# as an FBX for Unreal.
#
# Run it headless (no Blender window needed):
#   blender --background --python edison_lab_bench.py
#
# Output (default): Content/ECHO/Imported/Blender/edison_lab_bench.fbx
# relative to the ECHO project folder. Override with an env var:
#   ECHO_BLENDER_OUT="C:/path/to/out" blender --background --python edison_lab_bench.py
#
# Units: built in metres (Blender native). The FBX export uses
# global_scale=100 so 1 m becomes 100 cm in Unreal. If the bench
# lands 100x too big or too small on first import, the fix is the FBX
# import Uniform Scale in Unreal — the geometry itself is in metres.
#
# NOT tested in Blender on this VM: no Blender is installed here, so
# these scripts are syntax-checked only. Run one, import the FBX,
# and check the scale before running the rest.
#
# The bench is 2.00 m wide x 0.80 m deep x 0.90 m tall: top slab,
# four legs, a lower shelf, the bulb rig (brass socket + glass bulb
# sphere + filament bar) on a stand at the left end, two battery
# jars at the right end, and wire runs along the back edge. Origin:
# floor centre under the bench, front facing +Y. It is NOT textured:
# assign a dark wood material for the bench, a brass material for
# the socket and jars' caps, and an emissive warm glass material
# for the bulb in Unreal (the bulb is the bright object in the lab).
import os

import bpy


OUT_DIR = os.environ.get(
    "ECHO_BLENDER_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "..", "Content", "ECHO", "Imported", "Blender"))
OUT_PATH = os.path.join(OUT_DIR, "edison_lab_bench.fbx")

BENCH_W = 2.00
BENCH_D = 0.80
BENCH_H = 0.90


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
    # Bench top and four legs.
    box("BenchTop", (0.0, 0.0, BENCH_H), (BENCH_W, BENCH_D, 0.06), bevel=0.01)
    for x in (-BENCH_W / 2.0 + 0.08, BENCH_W / 2.0 - 0.08):
        for y in (-BENCH_D / 2.0 + 0.08, BENCH_D / 2.0 - 0.08):
            box("BenchLeg_%s%s" % ("L" if x < 0 else "R", "F" if y > 0 else "B"),
                (x, y, BENCH_H / 2.0), (0.08, 0.08, BENCH_H), bevel=0.01)
    # Lower shelf.
    box("BenchShelf", (0.0, 0.0, 0.30), (BENCH_W - 0.16, BENCH_D - 0.16, 0.04),
        bevel=0.01)
    # Bulb rig at the left end: stand post, brass socket, glass bulb,
    # filament bar inside the bulb.
    cylinder("BulbStand", (-0.70, 0.0, BENCH_H + 0.15), 0.02, 0.30)
    cylinder("BulbSocket", (-0.70, 0.0, BENCH_H + 0.32), 0.05, 0.08)
    sphere("BulbGlass", (-0.70, 0.0, BENCH_H + 0.46), 0.09)
    box("BulbFilament", (-0.70, 0.0, BENCH_H + 0.46), (0.02, 0.02, 0.10),
        bevel=0.005)
    # Two battery jars at the right end: glass cylinders with caps.
    for x, tag in ((0.60, "A"), (0.82, "B")):
        cylinder("BatteryJar_%s" % tag, (x, -0.10, BENCH_H + 0.10), 0.07, 0.20)
        cylinder("BatteryCap_%s" % tag, (x, -0.10, BENCH_H + 0.22), 0.08, 0.03)
    # Wire runs along the back edge: two thin bars, bulb to jars.
    box("WireRun_L", (-0.35, -BENCH_D / 2.0 + 0.05, BENCH_H + 0.05),
        (0.70, 0.02, 0.02), bevel=0.005)
    box("WireRun_R", (0.35, -BENCH_D / 2.0 + 0.05, BENCH_H + 0.05),
        (0.70, 0.02, 0.02), bevel=0.005)


def main():
    clear_scene()
    build()
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=OUT_PATH, global_scale=100.0, apply_unit_scale=True,
        use_selection=False, object_types={"MESH"},
        use_mesh_modifiers=True, axis_forward="-Z", axis_up="Y")
    print("DONE edison_lab_bench -> %s" % OUT_PATH)


if __name__ == "__main__":
    main()
