"""Graphics detail — sixth pass, remaining maps (Nov 21, 2026).

What this is: the remaining-maps pass. Pass 5 dressed the five hero
maps; this pass dresses the maps pass 5 never touched — the six Trial
maps (2, 3, 4, 7 here; 5 and 6 reuse the same Trial material story
and are covered by the same keys), two historic maps (China 105 CE,
Egypt c. 2650 BCE), and the three Josh maps that were still greybox
bare (FAR camp, sewers, campus) — with 6 more real textures (plus 2 materials already on disk
since pass 1, reused under their base-catalogue keys), three
real prop models (a lantern for the sewers / camp, a wooden chair for
the fundraiser / campus, a concrete road barrier for the FAR
checkpoint), a storm HDRI for the FAR camp, and 30 more dressing
items using the new materials, plus lighting polish tying them into
the rigs.

What it is NOT: an Unreal import. Nothing here ran in Unreal Editor,
no .uasset exists for any of it, and no in-engine screenshot exists.
The import is Hunter's laptop step (Docs/ASSETS-SOURCED.md §4).

Licence: every downloaded file is Poly Haven CC0 (commercial use,
no attribution required), verified at https://polyhaven.com/license.
Every file is recorded with URL + md5 + sha256 + size in
Content/ECHO/Imported/MANIFEST.json. No login was used anywhere.
The Poly Haven API was up for this pass, so slugs and md5s came
from https://api.polyhaven.com/files/<slug> directly.

Honest measurements (64x64 downsample average RGB of the diff):
  - MI_Brick_Mossy (mossy_brick) averages #261F0C — near-black
    brown, NOT green. The moss reads in the normal/rough variation,
    not the average. Use it as dark sewer / tenement brick, never
    as a green wall.
  - MI_Sandstone_Blocks (large_sandstone_blocks, pass 3) averages
    #55534A — grey, NOT warm sand. It stays the grey stone block.
    The warm sandstone this pass adds is MI_Sandstone_Old
    (old_sandstone_02), which measures #88683E — genuinely warm
    brown — and fills the warm-sandstone need pass 5 left open.
  - MI_Wood_Floor (dark_wooden_planks, base catalogue, pass 1)
    averages #53493E — mid grey-brown, not very dark. Use it as
    worn planks, never where near-black wood is the point.
The other five measure as advertised: moss concrete #57571D
genuinely olive-green, green rusted metal #3E4C33 dark green,
fresh snow #A5A5A7 light grey, corrugated iron #A9B2AE light
grey-green (MI_Metal_Corrugated, base catalogue, pass 1),
mossy stone wall #4E4430 brown-olive.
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
EXTENDED_CATALOGUE_6 = {
    "MI_Brick_Mossy": {"slug": "mossy_brick", "res": "2k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/mossy_brick/", "files": ["diff", "rough", "normal"],
        "use": "Mossy brick - sewer walls, Trial 2 tenement walls",
        "tuning": {"roughness": 0.95, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#261F0C"},
        "note": "Averages near-black brown (#261F0C), NOT green - dark sewer brick only, never a green wall."},
    "MI_Concrete_Moss": {"slug": "concrete_moss", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/concrete_moss/", "files": ["diff", "rough", "normal"],
        "use": "Moss-covered concrete - sewer walls and floor",
        "tuning": {"roughness": 0.95, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#57571D"},
        "note": "Genuinely olive-green (#57571D) - the sewer floor finally reads as damp and overgrown."},
    "MI_Metal_Rust_Green": {"slug": "green_metal_rust", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/green_metal_rust/", "files": ["diff", "rough", "normal"],
        "use": "Green rusted metal - sewer pipes, FAR camp stove pipe, Trial 4 girders",
        "tuning": {"roughness": 0.7, "metalness": 0.6, "normal_strength": 0.6, "base_colour": "#3E4C33"},
        "note": "Dark green rust (#3E4C33) - pipes and girders that have been wet for years."},
    "MI_Sandstone_Old": {"slug": "old_sandstone_02", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/old_sandstone_02/", "files": ["diff", "rough", "normal"],
        "use": "Old sandstone - Egypt 2650 BCE pyramid site, Trial 7 city hall steps",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#88683E"},
        "note": "Genuinely warm brown (#88683E) - the warm sandstone pass 5 left open; the grey blocks are MI_Sandstone_Blocks (pass 3)."},
    "MI_Snow_Fresh": {"slug": "snow_02", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/snow_02/", "files": ["diff", "rough", "normal"],
        "use": "Fresh snow - FAR camp ground, snowy bridge, campus steps",
        "tuning": {"roughness": 1.0, "metalness": 0.0, "normal_strength": 0.4, "base_colour": "#A5A5A7"},
        "note": "Light grey (#A5A5A7) - reads white under a key light, grey in shadow; the FAR camp finally has snow underfoot."},
    "MI_Stone_Wall_Mossy": {"slug": "mossy_stone_wall", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/mossy_stone_wall/", "files": ["diff", "rough", "normal"],
        "use": "Mossy stone wall - Florence 1478, Trial 7 city hall, Trial 2 stairwell, campus",
        "tuning": {"roughness": 0.95, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#4E4430"},
        "note": "Brown-olive (#4E4430) - old stone that has been outside for centuries."},
}

# ------------------------------------------------------------------ reused keys
# Two of this pass's eight materials were already on disk since the
# first assets pass, under base-catalogue keys — re-keying them would
# create two Material Instances from the same source files, so they
# are REUSED here, not re-catalogued. Measured averages (same method
# as the catalogue above) are recorded so the validator pins them.
REUSED_KEYS_6 = {
    "MI_Metal_Corrugated": {"slug": "corrugated_iron", "res": "1k",
        "use": "Corrugated iron - FAR camp shelter roofs, Trial 4 elevated roof, service doors",
        "tuning": {"roughness": 0.6, "metalness": 0.7, "normal_strength": 0.7, "base_colour": "#A9B2AE"},
        "note": "Light grey-green (#A9B2AE) - already sourced in pass 1 as a base-catalogue key; reused, not duplicated."},
    "MI_Wood_Floor": {"slug": "dark_wooden_planks", "res": "1k",
        "use": "Dark wooden planks - FAR camp floor, Trial 2 tenement floor, ballroom floor",
        "tuning": {"roughness": 0.8, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#53493E"},
        "note": "Mid grey-brown (#53493E), not very dark - already sourced in pass 1 as a base-catalogue key; reused, not duplicated."},
}

# ------------------------------------------------------------------ HDRI
HDRI_ENVIRONMENTS_6 = {
    "approaching_storm": {"file": IMPORTED + "/PolyHaven/HDRIs/approaching_storm/approaching_storm_1k.hdr",
        "use": "Storm sky - FAR camp, Trial maps at night",
        "maps": ["L_Josh_FAR"], "states": ["S3"],
        "exposure": 1.0, "rotation_yaw": 180.0, "sky_light_intensity": 0.5,
        "note": "The FAR camp finally has a storm sky: low grey cloud, cold key, the snow reads against it."},
}
HDRI_TO_PULL_6 = {}

# ------------------------------------------------------------------ lighting polish
LIGHTING_POLISH_6 = {
    "L_Trial2_Riverside1978": {"hdri": None, "key_lux": 8.0, "fill_lux": 3.0,
        "note": "Night tenement: mossy brick under a single bulb, dark planks in shadow — the fire chapter reads as a place before it reads as a fire."},
    "L_Trial3_Midtown1990s": {"hdri": None, "key_lux": 40.0, "fill_lux": 12.0,
        "note": "Fundraiser ballroom warm key; dark planks floor and mossy stone wall behind the crowd."},
    "L_Trial4_Elevated1960s": {"hdri": None, "key_lux": 25.0, "fill_lux": 8.0,
        "note": "Elevated at dusk: corrugated iron roof catches the low key, rusted girders go dark green."},
    "L_Trial7_CityHall": {"hdri": None, "key_lux": 35.0, "fill_lux": 10.0,
        "note": "City hall interior: grey sandstone steps and mossy stone wall under a cool civic key."},
    "L_Historic_China105": {"hdri": None, "key_lux": 300.0, "fill_lux": 90.0,
        "note": "Paper workshop daylight: dark planks floor, mossy stone and brick walls in warm sun."},
    "L_Historic_Egypt2650": {"hdri": None, "key_lux": 500.0, "fill_lux": 150.0,
        "note": "Desert sun on the grey sandstone blocks; the pyramid face is lit, the scaffold floor in shadow."},
    "L_Josh_FAR": {"hdri": "approaching_storm", "key_lux": 180.0, "fill_lux": 60.0,
        "note": "Storm light over the snow camp from the approaching-storm HDRI; corrugated roofs go cold grey-green."},
    "L_Josh_Sewers": {"hdri": None, "key_lux": 6.0, "fill_lux": 2.0,
        "note": "Lantern-lit damp: mossy brick and moss concrete barely lit, rusted pipes catching the lantern rim."},
    "L_Josh_Campus": {"hdri": None, "key_lux": 120.0, "fill_lux": 40.0,
        "note": "Overcast S4 campus: mossy stone wall and dark planks under a flat grey key, snow on the steps."},
}

# ------------------------------------------------------------------ dressing (extra, pass 6)
# Same shape as graphics_detail.DRESSING_EXTRA: map -> [(label, centre,
# size, material_key, colour_hex, room/district, states)].
# Fictional names only — never real brands.
DRESSING_EXTRA_6 = {
    "L_Trial2_Riverside1978": [
        ("MossyBrickTenementWall", (0, 1500, 200), (600, 30, 350), "MI_Brick_Mossy", "#261F0C", "Tenement", None),
        ("DarkPlanksTenementFloor", (0, 0, 3), (1200, 1200, 4), "MI_Wood_Floor", "#53493E", "Tenement", None),
        ("MossyStoneStairwell", (-1500, -1000, 200), (400, 30, 350), "MI_Stone_Wall_Mossy", "#4E4430", "Tenement", None),
        ("RustedGreenPipeRun", (1000, -1500, 250), (800, 60, 60), "MI_Metal_Rust_Green", "#3E4C33", "Tenement", None),
    ],
    "L_Trial3_Midtown1990s": [
        ("MossyStoneFundraiserWall", (-1000, 1000, 200), (600, 30, 350), "MI_Stone_Wall_Mossy", "#4E4430", "Ballroom", None),
        ("DarkPlanksBallroomFloor", (0, 0, 3), (1400, 1000, 4), "MI_Wood_Floor", "#53493E", "Ballroom", None),
        ("CorrugatedIronServiceDoor", (2000, -500, 200), (300, 30, 300), "MI_Metal_Corrugated", "#A9B2AE", "Service", None),
    ],
    "L_Trial4_Elevated1960s": [
        ("CorrugatedIronElevatedRoof", (0, 0, 400), (1500, 1000, 10), "MI_Metal_Corrugated", "#A9B2AE", "Elevated", None),
        ("RustedGreenGirder", (500, 500, 300), (800, 60, 60), "MI_Metal_Rust_Green", "#3E4C33", "Elevated", None),
        ("DarkPlanksPlatform", (0, -1000, 60), (800, 400, 10), "MI_Wood_Floor", "#53493E", "Elevated", None),
    ],
    "L_Trial7_CityHall": [
        ("MossyStoneHallWall", (-1500, 0, 200), (600, 30, 350), "MI_Stone_Wall_Mossy", "#4E4430", "CityHall", None),
        ("DarkPlanksCourtFloor", (0, 0, 3), (1200, 900, 4), "MI_Wood_Floor", "#53493E", "CityHall", None),
        ("CorrugatedIronRoofEdge", (1500, 1000, 400), (700, 30, 60), "MI_Metal_Corrugated", "#A9B2AE", "CityHall", None),
        ("SandstoneBlocksSteps", (2000, 0, 60), (500, 300, 120), "MI_Sandstone_Old", "#88683E", "CityHall", None),
    ],
    "L_Historic_China105": [
        ("DarkPlanksWorkshopFloor", (0, 0, 3), (1000, 800, 4), "MI_Wood_Floor", "#53493E", "Workshop", None),
        ("MossyStoneWorkshopWall", (-1200, 500, 200), (500, 30, 350), "MI_Stone_Wall_Mossy", "#4E4430", "Workshop", None),
        ("MossyBrickKilnWall", (1200, -800, 200), (400, 30, 300), "MI_Brick_Mossy", "#261F0C", "Workshop", None),
    ],
    "L_Historic_Egypt2650": [
        ("SandstoneBlocksPyramidFace", (0, 1500, 300), (1200, 60, 600), "MI_Sandstone_Old", "#88683E", "PyramidSite", None),
        ("SandstoneBlocksRamp", (800, 0, 60), (700, 400, 120), "MI_Sandstone_Old", "#88683E", "PyramidSite", None),
        ("DarkPlanksScaffoldFloor", (-1000, -1000, 120), (500, 300, 10), "MI_Wood_Floor", "#53493E", "PyramidSite", None),
    ],
    "L_Josh_FAR": [
        ("SnowFreshCampGround", (0, 0, 3), (1500, 1200, 4), "MI_Snow_Fresh", "#A5A5A7", "Camp", None),
        ("CorrugatedIronShelterRoof", (-800, 600, 250), (600, 400, 10), "MI_Metal_Corrugated", "#A9B2AE", "Camp", None),
        ("DarkPlanksCampFloor", (800, -600, 60), (500, 400, 10), "MI_Wood_Floor", "#53493E", "Camp", None),
        ("RustedGreenStovePipe", (1200, 800, 250), (60, 60, 300), "MI_Metal_Rust_Green", "#3E4C33", "Camp", None),
    ],
    "L_Josh_Sewers": [
        ("MossyBrickSewerWall", (0, 1200, 200), (800, 30, 350), "MI_Brick_Mossy", "#261F0C", "Sewer", None),
        ("ConcreteMossSewerFloor", (0, 0, 3), (1200, 1000, 4), "MI_Concrete_Moss", "#57571D", "Sewer", None),
        ("RustedGreenSewerPipe", (-1000, -800, 250), (700, 60, 60), "MI_Metal_Rust_Green", "#3E4C33", "Sewer", None),
    ],
    "L_Josh_Campus": [
        ("MossyStoneCampusWall", (-2000, 1000, 200), (600, 30, 350), "MI_Stone_Wall_Mossy", "#4E4430", "Campus", None),
        ("DarkPlanksLectureFloor", (1000, 0, 3), (900, 700, 4), "MI_Wood_Floor", "#53493E", "Campus", None),
        ("SnowFreshCampusSteps", (2000, -1500, 60), (500, 300, 120), "MI_Snow_Fresh", "#A5A5A7", "Campus", None),
    ],
}

# ------------------------------------------------------------------ model placements
MODEL_PLACEMENTS_6 = {
    "Lantern_01": [
        ("L_Josh_Sewers", (0, 1200, 0), 0.0, 1.0, "Sewer"),
        ("L_Josh_Sewers", (-1000, -800, 0), 90.0, 1.0, "Sewer"),
        ("L_Josh_FAR", (-800, 600, 0), 0.0, 1.0, "Camp"),
    ],
    "WoodenChair_01": [
        ("L_Trial3_Midtown1990s", (-1000, 1000, 0), 90.0, 1.0, "Ballroom"),
        ("L_Trial3_Midtown1990s", (1000, -500, 0), 0.0, 1.0, "Ballroom"),
        ("L_Josh_Campus", (1000, 0, 0), 45.0, 1.0, "Campus"),
    ],
    "concrete_road_barrier": [
        ("L_Josh_FAR", (1500, 0, 0), 0.0, 1.0, "Camp"),
        ("L_Trial7_CityHall", (2000, 1500, 0), 90.0, 1.0, "CityHall"),
    ],
}


def extended_dressing_plan6(map_name):
    """Pure: this pass's dressing entries for a map, as spawn specs."""
    if map_name not in DRESSING_EXTRA_6:
        raise ValueError("no pass-6 dressing for map %s" % map_name)
    out = []
    for label, centre, size, mat, colour, room, states in DRESSING_EXTRA_6[map_name]:
        out.append({"map": map_name, "label": label, "centre": tuple(centre),
                    "size": tuple(size), "material": mat, "colour": colour,
                    "room": room, "states": list(states) if states else None})
    return out


def apply_dressing_extra6(w, map_name):
    """Editor: spawn this pass's dressing boxes for a map, tagged
    ECHO.Dress.<map>.<label> (+ ECHO.State.<sid> per state).
    Returns the spawned actors (empty offline)."""
    if unreal is None:
        return []
    from . import util as U
    from . import materials as M
    spawned = []
    for spec in extended_dressing_plan6(map_name):
        try:
            mat = None
            try:
                mat = M.get(spec["material"])
            except Exception:
                mat = None
            a = U.box(spec["centre"], spec["size"], mat,
                      label="Dress6_%s" % spec["label"], folder="Design/Dressing6")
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
                U.warn("dressing6 tagging %s: %s" % (spec["label"], exc))
            spawned.append(a)
        except Exception as exc:
            U.warn("dressing6 %s (%s): %s" % (spec["label"], map_name, exc))
    U.log("dressing6 applied: %s (%d items)" % (map_name, len(spawned)))
    return spawned


def validate_graphics_detail6():
    """Offline checks for this pass. Returns a list of error strings."""
    errors = []
    try:
        from . import visual_design as VD
        from . import graphics_detail as G2
        from . import graphics_detail3 as G3
        from . import graphics_detail4 as G4
        from . import graphics_detail5 as G5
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
            import echo_kit.timeline as TL
        except Exception as exc:
            return ["graphics6 imports failed: %s" % exc]
    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    # Catalogue: tuning in range, hex base colour, licence, files on disk
    # (res-aware: <slug>_<kind>_<res>.jpg, normal saved from nor_dx).
    for key, rec in EXTENDED_CATALOGUE_6.items():
        t = rec.get("tuning", {})
        for f in ("roughness", "metalness", "normal_strength"):
            v = t.get(f)
            if v is None or not (0.0 <= v <= 1.0):
                errors.append("graphics6 %s tuning %s %s out of range" % (key, f, v))
        if not _HEX.match(t.get("base_colour", "")):
            errors.append("graphics6 %s base_colour %s is not hex" % (key, t.get("base_colour")))
        if not rec.get("licence"):
            errors.append("graphics6 %s missing licence" % key)
        if rec.get("res") not in ("1k", "2k"):
            errors.append("graphics6 %s res %s is not 1k or 2k" % (key, rec.get("res")))
        folder = rec.get("folder")
        if folder:
            slug = rec["slug"]
            for kind in rec["files"]:
                fname = "%s_%s_%s.jpg" % (slug, kind, rec["res"])
                if not os.path.isfile(os.path.join(repo, folder, fname)):
                    errors.append("graphics6 %s missing file %s" % (key, fname))
    # No key collision with the pass-2/3/4/5 extended catalogues, the
    # derived keys, or the base catalogue.
    for key in EXTENDED_CATALOGUE_6:
        if (key in G2.EXTENDED_CATALOGUE or key in G3.EXTENDED_CATALOGUE_3
                or key in G4.EXTENDED_CATALOGUE_4 or key in G4.DERIVED_BLUE_TILE
                or key in G3.DERIVED_GLASS or key in G5.EXTENDED_CATALOGUE_5
                or key in VD.MATERIAL_CATALOGUE):
            errors.append("graphics6 catalogue key %s collides with an earlier catalogue" % key)
    # Honest measurements: the two keys whose names lie about their
    # colour must keep their measured averages (the validator pins
    # them so a later pass cannot silently re-tint them in the docs).
    if EXTENDED_CATALOGUE_6["MI_Brick_Mossy"]["tuning"]["base_colour"] != "#261F0C":
        errors.append("graphics6 mossy brick base_colour is not the measured #261F0C")
    if EXTENDED_CATALOGUE_6["MI_Sandstone_Old"]["tuning"]["base_colour"] != "#88683E":
        errors.append("graphics6 old sandstone base_colour is not the measured #88683E")
    if REUSED_KEYS_6["MI_Wood_Floor"]["tuning"]["base_colour"] != "#53493E":
        errors.append("graphics6 reused wood floor base_colour is not the measured #53493E")
    if REUSED_KEYS_6["MI_Metal_Corrugated"]["tuning"]["base_colour"] != "#A9B2AE":
        errors.append("graphics6 reused corrugated iron base_colour is not the measured #A9B2AE")
    # Reused keys must be real base-catalogue keys whose assets record
    # names the same slug — otherwise this pass is quietly inventing
    # a second key for an already-sourced file.
    for key, rec in REUSED_KEYS_6.items():
        if key not in VD.MATERIAL_CATALOGUE:
            errors.append("graphics6 reused key %s is not in the base catalogue" % key)
        else:
            sourced = VD.MATERIAL_CATALOGUE[key].get("sourced", {})
            if sourced.get("slug") != rec["slug"]:
                errors.append("graphics6 reused key %s names slug %s, assets record says %s"
                              % (key, rec["slug"], sourced.get("slug")))
    # HDRIs exist on disk; maps are real; states are timeline states
    # or anchor eras. No HDRI left to pull.
    known_maps = set(VD.MAP_PALETTE) | set(G3.LIGHTING_RIGS_3) | {"L_Anchor_Steppe"}
    anchor_eras = {"A2008", "A1989", "A1900", "A2010", "A0800", "A1100"}
    for slug, rec in HDRI_ENVIRONMENTS_6.items():
        if not os.path.isfile(os.path.join(repo, rec["file"])):
            errors.append("graphics6 HDRI %s missing file %s" % (slug, rec["file"]))
        for m in rec["maps"]:
            if m not in known_maps:
                errors.append("graphics6 HDRI %s names unknown map %s" % (slug, m))
        for s in rec["states"]:
            if s not in TL.STATES and s not in anchor_eras:
                errors.append("graphics6 HDRI %s names unknown state %s" % (slug, s))
    if HDRI_TO_PULL_6:
        errors.append("graphics6 still has HDRIs to pull: %s" % sorted(HDRI_TO_PULL_6))
    # Lighting polish: hdri (if any) is a pass-6 HDRI, lux in range.
    for map_name, spec in LIGHTING_POLISH_6.items():
        if spec["hdri"] and spec["hdri"] not in HDRI_ENVIRONMENTS_6:
            errors.append("graphics6 polish %s names unknown HDRI %s" % (map_name, spec["hdri"]))
        if not (0.0 <= spec["key_lux"] <= 1000.0 and 0.0 <= spec["fill_lux"] <= 1000.0):
            errors.append("graphics6 polish %s lux out of range" % map_name)
    # Dressing 6: material known (pass-6, pass-5, pass-4, pass-3,
    # pass-2 or base), colour hex, centre in map bounds, no label
    # collision with base or pass-2/3/4/5 dressing on that map,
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
    known_materials = (set(EXTENDED_CATALOGUE_6)
                       | set(G5.EXTENDED_CATALOGUE_5)
                       | set(G4.EXTENDED_CATALOGUE_4) | set(G4.DERIVED_BLUE_TILE)
                       | set(G3.EXTENDED_CATALOGUE_3) | set(G3.DERIVED_GLASS)
                       | set(G2.EXTENDED_CATALOGUE) | set(VD.MATERIAL_CATALOGUE))
    for map_name, items in DRESSING_EXTRA_6.items():
        if map_name not in bounds:
            errors.append("graphics6 dressing map %s has no bounds" % map_name)
            continue
        mnx, mxx, mny, mxy = bounds[map_name][:4]
        base_labels = {label for label, *_ in VD.DRESSING.get(map_name, [])}
        base_labels |= {label for label, *_ in G2.DRESSING_EXTRA.get(map_name, [])}
        base_labels |= {label for label, *_ in G3.DRESSING_EXTRA_3.get(map_name, [])}
        base_labels |= {label for label, *_ in G4.DRESSING_EXTRA_4.get(map_name, [])}
        base_labels |= {label for label, *_ in G5.DRESSING_EXTRA_5.get(map_name, [])}
        seen = set()
        for label, centre, size, mat, colour, room, states in items:
            if label in seen or label in base_labels:
                errors.append("graphics6 dressing %s has duplicate label %s" % (map_name, label))
            seen.add(label)
            if mat not in known_materials:
                errors.append("graphics6 dressing %s.%s names unknown material %s" % (map_name, label, mat))
            if not _HEX.match(colour):
                errors.append("graphics6 dressing %s.%s colour %s is not hex" % (map_name, label, colour))
            if not (mnx <= centre[0] <= mxx and mny <= centre[1] <= mxy):
                errors.append("graphics6 dressing %s.%s centre %s outside bounds" % (map_name, label, centre))
            if any(s <= 0 for s in size):
                errors.append("graphics6 dressing %s.%s size %s is not positive" % (map_name, label, size))
            if states and any(s not in TL.STATES for s in states):
                errors.append("graphics6 dressing %s.%s names unknown state %s" % (map_name, label, states))
            for banned in VD.BANNED_BRANDS:
                if banned.lower() in label.lower():
                    errors.append("graphics6 dressing %s.%s uses banned brand %s" % (map_name, label, banned))
    # Model placements: FBX exists, map is real, scale positive.
    for slug, places in MODEL_PLACEMENTS_6.items():
        fbx = os.path.join(repo, IMPORTED, "PolyHaven/Models", slug, "%s_1k.fbx" % slug)
        if not os.path.isfile(fbx):
            errors.append("graphics6 model %s missing FBX %s" % (slug, fbx))
        for map_name, centre, yaw, scale, room in places:
            if map_name not in known_maps and map_name not in bounds:
                errors.append("graphics6 model %s placed on unknown map %s" % (slug, map_name))
            if scale <= 0:
                errors.append("graphics6 model %s scale %s is not positive" % (slug, scale))
    return errors


if __name__ == "__main__":
    errs = validate_graphics_detail6()
    print("graphics_detail6 errors: %d" % len(errs))
    for e in errs:
        print(" -", e)
    print("extended catalogue 6 keys:", len(EXTENDED_CATALOGUE_6))
    print("reused keys 6:", len(REUSED_KEYS_6))
    print("HDRI environments 6:", len(HDRI_ENVIRONMENTS_6))
    print("lighting polish entries:", len(LIGHTING_POLISH_6))
    print("extra dressing items:", sum(len(v) for v in DRESSING_EXTRA_6.values()))
    print("model placements 6:", sum(len(v) for v in MODEL_PLACEMENTS_6.values()))
