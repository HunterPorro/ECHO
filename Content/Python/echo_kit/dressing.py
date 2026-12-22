"""Scanned furniture and plants (Poly Haven, CC0) in place of box and sphere stand-ins.
Kit/tools/fetch_dressing.py downloads them to <Project>/RawAssets/dressing.

    import_all()                      - stage 'dressing' (and 'real'): textures, Nanite meshes, materials
    place(slot, base, height, yaw)    - one model standing on `base`; False means "keep the primitives"
    furnish(slot, footprint, yaw)     - one piece of furniture at its scanned size, fitted to a footprint
"""
import json
import math
import os

import unreal

from . import materials as M
from . import real_assets as RA
from .util import create_asset, log, save_asset, set_prop, spawn, warn

DIR = "/Game/ECHO/Dressing"
MEL = unreal.MaterialEditingLibrary
MP = unreal.MaterialProperty


def _lock():
    p = os.path.join(RA.raw_dir(), "dressing.lock.json")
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
    """One master per kind: leaf (masked, two-sided), metal (has a metalness map) and solid."""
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
    if tex.get("metal") is not None:
        mt = RA._tex_param(m, "MetalTex", tex["metal"], "SAMPLERTYPE_MASKS", uv, -600, 450)
        M._out(M._mask(m, M._mask_rgb(m, mt, -350, 450), "r", -200, 450), "", MP.MP_METALLIC)
    M._out(M._sparam(m, "Specular", 0.5 if not leaf else 0.25, -350, 550), "", MP.MP_SPECULAR)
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
    # Some scans ship with a rig (clock hands, stove knobs); without this the factory overrides the type below.
    set_prop(ui, "automated_import_should_detect_type", False)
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


def _sky_master(cube):
    """Unlit, Is Sky: the panorama seen along the view ray (so it sits at infinity), turned by Yaw."""
    m = M._new_master("M_ECHO_PhotoSky")
    set_prop(m, "shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
    set_prop(m, "two_sided", True)
    set_prop(m, "is_sky", True, quiet=True)
    view = M._expr(m, "MaterialExpressionCameraVectorWS", -900, 0)
    yaw = M._sparam(m, "Yaw", 0.0, -900, 200)
    turn = M._expr(m, "MaterialExpressionCustom", -650, 0)
    inputs = []
    for name in ("V", "Yaw"):
        ci = unreal.CustomInput()
        ci.set_editor_property("input_name", name)
        inputs.append(ci)
    turn.set_editor_property("inputs", inputs)
    turn.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
    turn.set_editor_property("code", "float a = radians(Yaw); float3 d = -V; "
                             "return float3(d.x*cos(a) - d.y*sin(a), d.x*sin(a) + d.y*cos(a), d.z);")
    M._link(view, "", turn, "V")
    M._link(yaw, "", turn, "Yaw")
    tex = M._expr(m, "MaterialExpressionTextureSampleParameterCube", -350, 0, parameter_name="Sky", texture=cube)
    set_prop(tex, "sampler_type", unreal.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR, quiet=True)
    if not MEL.connect_material_expressions(turn, "", tex, "UVs"):
        M._link(turn, "", tex, "Coordinates")
    out = M._mul(m, M._mask_rgb(m, tex, -100, 0), M._sparam(m, "Strength", 1.0, -100, 200), 100, 0)
    M._out(out, "", MP.MP_EMISSIVE_COLOR)
    return M._finish(m)


def import_skies():
    done = 0
    for slot, e in sorted((_lock().get("skies") or {}).items()):
        name = "TC_" + slot
        cube = RA._import(os.path.join(RA.raw_dir(), e["file"]), DIR + "/Skies", name)
        if cube is None:
            warn("sky %s did not import" % e["id"])
            continue
        mi, _ = create_asset("MI_Sky_" + slot, DIR + "/Skies", unreal.MaterialInstanceConstant,
                             unreal.MaterialInstanceConstantFactoryNew())
        MEL.set_material_instance_parent(mi, _sky_master(cube))
        MEL.set_material_instance_texture_parameter_value(mi, "Sky", cube)
        save_asset(mi)
        done += 1
    log("photographed skies imported: %d" % done)
    return done


def sky(slot, strength, yaw):
    """The photographed-sky material for `slot` with this strength and heading, or None if not imported."""
    path = "%s/Skies/MI_Sky_%s" % (DIR, slot)
    if not unreal.EditorAssetLibrary.does_asset_exist(path):
        return None
    mi = unreal.EditorAssetLibrary.load_asset(path)
    MEL.set_material_instance_scalar_parameter_value(mi, "Strength", float(strength))
    MEL.set_material_instance_scalar_parameter_value(mi, "Yaw", float(yaw))
    save_asset(mi)
    return mi


def import_all():
    models = _lock().get("models") or {}
    if not models:
        warn("no RawAssets/dressing.lock.json - setup.ps1 -FetchAssets downloads the furniture and plants")
        return 0
    unreal.SystemLibrary.execute_console_command(None, "Interchange.FeatureFlags.Import.FBX 0")
    masters = {}
    done = 0
    for slot, e in sorted(models.items()):
        folder = DIR + "/" + slot
        mis = {}
        # A rigged import leaves a skeleton and physics asset behind, and they block the static re-import:
        # start such a folder again from nothing.
        if unreal.EditorAssetLibrary.does_directory_exist(folder) and not _meshes(folder):
            unreal.EditorAssetLibrary.delete_directory(folder)
        for group, maps in sorted(e["groups"].items()):
            tex = dict((role, _texture(rel, role, folder + "/Textures")) for role, rel in maps.items())
            if tex.get("color") is None:
                continue
            leaf = tex.get("alpha") is not None
            key = "leaf" if leaf else ("metal" if tex.get("metal") is not None else "solid")
            if key not in masters:
                masters[key] = _master("M_ECHO_Dressing_" + key.title(), tex, leaf)
            mi, _ = create_asset("MI_%s_%s" % (slot, group), folder, unreal.MaterialInstanceConstant,
                                 unreal.MaterialInstanceConstantFactoryNew())
            MEL.set_material_instance_parent(mi, masters[key])
            for role, param in (("color", "BaseColorTex"), ("normal", "NormalTex"), ("rough", "RoughnessTex"),
                                ("alpha", "AlphaTex"), ("metal", "MetalTex")):
                if tex.get(role) is not None:
                    MEL.set_material_instance_texture_parameter_value(mi, param, tex[role])
            save_asset(mi)
            mis[group] = mi
        if not _meshes(folder):
            _import_mesh(os.path.join(RA.raw_dir(), e["mesh"]), folder)
        meshes = _meshes(folder)
        if not meshes or not mis:
            warn("model %s did not import" % e["id"])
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
            log("model %s: %.0f x %.0f x %.0f cm, slots %s" % (e["id"], 2 * ext.x, 2 * ext.y, 2 * ext.z, ", ".join(slots)))
        done += 1
    log("set-dressing models imported: %d" % done)
    import_skies()
    return done


def fit_scale(mesh_x, mesh_y, want_x, want_y, lo=0.75, hi=1.35):
    """Scanned furniture is life size, so only nudge it: uniform scale that fits the footprint, clamped."""
    k = min(max(want_x, want_y) / max(mesh_x, mesh_y, 1.0), 1.25 * min(want_x, want_y) / max(min(mesh_x, mesh_y), 1.0))
    return max(lo, min(hi, k))


def furnish(slot, footprint, z, yaw=0.0, folder="Dressing", label=None):
    """Put furniture in the middle of footprint (x0, x1, y0, y1) with its feet at z. yaw 0 = front faces +Y.
    Returns the placed height in cm, or 0.0 when the model is not available."""
    meshes = _meshes(DIR + "/" + slot)
    if not meshes:
        return 0.0
    ext = meshes[0].get_bounds().get_editor_property("box_extent")
    if ext.z < 0.5:
        return 0.0
    x0, x1, y0, y1 = footprint
    mx, my = 2.0 * ext.x, 2.0 * ext.y
    if int(round(yaw / 90.0)) % 2:
        mx, my = my, mx
    height = 2.0 * ext.z * fit_scale(mx, my, x1 - x0, y1 - y0)
    ok = place(slot, ((x0 + x1) / 2.0, (y0 + y1) / 2.0, z), height, yaw, folder, label)
    return height if ok else 0.0


def place(slot, base, height, yaw=0.0, folder="Dressing", label=None):
    """Stand the model's base centre on `base`, scaled to `height` cm."""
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
    a = spawn(unreal.StaticMeshActor, loc, (0, yaw, 0), label or ("Dressing_" + slot), folder, (k, k, k))
    comp = a.static_mesh_component
    comp.set_static_mesh(mesh)
    comp.set_collision_profile_name("NoCollision")
    return True
