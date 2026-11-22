# Blender props for ECHO — gala stage podium (Nov 22, 2026)
#
# What this is: a Blender Python (bpy) script Hunter runs locally in
# Blender on his own computer. It builds the gala stage podium —
# the lectern Dr. Rivers speaks from at the Echo unveiling (P02/P03)
# — and exports it as an FBX for Unreal.
#
# Run it headless (no Blender window needed):
#   blender --background --python gala_podium.py
#
# Output (default): Content/ECHO/Imported/Blender/gala_podium.fbx
# relative to the ECHO project folder. Override with an env var:
#   ECHO_BLENDER_OUT="C:/path/to/out" blender --background --python gala_podium.py
#
# Units: built in metres (Blender native). The FBX export uses
# global_scale=100 so 1 m becomes 100 cm in Unreal. If the podium
# lands 100x too big or too small on first import, the fix is the FBX
# import Uniform Scale in Unreal — the geometry itself is in metres.
#
# NOT tested in Blender on this VM: no Blender is installed here, so
# these scripts are syntax-checked only. Run one, import the FBX,
# and check the scale before running the rest.
#
# The podium is 0.70 m wide x 0.55 m deep x 1.20 m tall: a weighted
# base, a tapered column, a slanted reading top, a front logo plate
# for the Rivers Industries mark, and a gooseneck mic stand with a
# mic head. Origin: floor centre of the podium, front (the side
# Rivers stands behind) facing +Y — the speaker stands at -Y behind
# it, the audience at +Y in front. Rotate the actor 90 degrees on Z
# in the editor if it faces the wrong way. It is NOT textured:
# assign dark walnut in Unreal (MI_Walnut_Black is the catalogue key
# for the gala trim).
import os

import bpy


OUT_DIR = os.environ.get(
    "ECHO_BLENDER_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "..", "Content", "ECHO", "Imported", "Blender"))
OUT_PATH = os.path.join(OUT_DIR, "gala_podium.fbx")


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


def sphere(name, loc, radius):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, radius=radius)
    obj = bpy.context.active_object
    obj.name = name
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj


def build():
    # Weighted base and tapered column.
    box("PodiumBase", (0.0, 0.0, 0.03), (0.70, 0.55, 0.06), bevel=0.01)
    box("PodiumColumn", (0.0, 0.0, 0.62), (0.42, 0.34, 1.10), bevel=0.01)
    # Slanted reading top, tilted toward the speaker (-Y).
    box("PodiumTop", (0.0, 0.0, 1.20), (0.70, 0.55, 0.05),
        bevel=0.008, rotation=(0.26, 0.0, 0.0))
    # Front logo plate, on the audience (+Y) face of the column.
    box("PodiumLogoPlate", (0.0, 0.185, 0.75), (0.34, 0.01, 0.22),
        bevel=0.004)
    # Gooseneck mic: thin vertical stem from the top, bent toward the
    # speaker, with a mic head sphere.
    cylinder("PodiumMicStem", (-0.18, -0.10, 1.38), 0.012, 0.30)
    cylinder("PodiumMicNeck", (-0.18, -0.16, 1.52), 0.010, 0.14,
             rotation=(0.6, 0.0, 0.0))
    sphere("PodiumMicHead", (-0.18, -0.20, 1.58), 0.035)


def main():
    clear_scene()
    build()
    os.makedirs(OUT_DIR, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=OUT_PATH, global_scale=100.0, apply_unit_scale=True,
        use_selection=False, object_types={"MESH"},
        use_mesh_modifiers=True, axis_forward="-Z", axis_up="Y")
    print("DONE gala_podium -> %s" % OUT_PATH)


if __name__ == "__main__":
    main()
