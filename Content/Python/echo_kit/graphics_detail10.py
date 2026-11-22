"""Graphics detail — tenth pass, H31-H35 historic maps (Nov 22, 2026).

What this is: the second graphics pass of the sixth batch of 10
Hunter set ("do 5 more", "next sprint focus on detail and visuals").
Pass 8 dressed the H26-H30 maps; this pass dresses the five new
H31-H35 maps — Boston 1876 (Bell's workshop), Menlo Park 1879
(Edison's laboratory), Kitty Hawk 1903 (the Wrights' dunes),
Harbour Grace 1932 (Earhart's field), and the Moon 1969 (the Eagle's
landing site) — 6 more real textures, three real prop models (the
wall telephone, the light bulb, the binoculars), a derelict-airfield
HDRI for Harbour Grace, and 30 more dressing items using the new
materials, plus lighting polish tying them into the rigs.

The five maps: L_Historic_Boston1876, L_Historic_MenloPark1879,
L_Historic_KittyHawk1903, L_Historic_HarbourGrace1932,
L_Historic_Moon1969. Their lighting rigs and establishing shots
already live in graphics_detail3.py since sprint 1 of this batch;
this pass adds the material layer on top of them.

This pass also continues the Blender line: four more bpy scripts
under Kit/blender/ (a simplified Wright Flyer biplane, an 1876
telephone box, an Edison lab bench with a bulb rig, and a 1969 lunar
module leg section). See section 7 of Docs/design-realism-10.md and
Kit/blender/README.md.

What it is NOT: an Unreal import. Nothing here ran in Unreal Editor,
no .uasset exists for any of it, and no in-engine screenshot exists.
The import is Hunter's laptop step (Docs/ASSETS-SOURCED.md §4).

Licence: every downloaded file is Poly Haven CC0 (commercial use,
no attribution required), verified at https://polyhaven.com/license.
Every file is recorded with URL + md5 + sha256 + size in
Content/ECHO/Imported/MANIFEST.json. No login was used anywhere.
The Poly Haven API was up for this pass, so slugs and md5s came
from https://api.polyhaven.com/files/<slug> directly.

No reused keys this pass: all six texture slugs were checked against
the on-disk catalogue before download and none was already sourced —
the one-slug-one-key check in echo_validate._sourced still guards it.
Note the near-misses: sand_01, grass_ground, and metal_plate were
already on disk since earlier passes, so this pass uses
coast_sand_01, sparse_grass, and brick_wall_001 instead — different
slugs, different files, no re-keying.

Honest measurements (64x64 downsample average RGB of the diff):
  - MI_Sand_Coast (coast_sand_01) averages #81725B — warm mid-brown
    grey sand, as advertised: pale dune sand, not white beach sand.
  - MI_Moon_Regolith (moon_01) averages #7D766C — mid grey-BROWN,
    NOT grey. The lunar surface reads warm, not cold — the cold grey
    moon is still unsourced; this is the warm grey-brown one.
  - MI_Brick_Wall_1876 (brick_wall_001) averages #644A3B — dark warm
    brown brick, NOT red. The red brick wall is still unsourced;
    this is the brown one (MI_Brick_Red is the standard red brick).
  - MI_Wood_Planks_Brown (brown_planks_03) averages #6B6359 — mid
    grey-brown, NOT brown. The warm brown planks are still
    unsourced; this is the grey-brown one.
  - MI_Grass_Sparse (sparse_grass) averages #4F3D15 — dark
    olive-brown, NOT green. The green field is still unsourced;
    this is dry, sparse, late-autumn grass.
  - MI_Dirt_Floor (dirt_floor) averages #B68B63 — warm tan dirt,
    as advertised.
"""
import os
import re

try:
    import unreal
except ImportError:  # offline / validator
    unreal = None

_HEX = re.compile(r"^#[0-9a-fA-F]{6}$")

IMPORTED = "Content/ECHO/Imported"

# ------------------------------------------------------------------ catalogue
# key -> {slug, res, source, licence, folder, files, use, tuning}
# tuning: roughness (0-1), metalness (0-1), normal_strength (0-1),
# base_colour (hex, measured average RGB of the diff, 64x64 downsample).
EXTENDED_CATALOGUE_10 = {
    "MI_Sand_Coast": {"slug": "coast_sand_01", "res": "2k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/coast_sand_01/", "files": ["diff", "rough", "normal"],
        "use": "Coast sand - Kitty Hawk dunes and beach, Harbour Grace shore",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#81725B"},
        "note": "Warm mid-brown grey sand (#81725B) - pale dune sand, not white beach sand; sand_01 was already on disk, this is a different slug."},
    "MI_Moon_Regolith": {"slug": "moon_01", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/moon_01/", "files": ["diff", "rough", "normal"],
        "use": "Moon regolith - the Eagle's landing site, Sea of Tranquility surface",
        "tuning": {"roughness": 1.0, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#7D766C"},
        "note": "Mid grey-brown (#7D766C), NOT grey - the lunar surface reads warm, not cold; the cold grey moon is still unsourced."},
    "MI_Brick_Wall_1876": {"slug": "brick_wall_001", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/brick_wall_001/", "files": ["diff", "rough", "normal"],
        "use": "Brick wall - Boston 1876 workshop walls, Menlo Park lab walls",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#644A3B"},
        "note": "Dark warm brown brick (#644A3B), NOT red - the red brick wall is still unsourced; MI_Brick_Red is the standard red brick."},
    "MI_Wood_Planks_Brown": {"slug": "brown_planks_03", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/brown_planks_03/", "files": ["diff", "rough", "normal"],
        "use": "Brown planks - Boston workshop floor and bench, Menlo Park bench, Kitty Hawk launch rail",
        "tuning": {"roughness": 0.7, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#6B6359"},
        "note": "Mid grey-brown (#6B6359), NOT brown - the warm brown planks are still unsourced; this is the grey-brown one."},
    "MI_Grass_Sparse": {"slug": "sparse_grass", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/sparse_grass/", "files": ["diff", "rough", "normal"],
        "use": "Sparse grass - Harbour Grace field, Kitty Hawk dune grass, Menlo Park yard edge",
        "tuning": {"roughness": 1.0, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#4F3D15"},
        "note": "Dark olive-brown (#4F3D15), NOT green - dry, sparse, late-autumn grass; grass_ground was already on disk, this is a different slug."},
    "MI_Dirt_Floor": {"slug": "dirt_floor", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/dirt_floor/", "files": ["diff", "rough", "normal"],
        "use": "Dirt floor - Menlo Park yard and lab floor, Kitty Hawk camp, Harbour Grace takeoff strip",
        "tuning": {"roughness": 1.0, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#B68B63"},
        "note": "Warm tan dirt (#B68B63) - the yard stops being plain greybox ground."},
}

# ------------------------------------------------------------------ HDRI
HDRI_ENVIRONMENTS_10 = {
    "derelict_airfield_01": {"file": IMPORTED + "/PolyHaven/HDRIs/derelict_airfield_01/derelict_airfield_01_1k.hdr",
        "use": "Derelict airfield sky - Harbour Grace 1932, overcast morning over the field",
        "maps": ["L_Historic_HarbourGrace1932"], "states": ["S3"],
        "exposure": 1.0, "rotation_yaw": 0.0, "sky_light_intensity": 0.5,
        "note": "Harbour Grace finally has its own sky: low overcast light over a grass field, not the storm sky or the sunset — the Vega waits on the strip."},
}
HDRI_TO_PULL_10 = {}

# ------------------------------------------------------------------ lighting polish
LIGHTING_POLISH_10 = {
    "L_Historic_Boston1876": {"hdri": None, "key_lux": 28.0, "fill_lux": 10.0,
        "note": "Warm workshop interior, gaslight key: the dark brown brick wall goes warm under it, the grey-brown planks read as workbench wood — the wall telephone is the bright object."},
    "L_Historic_MenloPark1879": {"hdri": None, "key_lux": 30.0, "fill_lux": 11.0,
        "note": "Warm lab interior: the tan dirt floor is the one soft surface, the brick wall goes dark behind the bench — the bulb rig is the bright object, the first light that stays on."},
    "L_Historic_KittyHawk1903": {"hdri": None, "key_lux": 750.0, "fill_lux": 260.0,
        "note": "December midday coastal sun, no HDRI: the pale dune sand goes near-white in the key, the dune grass stays dark olive — the Flyer on its rail is the bright object."},
    "L_Historic_HarbourGrace1932": {"hdri": "derelict_airfield_01", "key_lux": 500.0, "fill_lux": 180.0,
        "note": "Overcast airfield morning from the airfield HDRI: the sparse grass field reads dry olive under flat light, the dirt strip is the warm line through it — the red Vega is the bright object."},
    "L_Historic_Moon1969": {"hdri": None, "key_lux": 950.0, "fill_lux": 8.0,
        "note": "Harsh unfiltered sun, near-black fill (no atmosphere): the grey-brown regolith goes hard bright in the key and falls off a cliff in shadow — the LM leg and the footprints are the bright objects."},
}

# ------------------------------------------------------------------ dressing (extra, pass 10)
# Same shape as graphics_detail.DRESSING_EXTRA: map -> [(label, centre,
# size, material_key, colour_hex, room/district, states)].
# Fictional names only — never real brands.
DRESSING_EXTRA_10 = {
    "L_Historic_Boston1876": [
        ("BrickWorkshopWall", (800, 0, 200), (40, 1400, 350), "MI_Brick_Wall_1876", "#644A3B", "Workshop", None),
        ("PlankWorkshopFloor", (800, 0, 3), (1200, 1400, 4), "MI_Wood_Planks_Brown", "#6B6359", "Workshop", None),
        ("DirtBostonStreet", (-1500, 0, 3), (1800, 4000, 4), "MI_Dirt_Floor", "#B68B63", "Street", None),
        ("BrickAtticWall", (-200, 0, 200), (40, 1800, 300), "MI_Brick_Wall_1876", "#644A3B", "Attic", None),
        ("PlankAtticFloor", (-200, 0, 3), (800, 1800, 4), "MI_Wood_Planks_Brown", "#6B6359", "Attic", None),
        ("BrickStreetWall", (-1800, 1500, 200), (40, 800, 350), "MI_Brick_Wall_1876", "#644A3B", "Street", None),
    ],
    "L_Historic_MenloPark1879": [
        ("BrickLabWall", (800, 0, 200), (40, 1400, 350), "MI_Brick_Wall_1876", "#644A3B", "Lab", None),
        ("DirtLabFloor", (800, 0, 3), (1200, 1400, 4), "MI_Dirt_Floor", "#B68B63", "Lab", None),
        ("PlankBenchTop", (1000, 300, 110), (320, 220, 20), "MI_Wood_Planks_Brown", "#6B6359", "Lab", None),
        ("DirtMenloYard", (-200, 0, 3), (800, 1800, 4), "MI_Dirt_Floor", "#B68B63", "Yard", None),
        ("GrassYardEdge", (-200, 1500, 3), (800, 600, 4), "MI_Grass_Sparse", "#4F3D15", "Yard", None),
        ("BrickMenloStreetWall", (-1800, -1500, 200), (40, 800, 350), "MI_Brick_Wall_1876", "#644A3B", "Street", None),
    ],
    "L_Historic_KittyHawk1903": [
        ("SandDunes", (800, 0, 3), (1200, 1400, 4), "MI_Sand_Coast", "#81725B", "Dunes", None),
        ("SandBeach", (-1500, 0, 3), (1800, 4000, 4), "MI_Sand_Coast", "#81725B", "Beach", None),
        ("DirtCampFloor", (-200, 0, 3), (800, 1800, 4), "MI_Dirt_Floor", "#B68B63", "Camp", None),
        ("SandCampEdge", (-200, 1200, 3), (800, 600, 4), "MI_Sand_Coast", "#81725B", "Camp", None),
        ("GrassDuneEdge", (1400, 1200, 3), (400, 600, 4), "MI_Grass_Sparse", "#4F3D15", "Dunes", None),
        ("PlankLaunchRail", (1000, 300, 5), (600, 60, 10), "MI_Wood_Planks_Brown", "#6B6359", "Dunes", None),
    ],
    "L_Historic_HarbourGrace1932": [
        ("GrassHarbourField", (800, 0, 3), (1200, 1400, 4), "MI_Grass_Sparse", "#4F3D15", "Field", None),
        ("SandHarbourShore", (-1500, 0, 3), (1800, 4000, 4), "MI_Sand_Coast", "#81725B", "Shore", None),
        ("DirtHangarFloor", (-200, 0, 3), (800, 1800, 4), "MI_Dirt_Floor", "#B68B63", "Hangar", None),
        ("GrassFieldEdge", (1400, -1200, 3), (400, 600, 4), "MI_Grass_Sparse", "#4F3D15", "Field", None),
        ("PlankHangarWall", (-200, 900, 200), (800, 40, 300), "MI_Wood_Planks_Brown", "#6B6359", "Hangar", None),
        ("DirtTakeoffStrip", (800, -700, 4), (1200, 300, 4), "MI_Dirt_Floor", "#B68B63", "Field", None),
    ],
    "L_Historic_Moon1969": [
        ("RegolithSurface", (800, 0, 3), (1200, 1400, 4), "MI_Moon_Regolith", "#7D766C", "Surface", None),
        ("RegolithField", (-1500, 0, 3), (1800, 4000, 4), "MI_Moon_Regolith", "#7D766C", "Regolith", None),
        ("RegolithLMFloor", (-200, 0, 3), (800, 1800, 4), "MI_Moon_Regolith", "#7D766C", "LM", None),
        ("RegolithCraterRim", (1400, 1200, 10), (400, 400, 20), "MI_Moon_Regolith", "#7D766C", "Surface", None),
        ("RegolithFootprintTrail", (0, 0, 4), (1600, 120, 4), "MI_Moon_Regolith", "#7D766C", "Surface", None),
        ("MoonRockOutcrop", (-1800, 1500, 50), (300, 300, 100), "MI_Moon_Regolith", "#7D766C", "Regolith", None),
    ],
}

# ------------------------------------------------------------------ model placements
MODEL_PLACEMENTS_10 = {
    "vintage_telephone_wall_clock": [
        ("L_Historic_Boston1876", (1000, 300, 0), 0.0, 1.0, "Workshop"),
        ("L_Historic_Boston1876", (-200, 0, 0), 180.0, 1.0, "Attic"),
    ],
    "lightbulb_01": [
        ("L_Historic_MenloPark1879", (1000, 300, 0), 0.0, 1.0, "Lab"),
        ("L_Historic_MenloPark1879", (600, -300, 0), 90.0, 1.0, "Lab"),
    ],
    "binoculars": [
        ("L_Historic_KittyHawk1903", (1000, 300, 0), 0.0, 1.0, "Dunes"),
        ("L_Historic_HarbourGrace1932", (800, 0, 0), 0.0, 1.0, "Field"),
    ],
}


def extended_dressing_plan10(map_name):
    """Pure: this pass's dressing entries for a map, as spawn specs."""
    if map_name not in DRESSING_EXTRA_10:
        raise ValueError("no pass-10 dressing for map %s" % map_name)
    out = []
    for label, centre, size, mat, colour, room, states in DRESSING_EXTRA_10[map_name]:
        out.append({"map": map_name, "label": label, "centre": tuple(centre),
                    "size": tuple(size), "material": mat, "colour": colour,
                    "room": room, "states": list(states) if states else None})
    return out


def apply_dressing_extra10(w, map_name):
    """Editor: spawn this pass's dressing boxes for a map, tagged
    ECHO.Dress.<map>.<label> (+ ECHO.State.<sid> per state).
    Returns the spawned actors (empty offline)."""
    if unreal is None:
        return []
    from . import util as U
    from . import materials as M
    spawned = []
    for spec in extended_dressing_plan10(map_name):
        try:
            mat = None
            try:
                mat = M.get(spec["material"])
            except Exception:
                mat = None
            a = U.box(spec["centre"], spec["size"], mat,
                      label="Dress10_%s" % spec["label"], folder="Design/Dressing10")
            tags = ["ECHO.Dress", "ECHO.Dress." + map_name,
                    "ECHO.Dress." + spec["label"]]
            if spec["states"]:
                tags.append("ECHO.StateActor")
                tags += ["ECHO.State." + s for s in spec["states"]]
            else:
                tags += ["ECHO.StateActor", "ECHO.State.Base"]
            try:
                cur = list(a.get_editor_property("tags") or [])
                cur += [unreal.Name(t) for t in tags]
                a.set_editor_property("tags", cur)
            except Exception as exc:
                U.warn("dressing10 tagging %s: %s" % (spec["label"], exc))
            spawned.append(a)
        except Exception as exc:
            U.warn("dressing10 %s (%s): %s" % (spec["label"], map_name, exc))
    U.log("dressing10 applied: %s (%d items)" % (map_name, len(spawned)))
    return spawned


def validate_graphics_detail10():
    """Offline checks for this pass. Returns a list of error strings."""
    errors = []
    try:
        from . import visual_design as VD
        from . import graphics_detail as G2
        from . import graphics_detail3 as G3
        from . import graphics_detail4 as G4
        from . import graphics_detail5 as G5
        from . import graphics_detail6 as G6
        from . import graphics_detail7 as G7
        from . import graphics_detail8 as G8
        from . import graphics_detail9 as G9
        from . import timeline as TL
    except Exception:
        try:
            import sys
            sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            import echo_kit.visual_design as VD
            import echo_kit.graphics_detail as G2
            import echo_kit.graphics_detail3 as G3
            import echo_kit.graphics_detail4 as G4
            import echo_kit.graphics_detail5 as G5
            import echo_kit.graphics_detail6 as G6
            import echo_kit.graphics_detail7 as G7
            import echo_kit.graphics_detail8 as G8
            import echo_kit.graphics_detail9 as G9
            import echo_kit.timeline as TL
        except Exception as exc:
            return ["graphics10 imports failed: %s" % exc]
    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    # Catalogue: tuning in range, hex base colour, licence, files on disk
    # (res-aware: <slug>_<kind>_<res>.jpg, normal saved from nor_dx).
    for key, rec in EXTENDED_CATALOGUE_10.items():
        t = rec.get("tuning", {})
        for f in ("roughness", "metalness", "normal_strength"):
            v = t.get(f)
            if v is None or not (0.0 <= v <= 1.0):
                errors.append("graphics10 %s tuning %s %s out of range" % (key, f, v))
        if not _HEX.match(t.get("base_colour", "")):
            errors.append("graphics10 %s base_colour %s is not hex" % (key, t.get("base_colour")))
        if not rec.get("licence"):
            errors.append("graphics10 %s missing licence" % key)
        if rec.get("res") not in ("1k", "2k"):
            errors.append("graphics10 %s res %s is not 1k or 2k" % (key, rec.get("res")))
        folder = rec.get("folder")
        if folder:
            slug = rec["slug"]
            for kind in rec["files"]:
                fname = "%s_%s_%s.jpg" % (slug, kind, rec["res"])
                if not os.path.isfile(os.path.join(repo, folder, fname)):
                    errors.append("graphics10 %s missing file %s" % (key, fname))
    # No key collision with the pass-2/3/4/5/6/7/8/9 extended catalogues,
    # the derived keys, or the base catalogue.
    for key in EXTENDED_CATALOGUE_10:
        if (key in G2.EXTENDED_CATALOGUE or key in G3.EXTENDED_CATALOGUE_3
                or key in G4.EXTENDED_CATALOGUE_4 or key in G4.DERIVED_BLUE_TILE
                or key in G3.DERIVED_GLASS or key in G5.EXTENDED_CATALOGUE_5
                or key in G6.EXTENDED_CATALOGUE_6 or key in G6.REUSED_KEYS_6
                or key in G7.EXTENDED_CATALOGUE_7 or key in G8.EXTENDED_CATALOGUE_8
                or key in G9.EXTENDED_CATALOGUE_9
                or key in VD.MATERIAL_CATALOGUE):
            errors.append("graphics10 catalogue key %s collides with an earlier catalogue" % key)
    # Honest measurements: the keys whose names lie about their colour
    # must keep their measured averages (the validator pins them so a
    # later pass cannot silently re-tint them in the docs).
    if EXTENDED_CATALOGUE_10["MI_Moon_Regolith"]["tuning"]["base_colour"] != "#7D766C":
        errors.append("graphics10 moon regolith base_colour is not the measured #7D766C")
    if EXTENDED_CATALOGUE_10["MI_Brick_Wall_1876"]["tuning"]["base_colour"] != "#644A3B":
        errors.append("graphics10 1876 brick base_colour is not the measured #644A3B")
    if EXTENDED_CATALOGUE_10["MI_Wood_Planks_Brown"]["tuning"]["base_colour"] != "#6B6359":
        errors.append("graphics10 brown planks base_colour is not the measured #6B6359")
    if EXTENDED_CATALOGUE_10["MI_Grass_Sparse"]["tuning"]["base_colour"] != "#4F3D15":
        errors.append("graphics10 sparse grass base_colour is not the measured #4F3D15")
    if EXTENDED_CATALOGUE_10["MI_Sand_Coast"]["tuning"]["base_colour"] != "#81725B":
        errors.append("graphics10 coast sand base_colour is not the measured #81725B")
    if EXTENDED_CATALOGUE_10["MI_Dirt_Floor"]["tuning"]["base_colour"] != "#B68B63":
        errors.append("graphics10 dirt floor base_colour is not the measured #B68B63")
    # HDRIs exist on disk; maps are real; states are timeline states
    # or anchor eras. No HDRI left to pull.
    known_maps = set(VD.MAP_PALETTE) | set(G3.LIGHTING_RIGS_3) | {"L_Anchor_Steppe"}
    anchor_eras = {"A2008", "A1989", "A1900", "A2010", "A0800", "A1100"}
    for slug, rec in HDRI_ENVIRONMENTS_10.items():
        if not os.path.isfile(os.path.join(repo, rec["file"])):
            errors.append("graphics10 HDRI %s missing file %s" % (slug, rec["file"]))
        for m in rec["maps"]:
            if m not in known_maps:
                errors.append("graphics10 HDRI %s names unknown map %s" % (slug, m))
        for s in rec["states"]:
            if s not in TL.STATES and s not in anchor_eras:
                errors.append("graphics10 HDRI %s names unknown state %s" % (slug, s))
    if HDRI_TO_PULL_10:
        errors.append("graphics10 still has HDRIs to pull: %s" % sorted(HDRI_TO_PULL_10))
    # Lighting polish: hdri (if any) is a pass-10 HDRI, lux in range.
    # The Moon's fill is near-black on purpose (no atmosphere).
    for map_name, spec in LIGHTING_POLISH_10.items():
        if spec["hdri"] and spec["hdri"] not in HDRI_ENVIRONMENTS_10:
            errors.append("graphics10 polish %s names unknown HDRI %s" % (map_name, spec["hdri"]))
        if not (0.0 <= spec["key_lux"] <= 1000.0 and 0.0 <= spec["fill_lux"] <= 1000.0):
            errors.append("graphics10 polish %s lux out of range" % map_name)
    # Dressing 10: material known (pass-10, pass-9, pass-8, pass-7,
    # pass-6, pass-5, pass-4, pass-3, pass-2 or base), colour hex,
    # centre in map bounds, no label collision with base or
    # pass-2/3/4/5/6/7/8/9 dressing on that map, states are real
    # timeline states.
    try:
        from . import intro_beats as IB
        from . import quest_beats as QB
        from . import josh_beats as JB
        from . import anchors_beats as AB
        from . import historic_beats as HB
        from . import rivers_beats as RB
        from . import trials_beats as TB
    except Exception:
        import sys
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        from echo_kit import intro_beats as IB
        from echo_kit import quest_beats as QB
        from echo_kit import josh_beats as JB
        from echo_kit import anchors_beats as AB
        from echo_kit import historic_beats as HB
        from echo_kit import rivers_beats as RB
        from echo_kit import trials_beats as TB
    bounds = {}
    bounds.update(IB.MAP_BOUNDS)
    bounds.update(QB.MAP_BOUNDS)
    bounds.update(JB.MAP_BOUNDS)
    bounds.update(AB.MAP_BOUNDS)
    bounds.update(HB.MAP_BOUNDS)
    bounds.update(RB.MAP_BOUNDS)
    bounds.update(TB.MAP_BOUNDS)
    bounds["L_Prologue_Gala"] = (0.0, 6000.0, -2000.0, 2000.0, 0.0, 1400.0)
    bounds["L_Trial1_Riverside2008"] = (-2850.0, 2350.0, -1500.0, 4200.0, 0.0, 900.0)
    known_materials = (set(EXTENDED_CATALOGUE_10) | set(G9.EXTENDED_CATALOGUE_9)
                       | set(G8.EXTENDED_CATALOGUE_8)
                       | set(G7.EXTENDED_CATALOGUE_7)
                       | set(G6.EXTENDED_CATALOGUE_6) | set(G6.REUSED_KEYS_6)
                       | set(G5.EXTENDED_CATALOGUE_5)
                       | set(G4.EXTENDED_CATALOGUE_4) | set(G4.DERIVED_BLUE_TILE)
                       | set(G3.EXTENDED_CATALOGUE_3) | set(G3.DERIVED_GLASS)
                       | set(G2.EXTENDED_CATALOGUE) | set(VD.MATERIAL_CATALOGUE))
    for map_name, items in DRESSING_EXTRA_10.items():
        if map_name not in bounds:
            errors.append("graphics10 dressing map %s has no bounds" % map_name)
            continue
        mnx, mxx, mny, mxy = bounds[map_name][:4]
        base_labels = {label for label, *_ in VD.DRESSING.get(map_name, [])}
        base_labels |= {label for label, *_ in G2.DRESSING_EXTRA.get(map_name, [])}
        base_labels |= {label for label, *_ in G3.DRESSING_EXTRA_3.get(map_name, [])}
        base_labels |= {label for label, *_ in G4.DRESSING_EXTRA_4.get(map_name, [])}
        base_labels |= {label for label, *_ in G5.DRESSING_EXTRA_5.get(map_name, [])}
        base_labels |= {label for label, *_ in G6.DRESSING_EXTRA_6.get(map_name, [])}
        base_labels |= {label for label, *_ in G7.DRESSING_EXTRA_7.get(map_name, [])}
        base_labels |= {label for label, *_ in G8.DRESSING_EXTRA_8.get(map_name, [])}
        base_labels |= {label for label, *_ in G9.DRESSING_EXTRA_9.get(map_name, [])}
        seen = set()
        for label, centre, size, mat, colour, room, states in items:
            if label in seen or label in base_labels:
                errors.append("graphics10 dressing %s has duplicate label %s" % (map_name, label))
            seen.add(label)
            if mat not in known_materials:
                errors.append("graphics10 dressing %s.%s names unknown material %s" % (map_name, label, mat))
            if not _HEX.match(colour):
                errors.append("graphics10 dressing %s.%s colour %s is not hex" % (map_name, label, colour))
            if not (mnx <= centre[0] <= mxx and mny <= centre[1] <= mxy):
                errors.append("graphics10 dressing %s.%s centre %s outside bounds" % (map_name, label, centre))
            if any(s <= 0 for s in size):
                errors.append("graphics10 dressing %s.%s size %s is not positive" % (map_name, label, size))
            if states and any(s not in TL.STATES for s in states):
                errors.append("graphics10 dressing %s.%s names unknown state %s" % (map_name, label, states))
            for banned in VD.BANNED_BRANDS:
                if banned.lower() in label.lower():
                    errors.append("graphics10 dressing %s.%s uses banned brand %s" % (map_name, label, banned))
    # Model placements: FBX exists, map is real, scale positive.
    for slug, places in MODEL_PLACEMENTS_10.items():
        fbx = os.path.join(repo, IMPORTED, "PolyHaven/Models", slug, "%s_1k.fbx" % slug)
        if not os.path.isfile(fbx):
            errors.append("graphics10 model %s missing FBX %s" % (slug, fbx))
        for map_name, centre, yaw, scale, room in places:
            if map_name not in known_maps and map_name not in bounds:
                errors.append("graphics10 model %s placed on unknown map %s" % (slug, map_name))
            if scale <= 0:
                errors.append("graphics10 model %s scale %s is not positive" % (slug, scale))
    return errors


if __name__ == "__main__":
    errs = validate_graphics_detail10()
    print("graphics_detail10 errors: %d" % len(errs))
    for e in errs:
        print(" -", e)
    print("extended catalogue 10 keys:", len(EXTENDED_CATALOGUE_10))
    print("HDRI environments 10:", len(HDRI_ENVIRONMENTS_10))
    print("lighting polish entries:", len(LIGHTING_POLISH_10))
    print("extra dressing items:", sum(len(v) for v in DRESSING_EXTRA_10.values()))
    print("model placements 10:", sum(len(v) for v in MODEL_PLACEMENTS_10.values()))
