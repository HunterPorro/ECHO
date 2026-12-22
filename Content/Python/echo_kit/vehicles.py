"""The limo. Only artist-made models are used; nothing here generates geometry.

A downloaded model wins: put a .glb (or a Sketchfab glTF .zip) in <Project>/RawAssets/drops/limo. It is imported
with its own materials and sized to LENGTH. If it drives backwards, add an empty file called flip.txt beside it.
Until then Epic's concept car (engine template content, copied by setup.ps1) stands in.
"""
import math
import os

LENGTH = 620.0                      # a downloaded limousine
STAND_IN_LENGTH = 500.0             # the concept car keeps life size rather than being stretched
STAND_IN = "/Game/ConceptCar/Car/SM_AutomotiveTP_Car"
DROP_DIR = "/Game/ECHO/Imported/Limo"


def drop_file(folder):
    """The model the player dropped in: a .glb / .gltf, unpacking a .zip first. None if there is none."""
    import zipfile
    if not os.path.isdir(folder):
        return None
    for name in sorted(os.listdir(folder)):
        if name.lower().endswith(".zip"):
            with zipfile.ZipFile(os.path.join(folder, name)) as z:            # extractall strips ".." paths
                z.extractall(os.path.join(folder, os.path.splitext(name)[0]))
    found = []
    for base, _, names in os.walk(folder):
        found += [os.path.join(base, n) for n in names if n.lower().endswith((".glb", ".gltf"))]
    return sorted(found)[0] if found else None


def fit(lo, hi, length=LENGTH, flip=False):
    """(scale, yaw, location) that lays a model with bounds lo..hi along +X, `length` long, wheels at z=0,
    centred on the origin."""
    size = [hi[i] - lo[i] for i in range(3)]
    yaw = (90.0 if size[1] > size[0] else 0.0) + (180.0 if flip else 0.0)
    k = length / max(size[0], size[1], 1e-3)
    mx, my = (lo[0] + hi[0]) / 2.0, (lo[1] + hi[1]) / 2.0
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return k, yaw, (-(mx * c - my * s) * k, -(mx * s + my * c) * k, -lo[2] * k)


def _meshes_in(folder):
    import unreal
    out = []
    if unreal.EditorAssetLibrary.does_directory_exist(folder):
        for p in unreal.EditorAssetLibrary.list_assets(folder, recursive=True):
            a = unreal.EditorAssetLibrary.load_asset(str(p).split(".")[0])
            if a is not None and str(a.get_class().get_name()) == "StaticMesh":
                out.append(a)
    return out


def limo():
    """(mesh, scale, yaw, location, is_stand_in), or None when neither model is in the project."""
    import unreal
    from . import real_assets as RA
    meshes = _meshes_in(DROP_DIR)
    stand_in = not meshes
    if meshes:
        mesh = max(meshes, key=lambda m: m.get_bounds().get_editor_property("sphere_radius"))
    elif unreal.EditorAssetLibrary.does_asset_exist(STAND_IN):
        mesh = unreal.EditorAssetLibrary.load_asset(STAND_IN)
    else:
        return None
    flip = not stand_in and os.path.exists(os.path.join(RA.raw_dir(), "drops", "limo", "flip.txt"))
    try:
        b = mesh.get_bounds()
        o, e = b.get_editor_property("origin"), b.get_editor_property("box_extent")
        lo = [float(o.x - e.x), float(o.y - e.y), float(o.z - e.z)]
        hi = [float(o.x + e.x), float(o.y + e.y), float(o.z + e.z)]
    except (TypeError, ValueError):                 # no usable bounds (the offline mock)
        return None
    k, yaw, loc = fit(lo, hi, STAND_IN_LENGTH if stand_in else LENGTH, flip)
    return mesh, k, yaw, loc, stand_in


def import_download():
    """Import the dropped model as one combined mesh with its own materials. True if one is ready."""
    import unreal
    from . import real_assets as RA
    from .util import log, warn
    src = drop_file(os.path.join(RA.raw_dir(), "drops", "limo"))
    if src is None:
        return False
    if not _meshes_in(DROP_DIR):
        pipeline = unreal.InterchangeGenericAssetsPipeline()
        pipeline.get_editor_property("mesh_pipeline").set_editor_property(
            "combine_static_meshes_behavior", unreal.InterchangeCombineStaticMeshesBehavior.ALL)
        stack = unreal.InterchangePipelineStackOverride()
        stack.add_pipeline(pipeline)
        t = unreal.AssetImportTask()
        for k, v in (("filename", src.replace("\\", "/")), ("destination_path", DROP_DIR), ("automated", True),
                     ("replace_existing", True), ("save", True), ("options", stack)):
            t.set_editor_property(k, v)
        unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
        unreal.EditorAssetLibrary.save_directory(DROP_DIR, only_if_is_dirty=True, recursive=True)
    n = len(_meshes_in(DROP_DIR))
    if not n:
        warn("limo: %s did not import" % src)
    else:
        log("limo: using the downloaded model %s (%d mesh%s)" % (os.path.basename(src), n, "" if n == 1 else "es"))
    return bool(n)
