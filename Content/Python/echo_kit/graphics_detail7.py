"""Graphics detail — seventh pass, H21-H25 historic maps + Trial 5/6 (Nov 22, 2026).

What this is: the maps pass 6 left undressed. Pass 5 dressed the five
hero maps; pass 6 dressed Trial 2/3/4/7, China 105, Egypt 2650, FAR,
sewers, campus. This pass dresses the five new H21-H25 historic maps
(Frombork 1543, Brno 1865, Paris 1885, Gombe 1960, Silver Spring 1962)
plus the two Trial maps that still reuse the same Trial material story
with no dressing of their own (Trial 5 courthouse, Trial 6 family home)
— with 6 more real textures, three real prop models (a microscope for
Pasteur's lab bench, a compass for Copernicus's tower desk, a
television for the 1990s family home), a rainforest HDRI for Gombe,
and 30 more dressing items using the new materials, plus lighting
polish tying them into the rigs.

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
  - MI_Wood_Paneled_Dark (dark_paneled_wood) averages #291511 —
    genuinely very dark brown. This FILLS the dark-wood need pass 5
    left open (MI_Walnut_Black is pale tan #AB947E): the study
    panelling, the courtroom bench, and the lab bench finally have
    dark wood that is actually dark.
  - MI_Forest_Floor (forest_floor) averages #A07F57 — dry leaf-litter
    brown, NOT green. The green jungle floor need stays open; use it
    as leaf litter underfoot in Gombe, never as a green jungle floor.
  - MI_Tile_White_Long (long_white_tiles) averages #CDC6B5 — warm
    cream, NOT clinical white. Use it as aged lab / court tile, never
    where a bright white tile is the point.
The other three measure as advertised: castle brick #87785D warm
mid-brown, farm soil #573F27 dark brown, old linoleum #B0834F warm
ochre.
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
EXTENDED_CATALOGUE_7 = {
    "MI_Brick_Castle": {"slug": "castle_brick_01", "res": "2k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/castle_brick_01/", "files": ["diff", "rough", "normal"],
        "use": "Castle brick - Frombork cathedral tower, Trial 5 courthouse steps",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#87785D"},
        "note": "Warm mid-brown (#87785D) - genuinely castle brick; the tower and the courthouse finally have old brick that is not mossy or scorched."},
    "MI_Soil_Farm": {"slug": "farm_soil", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/farm_soil/", "files": ["diff", "rough", "normal"],
        "use": "Farm soil - Brno monastery garden pea beds, Gombe termite mound",
        "tuning": {"roughness": 1.0, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#573F27"},
        "note": "Dark brown (#573F27) - the pea beds finally read as turned earth, not flat ground."},
    "MI_Tile_White_Long": {"slug": "long_white_tiles", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/long_white_tiles/", "files": ["diff", "rough", "normal"],
        "use": "Long white tiles - Paris 1885 lab floor and wall, Trial 5 courtroom floor, Trial 6 bathroom",
        "tuning": {"roughness": 0.4, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#CDC6B5"},
        "note": "Warm cream (#CDC6B5), NOT clinical white - aged lab / court tile only, never where bright white is the point."},
    "MI_Forest_Floor": {"slug": "forest_floor", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/forest_floor/", "files": ["diff", "rough", "normal"],
        "use": "Forest floor - Gombe clearing, forest ground, jungle trail",
        "tuning": {"roughness": 1.0, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#A07F57"},
        "note": "Dry leaf-litter brown (#A07F57), NOT green - leaf litter underfoot only; the green jungle floor need stays open."},
    "MI_Wood_Paneled_Dark": {"slug": "dark_paneled_wood", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/dark_paneled_wood/", "files": ["diff", "rough", "normal"],
        "use": "Dark panelled wood - Silver Spring study, Trial 5 courtroom bench, Paris lab bench, Frombork tower desk",
        "tuning": {"roughness": 0.6, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#291511"},
        "note": "Genuinely very dark brown (#291511) - FILLS the dark-wood need pass 5 left open (MI_Walnut_Black is pale tan #AB947E)."},
    "MI_Linoleum_Old": {"slug": "old_linoleum_flooring_01", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/old_linoleum_flooring_01/", "files": ["diff", "rough", "normal"],
        "use": "Old linoleum - Trial 6 family kitchen and post office floor",
        "tuning": {"roughness": 0.7, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#B0834F"},
        "note": "Warm ochre (#B0834F) - the 1990s family kitchen finally has a floor that reads as linoleum, not concrete."},
}

# ------------------------------------------------------------------ HDRI
HDRI_ENVIRONMENTS_7 = {
    "rainforest_trail": {"file": IMPORTED + "/PolyHaven/HDRIs/rainforest_trail/rainforest_trail_1k.hdr",
        "use": "Rainforest sky - Gombe 1960, Jane Goodall clearing",
        "maps": ["L_Historic_Gombe1960"], "states": ["S3"],
        "exposure": 1.0, "rotation_yaw": 0.0, "sky_light_intensity": 0.6,
        "note": "The Gombe clearing finally has a rainforest sky: green canopy light from above, hard noon sun breaking through."},
}
HDRI_TO_PULL_7 = {}

# ------------------------------------------------------------------ lighting polish
LIGHTING_POLISH_7 = {
    "L_Historic_Frombork1543": {"hdri": None, "key_lux": 150.0, "fill_lux": 40.0,
        "note": "Dusk study: castle brick under candle warm, dark wood desk in shadow — the manuscript is the bright object."},
    "L_Historic_Brno1865": {"hdri": None, "key_lux": 280.0, "fill_lux": 90.0,
        "note": "Noon garden: sun warm on the farm-soil pea beds; the notebook is the bright object."},
    "L_Historic_Paris1885": {"hdri": None, "key_lux": 60.0, "fill_lux": 20.0,
        "note": "Gaslight lab at dusk: cream tile catches the lamp, dark wood bench goes near-black — the vial is the bright object."},
    "L_Historic_Gombe1960": {"hdri": "rainforest_trail", "key_lux": 340.0, "fill_lux": 120.0,
        "note": "Hard noon sun through the canopy from the rainforest HDRI; leaf-litter floor reads brown in sun, dark in shade."},
    "L_Historic_SilverSpring1962": {"hdri": None, "key_lux": 80.0, "fill_lux": 25.0,
        "note": "Lamp-warm dusk study: dark panelled wood reads as panelling, not as a black void — the manuscript is the bright object."},
    "L_Trial5_Courthouse1980s": {"hdri": None, "key_lux": 90.0, "fill_lux": 30.0,
        "note": "Fluorescent civic interior: cream tile floor under a flat key, dark wood bench as the warm object in the room."},
    "L_Trial6_Family1990s": {"hdri": None, "key_lux": 70.0, "fill_lux": 25.0,
        "note": "Warm domestic evening: ochre linoleum in the kitchen, dark wood floor in the living room, the television as the bright object."},
}

# ------------------------------------------------------------------ dressing (extra, pass 7)
# Same shape as graphics_detail.DRESSING_EXTRA: map -> [(label, centre,
# size, material_key, colour_hex, room/district, states)].
# Fictional names only — never real brands.
DRESSING_EXTRA_7 = {
    "L_Historic_Frombork1543": [
        ("CastleBrickTowerWall", (800, 0, 200), (600, 30, 350), "MI_Brick_Castle", "#87785D", "Study", None),
        ("CastleBrickCathedralWall", (-200, 0, 200), (500, 30, 350), "MI_Brick_Castle", "#87785D", "Cathedral", None),
        ("CastleBrickCathedralFloor", (-200, 0, 3), (500, 1200, 4), "MI_Brick_Castle", "#87785D", "Cathedral", None),
        ("DarkWoodStudyFloor", (800, 0, 3), (1200, 1400, 4), "MI_Wood_Paneled_Dark", "#291511", "Study", None),
        ("DarkWoodTowerDesk", (1200, 400, 100), (300, 150, 120), "MI_Wood_Paneled_Dark", "#291511", "Study", None),
        ("CastleBrickStreetWall", (-1800, 800, 200), (600, 30, 350), "MI_Brick_Castle", "#87785D", "Street", None),
    ],
    "L_Historic_Brno1865": [
        ("FarmSoilPeaBeds", (800, 0, 3), (1000, 1200, 4), "MI_Soil_Farm", "#573F27", "Garden", None),
        ("FarmSoilGardenPath", (800, -600, 3), (1000, 200, 4), "MI_Soil_Farm", "#573F27", "Garden", None),
        ("CastleBrickMonasteryWall", (-200, 0, 200), (500, 30, 350), "MI_Brick_Castle", "#87785D", "Monastery", None),
        ("DarkWoodGardenBench", (1200, 500, 60), (200, 80, 100), "MI_Wood_Paneled_Dark", "#291511", "Garden", None),
    ],
    "L_Historic_Paris1885": [
        ("WhiteTileLabFloor", (800, 0, 3), (1200, 1400, 4), "MI_Tile_White_Long", "#CDC6B5", "Lab", None),
        ("WhiteTileLabWall", (800, -700, 200), (1200, 30, 350), "MI_Tile_White_Long", "#CDC6B5", "Lab", None),
        ("DarkWoodLabBench", (1000, 200, 100), (400, 150, 120), "MI_Wood_Paneled_Dark", "#291511", "Lab", None),
        ("CastleBrickCourtyardWall", (-200, 0, 200), (500, 30, 350), "MI_Brick_Castle", "#87785D", "Courtyard", None),
    ],
    "L_Historic_Gombe1960": [
        ("ForestFloorClearingGround", (800, 0, 3), (1200, 1400, 4), "MI_Forest_Floor", "#A07F57", "Forest", None),
        ("ForestFloorTrail", (-1500, 0, 3), (1200, 1400, 4), "MI_Forest_Floor", "#A07F57", "Trail", None),
        ("FarmSoilTermiteMound", (-200, 0, 80), (200, 200, 160), "MI_Soil_Farm", "#573F27", "Clearing", None),
        ("ForestFloorCampGround", (1200, -500, 3), (600, 400, 4), "MI_Forest_Floor", "#A07F57", "Forest", None),
    ],
    "L_Historic_SilverSpring1962": [
        ("DarkWoodStudyPanelWall", (800, -700, 200), (1200, 30, 350), "MI_Wood_Paneled_Dark", "#291511", "Study", None),
        ("DarkWoodStudyFloor", (800, 0, 3), (1200, 1400, 4), "MI_Wood_Paneled_Dark", "#291511", "Study", None),
        ("DarkWoodStudyDesk", (1200, 300, 100), (300, 150, 120), "MI_Wood_Paneled_Dark", "#291511", "Study", None),
        ("FarmSoilGardenBeds", (-200, 0, 3), (500, 1200, 4), "MI_Soil_Farm", "#573F27", "Garden", None),
    ],
    "L_Trial5_Courthouse1980s": [
        ("DarkWoodCourtPanel", (-1000, -1400, 200), (1400, 30, 350), "MI_Wood_Paneled_Dark", "#291511", "Courthouse", None),
        ("WhiteTileCourtFloor", (-1000, 0, 3), (1400, 2000, 4), "MI_Tile_White_Long", "#CDC6B5", "Courthouse", None),
        ("DarkWoodArchiveShelves", (1000, 1000, 150), (800, 100, 300), "MI_Wood_Paneled_Dark", "#291511", "Archive", None),
        ("CastleBrickCourtSteps", (-1500, 1000, 60), (600, 400, 120), "MI_Brick_Castle", "#87785D", "Courthouse", None),
    ],
    "L_Trial6_Family1990s": [
        ("LinoleumKitchenFloor", (1000, 0, 3), (1000, 1200, 4), "MI_Linoleum_Old", "#B0834F", "FamilyHouse", None),
        ("DarkWoodFamilyFloor", (1500, -800, 3), (800, 600, 4), "MI_Wood_Paneled_Dark", "#291511", "FamilyHouse", None),
        ("WhiteTileBathroomFloor", (500, 1000, 3), (400, 400, 4), "MI_Tile_White_Long", "#CDC6B5", "FamilyHouse", None),
        ("LinoleumPostOfficeFloor", (-1000, 0, 3), (1200, 2000, 4), "MI_Linoleum_Old", "#B0834F", "PostOffice", None),
    ],
}

# ------------------------------------------------------------------ model placements
MODEL_PLACEMENTS_7 = {
    "vintage_microscope": [
        ("L_Historic_Paris1885", (1000, 200, 0), 0.0, 1.0, "Lab"),
        ("L_Historic_Paris1885", (600, -400, 0), 90.0, 1.0, "Lab"),
    ],
    "seadogs_compass": [
        ("L_Historic_Frombork1543", (1200, 400, 0), 0.0, 1.0, "Study"),
        ("L_Historic_Frombork1543", (800, -300, 0), 45.0, 1.0, "Study"),
    ],
    "Television_01": [
        ("L_Trial6_Family1990s", (1500, -800, 0), 0.0, 1.0, "FamilyHouse"),
        ("L_Trial6_Family1990s", (1000, 500, 0), 180.0, 1.0, "FamilyHouse"),
    ],
}


def extended_dressing_plan7(map_name):
    """Pure: this pass's dressing entries for a map, as spawn specs."""
    if map_name not in DRESSING_EXTRA_7:
        raise ValueError("no pass-7 dressing for map %s" % map_name)
    out = []
    for label, centre, size, mat, colour, room, states in DRESSING_EXTRA_7[map_name]:
        out.append({"map": map_name, "label": label, "centre": tuple(centre),
                    "size": tuple(size), "material": mat, "colour": colour,
                    "room": room, "states": list(states) if states else None})
    return out


def apply_dressing_extra7(w, map_name):
    """Editor: spawn this pass's dressing boxes for a map, tagged
    ECHO.Dress.<map>.<label> (+ ECHO.State.<sid> per state).
    Returns the spawned actors (empty offline)."""
    if unreal is None:
        return []
    from . import util as U
    from . import materials as M
    spawned = []
    for spec in extended_dressing_plan7(map_name):
        try:
            mat = None
            try:
                mat = M.get(spec["material"])
            except Exception:
                mat = None
            a = U.box(spec["centre"], spec["size"], mat,
                      label="Dress7_%s" % spec["label"], folder="Design/Dressing7")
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
                U.warn("dressing7 tagging %s: %s" % (spec["label"], exc))
            spawned.append(a)
        except Exception as exc:
            U.warn("dressing7 %s (%s): %s" % (spec["label"], map_name, exc))
    U.log("dressing7 applied: %s (%d items)" % (map_name, len(spawned)))
    return spawned


def validate_graphics_detail7():
    """Offline checks for this pass. Returns a list of error strings."""
    errors = []
    try:
        from . import visual_design as VD
        from . import graphics_detail as G2
        from . import graphics_detail3 as G3
        from . import graphics_detail4 as G4
        from . import graphics_detail5 as G5
        from . import graphics_detail6 as G6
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
            import echo_kit.timeline as TL
        except Exception as exc:
            return ["graphics7 imports failed: %s" % exc]
    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    # Catalogue: tuning in range, hex base colour, licence, files on disk
    # (res-aware: <slug>_<kind>_<res>.jpg, normal saved from nor_dx).
    for key, rec in EXTENDED_CATALOGUE_7.items():
        t = rec.get("tuning", {})
        for f in ("roughness", "metalness", "normal_strength"):
            v = t.get(f)
            if v is None or not (0.0 <= v <= 1.0):
                errors.append("graphics7 %s tuning %s %s out of range" % (key, f, v))
        if not _HEX.match(t.get("base_colour", "")):
            errors.append("graphics7 %s base_colour %s is not hex" % (key, t.get("base_colour")))
        if not rec.get("licence"):
            errors.append("graphics7 %s missing licence" % key)
        if rec.get("res") not in ("1k", "2k"):
            errors.append("graphics7 %s res %s is not 1k or 2k" % (key, rec.get("res")))
        folder = rec.get("folder")
        if folder:
            slug = rec["slug"]
            for kind in rec["files"]:
                fname = "%s_%s_%s.jpg" % (slug, kind, rec["res"])
                if not os.path.isfile(os.path.join(repo, folder, fname)):
                    errors.append("graphics7 %s missing file %s" % (key, fname))
    # No key collision with the pass-2/3/4/5/6 extended catalogues, the
    # derived keys, or the base catalogue.
    for key in EXTENDED_CATALOGUE_7:
        if (key in G2.EXTENDED_CATALOGUE or key in G3.EXTENDED_CATALOGUE_3
                or key in G4.EXTENDED_CATALOGUE_4 or key in G4.DERIVED_BLUE_TILE
                or key in G3.DERIVED_GLASS or key in G5.EXTENDED_CATALOGUE_5
                or key in G6.EXTENDED_CATALOGUE_6 or key in G6.REUSED_KEYS_6
                or key in VD.MATERIAL_CATALOGUE):
            errors.append("graphics7 catalogue key %s collides with an earlier catalogue" % key)
    # Honest measurements: the three keys whose names lie about their
    # colour must keep their measured averages (the validator pins
    # them so a later pass cannot silently re-tint them in the docs).
    if EXTENDED_CATALOGUE_7["MI_Wood_Paneled_Dark"]["tuning"]["base_colour"] != "#291511":
        errors.append("graphics7 dark panelled wood base_colour is not the measured #291511")
    if EXTENDED_CATALOGUE_7["MI_Forest_Floor"]["tuning"]["base_colour"] != "#A07F57":
        errors.append("graphics7 forest floor base_colour is not the measured #A07F57")
    if EXTENDED_CATALOGUE_7["MI_Tile_White_Long"]["tuning"]["base_colour"] != "#CDC6B5":
        errors.append("graphics7 white tile base_colour is not the measured #CDC6B5")
    # HDRIs exist on disk; maps are real; states are timeline states
    # or anchor eras. No HDRI left to pull.
    known_maps = set(VD.MAP_PALETTE) | set(G3.LIGHTING_RIGS_3) | {"L_Anchor_Steppe"}
    anchor_eras = {"A2008", "A1989", "A1900", "A2010", "A0800", "A1100"}
    for slug, rec in HDRI_ENVIRONMENTS_7.items():
        if not os.path.isfile(os.path.join(repo, rec["file"])):
            errors.append("graphics7 HDRI %s missing file %s" % (slug, rec["file"]))
        for m in rec["maps"]:
            if m not in known_maps:
                errors.append("graphics7 HDRI %s names unknown map %s" % (slug, m))
        for s in rec["states"]:
            if s not in TL.STATES and s not in anchor_eras:
                errors.append("graphics7 HDRI %s names unknown state %s" % (slug, s))
    if HDRI_TO_PULL_7:
        errors.append("graphics7 still has HDRIs to pull: %s" % sorted(HDRI_TO_PULL_7))
    # Lighting polish: hdri (if any) is a pass-7 HDRI, lux in range.
    for map_name, spec in LIGHTING_POLISH_7.items():
        if spec["hdri"] and spec["hdri"] not in HDRI_ENVIRONMENTS_7:
            errors.append("graphics7 polish %s names unknown HDRI %s" % (map_name, spec["hdri"]))
        if not (0.0 <= spec["key_lux"] <= 1000.0 and 0.0 <= spec["fill_lux"] <= 1000.0):
            errors.append("graphics7 polish %s lux out of range" % map_name)
    # Dressing 7: material known (pass-7, pass-6, pass-5, pass-4, pass-3,
    # pass-2 or base), colour hex, centre in map bounds, no label
    # collision with base or pass-2/3/4/5/6 dressing on that map,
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
    known_materials = (set(EXTENDED_CATALOGUE_7)
                       | set(G6.EXTENDED_CATALOGUE_6) | set(G6.REUSED_KEYS_6)
                       | set(G5.EXTENDED_CATALOGUE_5)
                       | set(G4.EXTENDED_CATALOGUE_4) | set(G4.DERIVED_BLUE_TILE)
                       | set(G3.EXTENDED_CATALOGUE_3) | set(G3.DERIVED_GLASS)
                       | set(G2.EXTENDED_CATALOGUE) | set(VD.MATERIAL_CATALOGUE))
    for map_name, items in DRESSING_EXTRA_7.items():
        if map_name not in bounds:
            errors.append("graphics7 dressing map %s has no bounds" % map_name)
            continue
        mnx, mxx, mny, mxy = bounds[map_name][:4]
        base_labels = {label for label, *_ in VD.DRESSING.get(map_name, [])}
        base_labels |= {label for label, *_ in G2.DRESSING_EXTRA.get(map_name, [])}
        base_labels |= {label for label, *_ in G3.DRESSING_EXTRA_3.get(map_name, [])}
        base_labels |= {label for label, *_ in G4.DRESSING_EXTRA_4.get(map_name, [])}
        base_labels |= {label for label, *_ in G5.DRESSING_EXTRA_5.get(map_name, [])}
        base_labels |= {label for label, *_ in G6.DRESSING_EXTRA_6.get(map_name, [])}
        seen = set()
        for label, centre, size, mat, colour, room, states in items:
            if label in seen or label in base_labels:
                errors.append("graphics7 dressing %s has duplicate label %s" % (map_name, label))
            seen.add(label)
            if mat not in known_materials:
                errors.append("graphics7 dressing %s.%s names unknown material %s" % (map_name, label, mat))
            if not _HEX.match(colour):
                errors.append("graphics7 dressing %s.%s colour %s is not hex" % (map_name, label, colour))
            if not (mnx <= centre[0] <= mxx and mny <= centre[1] <= mxy):
                errors.append("graphics7 dressing %s.%s centre %s outside bounds" % (map_name, label, centre))
            if any(s <= 0 for s in size):
                errors.append("graphics7 dressing %s.%s size %s is not positive" % (map_name, label, size))
            if states and any(s not in TL.STATES for s in states):
                errors.append("graphics7 dressing %s.%s names unknown state %s" % (map_name, label, states))
            for banned in VD.BANNED_BRANDS:
                if banned.lower() in label.lower():
                    errors.append("graphics7 dressing %s.%s uses banned brand %s" % (map_name, label, banned))
    # Model placements: FBX exists, map is real, scale positive.
    for slug, places in MODEL_PLACEMENTS_7.items():
        fbx = os.path.join(repo, IMPORTED, "PolyHaven/Models", slug, "%s_1k.fbx" % slug)
        if not os.path.isfile(fbx):
            errors.append("graphics7 model %s missing FBX %s" % (slug, fbx))
        for map_name, centre, yaw, scale, room in places:
            if map_name not in known_maps and map_name not in bounds:
                errors.append("graphics7 model %s placed on unknown map %s" % (slug, map_name))
            if scale <= 0:
                errors.append("graphics7 model %s scale %s is not positive" % (slug, scale))
    return errors


if __name__ == "__main__":
    errs = validate_graphics_detail7()
    print("graphics_detail7 errors: %d" % len(errs))
    for e in errs:
        print(" -", e)
    print("extended catalogue 7 keys:", len(EXTENDED_CATALOGUE_7))
    print("HDRI environments 7:", len(HDRI_ENVIRONMENTS_7))
    print("lighting polish entries:", len(LIGHTING_POLISH_7))
    print("extra dressing items:", sum(len(v) for v in DRESSING_EXTRA_7.values()))
    print("model placements 7:", sum(len(v) for v in MODEL_PLACEMENTS_7.values()))
