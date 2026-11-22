"""Graphics detail — eighth pass, H26-H30 historic maps (Nov 22, 2026).

What this is: the maps pass 7 left undressed. Pass 5 dressed the five
hero maps; pass 6 dressed Trial 2/3/4/7, China 105, Egypt 2650, FAR,
sewers, campus; pass 7 dressed the five H21-H25 historic maps plus
Trial 5/6. This pass dresses the five new H26-H30 historic maps
(Alexandria c. 300 BCE, Croton c. 530 BCE, London 1928, Pittsburgh
1955, London 1953) — with 6 more real textures, three real prop models
(an encyclopedia set for Euclid's library, a ceramic vase for
Pythagoras's school, a camera for Franklin's darkroom), a harbour
sunset HDRI for Alexandria, and 30 more dressing items using the new
materials, plus lighting polish tying them into the rigs.

Trial 1 was checked for this pass and is NOT dressed again: it already
has dressing in graphics_detail.py (the base pass) — a street wall,
bodega front, and Cortaz marks on L_Trial1_Riverside2008. Re-dressing
it would duplicate labels, not add depth.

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

Honest measurements (64x64 downsample average RGB of the diff):
  - MI_Sandstone_White (white_sandstone_blocks_02) averages #B2A38F —
    pale warm sandstone, NOT white. Warm beige-grey; library and
    garden walls, never where a bright white stone is the point.
  - MI_Mosaic_Old (old_mosaic_floor) averages #695C49 — dark
    olive-brown, NOT bright tesserae. Old mosaic floors only.
  - MI_Brick_Villa (brick_villa_floor) averages #413222 — very dark
    brown, NOT red brick. The villa floor reads as old dark brick.
  - MI_Tile_Dirty (dirty_tiles) averages #43220F — dark olive-brown
    grime; the dirt is the point, 1928 lab floor and ward wall.
  - MI_Tile_Brown_Floor (brown_floor_tiles) averages #886E54 — mid
    warm brown tile, as advertised.
  - MI_Wood_Painted_Black (black_painted_planks) averages #191A1F —
    near-black blue-grey, genuinely near-black. This FILLS the
    black-wood need: MI_Wood_Paneled_Dark #291511 is very dark brown,
    this is darker.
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
EXTENDED_CATALOGUE_8 = {
    "MI_Sandstone_White": {"slug": "white_sandstone_blocks_02", "res": "2k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/white_sandstone_blocks_02/", "files": ["diff", "rough", "normal"],
        "use": "White sandstone - Alexandria library walls and garden walls, Croton school walls",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#B2A38F"},
        "note": "Pale warm sandstone (#B2A38F), NOT white - warm beige-grey; library and garden walls, never where a bright white stone is the point."},
    "MI_Mosaic_Old": {"slug": "old_mosaic_floor", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/old_mosaic_floor/", "files": ["diff", "rough", "normal"],
        "use": "Old mosaic floor - Alexandria library floor, Croton school floor, London 1953 courtyard",
        "tuning": {"roughness": 0.6, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#695C49"},
        "note": "Dark olive-brown (#695C49), NOT bright tesserae - old mosaic floors only."},
    "MI_Brick_Villa": {"slug": "brick_villa_floor", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/brick_villa_floor/", "files": ["diff", "rough", "normal"],
        "use": "Villa brick floor - Croton courtyard floor and wall",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#413222"},
        "note": "Very dark brown (#413222), NOT red brick - the villa floor reads as old dark brick underfoot."},
    "MI_Tile_Dirty": {"slug": "dirty_tiles", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/dirty_tiles/", "files": ["diff", "rough", "normal"],
        "use": "Dirty tiles - London 1928 lab floor and wall, Pittsburgh 1955 ward wall",
        "tuning": {"roughness": 0.5, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#43220F"},
        "note": "Dark olive-brown grime (#43220F) - the dirt is the point; 1928 lab floor and ward wall."},
    "MI_Tile_Brown_Floor": {"slug": "brown_floor_tiles", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/brown_floor_tiles/", "files": ["diff", "rough", "normal"],
        "use": "Brown floor tiles - Pittsburgh 1955 lab and ward floors",
        "tuning": {"roughness": 0.5, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#886E54"},
        "note": "Mid warm brown (#886E54) - the 1955 clinic floor reads as brown tile, as advertised."},
    "MI_Wood_Painted_Black": {"slug": "black_painted_planks", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/black_painted_planks/", "files": ["diff", "rough", "normal"],
        "use": "Black painted planks - London 1953 darkroom floor and wall",
        "tuning": {"roughness": 0.6, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#191A1F"},
        "note": "Near-black blue-grey (#191A1F) - genuinely near-black; FILLS the black-wood need (MI_Wood_Paneled_Dark #291511 is very dark brown, this is darker)."},
}

# ------------------------------------------------------------------ HDRI
HDRI_ENVIRONMENTS_8 = {
    "small_harbour_sunset": {"file": IMPORTED + "/PolyHaven/HDRIs/small_harbour_sunset/small_harbour_sunset_1k.hdr",
        "use": "Harbour sunset sky - Alexandria 300 BCE, Euclid library",
        "maps": ["L_Historic_Alexandria300"], "states": ["S3"],
        "exposure": 1.0, "rotation_yaw": 0.0, "sky_light_intensity": 0.6,
        "note": "The Alexandria library finally has a harbour sunset: warm low sun through the colonnade, cool sea light behind."},
}
HDRI_TO_PULL_8 = {}

# ------------------------------------------------------------------ lighting polish
LIGHTING_POLISH_8 = {
    "L_Historic_Alexandria300": {"hdri": "small_harbour_sunset", "key_lux": 140.0, "fill_lux": 45.0,
        "note": "Dusk harbour: warm sunset from the HDRI through the colonnade, pale sandstone reads warm — the scroll is the bright object."},
    "L_Historic_Croton530": {"hdri": None, "key_lux": 300.0, "fill_lux": 95.0,
        "note": "Noon school: hard sun on the dark villa-brick courtyard, sandstone wall warm — the sand triangle is the bright object."},
    "L_Historic_London1928": {"hdri": None, "key_lux": 55.0, "fill_lux": 18.0,
        "note": "Gaslight lab at dusk: dirty tile goes near-black in the corners, dark wood bench in shadow — the green plate is the bright object."},
    "L_Historic_Pittsburgh1955": {"hdri": None, "key_lux": 95.0, "fill_lux": 30.0,
        "note": "Fluorescent clinic interior: brown tile floor under a flat key, dark wood bench as the warm object — the three vials are the bright object."},
    "L_Historic_London1953": {"hdri": None, "key_lux": 25.0, "fill_lux": 8.0,
        "note": "Darkroom safelight: near-black planks, the red lamp the only warm light — the photograph is the bright object."},
}

# ------------------------------------------------------------------ dressing (extra, pass 8)
# Same shape as graphics_detail.DRESSING_EXTRA: map -> [(label, centre,
# size, material_key, colour_hex, room/district, states)].
# Fictional names only — never real brands.
DRESSING_EXTRA_8 = {
    "L_Historic_Alexandria300": [
        ("SandstoneLibraryWall", (800, -700, 200), (1200, 30, 350), "MI_Sandstone_White", "#B2A38F", "Library", None),
        ("MosaicLibraryFloor", (800, 0, 3), (1200, 1400, 4), "MI_Mosaic_Old", "#695C49", "Library", None),
        ("SandstoneScrollTable", (1000, 300, 100), (300, 200, 160), "MI_Sandstone_White", "#B2A38F", "Library", None),
        ("MosaicGardenPath", (-200, -600, 3), (500, 200, 4), "MI_Mosaic_Old", "#695C49", "Gardens", None),
        ("SandstoneGardenWall", (-200, 0, 200), (500, 30, 350), "MI_Sandstone_White", "#B2A38F", "Gardens", None),
        ("SandstoneStreetWall", (-1800, 800, 200), (600, 30, 350), "MI_Sandstone_White", "#B2A38F", "Street", None),
    ],
    "L_Historic_Croton530": [
        ("VillaBrickCourtyardFloor", (-200, 0, 3), (500, 1200, 4), "MI_Brick_Villa", "#413222", "Courtyard", None),
        ("SandstoneSchoolWall", (800, -700, 200), (1200, 30, 350), "MI_Sandstone_White", "#B2A38F", "School", None),
        ("MosaicSchoolFloor", (800, 0, 3), (1200, 1400, 4), "MI_Mosaic_Old", "#695C49", "School", None),
        ("VillaBrickCourtyardWall", (-200, 0, 200), (500, 30, 350), "MI_Brick_Villa", "#413222", "Courtyard", None),
        ("SandstoneSandTable", (1000, 300, 100), (300, 200, 160), "MI_Sandstone_White", "#B2A38F", "School", None),
        ("SandstoneStreetWall", (-1800, 800, 200), (600, 30, 350), "MI_Sandstone_White", "#B2A38F", "Street", None),
    ],
    "L_Historic_London1928": [
        ("DirtyTileLabFloor", (800, 0, 3), (1200, 1400, 4), "MI_Tile_Dirty", "#43220F", "Lab", None),
        ("DirtyTileLabWall", (800, -700, 200), (1200, 30, 350), "MI_Tile_Dirty", "#43220F", "Lab", None),
        ("DarkWoodLabBench", (1000, 200, 100), (400, 150, 120), "MI_Wood_Paneled_Dark", "#291511", "Lab", None),
        ("DirtyTileCourtyardFloor", (-200, 0, 3), (500, 1200, 4), "MI_Tile_Dirty", "#43220F", "Courtyard", None),
        ("CastleBrickCourtyardWall", (-200, 0, 200), (500, 30, 350), "MI_Brick_Castle", "#87785D", "Courtyard", None),
        ("DarkWoodPetriShelf", (600, -300, 150), (200, 120, 200), "MI_Wood_Paneled_Dark", "#291511", "Lab", None),
    ],
    "L_Historic_Pittsburgh1955": [
        ("BrownTileLabFloor", (800, 0, 3), (1200, 1400, 4), "MI_Tile_Brown_Floor", "#886E54", "Lab", None),
        ("BrownTileLabWall", (800, -700, 200), (1200, 30, 350), "MI_Tile_Brown_Floor", "#886E54", "Lab", None),
        ("BrownTileWardFloor", (-200, 0, 3), (500, 1200, 4), "MI_Tile_Brown_Floor", "#886E54", "Ward", None),
        ("DirtyTileWardWall", (-200, 0, 200), (500, 30, 350), "MI_Tile_Dirty", "#43220F", "Ward", None),
        ("DarkWoodLabBench", (1000, 200, 100), (400, 150, 120), "MI_Wood_Paneled_Dark", "#291511", "Lab", None),
        ("CastleBrickStreetWall", (-1800, 800, 200), (600, 30, 350), "MI_Brick_Castle", "#87785D", "Street", None),
    ],
    "L_Historic_London1953": [
        ("BlackPlankDarkroomFloor", (800, 0, 3), (1200, 1400, 4), "MI_Wood_Painted_Black", "#191A1F", "Darkroom", None),
        ("BlackPlankDarkroomWall", (800, -700, 200), (1200, 30, 350), "MI_Wood_Painted_Black", "#191A1F", "Darkroom", None),
        ("DarkWoodDarkroomBench", (1000, 200, 100), (400, 150, 120), "MI_Wood_Paneled_Dark", "#291511", "Darkroom", None),
        ("MosaicCourtyardFloor", (-200, 0, 3), (500, 1200, 4), "MI_Mosaic_Old", "#695C49", "Courtyard", None),
        ("SandstoneCourtyardWall", (-200, 0, 200), (500, 30, 350), "MI_Sandstone_White", "#B2A38F", "Courtyard", None),
        ("SandstoneStreetWall", (-1800, 800, 200), (600, 30, 350), "MI_Sandstone_White", "#B2A38F", "Street", None),
    ],
}

# ------------------------------------------------------------------ model placements
MODEL_PLACEMENTS_8 = {
    "book_encyclopedia_set_01": [
        ("L_Historic_Alexandria300", (1000, 300, 0), 0.0, 1.0, "Library"),
        ("L_Historic_Alexandria300", (600, -300, 0), 45.0, 1.0, "Library"),
    ],
    "antique_ceramic_vase_01": [
        ("L_Historic_Croton530", (1000, 300, 0), 0.0, 1.0, "School"),
        ("L_Historic_Croton530", (-200, 0, 0), 90.0, 1.0, "Courtyard"),
    ],
    "Camera_01": [
        ("L_Historic_London1953", (1000, 300, 0), 0.0, 1.0, "Darkroom"),
        ("L_Historic_London1953", (600, -300, 0), 180.0, 1.0, "Darkroom"),
    ],
}


def extended_dressing_plan8(map_name):
    """Pure: this pass's dressing entries for a map, as spawn specs."""
    if map_name not in DRESSING_EXTRA_8:
        raise ValueError("no pass-8 dressing for map %s" % map_name)
    out = []
    for label, centre, size, mat, colour, room, states in DRESSING_EXTRA_8[map_name]:
        out.append({"map": map_name, "label": label, "centre": tuple(centre),
                    "size": tuple(size), "material": mat, "colour": colour,
                    "room": room, "states": list(states) if states else None})
    return out


def apply_dressing_extra8(w, map_name):
    """Editor: spawn this pass's dressing boxes for a map, tagged
    ECHO.Dress.<map>.<label> (+ ECHO.State.<sid> per state).
    Returns the spawned actors (empty offline)."""
    if unreal is None:
        return []
    from . import util as U
    from . import materials as M
    spawned = []
    for spec in extended_dressing_plan8(map_name):
        try:
            mat = None
            try:
                mat = M.get(spec["material"])
            except Exception:
                mat = None
            a = U.box(spec["centre"], spec["size"], mat,
                      label="Dress8_%s" % spec["label"], folder="Design/Dressing8")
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
                U.warn("dressing8 tagging %s: %s" % (spec["label"], exc))
            spawned.append(a)
        except Exception as exc:
            U.warn("dressing8 %s (%s): %s" % (spec["label"], map_name, exc))
    U.log("dressing8 applied: %s (%d items)" % (map_name, len(spawned)))
    return spawned


def validate_graphics_detail8():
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
            import echo_kit.timeline as TL
        except Exception as exc:
            return ["graphics8 imports failed: %s" % exc]
    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    # Catalogue: tuning in range, hex base colour, licence, files on disk
    # (res-aware: <slug>_<kind>_<res>.jpg, normal saved from nor_dx).
    for key, rec in EXTENDED_CATALOGUE_8.items():
        t = rec.get("tuning", {})
        for f in ("roughness", "metalness", "normal_strength"):
            v = t.get(f)
            if v is None or not (0.0 <= v <= 1.0):
                errors.append("graphics8 %s tuning %s %s out of range" % (key, f, v))
        if not _HEX.match(t.get("base_colour", "")):
            errors.append("graphics8 %s base_colour %s is not hex" % (key, t.get("base_colour")))
        if not rec.get("licence"):
            errors.append("graphics8 %s missing licence" % key)
        if rec.get("res") not in ("1k", "2k"):
            errors.append("graphics8 %s res %s is not 1k or 2k" % (key, rec.get("res")))
        folder = rec.get("folder")
        if folder:
            slug = rec["slug"]
            for kind in rec["files"]:
                fname = "%s_%s_%s.jpg" % (slug, kind, rec["res"])
                if not os.path.isfile(os.path.join(repo, folder, fname)):
                    errors.append("graphics8 %s missing file %s" % (key, fname))
    # No key collision with the pass-2/3/4/5/6/7 extended catalogues, the
    # derived keys, or the base catalogue.
    for key in EXTENDED_CATALOGUE_8:
        if (key in G2.EXTENDED_CATALOGUE or key in G3.EXTENDED_CATALOGUE_3
                or key in G4.EXTENDED_CATALOGUE_4 or key in G4.DERIVED_BLUE_TILE
                or key in G3.DERIVED_GLASS or key in G5.EXTENDED_CATALOGUE_5
                or key in G6.EXTENDED_CATALOGUE_6 or key in G6.REUSED_KEYS_6
                or key in G7.EXTENDED_CATALOGUE_7
                or key in VD.MATERIAL_CATALOGUE):
            errors.append("graphics8 catalogue key %s collides with an earlier catalogue" % key)
    # Honest measurements: the keys whose names lie about their colour
    # must keep their measured averages (the validator pins them so a
    # later pass cannot silently re-tint them in the docs).
    if EXTENDED_CATALOGUE_8["MI_Sandstone_White"]["tuning"]["base_colour"] != "#B2A38F":
        errors.append("graphics8 white sandstone base_colour is not the measured #B2A38F")
    if EXTENDED_CATALOGUE_8["MI_Mosaic_Old"]["tuning"]["base_colour"] != "#695C49":
        errors.append("graphics8 old mosaic base_colour is not the measured #695C49")
    if EXTENDED_CATALOGUE_8["MI_Brick_Villa"]["tuning"]["base_colour"] != "#413222":
        errors.append("graphics8 villa brick base_colour is not the measured #413222")
    if EXTENDED_CATALOGUE_8["MI_Wood_Painted_Black"]["tuning"]["base_colour"] != "#191A1F":
        errors.append("graphics8 black painted wood base_colour is not the measured #191A1F")
    # HDRIs exist on disk; maps are real; states are timeline states
    # or anchor eras. No HDRI left to pull.
    known_maps = set(VD.MAP_PALETTE) | set(G3.LIGHTING_RIGS_3) | {"L_Anchor_Steppe"}
    anchor_eras = {"A2008", "A1989", "A1900", "A2010", "A0800", "A1100"}
    for slug, rec in HDRI_ENVIRONMENTS_8.items():
        if not os.path.isfile(os.path.join(repo, rec["file"])):
            errors.append("graphics8 HDRI %s missing file %s" % (slug, rec["file"]))
        for m in rec["maps"]:
            if m not in known_maps:
                errors.append("graphics8 HDRI %s names unknown map %s" % (slug, m))
        for s in rec["states"]:
            if s not in TL.STATES and s not in anchor_eras:
                errors.append("graphics8 HDRI %s names unknown state %s" % (slug, s))
    if HDRI_TO_PULL_8:
        errors.append("graphics8 still has HDRIs to pull: %s" % sorted(HDRI_TO_PULL_8))
    # Lighting polish: hdri (if any) is a pass-8 HDRI, lux in range.
    for map_name, spec in LIGHTING_POLISH_8.items():
        if spec["hdri"] and spec["hdri"] not in HDRI_ENVIRONMENTS_8:
            errors.append("graphics8 polish %s names unknown HDRI %s" % (map_name, spec["hdri"]))
        if not (0.0 <= spec["key_lux"] <= 1000.0 and 0.0 <= spec["fill_lux"] <= 1000.0):
            errors.append("graphics8 polish %s lux out of range" % map_name)
    # Dressing 8: material known (pass-8, pass-7, pass-6, pass-5, pass-4,
    # pass-3, pass-2 or base), colour hex, centre in map bounds, no label
    # collision with base or pass-2/3/4/5/6/7 dressing on that map,
    # states are real timeline states.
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
    known_materials = (set(EXTENDED_CATALOGUE_8)
                       | set(G7.EXTENDED_CATALOGUE_7)
                       | set(G6.EXTENDED_CATALOGUE_6) | set(G6.REUSED_KEYS_6)
                       | set(G5.EXTENDED_CATALOGUE_5)
                       | set(G4.EXTENDED_CATALOGUE_4) | set(G4.DERIVED_BLUE_TILE)
                       | set(G3.EXTENDED_CATALOGUE_3) | set(G3.DERIVED_GLASS)
                       | set(G2.EXTENDED_CATALOGUE) | set(VD.MATERIAL_CATALOGUE))
    for map_name, items in DRESSING_EXTRA_8.items():
        if map_name not in bounds:
            errors.append("graphics8 dressing map %s has no bounds" % map_name)
            continue
        mnx, mxx, mny, mxy = bounds[map_name][:4]
        base_labels = {label for label, *_ in VD.DRESSING.get(map_name, [])}
        base_labels |= {label for label, *_ in G2.DRESSING_EXTRA.get(map_name, [])}
        base_labels |= {label for label, *_ in G3.DRESSING_EXTRA_3.get(map_name, [])}
        base_labels |= {label for label, *_ in G4.DRESSING_EXTRA_4.get(map_name, [])}
        base_labels |= {label for label, *_ in G5.DRESSING_EXTRA_5.get(map_name, [])}
        base_labels |= {label for label, *_ in G6.DRESSING_EXTRA_6.get(map_name, [])}
        base_labels |= {label for label, *_ in G7.DRESSING_EXTRA_7.get(map_name, [])}
        seen = set()
        for label, centre, size, mat, colour, room, states in items:
            if label in seen or label in base_labels:
                errors.append("graphics8 dressing %s has duplicate label %s" % (map_name, label))
            seen.add(label)
            if mat not in known_materials:
                errors.append("graphics8 dressing %s.%s names unknown material %s" % (map_name, label, mat))
            if not _HEX.match(colour):
                errors.append("graphics8 dressing %s.%s colour %s is not hex" % (map_name, label, colour))
            if not (mnx <= centre[0] <= mxx and mny <= centre[1] <= mxy):
                errors.append("graphics8 dressing %s.%s centre %s outside bounds" % (map_name, label, centre))
            if any(s <= 0 for s in size):
                errors.append("graphics8 dressing %s.%s size %s is not positive" % (map_name, label, size))
            if states and any(s not in TL.STATES for s in states):
                errors.append("graphics8 dressing %s.%s names unknown state %s" % (map_name, label, states))
            for banned in VD.BANNED_BRANDS:
                if banned.lower() in label.lower():
                    errors.append("graphics8 dressing %s.%s uses banned brand %s" % (map_name, label, banned))
    # Model placements: FBX exists, map is real, scale positive.
    for slug, places in MODEL_PLACEMENTS_8.items():
        fbx = os.path.join(repo, IMPORTED, "PolyHaven/Models", slug, "%s_1k.fbx" % slug)
        if not os.path.isfile(fbx):
            errors.append("graphics8 model %s missing FBX %s" % (slug, fbx))
        for map_name, centre, yaw, scale, room in places:
            if map_name not in known_maps and map_name not in bounds:
                errors.append("graphics8 model %s placed on unknown map %s" % (slug, map_name))
            if scale <= 0:
                errors.append("graphics8 model %s scale %s is not positive" % (slug, scale))
    return errors


if __name__ == "__main__":
    errs = validate_graphics_detail8()
    print("graphics_detail8 errors: %d" % len(errs))
    for e in errs:
        print(" -", e)
    print("extended catalogue 8 keys:", len(EXTENDED_CATALOGUE_8))
    print("HDRI environments 8:", len(HDRI_ENVIRONMENTS_8))
    print("lighting polish entries:", len(LIGHTING_POLISH_8))
    print("extra dressing items:", sum(len(v) for v in DRESSING_EXTRA_8.values()))
    print("model placements 8:", sum(len(v) for v in MODEL_PLACEMENTS_8.values()))
