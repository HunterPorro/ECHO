"""Real-world assets: imports the CC0 scans that Kit/tools/fetch_assets.py downloaded and upgrades
every ECHO level with them. Stages (main.py):
    real_import  - textures / HDRIs / scanned meshes from <Project>/RawAssets (assets.lock.json) into
                   /Game/ECHO/Real, plus the two scan masters and one MX_* instance per upgraded material
    real_apply   - opens each built level and swaps materials, props and the sky light in place
    real         - both
When a lock exists and settings.REAL_ASSETS_AUTO is on, the level stages call apply_current() too,
so rebuilding a level never drops it back to greybox.

Masters (built node by node like materials.py; graphs only use nodes/pins the kit already relies on):
    M_ECHO_Scan        lit opaque. Scanned colour / normal / roughness / AO, world-space triplanar
                       (the blockout is scaled engine cubes, so mesh UVs would stretch) or mesh UVs for
                       the scanned props (static switch UseMeshUVs). Tint toward the original
                       art-directed colour, roughness remap, normal strength, emissive pass-through.
    M_ECHO_ScanRipple  the same, masked by MPC_Ripple with the ripple char / ember / rim terms, so
                       Riverside and Trial 1 keep their timeline shift on real surfaces.
Nothing here deletes or edits the procedural MI_* instances: MX_* instances sit beside them and
the swap is reversible (delete /Game/ECHO/Real and rebuild the level).
"""
import json
import math
import os

import unreal

from . import materials as M
from . import settings as S
from .util import LC, V, create_asset, enum, error, log, save_asset, set_prop, warn

MEL = unreal.MaterialEditingLibrary
MP = unreal.MaterialProperty

STATE = {"lock": None, "masters": {}, "defaults": {}}
TEX = {}        # lock-relative path -> Texture2D
CUBES = {}      # hdri slot -> TextureCube
MESHES = {}     # model slot -> StaticMesh
SOUNDS = {}     # sound slot -> SoundWave
SWAP = {}       # procedural MI name -> MX_* instance
PROPS = {}      # procedural MI name -> (model slot, {side: [materials per mesh slot]})
INFO = {"textures": 0, "hdris": 0, "meshes": 0, "sounds": 0, "mx": 0, "slots_swapped": 0, "props_swapped": 0,
        "ism_props": 0, "skylights": 0, "ambience": 0, "maps": []}

BASIC_SHAPES = ("/Engine/BasicShapes/Cube", "/Engine/BasicShapes/Cylinder", "/Engine/BasicShapes/Sphere")
ROLE_ORDER = ("diffuse", "normal_dx", "normal_gl", "rough", "ao", "arm")   # arm = AO / rough / metal packed in R/G/B


# =========================================================================== lock + paths
def raw_dir():
    d = getattr(S, "REAL_RAW_DIR", "") or ""
    if not d:
        proj = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
        d = os.path.join(proj, "RawAssets")
    return d


def load_lock(force=False):
    if STATE["lock"] is not None and not force:
        return STATE["lock"]
    p = os.path.join(raw_dir(), "assets.lock.json")
    if not os.path.exists(p):
        STATE["lock"] = {}
        return STATE["lock"]
    try:
        with open(p, "r", encoding="utf-8") as fh:
            STATE["lock"] = json.load(fh)
    except Exception as exc:
        warn("could not read %s: %s" % (p, exc))
        STATE["lock"] = {}
    return STATE["lock"]


def have_lock():
    try:
        lk = load_lock()
    except Exception as exc:
        warn("real assets lock: %s" % exc)
        return False
    return bool(lk.get("surfaces") or lk.get("models") or lk.get("hdris") or lk.get("sounds"))


def load_catalog():
    """The catalog's apply_to / props lists (copied into Content/Python by setup.ps1, or read
    from the kit next to the project)."""
    here = os.path.dirname(os.path.abspath(__file__))
    for p in (os.path.join(here, "real_catalog.json"),
              os.path.join(here, "..", "..", "..", "Kit", "assets", "catalog.json")):
        if os.path.exists(p):
            with open(p, "r", encoding="utf-8") as fh:
                return json.load(fh)
    warn("asset catalog not found next to echo_kit - nothing to map")
    return {"surfaces": {}, "hdris": {}, "models": {}}


def _asset_name(prefix, rel):
    base = os.path.splitext(os.path.basename(rel))[0]
    clean = "".join(c if c.isalnum() else "_" for c in base)
    return (prefix + clean)[:96]


# =========================================================================== pure maths (offline-tested)
def fit_uniform_scale(prim_size, mesh_size, clamp=(0.01, 500.0)):
    """Uniform scale that gives the scanned mesh the primitive's volume, with the axes matched by
    size order (a crate lying on its side still fits). Returns (scale, swap_xy)."""
    ps = [max(1e-3, float(v)) for v in prim_size]
    ms = [max(1e-3, float(v)) for v in mesh_size]
    k = (ps[0] * ps[1] * ps[2] / (ms[0] * ms[1] * ms[2])) ** (1.0 / 3.0)
    k = max(clamp[0], min(clamp[1], k))
    # turn the mesh 90 degrees when its long horizontal axis runs across the primitive's
    swap = (ps[0] >= ps[1]) != (ms[0] >= ms[1]) and abs(ps[0] - ps[1]) > 0.15 * max(ps[0], ps[1])
    return k, swap


def basic_shape_size(scale):
    """World size (cm) of an engine basic shape (100 cm cube/cylinder/sphere) at a given scale."""
    return (100.0 * abs(scale[0]), 100.0 * abs(scale[1]), 100.0 * abs(scale[2]))


def placement(prim_center, yaw_deg, k, mesh_origin, swap):
    """Location + yaw that put the scanned mesh's bounds centre on the primitive's centre."""
    yaw = yaw_deg + (90.0 if swap else 0.0)
    a = math.radians(yaw)
    ox, oy, oz = (k * mesh_origin[0], k * mesh_origin[1], k * mesh_origin[2])
    wx = ox * math.cos(a) - oy * math.sin(a)
    wy = ox * math.sin(a) + oy * math.cos(a)
    return (prim_center[0] - wx, prim_center[1] - wy, prim_center[2] - oz), yaw


def source_tint(rgb, floor=0.04):
    """Art-directed linear colour -> a tint around 1.0 so a scan keeps its detail but takes the hue."""
    lum = 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    lum = max(floor, lum)
    return tuple(max(0.0, min(4.0, c / lum)) for c in rgb), lum


# =========================================================================== import
def _tools():
    return unreal.AssetToolsHelpers.get_asset_tools()


def _import(src, dest_dir, name, options=None):
    if not os.path.exists(src):
        warn("missing file %s" % src)
        return None
    dest = dest_dir + "/" + name
    if unreal.EditorAssetLibrary.does_asset_exist(dest) and not getattr(S, "REAL_REIMPORT", False):
        return unreal.EditorAssetLibrary.load_asset(dest)
    t = unreal.AssetImportTask()
    t.set_editor_property("filename", src.replace("\\", "/"))
    t.set_editor_property("destination_path", dest_dir)
    t.set_editor_property("destination_name", name)
    t.set_editor_property("automated", True)
    t.set_editor_property("replace_existing", True)
    t.set_editor_property("save", True)
    if options is not None:
        t.set_editor_property("options", options)
    _tools().import_asset_tasks([t])
    paths = []
    try:
        paths = list(t.get_editor_property("imported_object_paths") or [])
    except Exception:
        pass
    for p in paths:
        a = unreal.EditorAssetLibrary.load_asset(str(p))
        if a is not None:
            return a
    if unreal.EditorAssetLibrary.does_asset_exist(dest):
        return unreal.EditorAssetLibrary.load_asset(dest)
    warn("import produced nothing: %s" % src)
    return None


def _texture_settings(tex, role):
    tc = unreal.TextureCompressionSettings
    if role == "diffuse":
        set_prop(tex, "srgb", True)
        set_prop(tex, "compression_settings", tc.TC_DEFAULT)
    elif role in ("normal_dx", "normal_gl"):
        set_prop(tex, "srgb", False)
        set_prop(tex, "compression_settings", tc.TC_NORMALMAP)
        # Unreal is DirectX-style (green down); OpenGL maps get their green channel flipped on import
        set_prop(tex, "flip_green_channel", role == "normal_gl", quiet=True)
    else:   # rough / ao / metal: linear single-channel data, sampled as Masks
        set_prop(tex, "srgb", False)
        set_prop(tex, "compression_settings", tc.TC_MASKS)
    lod = enum("TextureGroup", "TEXTUREGROUP_WORLD_NORMAL_MAP" if role.startswith("normal") else "TEXTUREGROUP_WORLD")
    if lod is not None:
        set_prop(tex, "lod_group", lod, quiet=True)
    save_asset(tex)


def import_texture(rel, role, folder):
    if rel in TEX:
        return TEX[rel]
    tex = _import(os.path.join(raw_dir(), rel), folder, _asset_name("T_", rel))
    if tex is not None:
        _texture_settings(tex, role)
        TEX[rel] = tex
        INFO["textures"] += 1
        kind = "color" if role == "diffuse" else ("normal" if role.startswith("normal") else "mask")
        STATE["defaults"].setdefault(kind, tex)
    return tex


def _fbx_options():
    try:
        ui = unreal.FbxImportUI()
    except Exception:
        return None
    set_prop(ui, "import_mesh", True)
    set_prop(ui, "import_as_skeletal", False)
    set_prop(ui, "import_materials", False)
    set_prop(ui, "import_textures", False)
    set_prop(ui, "import_animations", False, quiet=True)
    set_prop(ui, "create_physics_asset", False, quiet=True)
    try:
        smd = ui.get_editor_property("static_mesh_import_data")
        set_prop(smd, "combine_meshes", True, quiet=True)
        set_prop(smd, "auto_generate_collision", True, quiet=True)
        set_prop(smd, "build_nanite", bool(getattr(S, "REAL_NANITE", True)), quiet=True)
        set_prop(smd, "generate_lightmap_u_vs", False, quiet=True)
    except Exception:
        pass
    return ui


def import_all():
    lock = load_lock(force=True)
    if not have_lock():
        warn("no RawAssets/assets.lock.json - run Kit/tools/fetch_assets.py (or setup.ps1 -FetchAssets) first")
        return False
    base = S.REAL_DIR
    for slot, e in sorted(lock.get("surfaces", {}).items()):
        for role in ROLE_ORDER:
            rel = e["files"].get(role)
            if rel:
                import_texture(rel, role, base + "/Surfaces/" + slot)
    for slot, e in sorted(lock.get("models", {}).items()):
        mesh = _import(os.path.join(raw_dir(), e["files"]["mesh"]), base + "/Props/" + slot,
                       _asset_name("SM_", e["files"]["mesh"]), _fbx_options())
        if mesh is not None and ("StaticMesh" in _cls(mesh) or getattr(S, "REAL_TRUST_IMPORTS", False)):
            MESHES[slot] = mesh
            INFO["meshes"] += 1
        elif mesh is not None:
            warn("model %s imported as %s, not a StaticMesh - skipped" % (slot, _cls(mesh)))
        for grp, roles in sorted((e.get("material_groups") or {}).items()):
            for role in ROLE_ORDER:
                if roles.get(role):
                    import_texture(roles[role], role, base + "/Props/" + slot)
    for slot, e in sorted(lock.get("hdris", {}).items()):
        cube = _import(os.path.join(raw_dir(), e["files"]["hdr"]), base + "/HDRI", _asset_name("HDR_", e["files"]["hdr"]))
        if cube is not None:
            CUBES[slot] = cube
            INFO["hdris"] += 1
    for slot, e in sorted(lock.get("sounds", {}).items()):
        snd = _import(os.path.join(raw_dir(), e["files"]["audio"]), base + "/Audio", _asset_name("A_", e["files"]["audio"]))
        if snd is not None:
            # beds loop; one-shot cues (a 'cue' name in the catalog) must not, or a gunshot repeats forever
            is_cue = bool((load_catalog().get("sounds", {}).get(slot) or {}).get("cue"))
            set_prop(snd, "looping", not is_cue, quiet=True)
            save_asset(snd)
            SOUNDS[slot] = snd
            INFO["sounds"] += 1
    log("real assets imported: %d textures, %d meshes, %d HDRIs, %d sounds" % (
        INFO["textures"], INFO["meshes"], INFO["hdris"], INFO["sounds"]))
    return True


# =========================================================================== masters
def _tex_param(m, name, default, sampler, uvs, x, y):
    e = M._expr(m, "MaterialExpressionTextureSampleParameter2D", x, y, parameter_name=name)
    set_prop(e, "texture", default)
    st = enum("MaterialSamplerType", sampler)
    if st is not None:
        set_prop(e, "sampler_type", st)
    M._link(uvs, "", e, "UVs")
    return e


def _append(m, a, b, x, y):
    e = M._expr(m, "MaterialExpressionAppendVector", x, y)
    M._link(a, "", e, "A")
    M._link(b, "", e, "B")
    return e


def _switch(m, name, true_e, false_e, x, y, default=False):
    e = M._expr(m, "MaterialExpressionStaticSwitchParameter", x, y, parameter_name=name, default_value=bool(default))
    M._link(true_e, "", e, "True")
    M._link(false_e, "", e, "False")
    return e


def _triplanar(m, name, default, sampler, uv3, w, uv_mesh, x, y):
    """Sample one texture three ways (world YZ / XZ / XY) blended by the normal, or once by mesh
    UV. Returns (blended_rgb_or_switch, (sx, sy, sz, sm)) - the raw samples for normal maps."""
    ux, uy, uz = uv3
    sx = _tex_param(m, name, default, sampler, ux, x, y)
    sy = _tex_param(m, name, default, sampler, uy, x, y + 220)
    sz = _tex_param(m, name, default, sampler, uz, x, y + 440)
    sm = _tex_param(m, name, default, sampler, uv_mesh, x, y + 660)
    return (sx, sy, sz, sm)


def _blend3(m, s, w, x, y, out=""):
    wx, wy, wz = w
    a = M._mul(m, M._unary(m, "MaterialExpressionComponentMask", s[0], x, y, r=True, g=True, b=True, a=False)
               if out == "rgb" else s[0], wx, x + 140, y)
    b = M._mul(m, M._unary(m, "MaterialExpressionComponentMask", s[1], x, y + 100, r=True, g=True, b=True, a=False)
               if out == "rgb" else s[1], wy, x + 140, y + 100)
    c = M._mul(m, M._unary(m, "MaterialExpressionComponentMask", s[2], x, y + 200, r=True, g=True, b=True, a=False)
               if out == "rgb" else s[2], wz, x + 140, y + 200)
    return M._add(m, M._add(m, a, b, x + 280, y + 50), c, x + 420, y + 100)


def _chan(m, s, mask_rgb, x, y):
    """One channel of a mask texture, picked by a vector parameter: (1,0,0) = R ... (0,1,0) = G (ARM roughness)."""
    d = M._expr(m, "MaterialExpressionDotProduct", x, y)
    M._link(M._mask_rgb(m, s, x - 120, y), "", d, "A")
    M._link(mask_rgb, "", d, "B")
    return d


def build_master(ripple=False):
    """M_ECHO_Scan / M_ECHO_ScanRipple. Needs one imported colour texture (and normal / mask ones
    when the lock has them) to use as sampler defaults: a default of the wrong compression type
    would fail the compile, so they come from this run's imports."""
    d = STATE["defaults"]
    if "color" not in d:
        raise RuntimeError("no scanned colour texture imported")
    name = "M_ECHO_ScanRipple" if ripple else "M_ECHO_Scan"
    m = M._new_master(name)
    M._usage(m, skeletal=True)
    set_prop(m, "used_with_nanite", True, quiet=True)
    set_prop(m, "tangent_space_normal", False)      # we output a world-space normal
    if ripple:
        from . import ripple_materials as RM
        if RM.load_mpc() is None:
            raise RuntimeError("MPC_Ripple missing - build the ripple materials first")
        RM._masked(m)
    X = -4200
    # --- projection space
    wp = M._expr(m, "MaterialExpressionWorldPosition", X, 0)
    tile = M._sparam(m, "TileSize", 200.0, X, 150)
    p = M._binop(m, "MaterialExpressionDivide", wp, tile, X + 150, 50)
    px, py, pz = M._mask(m, p, "r", X + 300, 0), M._mask(m, p, "g", X + 300, 100), M._mask(m, p, "b", X + 300, 200)
    # V runs down in UE texture space: negate world-up so the scans aren't upside down on walls
    nz = M._mulc(m, pz, -1.0, X + 450, 200)
    uvx = _append(m, py, nz, X + 600, 0)       # wall facing X
    uvy = _append(m, px, nz, X + 600, 100)     # wall facing Y
    uvz = _append(m, px, py, X + 600, 200)     # floor / ceiling
    tc = M._expr(m, "MaterialExpressionTextureCoordinate", X + 300, 350)
    uvm = M._mul(m, tc, M._sparam(m, "UVTiling", 1.0, X + 300, 450), X + 450, 400)
    # --- blend weights: |N|^k normalised
    nrm = M._expr(m, "MaterialExpressionVertexNormalWS", X, 600)
    an = M._unary(m, "MaterialExpressionAbs", nrm, X + 150, 600)
    a2 = M._mul(m, an, an, X + 300, 600)
    pw = M._mul(m, a2, a2, X + 450, 650)        # |N|^4: a crisp but seamless blend between projections
    tot = M._add(m, M._add(m, M._mask(m, pw, "r", X + 450, 600), M._mask(m, pw, "g", X + 450, 700), X + 600, 650),
                 M._mask(m, pw, "b", X + 450, 800), X + 750, 700)
    w = tuple(M._binop(m, "MaterialExpressionDivide", M._mask(m, pw, ch, X + 900, 600 + i * 100), tot,
                       X + 1050, 600 + i * 100) for i, ch in enumerate("rgb"))
    uv3 = (uvx, uvy, uvz)

    # --- colour
    cs = _triplanar(m, "BaseColorTex", d["color"], "SAMPLERTYPE_COLOR", uv3, w, uvm, X + 1300, -1400)
    col_tri = _blend3(m, cs, w, X + 1600, -1400, out="rgb")
    col_mesh = M._mask_rgb(m, cs[3], X + 1600, -1000)
    col = _switch(m, "UseMeshUVs", col_mesh, col_tri, X + 2100, -1200)
    # tint toward the art-directed colour: lerp(tex, lum(tex)/TexLum * Tint, TintAmount) * Brightness
    lum = M._expr(m, "MaterialExpressionDotProduct", X + 2300, -1100)
    M._link(col, "", lum, "A")
    M._link(M._expr(m, "MaterialExpressionConstant3Vector", X + 2150, -1000, constant=LC(0.2126, 0.7152, 0.0722)),
            "", lum, "B")
    rel_lum = M._binop(m, "MaterialExpressionDivide", lum, M._sparam(m, "TexLuminance", 0.25, X + 2300, -950),
                       X + 2450, -1050)
    tinted = M._mul(m, rel_lum, M._mask_rgb(m, M._vparam(m, "Tint", (1, 1, 1), X + 2300, -850), X + 2450, -850),
                    X + 2600, -1000)
    base = M._lerp(m, col, tinted, M._sparam(m, "TintAmount", 0.0, X + 2600, -850), X + 2800, -1100)
    base = M._mul(m, base, M._sparam(m, "Brightness", 1.0, X + 2800, -950), X + 2950, -1100)

    # --- normal (world space): N + sum_i w_i * plane-offset(t.xy), then normalise
    if "normal" in d:
        ns = _triplanar(m, "NormalTex", d["normal"], "SAMPLERTYPE_NORMAL", uv3, w, uvm, X + 1300, -300)
        zero = M._const(m, 0.0, X + 1600, 100)
        t = [M._unary(m, "MaterialExpressionComponentMask", ns[i], X + 1600, -300 + i * 220, r=True, g=True,
                      b=False, a=False) for i in range(3)]
        offx = _append(m, zero, t[0], X + 1750, -300)                                         # (0, tx, ty)
        offy = _append(m, _append(m, M._mask(m, t[1], "r", X + 1750, -60), zero, X + 1900, -80),
                       M._mask(m, t[1], "g", X + 1750, 20), X + 2050, -60)                    # (tx, 0, ty)
        offz = _append(m, t[2], zero, X + 1750, 140)                                          # (tx, ty, 0)
        off = M._add(m, M._add(m, M._mul(m, offx, w[0], X + 2200, -300), M._mul(m, offy, w[1], X + 2200, -60),
                               X + 2350, -200), M._mul(m, offz, w[2], X + 2200, 140), X + 2500, -100)
        tri_n = M._expr(m, "MaterialExpressionNormalize", X + 2900, -150)
        nstr = M._sparam(m, "NormalStrength", float(getattr(S, "REAL_NORMAL_STRENGTH", 1.0)), X + 2500, 0)
        M._link(M._add(m, nrm, M._mul(m, off, nstr, X + 2650, -50), X + 2800, -100), "", tri_n, "")
        mesh_t = M._expr(m, "MaterialExpressionTransform", X + 1900, 450)
        src = enum("MaterialVectorCoordTransformSource", "TRANSFORMSOURCE_TANGENT")
        dst = enum("MaterialVectorCoordTransform", "TRANSFORM_WORLD")
        if src is not None:
            set_prop(mesh_t, "transform_source_type", src)
        if dst is not None:
            set_prop(mesh_t, "transform_type", dst)
        M._link(M._mask_rgb(m, ns[3], X + 1750, 450), "", mesh_t, "")
        n_out = _switch(m, "UseMeshUVs", mesh_t, tri_n, X + 3100, -100)
        M._out(n_out, "", MP.MP_NORMAL)

    # --- roughness + AO (mask textures, R channel); scalar fallbacks when a scan has neither
    rough_s = M._sparam(m, "Roughness", 0.5, X + 2600, 600)
    if "mask" in d:
        rmask = M._mask_rgb(m, M._vparam(m, "RoughnessMask", (1, 0, 0), X + 1100, 700), X + 1250, 700)
        aomask = M._mask_rgb(m, M._vparam(m, "AOMask", (1, 0, 0), X + 1100, 1700), X + 1250, 1700)
        rs = _triplanar(m, "RoughnessTex", d["mask"], "SAMPLERTYPE_MASKS", uv3, w, uvm, X + 1300, 800)
        r_tex = _switch(m, "UseMeshUVs", _chan(m, rs[3], rmask, X + 1600, 1460),
                        _blend3(m, [_chan(m, s, rmask, X + 1450, 800 + i * 220) for i, s in enumerate(rs[:3])], w,
                                X + 1600, 800), X + 2100, 900)
        r_tex = M._add(m, M._mul(m, r_tex, M._sparam(m, "RoughnessScale", 1.0, X + 2100, 1050), X + 2250, 950),
                       M._sparam(m, "RoughnessOffset", 0.0, X + 2250, 1100), X + 2400, 1000)
        rough = M._lerp(m, rough_s, r_tex, M._sparam(m, "RoughnessTexAmount", 1.0, X + 2600, 750), X + 2800, 800)
        aos = _triplanar(m, "AOTex", d["mask"], "SAMPLERTYPE_MASKS", uv3, w, uvm, X + 1300, 1800)
        ao_tex = _switch(m, "UseMeshUVs", _chan(m, aos[3], aomask, X + 1600, 2460),
                         _blend3(m, [_chan(m, s, aomask, X + 1450, 1800 + i * 220) for i, s in enumerate(aos[:3])], w,
                                 X + 1600, 1800), X + 2100, 1900)
        ao = M._lerp(m, M._const(m, 1.0, X + 2400, 1850), ao_tex, M._sparam(m, "AOAmount", 1.0, X + 2400, 2000),
                     X + 2600, 1900)
        M._out(ao, "", MP.MP_AMBIENT_OCCLUSION)
    else:
        rough = rough_s
    rough = M._unary(m, "MaterialExpressionSaturate", rough, X + 3000, 800)
    # wet streets: pull roughness down by Wetness (the gala plaza and Riverside asphalt are rain-soaked)
    rough = M._lerp(m, rough, M._mulc(m, rough, 0.25, X + 3100, 900),
                    M._sparam(m, "Wetness", 0.0, X + 3100, 1000), X + 3250, 850)
    M._out(rough, "", MP.MP_ROUGHNESS)
    M._out(M._sparam(m, "Metallic", 0.0, X + 3250, 1100), "", MP.MP_METALLIC)
    M._out(M._sparam(m, "Specular", 0.5, X + 3250, 1200), "", MP.MP_SPECULAR)
    em = M._mul(m, M._vparam(m, "EmissiveColor", (0, 0, 0), X + 3000, 1400),
                M._sparam(m, "EmissiveStrength", 0.0, X + 3000, 1550), X + 3200, 1450)

    if ripple:
        from . import ripple_materials as RM
        om, band3, band1 = RM._ripple_terms(m, X + 600, 2800)
        base = M._lerp(m, base, M._const(m, 0.0, X + 3100, -900), band1, X + 3250, -1050)   # char before the tear
        em = M._add(m, M._add(m, em, RM._ember(m, band3, X + 3300, 1700), X + 3450, 1500),
                    RM._rim_emissive(m), X + 3600, 1500)
        M._out(om, "", MP.MP_OPACITY_MASK)
    M._out(base, "", MP.MP_BASE_COLOR)
    M._out(em, "", MP.MP_EMISSIVE_COLOR)
    return M._finish(m)


def masters():
    if not STATE["masters"]:
        for key, ripple in (("scan", False), ("ripple", True)):
            try:
                STATE["masters"][key] = build_master(ripple)
                log("built %s" % ("M_ECHO_ScanRipple" if ripple else "M_ECHO_Scan"))
            except Exception as exc:
                error("scan master %s failed: %s" % (key, exc))
                STATE["masters"][key] = None
    return STATE["masters"]


# =========================================================================== instances
def _mi_scalar(mi, name, default=None):
    try:
        names = [str(n) for n in (MEL.get_scalar_parameter_names(mi) or [])]
        if names and name not in names:
            return default
        return float(MEL.get_material_instance_scalar_parameter_value(mi, name))
    except Exception:
        return default


def _mi_vector(mi, name, default=None):
    try:
        names = [str(n) for n in (MEL.get_vector_parameter_names(mi) or [])]
        if names and name not in names:
            return default
        c = MEL.get_material_instance_vector_parameter_value(mi, name)
        return (float(c.r), float(c.g), float(c.b))
    except Exception:
        return default


def _is_ripple(mi):
    try:
        p = mi
        for _ in range(4):
            p = p.get_editor_property("parent")
            if p is None:
                return False
            if "Ripple" in p.get_name():
                return True
    except Exception:
        pass
    return False


def _set_textures(mi, files):
    tx = {}
    if files.get("diffuse") in TEX:
        tx["BaseColorTex"] = TEX[files["diffuse"]]
    n = files.get("normal_dx") or files.get("normal_gl")
    if n in TEX:
        tx["NormalTex"] = TEX[n]
    masks = {}
    arm = TEX.get(files.get("arm"))
    if files.get("rough") in TEX:
        tx["RoughnessTex"] = TEX[files["rough"]]
    elif arm is not None:                          # packed ARM: roughness lives in G
        tx["RoughnessTex"], masks["RoughnessMask"] = arm, (0, 1, 0)
    if files.get("ao") in TEX:
        tx["AOTex"] = TEX[files["ao"]]
    elif arm is not None:                          # ... and ambient occlusion in R
        tx["AOTex"], masks["AOMask"] = arm, (1, 0, 0)
    for k, t in tx.items():
        try:
            MEL.set_material_instance_texture_parameter_value(mi, k, t)
        except Exception as exc:
            warn("%s.%s: %s" % (mi.get_name(), k, exc))
    for k, v in masks.items():
        MEL.set_material_instance_vector_parameter_value(mi, k, LC(*v))
    return tx


def _static_switch(mi, name, value):
    try:
        MEL.set_material_instance_static_switch_parameter_value(mi, name, bool(value))
    except TypeError:
        MEL.set_material_instance_static_switch_parameter_value(mi, name, bool(value),
                                                                 unreal.MaterialParameterAssociation.GLOBAL_PARAMETER)
    except Exception as exc:
        warn("static switch %s on %s: %s" % (name, mi.get_name(), exc))


def _mi_in(folder, name, parent, scalars, vectors):
    mi, _ = create_asset(name, folder, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    if parent is not None:
        MEL.set_material_instance_parent(mi, parent)
    for k, v in (scalars or {}).items():
        MEL.set_material_instance_scalar_parameter_value(mi, k, float(v))
    for k, v in (vectors or {}).items():
        MEL.set_material_instance_vector_parameter_value(mi, k, LC(*v))
    return mi


def _make_mx(name, parent, scalars, vectors, files, mesh_uvs=False, folder=None):
    mi = _mi_in(folder or (S.REAL_DIR + "/Materials"), name, parent, scalars, vectors)
    if mi is None:
        return None
    tx = _set_textures(mi, files)
    if "RoughnessTex" not in tx:
        MEL.set_material_instance_scalar_parameter_value(mi, "RoughnessTexAmount", 0.0)
    if "AOTex" not in tx:
        MEL.set_material_instance_scalar_parameter_value(mi, "AOAmount", 0.0)
    _static_switch(mi, "UseMeshUVs", mesh_uvs)
    try:
        MEL.update_material_instance(mi)
    except Exception:
        pass
    save_asset(mi)
    INFO["mx"] += 1
    return mi


def build_instances():
    """One MX_<name> per procedural instance listed in the catalog, carrying its look over."""
    lock, cat = load_lock(), load_catalog()
    ms = masters()
    if ms.get("scan") is None:
        return SWAP
    for slot, e in sorted(lock.get("surfaces", {}).items()):
        spec = cat.get("surfaces", {}).get(slot, {})
        for src_name in spec.get("apply_to", []):
            src = M.get(src_name) if unreal.EditorAssetLibrary.does_asset_exist(S.MAT_DIR + "/" + src_name) else None
            if src is None:
                continue
            ripple = _is_ripple(src)
            parent = ms.get("ripple") if ripple else ms.get("scan")
            if parent is None:
                warn("%s needs the ripple scan master, which failed - left procedural" % src_name)
                continue
            base = _mi_vector(src, "BaseColor") or _mi_vector(src, "BrickColor") or (0.5, 0.5, 0.5)
            tint, _lum = source_tint(base)
            sc = {"TileSize": float(spec.get("tile_cm", 200.0)),
                  "TintAmount": 1.0 if spec.get("tint_from_source") else 0.0,
                  "Metallic": _mi_scalar(src, "Metallic", 0.0) or 0.0,
                  "Specular": _mi_scalar(src, "Specular", 0.5) or 0.5,
                  "EmissiveStrength": _mi_scalar(src, "EmissiveStrength", 0.0) or 0.0,
                  "Roughness": _mi_scalar(src, "Roughness", 0.5) or 0.5,
                  "Wetness": float(spec.get("wetness", 0.6 if ("Wet" in src_name or "Puddle" in src_name) else 0.0)),
                  "RoughnessScale": float(spec.get("roughness_scale", 1.0)),
                  "RoughnessOffset": float(spec.get("roughness_offset", 0.0)),
                  "NormalStrength": float(spec.get("normal_strength", getattr(S, "REAL_NORMAL_STRENGTH", 1.0))),
                  "Brightness": float(spec.get("brightness", 1.0))}
            if ripple:
                sc["Side"] = _mi_scalar(src, "Side", 0.0) or 0.0
            vc = {"Tint": tint}
            ec = _mi_vector(src, "EmissiveColor")
            if ec:
                vc["EmissiveColor"] = ec
            mx = _make_mx("MX_" + src_name[3:] if src_name.startswith("MI_") else "MX_" + src_name,
                          parent, sc, vc, e["files"])
            if mx is not None:
                SWAP[src_name] = mx
    _build_prop_materials(lock, cat, ms)
    log("scan instances: %d surface swaps, %d prop materials" % (len(SWAP), len(PROPS)))
    return SWAP


def _build_prop_materials(lock, cat, ms):
    folder = S.REAL_DIR + "/Materials/Props"
    for slot, e in sorted(lock.get("models", {}).items()):
        mesh = MESHES.get(slot) or _load_mesh(slot, e)
        if mesh is None:
            continue
        MESHES[slot] = mesh
        groups = e.get("material_groups") or {}
        if not groups:
            continue
        try:
            slots = [str(sm.get_editor_property("material_slot_name")) for sm in mesh.get_editor_property("static_materials")]
        except Exception:
            slots = ["0"]
        gnames = sorted(groups)

        def group_for(slot_name):
            low = slot_name.lower()
            for g in gnames:
                if g in low or low in g:
                    return g
            return gnames[0]

        for src_name in cat.get("models", {}).get(slot, {}).get("props", []):
            path = S.MAT_DIR + "/" + src_name
            if not unreal.EditorAssetLibrary.does_asset_exist(path):
                continue
            src = unreal.EditorAssetLibrary.load_asset(path)
            ripple = _is_ripple(src)
            side = (_mi_scalar(src, "Side", 0.0) or 0.0) if ripple else None
            parent = ms.get("ripple") if ripple else ms.get("scan")
            if parent is None:
                continue
            mats = []
            for sname in slots:
                g = group_for(sname)
                tag = {-1: "StateA", 1: "StateB"}.get(int(round(side)), "Base") if side is not None else "Std"
                nm = _asset_name("MXP_%s_%s_" % (slot, tag), g)
                sc = {"TintAmount": 0.0, "UVTiling": 1.0, "Specular": 0.5}
                if side is not None:
                    sc["Side"] = side
                mats.append(_make_mx(nm, parent, sc, {}, groups[g], mesh_uvs=True, folder=folder))
            PROPS[src_name] = (slot, mats)


def _load_mesh(slot, e):
    p = S.REAL_DIR + "/Props/" + slot + "/" + _asset_name("SM_", e["files"]["mesh"])
    if unreal.EditorAssetLibrary.does_asset_exist(p):
        return unreal.EditorAssetLibrary.load_asset(p)
    return None


def load_existing():
    """For a level rebuild that didn't run real_import: pick up the assets imported earlier."""
    if SWAP or SOUNDS or not have_lock():
        return bool(SWAP or SOUNDS)
    lock = load_lock()
    for slot, e in lock.get("surfaces", {}).items():
        for role in ROLE_ORDER:
            rel = e["files"].get(role)
            if rel and rel not in TEX:
                p = S.REAL_DIR + "/Surfaces/" + slot + "/" + _asset_name("T_", rel)
                if unreal.EditorAssetLibrary.does_asset_exist(p):
                    TEX[rel] = unreal.EditorAssetLibrary.load_asset(p)
    for slot, e in lock.get("hdris", {}).items():
        p = S.REAL_DIR + "/HDRI/" + _asset_name("HDR_", e["files"]["hdr"])
        if unreal.EditorAssetLibrary.does_asset_exist(p):
            CUBES[slot] = unreal.EditorAssetLibrary.load_asset(p)
    cat = load_catalog()
    for slot, e in lock.get("surfaces", {}).items():
        for src_name in cat.get("surfaces", {}).get(slot, {}).get("apply_to", []):
            nm = "MX_" + src_name[3:] if src_name.startswith("MI_") else "MX_" + src_name
            p = S.REAL_DIR + "/Materials/" + nm
            if unreal.EditorAssetLibrary.does_asset_exist(p):
                SWAP[src_name] = unreal.EditorAssetLibrary.load_asset(p)
    for slot, e in lock.get("models", {}).items():
        mesh = _load_mesh(slot, e)
        if mesh is not None:
            MESHES[slot] = mesh
        for g, roles in (e.get("material_groups") or {}).items():
            for role in ROLE_ORDER:
                rel = roles.get(role)
                p = S.REAL_DIR + "/Props/" + slot + "/" + _asset_name("T_", rel) if rel else ""
                if rel and rel not in TEX and unreal.EditorAssetLibrary.does_asset_exist(p):
                    TEX[rel] = unreal.EditorAssetLibrary.load_asset(p)
    ms = {"scan": M.load_master("M_ECHO_Scan"), "ripple": M.load_master("M_ECHO_ScanRipple")}
    if ms["scan"] is not None and MESHES and getattr(S, "REAL_PROPS", True):
        try:
            _build_prop_materials(lock, cat, ms)     # re-links the MXP_* prop materials (cheap: they exist)
        except Exception as exc:
            warn("prop materials: %s" % exc)
    for slot, e in lock.get("sounds", {}).items():
        p = S.REAL_DIR + "/Audio/" + _asset_name("A_", e["files"]["audio"])
        if unreal.EditorAssetLibrary.does_asset_exist(p):
            SOUNDS[slot] = unreal.EditorAssetLibrary.load_asset(p)
    return bool(SWAP or SOUNDS or CUBES)


# =========================================================================== apply to a level
def _cls(obj):
    try:
        return str(obj.get_class().get_name())
    except Exception:
        return ""


def _mesh_path(comp):
    try:
        sm = comp.get_editor_property("static_mesh")
        return sm.get_path_name() if sm is not None else ""
    except Exception:
        return ""


def _mesh_bounds(mesh):
    """(origin xyz, full size xyz) of a static mesh in its own space."""
    try:
        b = mesh.get_bounds()
        o, ext = b.get_editor_property("origin"), b.get_editor_property("box_extent")
        return (o.x, o.y, o.z), (2 * ext.x, 2 * ext.y, 2 * ext.z)
    except Exception:
        return (0.0, 0.0, 0.0), (100.0, 100.0, 100.0)


def _set_mats(comp, mats):
    for i, mi in enumerate(mats):
        if mi is not None:
            try:
                comp.set_material(i, mi)
            except Exception:
                pass


def _swap_prop_actor(actor, comp, slot, mats):
    mesh = MESHES.get(slot)
    if mesh is None:
        return False
    sc = actor.get_actor_scale3d()
    prim = basic_shape_size((sc.x, sc.y, sc.z))
    org, size = _mesh_bounds(mesh)
    k, swap = fit_uniform_scale(prim, size)
    loc, rot = actor.get_actor_location(), actor.get_actor_rotation()
    (x, y, z), yaw = placement((loc.x, loc.y, loc.z), rot.yaw, k, org, swap)
    comp.set_static_mesh(mesh)
    actor.set_actor_scale3d(V(k, k, k))
    actor.set_actor_location(V(x, y, z), False, True)
    actor.set_actor_rotation(unreal.Rotator(rot.roll, rot.pitch, yaw), True)
    _set_mats(comp, mats)
    return True


def _swap_prop_ism(comp, slot, mats):
    mesh = MESHES.get(slot)
    if mesh is None:
        return 0
    org, size = _mesh_bounds(mesh)
    n = int(comp.get_instance_count())
    xforms = []
    for i in range(n):
        t = comp.get_instance_transform(i, False)
        if isinstance(t, tuple):                 # some engine builds return (ok, transform)
            t = [q for q in t if hasattr(q, "get_editor_property")][0]
        s, loc = t.get_editor_property("scale3d"), t.get_editor_property("translation")
        rot = t.get_editor_property("rotation").rotator()
        k, swap = fit_uniform_scale(basic_shape_size((s.x, s.y, s.z)), size)
        (x, y, z), yaw = placement((loc.x, loc.y, loc.z), rot.yaw, k, org, swap)
        xforms.append(unreal.Transform(location=V(x, y, z), rotation=unreal.Rotator(rot.roll, rot.pitch, yaw),
                                       scale=V(k, k, k)))
    comp.set_static_mesh(mesh)
    for i, t in enumerate(xforms):
        comp.update_instance_transform(i, t, False, i == len(xforms) - 1, True)
    _set_mats(comp, mats)
    return n


def _skylight(world_actors, level_key):
    lock, cat = load_lock(), load_catalog()
    for slot, spec in cat.get("hdris", {}).items():
        if level_key not in spec.get("levels", []) or slot not in CUBES:
            continue
        for a in world_actors:
            if _cls(a) != "SkyLight":
                continue
            try:
                kc = a.get_component_by_class(unreal.SkyLightComponent)
                try:
                    if kc.get_editor_property("cubemap") == CUBES[slot]:
                        continue                 # already applied (re-run without a rebuild): don't re-scale
                except Exception:
                    pass
                st = enum("SkyLightSourceType", "SLS_SPECIFIED_CUBEMAP")
                set_prop(kc, "real_time_capture", False, quiet=True)
                if st is not None:
                    set_prop(kc, "source_type", st)
                set_prop(kc, "cubemap", CUBES[slot])
                set_prop(kc, "intensity", float(kc.get_editor_property("intensity")) *
                         float(getattr(S, "REAL_HDRI_INTENSITY", 1.0)), quiet=True)
                try:
                    kc.recapture_sky()
                except Exception:
                    pass
                INFO["skylights"] += 1
                log("sky light %s now lit by scanned HDRI %s" % (a.get_actor_label(), lock["hdris"][slot]["name"]))
            except Exception as exc:
                warn("HDRI sky light: %s" % exc)
        return


def _mark(name):
    try:
        from . import trial1_beats as TB
        m = TB.MARKS.get(name)
        return (m[0], m[1], m[2] + 220.0) if m else None
    except Exception:
        return None


def _ambience(level_key):
    """Looping ambience beds from the catalog's sounds (spatial where it gives a spot, else 2D)."""
    from .util import spawn
    cat = load_catalog()
    n = 0
    for slot, spec in sorted(cat.get("sounds", {}).items()):
        lv = (spec.get("levels") or {}).get(level_key)
        if not lv or slot not in SOUNDS:
            continue
        at = tuple(lv["at"]) if lv.get("at") else (_mark(lv["at_mark"]) if lv.get("at_mark") else None)
        try:
            a = spawn(unreal.AmbientSound, at or (0, 0, 300), (0, 0, 0), "Ambience_" + slot, "Audio")
            ac = a.get_component_by_class(unreal.AudioComponent)
            ac.set_sound(SOUNDS[slot])
            set_prop(ac, "volume_multiplier", float(lv.get("volume", 0.5)), quiet=True)
            set_prop(ac, "auto_activate", True, quiet=True)
            if at is None:
                set_prop(ac, "allow_spatialization", False, quiet=True)      # a 2D bed under the level
            else:
                set_prop(ac, "override_attenuation", True, quiet=True)
                att = unreal.SoundAttenuationSettings()
                set_prop(att, "attenuate", True, quiet=True)
                set_prop(att, "spatialize", True, quiet=True)
                shape = enum("AttenuationShape", "SPHERE")
                if shape is not None:
                    set_prop(att, "attenuation_shape", shape, quiet=True)
                set_prop(att, "attenuation_shape_extents", V(float(lv.get("radius", 2000)) * 0.4, 0, 0), quiet=True)
                set_prop(att, "falloff_distance", float(lv.get("radius", 2000)), quiet=True)
                set_prop(ac, "attenuation_overrides", att, quiet=True)
            n += 1
        except Exception as exc:
            warn("ambience %s: %s" % (slot, exc))
    INFO["ambience"] += n
    return n


def apply_current(level_key=""):
    """Swap materials / props / sky light in the level that is open now. Returns swap count."""
    if not (SWAP or SOUNDS or CUBES) and not load_existing():
        return 0
    actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()
    n_slots = n_props = 0
    props_on = bool(getattr(S, "REAL_PROPS", True))
    for a in actors:
        try:
            comps = a.get_components_by_class(unreal.StaticMeshComponent)
        except Exception:
            continue
        for c in comps:
            try:
                nm = int(c.get_num_materials())
            except Exception:
                nm = 1
            mats = []
            for i in range(max(1, nm)):
                try:
                    mt = c.get_material(i)
                    mats.append(mt.get_name() if mt is not None else "")
                except Exception:
                    mats.append("")
            first = mats[0] if mats else ""
            if props_on and first in PROPS and _mesh_path(c).startswith(BASIC_SHAPES):
                slot, pm = PROPS[first]
                try:
                    if "InstancedStaticMeshComponent" in _cls(c):
                        got = _swap_prop_ism(c, slot, pm)
                        INFO["ism_props"] += got
                        n_props += got
                        continue
                    if len(comps) == 1 and _swap_prop_actor(a, c, slot, pm):
                        n_props += 1
                        continue
                except Exception as exc:
                    warn("prop swap on %s: %s" % (a.get_actor_label(), exc))
            for i, name in enumerate(mats):
                if name in SWAP:
                    try:
                        c.set_material(i, SWAP[name])
                        n_slots += 1
                    except Exception:
                        pass
    _skylight(actors, level_key)
    n_props += _ambience(level_key) if getattr(S, "REAL_AMBIENCE", True) else 0
    INFO["slots_swapped"] += n_slots
    INFO["props_swapped"] += n_props
    INFO["maps"].append(level_key)
    log("real assets on %s: %d material slots, %d props" % (level_key or "current level", n_slots, n_props))
    return n_slots + n_props


LEVELS = (("gala", "MAP_PATH"), ("ripple", "RIPPLE_MAP_PATH"), ("trial1", "T1_MAP_PATH"), ("ch1", "CH1_MAP_PATH"),
          ("ch2", "CH2_MAP_PATH"), ("ch2f", "CH2F_MAP_PATH"))


def apply_all():
    """Open every built ECHO level, upgrade it, save it."""
    from .util import level_sub
    for key, attr in LEVELS:
        path = getattr(S, attr, "")
        if not path or not unreal.EditorAssetLibrary.does_asset_exist(path):
            continue
        try:
            if not level_sub().load_level(path):
                warn("could not open %s" % path)
                continue
            if apply_current(key):
                level_sub().save_current_level()
        except Exception as exc:
            error("real assets on %s: %s" % (path, exc))
    return INFO
