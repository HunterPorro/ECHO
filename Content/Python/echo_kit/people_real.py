"""Real, clothed humans in place of the mannequins: the Microsoft Rocketbox cast (MIT) that
Kit/tools/fetch_people.py downloads to <Project>/RawAssets/people.

    import_all()   - stage 'people' (and 'real'): textures, skeletal meshes, idle clips, materials
    pick(label)    - what gala.People.place() asks for; None means "use the mannequin"

Every avatar keeps its own skeleton, so its idle clips are imported once per avatar.
"""
import json
import os

import unreal

from . import materials as M
from . import play_assets as PA
from . import real_assets as RA
from .util import create_asset, enum, log, save_asset, set_prop, warn

DIR = "/Game/ECHO/People"
MEL = unreal.MaterialEditingLibrary
MP = unreal.MaterialProperty
# labels that are background people: they cycle through every 'guest' avatar of their gender
GUEST_PREFIXES = ("Guest_", "Balcony_", "Press_", "Mourner")
# wardrobe: role -> (linear colour) painted over the dark cloth of the body texture
DRESS = {"Female_Party_02": (0.16, 0.004, 0.008)}       # Isabella's red gown

_LOCK = {}
_TURN = {True: 0, False: 0}


def _lock():
    if "data" not in _LOCK:
        p = os.path.join(RA.raw_dir(), "people.lock.json")
        data = {}
        if os.path.exists(p):
            with open(p, "r", encoding="utf-8") as fh:
                data = json.load(fh)
        _LOCK["data"] = data
    return _LOCK["data"]


def _assets_of(folder, cls_name):
    return PA.assets_in(folder, cls_name)            # works during play as well as in the editor


# =========================================================================== import
def _texture(rel, role, folder):
    tex = RA._import(os.path.join(RA.raw_dir(), rel), folder, RA._asset_name("T_", rel))
    if tex is not None:
        RA._texture_settings(tex, role)
    return tex


def _master(name, tex_color, tex_normal, tex_mask, hair):
    m = M._new_master(name)
    M._usage(m, skeletal=True)
    uv = M._expr(m, "MaterialExpressionTextureCoordinate", -1400, 0)
    col = RA._tex_param(m, "BaseColorTex", tex_color, "SAMPLERTYPE_COLOR", uv, -1100, -300)
    rgb = M._mask_rgb(m, col, -850, -300)
    if not hair:
        # repaint dark cloth (the dress) without touching skin, which is far brighter
        lum = M._expr(m, "MaterialExpressionDotProduct", -700, -450)
        M._link(rgb, "", lum, "A")
        M._link(M._expr(m, "MaterialExpressionConstant3Vector", -850, -450,
                        constant=unreal.LinearColor(0.2126, 0.7152, 0.0722, 1.0)), "", lum, "B")
        mask = M._unary(m, "MaterialExpressionSaturate",
                        M._mulc(m, M._add(m, M._mulc(m, lum, -1.0, -600, -450), M._const(m, 0.07, -600, -520),
                                          -450, -450), 40.0, -300, -450), -150, -450)
        dress = M._mask_rgb(m, M._vparam(m, "DressColor", (0.1, 0.0, 0.0), -600, -650), -450, -650)
        dress = M._mul(m, dress, M._add(m, M._const(m, 0.5, -450, -560), M._mulc(m, lum, 14.0, -450, -540),
                                        -300, -550), -150, -600)
        rgb = M._lerp(m, rgb, dress, M._mul(m, mask, M._sparam(m, "DressAmount", 0.0, -150, -350), 0, -400),
                      150, -450)
    M._out(rgb, "", MP.MP_BASE_COLOR)
    if tex_normal is not None:
        n = RA._tex_param(m, "NormalTex", tex_normal, "SAMPLERTYPE_NORMAL", uv, -1100, 0)
        M._out(M._mask_rgb(m, n, -850, 0), "", MP.MP_NORMAL)
    # hair cards seen edge-on flare white under a lamp, so hair gets next to no shine
    rough = M._sparam(m, "Roughness", 1.0 if hair else 0.7, -850, 450)
    if tex_mask is not None:
        s = RA._tex_param(m, "SpecularTex", tex_mask, "SAMPLERTYPE_MASKS", uv, -1100, 300)
        r = M._mask(m, M._mask_rgb(m, s, -900, 300), "r", -750, 300)
        rough = M._add(m, rough, M._mulc(m, r, -0.35, -600, 300), -450, 400)
    M._out(rough, "", MP.MP_ROUGHNESS)
    M._out(M._sparam(m, "Specular", 0.04 if hair else 0.35, -450, 550), "", MP.MP_SPECULAR)
    if hair:
        set_prop(m, "blend_mode", unreal.BlendMode.BLEND_MASKED)
        set_prop(m, "two_sided", True)
        set_prop(m, "opacity_mask_clip_value", 0.33, quiet=True)
        M._out(col, "A", MP.MP_OPACITY_MASK)
    return M._finish(m)


def _instance(folder, name, parent, textures, avatar):
    mi, _ = create_asset(name, folder, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    MEL.set_material_instance_parent(mi, parent)
    for param, tex in textures.items():
        if tex is not None:
            MEL.set_material_instance_texture_parameter_value(mi, param, tex)
    if avatar in DRESS:
        r, g, b = DRESS[avatar]
        MEL.set_material_instance_vector_parameter_value(mi, "DressColor", unreal.LinearColor(r, g, b, 1.0))
        MEL.set_material_instance_scalar_parameter_value(mi, "DressAmount", 1.0)
    else:
        MEL.set_material_instance_scalar_parameter_value(mi, "DressAmount", 0.0)   # clear an earlier paint
    try:
        MEL.update_material_instance(mi)
    except Exception:
        pass
    save_asset(mi)
    return mi


def _task(src, dest, options):
    t = unreal.AssetImportTask()
    t.set_editor_property("filename", src.replace("\\", "/"))
    t.set_editor_property("destination_path", dest)
    for k in ("automated", "replace_existing", "save"):
        t.set_editor_property(k, True)
    t.set_editor_property("options", options)
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])


def _mesh_options():
    ui = unreal.FbxImportUI()
    set_prop(ui, "import_mesh", True)
    set_prop(ui, "import_as_skeletal", True)
    set_prop(ui, "mesh_type_to_import", unreal.FBXImportType.FBXIT_SKELETAL_MESH)
    set_prop(ui, "import_materials", False)
    set_prop(ui, "import_textures", False)
    set_prop(ui, "import_animations", False)
    set_prop(ui, "create_physics_asset", False)
    return ui


def _anim_options(skeleton):
    ui = unreal.FbxImportUI()
    set_prop(ui, "import_mesh", False)
    set_prop(ui, "import_as_skeletal", True)
    set_prop(ui, "mesh_type_to_import", unreal.FBXImportType.FBXIT_ANIMATION)
    set_prop(ui, "import_animations", True)
    set_prop(ui, "import_materials", False)
    set_prop(ui, "import_textures", False)
    set_prop(ui, "skeleton", skeleton)
    return ui


def _dress_mesh(mesh, mats):
    """Put our instances on the mesh's own slots, matched by the slot name (…_body / _head / _opacity)."""
    out = []
    for slot in mesh.get_editor_property("materials"):
        name = str(slot.get_editor_property("material_slot_name")).lower()
        key = "opacity" if "opacity" in name else ("head" if "head" in name else "body")
        if mats.get(key) is not None:
            slot.set_editor_property("material_interface", mats[key])
        else:
            warn("%s: no material for slot '%s'" % (mesh.get_name(), name))
        out.append(slot)
    mesh.set_editor_property("materials", out)
    save_asset(mesh)


def import_all():
    lock = _lock()
    if not lock.get("avatars"):
        warn("no RawAssets/people.lock.json - setup.ps1 -FetchAssets downloads the cast")
        return 0
    # the classic FBX importer honours FbxImportUI (skeleton choice for the clips)
    unreal.SystemLibrary.execute_console_command(None, "Interchange.FeatureFlags.Import.FBX 0")
    masters = {}
    done = 0
    for name, a in sorted(lock["avatars"].items()):
        folder = DIR + "/" + name
        tx = a["textures"]
        tex = {}
        for key, rel in tx.items():
            part, kind = key.split("_", 1)
            role = {"color": "diffuse", "normal": "normal_dx", "specular": "rough"}[kind]
            tex[key] = _texture(rel, role, folder + "/Textures")
        if tex.get("body_color") is None:
            warn("avatar %s: no body texture - skipped" % name)
            continue
        if "skin" not in masters:
            masters["skin"] = _master("M_ECHO_Person", tex["body_color"], tex.get("body_normal"),
                                      tex.get("body_specular"), hair=False)
        if "hair" not in masters and tex.get("opacity_color") is not None:
            masters["hair"] = _master("M_ECHO_PersonHair", tex["opacity_color"], None, None, hair=True)
        mats = {}
        for part in ("body", "head"):
            mats[part] = _instance(folder, "MI_%s_%s" % (name, part), masters["skin"],
                                   {"BaseColorTex": tex.get(part + "_color"), "NormalTex": tex.get(part + "_normal"),
                                    "SpecularTex": tex.get(part + "_specular")},
                                   # the gown paint is for dark cloth; on the head it would paint dark hair too
                                   name if part == "body" else "")
        if tex.get("opacity_color") is not None:
            mats["opacity"] = _instance(folder, "MI_%s_hair" % name, masters["hair"],
                                        {"BaseColorTex": tex["opacity_color"]}, "")
        if not _assets_of(folder, "SkeletalMesh"):
            _task(os.path.join(RA.raw_dir(), a["mesh"]), folder, _mesh_options())
        meshes = _assets_of(folder, "SkeletalMesh")
        if not meshes:
            warn("avatar %s: skeletal mesh did not import" % name)
            continue
        mesh = meshes[0]
        _dress_mesh(mesh, mats)
        skeleton = mesh.get_editor_property("skeleton")
        anim_dir = folder + "/Anims"
        if not unreal.EditorAssetLibrary.does_directory_exist(anim_dir):
            for rel in lock["animations"]["female" if a["female"] else "male"]:
                _task(os.path.join(RA.raw_dir(), rel), anim_dir, _anim_options(skeleton))
        for kind, sub in (("walks", "/Walk"), ("runs", "/Run")):
            rel = (lock.get(kind) or {}).get("female" if a["female"] else "male")
            if rel and not unreal.EditorAssetLibrary.does_directory_exist(folder + sub):
                _task(os.path.join(RA.raw_dir(), rel), folder + sub, _anim_options(skeleton))
                for clip in _assets_of(folder + sub, "AnimSequence"):
                    set_prop(clip, "enable_root_motion", False, quiet=True)   # the game moves the actor,
                    set_prop(clip, "force_root_lock", True)                   # so the clip stays in place
                    save_asset(clip)
        b = mesh.get_bounds()
        ext = b.get_editor_property("box_extent")
        log("person %s: %.0f cm tall, %d idle clips" % (name, 2 * ext.z, len(_assets_of(anim_dir, "AnimSequence"))))
        done += 1
    unreal.EditorAssetLibrary.save_directory(DIR, only_if_is_dirty=True, recursive=True)
    log("real people imported: %d" % done)
    return done


# =========================================================================== casting
def walk_clip(label, sub="/Walk"):
    """The walk (or "/Run") cycle imported for whoever is cast as `label`, or None."""
    for name, a in sorted((_lock().get("avatars") or {}).items()):
        if label in a["roles"]:
            clips = []
            if PA.has_folder(DIR + "/" + name + sub):
                clips = _assets_of(DIR + "/" + name + sub, "AnimSequence")
            return clips[0] if clips else None
    return None


def gait(speed):
    """Which clip a player moving at `speed` cm/s should play, and how fast."""
    if speed < 15.0:
        return "idle", 1.0
    if speed < 300.0:
        return "walk", max(0.6, min(2.0, speed / 135.0))
    return "run", max(0.8, min(1.5, speed / 380.0))


_PAWN = {}          # pawn name -> (label, gait, clips)


def drive_pawn(pawn, label, female):
    """Play `label`'s avatar as the player: swap the mesh once, then idle / walk / run by speed. Call every
    tick. False means no such avatar is imported (keep the mannequin)."""
    try:
        comp = pawn.get_component_by_class(unreal.SkeletalMeshComponent)
        key = pawn.get_name()
        have = _PAWN.get(key)
        if have is None or have[0] != label:
            got = pick(label, female, None)                       # named roles never draw from the rng
            if got is None:
                return False
            mesh, idles = got
            try:
                comp.set_skeletal_mesh_asset(mesh)
            except Exception:
                comp.set_skeletal_mesh(mesh)
            comp.set_editor_property("override_materials", [])
            comp.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE)
            clips = {"idle": idles[0][0] if idles else None, "walk": walk_clip(label),
                     "run": walk_clip(label, "/Run")}
            have = _PAWN[key] = (label, None, clips)
        v = pawn.get_velocity()
        want, rate = gait((v.x * v.x + v.y * v.y) ** 0.5)
        clip = have[2].get(want) or have[2].get("walk") or have[2].get("idle")
        if clip is None:
            return True
        if have[1] != want:
            comp.play_animation(clip, True)
            _PAWN[key] = (label, want, have[2])
        comp.set_play_rate(rate)
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO] player avatar %s: %s" % (label, exc))
        return False


def forget_pawns():
    _PAWN.clear()


def pick(label, female, rng):
    """(skeletal mesh, [(anim, length)]) for this person, or None for the mannequin."""
    avatars = _lock().get("avatars") or {}
    if not avatars or not label:
        return None
    named = [n for n, a in sorted(avatars.items()) if label in a["roles"]]
    if named:
        name = named[0]
    else:
        if not label.startswith(GUEST_PREFIXES):
            return None
        pool = [n for n, a in sorted(avatars.items()) if "guest" in a["roles"] and a["female"] == bool(female)]
        if not pool:
            return None
        name = pool[_TURN[bool(female)] % len(pool)]
        _TURN[bool(female)] += 1
    folder = DIR + "/" + name
    if not PA.has_folder(folder):
        return None
    meshes = _assets_of(folder, "SkeletalMesh")
    if not meshes:
        return None
    anims = [(a, float(a.get_play_length())) for a in _assets_of(folder + "/Anims", "AnimSequence")]
    return meshes[0], anims
