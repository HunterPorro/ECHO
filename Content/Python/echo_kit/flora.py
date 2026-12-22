"""Scanned plants (Poly Haven, CC0) in place of sphere foliage. Kit/tools/fetch_flora.py downloads them to
<Project>/RawAssets/flora.

    import_all()                      - stage 'flora' (and 'real'): textures, Nanite meshes, materials
    place(slot, base, height, yaw)    - one plant standing on `base`; False means "keep the primitives"
"""
import json
import math
import os

import unreal

from . import materials as M
from . import real_assets as RA
from .util import create_asset, log, save_asset, set_prop, spawn, warn

DIR = "/Game/ECHO/Flora"
MEL = unreal.MaterialEditingLibrary
MP = unreal.MaterialProperty


def _lock():
    p = os.path.join(RA.raw_dir(), "flora.lock.json")
    if not os.path.exists(p):
        return {}
    with open(p, "r", encoding="utf-8") as fh:
        return json.load(fh)


def _meshes(folder):
    out = []
    if not unreal.EditorAssetLibrary.does_directory_exist(folder):
        return out
    for p in unreal.EditorAssetLibrary.list_assets(folder, recursive=False):
        a = unreal.EditorAssetLibrary.load_asset(str(p).split(".")[0])
        if a is not None and str(a.get_class().get_name()) == "StaticMesh":
            out.append(a)
    return out


def _texture(rel, role, folder):
    tex = RA._import(os.path.join(RA.raw_dir(), rel), folder, RA._asset_name("T_", rel))
    if tex is not None:
        RA._texture_settings(tex, {"color": "diffuse", "normal": "normal_dx"}.get(role, "rough"))
    return tex


def _master(name, tex, leaf):
    m = M._new_master(name)
    set_prop(m, "used_with_nanite", True, quiet=True)
    uv = M._expr(m, "MaterialExpressionTextureCoordinate", -900, 0)
    col = RA._tex_param(m, "BaseColorTex", tex["color"], "SAMPLERTYPE_COLOR", uv, -600, -300)
    M._out(M._mask_rgb(m, col, -350, -300), "", MP.MP_BASE_COLOR)
    if tex.get("normal") is not None:
        n = RA._tex_param(m, "NormalTex", tex["normal"], "SAMPLERTYPE_NORMAL", uv, -600, 0)
        M._out(M._mask_rgb(m, n, -350, 0), "", MP.MP_NORMAL)
    if tex.get("rough") is not None:
        r = RA._tex_param(m, "RoughnessTex", tex["rough"], "SAMPLERTYPE_MASKS", uv, -600, 300)
        M._out(M._mask(m, M._mask_rgb(m, r, -350, 300), "r", -200, 300), "", MP.MP_ROUGHNESS)
    M._out(M._sparam(m, "Specular", 0.25, -350, 550), "", MP.MP_SPECULAR)
    if leaf:
        set_prop(m, "blend_mode", unreal.BlendMode.BLEND_MASKED)
        set_prop(m, "two_sided", True)
        set_prop(m, "opacity_mask_clip_value", 0.33, quiet=True)
        a = RA._tex_param(m, "AlphaTex", tex["alpha"], "SAMPLERTYPE_MASKS", uv, -600, 600)
        M._out(M._mask(m, M._mask_rgb(m, a, -350, 600), "r", -200, 600), "", MP.MP_OPACITY_MASK)
    return M._finish(m)


def _group_of(slot_name, groups):
    hits = [g for g in groups if g != "base" and g.lower() in slot_name]
    if hits:
        return max(hits, key=len)
    return "base" if "base" in groups else sorted(groups)[0]


def _import_mesh(src, folder):
    ui = unreal.FbxImportUI()
    set_prop(ui, "import_mesh", True)
    set_prop(ui, "import_as_skeletal", False)
    set_prop(ui, "mesh_type_to_import", unreal.FBXImportType.FBXIT_STATIC_MESH)
    set_prop(ui, "import_materials", False)
    set_prop(ui, "import_textures", False)
    data = ui.get_editor_property("static_mesh_import_data")
    set_prop(data, "combine_meshes", True)
    t = unreal.AssetImportTask()
    t.set_editor_property("filename", src.replace("\\", "/"))
    t.set_editor_property("destination_path", folder)
    for k in ("automated", "replace_existing", "save"):
        t.set_editor_property(k, True)
    t.set_editor_property("options", ui)
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])


def _nanite(mesh):
    try:
        ns = mesh.get_editor_property("nanite_settings")
        ns.set_editor_property("enabled", True)
        mesh.set_editor_property("nanite_settings", ns)
    except Exception as exc:
        warn("nanite on %s: %s" % (mesh.get_name(), exc))


def import_all():
    models = _lock().get("models") or {}
    if not models:
        warn("no RawAssets/flora.lock.json - setup.ps1 -FetchAssets downloads the plants")
        return 0
    unreal.SystemLibrary.execute_console_command(None, "Interchange.FeatureFlags.Import.FBX 0")
    masters = {}
    done = 0
    for slot, e in sorted(models.items()):
        folder = DIR + "/" + slot
        mis = {}
        for group, maps in sorted(e["groups"].items()):
            tex = dict((role, _texture(rel, role, folder + "/Textures")) for role, rel in maps.items())
            if tex.get("color") is None:
                continue
            leaf = tex.get("alpha") is not None
            key = "leaf" if leaf else "solid"
            if key not in masters:
                masters[key] = _master("M_ECHO_Flora_" + key.title(), tex, leaf)
            mi, _ = create_asset("MI_%s_%s" % (slot, group), folder, unreal.MaterialInstanceConstant,
                                 unreal.MaterialInstanceConstantFactoryNew())
            MEL.set_material_instance_parent(mi, masters[key])
            for role, param in (("color", "BaseColorTex"), ("normal", "NormalTex"), ("rough", "RoughnessTex"),
                                ("alpha", "AlphaTex")):
                if tex.get(role) is not None:
                    MEL.set_material_instance_texture_parameter_value(mi, param, tex[role])
            save_asset(mi)
            mis[group] = mi
        if not _meshes(folder):
            _import_mesh(os.path.join(RA.raw_dir(), e["mesh"]), folder)
        meshes = _meshes(folder)
        if not meshes or not mis:
            warn("plant %s did not import" % e["id"])
            continue
        for mesh in meshes:
            slots = []
            for i, s in enumerate(mesh.get_editor_property("static_materials")):
                name = str(s.get_editor_property("material_slot_name")).lower()
                mesh.set_material(i, mis[_group_of(name, mis)])
                slots.append(name)
            _nanite(mesh)
            save_asset(mesh)
            ext = mesh.get_bounds().get_editor_property("box_extent")
            log("plant %s: %.0f cm tall, slots %s" % (e["id"], 2 * ext.z, ", ".join(slots)))
        done += 1
    log("real plants imported: %d" % done)
    return done


def place(slot, base, height, yaw=0.0, folder="Flora", label=None):
    """Stand the plant's base centre on `base`, scaled to `height` cm."""
    meshes = _meshes(DIR + "/" + slot)
    if not meshes:
        return False
    mesh = meshes[0]
    b = mesh.get_bounds()
    origin, ext = b.get_editor_property("origin"), b.get_editor_property("box_extent")
    if ext.z < 0.5:
        return False
    k = height / (2.0 * ext.z)
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    loc = (base[0] - (origin.x * c - origin.y * s) * k, base[1] - (origin.x * s + origin.y * c) * k,
           base[2] - (origin.z - ext.z) * k)
    a = spawn(unreal.StaticMeshActor, loc, (0, yaw, 0), label or ("Plant_" + slot), folder, (k, k, k))
    comp = a.static_mesh_component
    comp.set_static_mesh(mesh)
    comp.set_collision_profile_name("NoCollision")
    return True
