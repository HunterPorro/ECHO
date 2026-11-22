"""Graphics detail — ninth pass, vertical-slice-1 hero maps, second layer
(Nov 22, 2026).

What this is: the first graphics pass of the fifth batch of 10 Hunter
set ("do 5 more", "next sprint focus on detail and visuals"). Pass 5
dressed the five vertical-slice-1 hero maps once; this pass dresses
them a second time, deeper — 6 more real textures, three real prop
models (the covered car on the gala turntable, the grandfather clock
in Rivers' home, display shelves for the Miami library), an evening
street HDRI for Trial 1, and 30 more dressing items using the new
materials, plus lighting polish tying them into the rigs.

The five maps: L_Prologue_Gala, L_Intro_RiversHome, L_Intro_Lab,
L_Trial1_Riverside2008, L_Miami1989. They carry the first impression
— the gala is the first thing the player ever sees — so they get the
second layer before any other map gets a third.

This pass also continues the Blender line: four more bpy scripts
under Kit/blender/ (Echo car exterior body panels + wheels, Death
Squad convoy truck, Miami High trophy case, gala stage podium). See
§7 and Kit/blender/README.md.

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
  - MI_Terrazzo_Tiles (terrazzo_tiles) averages #896C56 — warm
    mid-brown terrazzo, NOT grey. The speckled grey school floor is
    still unsourced; this is the warm brown one.
  - MI_Wood_Floor_Hardwood (wood_floor) averages #7F5F42 — warm mid
    brown hardwood, as advertised.
  - MI_Brick_Red_Large (large_red_bricks) averages #A97352 — warm
    brick-red brown, genuinely redder than the dark villa brick
    #413222. The large-format red brick for the 2008 street wall;
    MI_Brick_Red (red_brick) already exists as the standard red
    brick wall, this is the large-format variant.
  - MI_Plaster_White (white_plaster_02) averages #8D877A — mid
    grey-beige, NOT white. The bright-white gap pass 8 left open
    stays open: there is still no bright white stone or plaster.
  - MI_Tile_Worn_Floor (worn_tile_floor) averages #4A443A — dark
    warm grey-brown worn tile, as advertised.
  - MI_Concrete_Tiles (concrete_tiles) averages #695946 — warm
    mid-brown grey concrete tile, as advertised.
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
EXTENDED_CATALOGUE_9 = {
    "MI_Terrazzo_Tiles": {"slug": "terrazzo_tiles", "res": "2k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/terrazzo_tiles/", "files": ["diff", "rough", "normal"],
        "use": "Terrazzo tiles - Miami High hallway and library floors, gala stage apron, bodega step",
        "tuning": {"roughness": 0.4, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#896C56"},
        "note": "Warm mid-brown terrazzo (#896C56), NOT grey - the speckled grey school floor is still unsourced; this is the warm brown one."},
    "MI_Wood_Floor_Hardwood": {"slug": "wood_floor", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/wood_floor/", "files": ["diff", "rough", "normal"],
        "use": "Hardwood floor - Rivers home hallway and living room, lab control room, Miami gym, Trial 1 Cortaz flat",
        "tuning": {"roughness": 0.6, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#7F5F42"},
        "note": "Warm mid brown hardwood (#7F5F42) - the home stops being all parquet and rug."},
    "MI_Brick_Red_Large": {"slug": "large_red_bricks", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/large_red_bricks/", "files": ["diff", "rough", "normal"],
        "use": "Large red bricks - Trial 1 bodega wall, Rivers home fireplace wall, lab stair wall, Miami school wall",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#A97352"},
        "note": "Warm brick-red brown (#A97352), genuinely redder than the dark villa brick #413222 - the large-format red brick; MI_Brick_Red already exists as the standard red brick wall."},
    "MI_Plaster_White": {"slug": "white_plaster_02", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/white_plaster_02/", "files": ["diff", "rough", "normal"],
        "use": "White plaster - gala walls, Rivers home bedroom wall, lab and control walls, Trial 1 alley wall, Miami hallway wall",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#8D877A"},
        "note": "Mid grey-beige (#8D877A), NOT white - the bright-white gap pass 8 left open stays open; no bright white stone or plaster yet."},
    "MI_Tile_Worn_Floor": {"slug": "worn_tile_floor", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/worn_tile_floor/", "files": ["diff", "rough", "normal"],
        "use": "Worn tile floor - lab server floor, Rivers home kitchen floor, Trial 1 bodega floor, gala backstage floor",
        "tuning": {"roughness": 0.5, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#4A443A"},
        "note": "Dark warm grey-brown worn tile (#4A443A) - the lab floor stops being painted concrete everywhere."},
    "MI_Concrete_Tiles": {"slug": "concrete_tiles", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/concrete_tiles/", "files": ["diff", "rough", "normal"],
        "use": "Concrete tiles - gala entry, Rivers home garage floor, lab cage floor, Trial 1 sidewalk, Miami street floor",
        "tuning": {"roughness": 0.8, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#695946"},
        "note": "Warm mid-brown grey concrete tile (#695946) - the 2008 sidewalk stops being plain pavement."},
}

# ------------------------------------------------------------------ HDRI
HDRI_ENVIRONMENTS_9 = {
    "modern_evening_street": {"file": IMPORTED + "/PolyHaven/HDRIs/modern_evening_street/modern_evening_street_1k.hdr",
        "use": "Evening street sky - Trial 1 Riverside 2008 night",
        "maps": ["L_Trial1_Riverside2008"], "states": ["A2008"],
        "exposure": 1.0, "rotation_yaw": 0.0, "sky_light_intensity": 0.4,
        "note": "Trial 1 finally has a night street sky: low evening light over Delancey, wet asphalt catching it — the rain is the point, the sky is the backlight."},
}
HDRI_TO_PULL_9 = {}

# ------------------------------------------------------------------ lighting polish
LIGHTING_POLISH_9 = {
    "L_Prologue_Gala": {"hdri": None, "key_lux": 50.0, "fill_lux": 16.0,
        "note": "Second layer: the grey-beige plaster walls bounce warm gold from the chandelier key — the gala stays warm because of the gold, not the walls; the covered car is the bright object."},
    "L_Intro_RiversHome": {"hdri": None, "key_lux": 32.0, "fill_lux": 11.0,
        "note": "Warm evening interior, second layer: hardwood floor reads warm under the lamps, the grandfather clock face catches the key — the clock is the bright object."},
    "L_Intro_Lab": {"hdri": None, "key_lux": 38.0, "fill_lux": 13.0,
        "note": "Cool portal key over worn tile: the white plaster walls go cool grey under it, the hardwood control floor is the one warm object — the portal ring stays the bright object."},
    "L_Trial1_Riverside2008": {"hdri": "modern_evening_street", "key_lux": 18.0, "fill_lux": 6.0,
        "note": "Night street from the evening HDRI: the large red brick bodega wall catches the streetlight, concrete tile sidewalk goes near-black in the wet — the Lucky Star neon is the bright object."},
    "L_Miami1989": {"hdri": "venice_sunset", "key_lux": 650.0, "fill_lux": 220.0,
        "note": "Golden-hour sunset key from the Venice HDRI (pass 5): the warm brown terrazzo hallway glows, the hardwood gym floor goes amber — the Art Deco facade stays the bright object."},
}

# ------------------------------------------------------------------ dressing (extra, pass 9)
# Same shape as graphics_detail.DRESSING_EXTRA: map -> [(label, centre,
# size, material_key, colour_hex, room/district, states)].
# Fictional names only — never real brands.
DRESSING_EXTRA_9 = {
    "L_Prologue_Gala": [
        ("WhitePlasterGalaWall", (3000, 1980, 300), (4000, 40, 600), "MI_Plaster_White", "#8D877A", "Hall", None),
        ("WhitePlasterStageBack", (5900, 0, 300), (40, 1200, 600), "MI_Plaster_White", "#8D877A", "Hall", None),
        ("ConcreteTileEntry", (200, 0, 3), (400, 1200, 4), "MI_Concrete_Tiles", "#695946", "Hall", None),
        ("WornTileBackstageFloor", (5800, -1200, 3), (400, 800, 4), "MI_Tile_Worn_Floor", "#4A443A", "Hall", None),
        ("HardwoodGreenRoomFloor", (5600, 1200, 3), (600, 600, 4), "MI_Wood_Floor_Hardwood", "#7F5F42", "Hall", None),
        ("WhitePlasterPressWall", (800, -1980, 300), (1200, 40, 600), "MI_Plaster_White", "#8D877A", "Hall", None),
    ],
    "L_Intro_RiversHome": [
        ("HardwoodHallwayFloor", (400, 600, 3), (700, 500, 4), "MI_Wood_Floor_Hardwood", "#7F5F42", "Hallway", None),
        ("WhitePlasterBedroomWall", (900, 980, 200), (600, 40, 350), "MI_Plaster_White", "#8D877A", "Bedroom", None),
        ("WornTileKitchenFloor", (1500, -600, 3), (500, 500, 4), "MI_Tile_Worn_Floor", "#4A443A", "Kitchen", None),
        ("ConcreteTileGarageFloor", (1700, 600, 3), (500, 600, 4), "MI_Concrete_Tiles", "#695946", "GarageBoard", None),
        ("RedBrickFireplaceWall", (1800, 900, 200), (300, 40, 300), "MI_Brick_Red_Large", "#A97352", "LivingRoom", None),
        ("TerrazzoEntryStep", (-200, 0, 5), (300, 200, 10), "MI_Terrazzo_Tiles", "#896C56", "Hallway", None),
    ],
    "L_Intro_Lab": [
        ("WornTileServerFloor", (400, -900, 3), (800, 500, 4), "MI_Tile_Worn_Floor", "#4A443A", "LabHall", None),
        ("WhitePlasterLabWall", (2400, 0, 200), (40, 1200, 350), "MI_Plaster_White", "#8D877A", "LabHall", None),
        ("ConcreteTileCageFloor", (1900, 900, 3), (400, 400, 4), "MI_Concrete_Tiles", "#695946", "LabHall", None),
        ("HardwoodControlFloor", (500, 900, 3), (500, 500, 4), "MI_Wood_Floor_Hardwood", "#7F5F42", "ControlRoom", None),
        ("RedBrickLabStairWall", (0, -1100, 200), (400, 40, 350), "MI_Brick_Red_Large", "#A97352", "LabHall", None),
        ("WhitePlasterControlWall", (500, 1150, 200), (500, 40, 350), "MI_Plaster_White", "#8D877A", "ControlRoom", None),
    ],
    "L_Trial1_Riverside2008": [
        ("RedBrickBodegaWall", (1150, 1400, 200), (40, 300, 350), "MI_Brick_Red_Large", "#A97352", "Bodega", None),
        ("ConcreteTileSidewalk", (-1500, 2500, 3), (800, 1200, 4), "MI_Concrete_Tiles", "#695946", "Street", None),
        ("WornTileBodegaFloor", (1150, 1250, 3), (500, 500, 4), "MI_Tile_Worn_Floor", "#4A443A", "Bodega", None),
        ("HardwoodCortazFloor", (1700, -800, 3), (600, 500, 4), "MI_Wood_Floor_Hardwood", "#7F5F42", "Cortaz", None),
        ("WhitePlasterAlleyWall", (500, 2000, 200), (40, 800, 350), "MI_Plaster_White", "#8D877A", "Street", None),
        ("TerrazzoBodegaStep", (1000, 800, 5), (300, 200, 10), "MI_Terrazzo_Tiles", "#896C56", "Bodega", None),
    ],
    "L_Miami1989": [
        ("TerrazzoHallwayFloor", (0, 0, 3), (1200, 800, 4), "MI_Terrazzo_Tiles", "#896C56", "MiamiHigh", None),
        ("TerrazzoLibraryFloor", (2400, -400, 3), (600, 500, 4), "MI_Terrazzo_Tiles", "#896C56", "Library", None),
        ("HardwoodGymFloor", (2000, 1200, 3), (800, 600, 4), "MI_Wood_Floor_Hardwood", "#7F5F42", "MiamiHigh", None),
        ("WhitePlasterHallwayWall", (0, 1500, 200), (800, 40, 350), "MI_Plaster_White", "#8D877A", "MiamiHigh", None),
        ("ConcreteTileStreetFloor", (-1500, -1500, 3), (900, 500, 4), "MI_Concrete_Tiles", "#695946", "MiamiHigh", None),
        ("RedBrickSchoolWall", (-2500, 1000, 200), (500, 40, 350), "MI_Brick_Red_Large", "#A97352", "MiamiHigh", None),
    ],
}

# ------------------------------------------------------------------ model placements
MODEL_PLACEMENTS_9 = {
    "covered_car": [
        ("L_Prologue_Gala", (5200, 0, 0), 0.0, 1.0, "Hall"),
        ("L_Intro_RiversHome", (1700, 600, 0), 90.0, 1.0, "GarageBoard"),
    ],
    "vintage_grandfather_clock_01": [
        ("L_Intro_RiversHome", (400, 900, 0), 180.0, 1.0, "Hallway"),
        ("L_Miami1989", (2600, -800, 0), 0.0, 1.0, "Library"),
    ],
    "wooden_display_shelves_01": [
        ("L_Miami1989", (2200, -800, 0), 90.0, 1.0, "Library"),
        ("L_Intro_RiversHome", (300, -900, 0), 0.0, 1.0, "Study"),
    ],
}


def extended_dressing_plan9(map_name):
    """Pure: this pass's dressing entries for a map, as spawn specs."""
    if map_name not in DRESSING_EXTRA_9:
        raise ValueError("no pass-9 dressing for map %s" % map_name)
    out = []
    for label, centre, size, mat, colour, room, states in DRESSING_EXTRA_9[map_name]:
        out.append({"map": map_name, "label": label, "centre": tuple(centre),
                    "size": tuple(size), "material": mat, "colour": colour,
                    "room": room, "states": list(states) if states else None})
    return out


def apply_dressing_extra9(w, map_name):
    """Editor: spawn this pass's dressing boxes for a map, tagged
    ECHO.Dress.<map>.<label> (+ ECHO.State.<sid> per state).
    Returns the spawned actors (empty offline)."""
    if unreal is None:
        return []
    from . import util as U
    from . import materials as M
    spawned = []
    for spec in extended_dressing_plan9(map_name):
        try:
            mat = None
            try:
                mat = M.get(spec["material"])
            except Exception:
                mat = None
            a = U.box(spec["centre"], spec["size"], mat,
                      label="Dress9_%s" % spec["label"], folder="Design/Dressing9")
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
                U.warn("dressing9 tagging %s: %s" % (spec["label"], exc))
            spawned.append(a)
        except Exception as exc:
            U.warn("dressing9 %s (%s): %s" % (spec["label"], map_name, exc))
    U.log("dressing9 applied: %s (%d items)" % (map_name, len(spawned)))
    return spawned


def validate_graphics_detail9():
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
            import echo_kit.timeline as TL
        except Exception as exc:
            return ["graphics9 imports failed: %s" % exc]
    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    # Catalogue: tuning in range, hex base colour, licence, files on disk
    # (res-aware: <slug>_<kind>_<res>.jpg, normal saved from nor_dx).
    for key, rec in EXTENDED_CATALOGUE_9.items():
        t = rec.get("tuning", {})
        for f in ("roughness", "metalness", "normal_strength"):
            v = t.get(f)
            if v is None or not (0.0 <= v <= 1.0):
                errors.append("graphics9 %s tuning %s %s out of range" % (key, f, v))
        if not _HEX.match(t.get("base_colour", "")):
            errors.append("graphics9 %s base_colour %s is not hex" % (key, t.get("base_colour")))
        if not rec.get("licence"):
            errors.append("graphics9 %s missing licence" % key)
        if rec.get("res") not in ("1k", "2k"):
            errors.append("graphics9 %s res %s is not 1k or 2k" % (key, rec.get("res")))
        folder = rec.get("folder")
        if folder:
            slug = rec["slug"]
            for kind in rec["files"]:
                fname = "%s_%s_%s.jpg" % (slug, kind, rec["res"])
                if not os.path.isfile(os.path.join(repo, folder, fname)):
                    errors.append("graphics9 %s missing file %s" % (key, fname))
    # No key collision with the pass-2/3/4/5/6/7/8 extended catalogues, the
    # derived keys, or the base catalogue.
    for key in EXTENDED_CATALOGUE_9:
        if (key in G2.EXTENDED_CATALOGUE or key in G3.EXTENDED_CATALOGUE_3
                or key in G4.EXTENDED_CATALOGUE_4 or key in G4.DERIVED_BLUE_TILE
                or key in G3.DERIVED_GLASS or key in G5.EXTENDED_CATALOGUE_5
                or key in G6.EXTENDED_CATALOGUE_6 or key in G6.REUSED_KEYS_6
                or key in G7.EXTENDED_CATALOGUE_7 or key in G8.EXTENDED_CATALOGUE_8
                or key in VD.MATERIAL_CATALOGUE):
            errors.append("graphics9 catalogue key %s collides with an earlier catalogue" % key)
    # Honest measurements: the keys whose names lie about their colour
    # must keep their measured averages (the validator pins them so a
    # later pass cannot silently re-tint them in the docs).
    if EXTENDED_CATALOGUE_9["MI_Terrazzo_Tiles"]["tuning"]["base_colour"] != "#896C56":
        errors.append("graphics9 terrazzo base_colour is not the measured #896C56")
    if EXTENDED_CATALOGUE_9["MI_Plaster_White"]["tuning"]["base_colour"] != "#8D877A":
        errors.append("graphics9 white plaster base_colour is not the measured #8D877A")
    if EXTENDED_CATALOGUE_9["MI_Brick_Red_Large"]["tuning"]["base_colour"] != "#A97352":
        errors.append("graphics9 large red brick base_colour is not the measured #A97352")
    # HDRIs exist on disk; maps are real; states are timeline states
    # or anchor eras. No HDRI left to pull.
    known_maps = set(VD.MAP_PALETTE) | set(G3.LIGHTING_RIGS_3) | {"L_Anchor_Steppe"}
    anchor_eras = {"A2008", "A1989", "A1900", "A2010", "A0800", "A1100"}
    for slug, rec in HDRI_ENVIRONMENTS_9.items():
        if not os.path.isfile(os.path.join(repo, rec["file"])):
            errors.append("graphics9 HDRI %s missing file %s" % (slug, rec["file"]))
        for m in rec["maps"]:
            if m not in known_maps:
                errors.append("graphics9 HDRI %s names unknown map %s" % (slug, m))
        for s in rec["states"]:
            if s not in TL.STATES and s not in anchor_eras:
                errors.append("graphics9 HDRI %s names unknown state %s" % (slug, s))
    if HDRI_TO_PULL_9:
        errors.append("graphics9 still has HDRIs to pull: %s" % sorted(HDRI_TO_PULL_9))
    # Lighting polish: hdri (if any) is a pass-9 HDRI or a pass-5 HDRI
    # (Miami reuses the venice_sunset sky from pass 5), lux in range.
    for map_name, spec in LIGHTING_POLISH_9.items():
        if spec["hdri"] and spec["hdri"] not in HDRI_ENVIRONMENTS_9 \
                and spec["hdri"] not in G5.HDRI_ENVIRONMENTS_5:
            errors.append("graphics9 polish %s names unknown HDRI %s" % (map_name, spec["hdri"]))
        if not (0.0 <= spec["key_lux"] <= 1000.0 and 0.0 <= spec["fill_lux"] <= 1000.0):
            errors.append("graphics9 polish %s lux out of range" % map_name)
    # Dressing 9: material known (pass-9, pass-8, pass-7, pass-6, pass-5,
    # pass-4, pass-3, pass-2 or base), colour hex, centre in map bounds,
    # no label collision with base or pass-2/3/4/5/6/7/8 dressing on that
    # map, states are real timeline states.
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
    known_materials = (set(EXTENDED_CATALOGUE_9) | set(G8.EXTENDED_CATALOGUE_8)
                       | set(G7.EXTENDED_CATALOGUE_7)
                       | set(G6.EXTENDED_CATALOGUE_6) | set(G6.REUSED_KEYS_6)
                       | set(G5.EXTENDED_CATALOGUE_5)
                       | set(G4.EXTENDED_CATALOGUE_4) | set(G4.DERIVED_BLUE_TILE)
                       | set(G3.EXTENDED_CATALOGUE_3) | set(G3.DERIVED_GLASS)
                       | set(G2.EXTENDED_CATALOGUE) | set(VD.MATERIAL_CATALOGUE))
    for map_name, items in DRESSING_EXTRA_9.items():
        if map_name not in bounds:
            errors.append("graphics9 dressing map %s has no bounds" % map_name)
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
        seen = set()
        for label, centre, size, mat, colour, room, states in items:
            if label in seen or label in base_labels:
                errors.append("graphics9 dressing %s has duplicate label %s" % (map_name, label))
            seen.add(label)
            if mat not in known_materials:
                errors.append("graphics9 dressing %s.%s names unknown material %s" % (map_name, label, mat))
            if not _HEX.match(colour):
                errors.append("graphics9 dressing %s.%s colour %s is not hex" % (map_name, label, colour))
            if not (mnx <= centre[0] <= mxx and mny <= centre[1] <= mxy):
                errors.append("graphics9 dressing %s.%s centre %s outside bounds" % (map_name, label, centre))
            if any(s <= 0 for s in size):
                errors.append("graphics9 dressing %s.%s size %s is not positive" % (map_name, label, size))
            if states and any(s not in TL.STATES for s in states):
                errors.append("graphics9 dressing %s.%s names unknown state %s" % (map_name, label, states))
            for banned in VD.BANNED_BRANDS:
                if banned.lower() in label.lower():
                    errors.append("graphics9 dressing %s.%s uses banned brand %s" % (map_name, label, banned))
    # Model placements: FBX exists, map is real, scale positive.
    for slug, places in MODEL_PLACEMENTS_9.items():
        fbx = os.path.join(repo, IMPORTED, "PolyHaven/Models", slug, "%s_1k.fbx" % slug)
        if not os.path.isfile(fbx):
            errors.append("graphics9 model %s missing FBX %s" % (slug, fbx))
        for map_name, centre, yaw, scale, room in places:
            if map_name not in known_maps and map_name not in bounds:
                errors.append("graphics9 model %s placed on unknown map %s" % (slug, map_name))
            if scale <= 0:
                errors.append("graphics9 model %s scale %s is not positive" % (slug, scale))
    return errors


if __name__ == "__main__":
    errs = validate_graphics_detail9()
    print("graphics_detail9 errors: %d" % len(errs))
    for e in errs:
        print(" -", e)
    print("extended catalogue 9 keys:", len(EXTENDED_CATALOGUE_9))
    print("HDRI environments 9:", len(HDRI_ENVIRONMENTS_9))
    print("lighting polish entries:", len(LIGHTING_POLISH_9))
    print("extra dressing items:", sum(len(v) for v in DRESSING_EXTRA_9.values()))
    print("model placements 9:", sum(len(v) for v in MODEL_PLACEMENTS_9.values()))
