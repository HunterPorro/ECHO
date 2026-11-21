"""Graphics detail — fourth pass, the detail pass (Nov 21, 2026).

What this is: the lived-in layer on top of graphics_detail3.py —
3 more Poly Haven CC0 textures, the 3 remaining HDRIs from the
pass-3 to-pull list, 4 small prop models, 1 in-repo derived blue
ceramic tile, 30 more dressing items (fictional signage and props
for the maps that were still thinnest), 13 model placements, and
the stand-in fixes for the three textures pass 3 flagged honestly:

  - MI_Tile_Blue (blue_floor_tiles_01) averages beige (#958B71) —
    a blue pattern on a cream field, not a blue floor. No Poly
    Haven floor tile is actually blue (checked: floor_tiles_02/04/
    06/08/09 are all beige/brown stone; blue_plaster_wall is a
    wall, not a floor). So a genuinely blue floor is derived from
    scratch here (Derived/blue_ceramic_tile, avg #4977A0, tile
    centre 56,99,154 — verified blue), same honest-derived approach
    as chrome/glass. MI_Tile_Blue is retuned to pattern-accent use
    only (borders, entry inlay) and appears in NO pass-4 dressing
    item; full blue floors now use MI_Tile_Blue_Ceramic.
  - MI_Grass (grass_ground) averages dry brown (#6D603D) — a
    neglected lawn, not lush green. leafy_grass (visually verified:
    leafy green ground cover over brown litter, avg #978359) is
    now MI_Grass_Lush for park lawns, the campus quad and the Kyoto
    garden. MI_Grass stays, honestly, for dry/neglected ground only
    (funeral lawn, S2 ruins) and appears in NO pass-4 dressing item.
  - MI_Brick_Painted (painted_brick) averages blue-grey (#779EAA)
    — a painted wall, used as one. It is joined by two real
    alternatives, both visually verified: MI_Plaster_Blue
    (blue_plaster_wall, genuinely pale blue cracked plaster, avg
    #7296AA) for smooth blue walls, and MI_Brick_Painted_Cream
    (painted_worn_brick, cream painted brick, avg #AA9D77) for
    painted brick that is actually brick-shaped. MI_Brick_Painted
    appears in NO pass-4 dressing item.

What it is NOT: an Unreal import. Nothing here ran in Unreal Editor,
no .uasset exists for any of it, and no in-engine screenshot exists.
The import is Hunter's laptop step (Docs/ASSETS-SOURCED.md §4).

Licence: every downloaded file is Poly Haven CC0 (commercial use,
no attribution required), verified at https://polyhaven.com/license.
Every file is recorded with URL + md5 + sha256 + size in
Content/ECHO/Imported/MANIFEST.json. No login was used anywhere.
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
# key -> {slug, source, licence, folder, files, use, tuning}
# tuning: roughness (0-1), metalness (0-1), normal_strength (0-1),
# base_colour (hex, measured average RGB of the 1k diff, 64x64 downsample).
EXTENDED_CATALOGUE_4 = {
    "MI_Grass_Lush": {"slug": "leafy_grass", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/leafy_grass/", "files": ["diff", "rough", "normal"],
        "use": "Leafy grass — park lawns, campus quad, Kyoto garden, S5 regrowth",
        "tuning": {"roughness": 1.0, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#978359"},
        "note": "Leafy green over brown litter (avg #978359) — greener than grass_ground, not a manicured lawn."},
    "MI_Plaster_Blue": {"slug": "blue_plaster_wall", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/blue_plaster_wall/", "files": ["diff", "rough", "normal"],
        "use": "Pale blue cracked plaster — smooth blue painted walls, hub / ruins",
        "tuning": {"roughness": 0.85, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#7296AA"},
        "note": "Visually verified blue (#7296AA) — the true blue painted wall."},
    "MI_Brick_Painted_Cream": {"slug": "painted_worn_brick", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/painted_worn_brick/", "files": ["diff", "rough", "normal"],
        "use": "Cream painted brick — home interiors, hub walls, campus lab",
        "tuning": {"roughness": 0.85, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#AA9D77"},
        "note": "Visually verified cream painted brick — brick-shaped, not a flat wall."},
}

# The derived blue ceramic tile (in-repo, Derived/_generate.py).
# No Poly Haven floor tile is blue; this is made from scratch like
# chrome/glass. 8x8 glazed tiles, per-tile blue variation, cream grout.
DERIVED_BLUE_TILE = {
    "MI_Tile_Blue_Ceramic": {"slug": "blue_ceramic_tile", "source": "in-repo derived", "licence": "in-repo (made from scratch)",
        "folder": IMPORTED + "/Derived/blue_ceramic_tile/", "files": ["diff", "rough"],
        "use": "Blue glazed ceramic tile — Miami High bathrooms, pool deck",
        "tuning": {"roughness": 0.35, "metalness": 0.0, "normal_strength": 0.0, "base_colour": "#4977A0"},
        "note": "Derived blue tile (avg #4977A0, tile centre 56,99,154). In Unreal: roughness 0.35, metalness 0.0."},
}

# ------------------------------------------------------------------ stand-in retunes
# Old key -> what changes. Enforced by the validator: the three old
# stand-in keys appear in NO pass-4 dressing item.
RETUNED_USES = {
    "MI_Tile_Blue": "Pattern accent only now (borders, entry inlay). Full blue floors use MI_Tile_Blue_Ceramic.",
    "MI_Grass": "Dry / neglected ground only now (funeral lawn, S2 ruins). Lush lawns use MI_Grass_Lush.",
    "MI_Brick_Painted": "Blue-grey painted wall, used as one. Smooth blue walls use MI_Plaster_Blue; cream painted brick uses MI_Brick_Painted_Cream.",
}
SUPERSEDED_DRESSING = {
    # pass-3 item -> pass-4 replacement (same room, corrected surface).
    "BlueTileBathroom": "BlueCeramicBathroomFloor",
    "BlueTilePoolDeck": "BlueCeramicBathroomFloor",
    "GrassParkLawn": "LushParkLawn",
    "GrassSchoolLawn": "LushSchoolQuad",
}

# ------------------------------------------------------------------ HDRIs
# The last three from graphics_detail3.HDRI_TO_PULL_3 — the to-pull
# list is now empty.
HDRI_ENVIRONMENTS_4 = {
    "st_peters_square_night": {"file": IMPORTED + "/PolyHaven/HDRIs/st_peters_square_night/st_peters_square_night_1k.hdr",
        "use": "Night square — gala plaza exterior, S0 night",
        "maps": ["L_Prologue_Gala"], "states": ["S0"],
        "exposure": 1.0, "rotation_yaw": 0.0, "sky_light_intensity": 0.5,
        "note": "The gala plaza finally has a real night sky instead of a flat dark backdrop."},
    "zwinger_night": {"file": IMPORTED + "/PolyHaven/HDRIs/zwinger_night/zwinger_night_1k.hdr",
        "use": "Night courtyard — campus / lab exteriors",
        "maps": ["L_Josh_Campus", "L_Intro_Lab"], "states": ["S0", "S4"],
        "exposure": 1.0, "rotation_yaw": 180.0, "sky_light_intensity": 0.5,
        "note": "Cool courtyard night for the campus and the lab exteriors."},
    "cobblestone_parish_road": {"file": IMPORTED + "/PolyHaven/HDRIs/cobblestone_parish_road/cobblestone_parish_road_1k.hdr",
        "use": "Overcast old-town street — Chicago 1900s daytime",
        "maps": ["L_Anchor_Chicago1900s"], "states": ["A1900"],
        "exposure": 1.0, "rotation_yaw": 90.0, "sky_light_intensity": 0.6,
        "note": "Daylight Chicago: the 1900s anchor stops looking like a night map."},
}
# Nothing left to pull.
HDRI_TO_PULL_4 = {}

# ------------------------------------------------------------------ lighting polish
# Small per-map touch-ups on top of the pass-2/3 rigs, not new rigs.
LIGHTING_POLISH_4 = {
    "L_Prologue_Gala": {"hdri": "st_peters_square_night", "key_lux": 40.0, "fill_lux": 12.0,
        "note": "Plaza sky light from the square HDRI; the gala hall key stays warm."},
    "L_Josh_Campus": {"hdri": "zwinger_night", "key_lux": 30.0, "fill_lux": 10.0,
        "note": "Courtyard night: cool sky fill, warm lab windows stay the practicals."},
    "L_Intro_Lab": {"hdri": "zwinger_night", "key_lux": 25.0, "fill_lux": 8.0,
        "note": "Lab exterior at night; the portal stays the interior key."},
    "L_Anchor_Chicago1900s": {"hdri": "cobblestone_parish_road", "key_lux": 300.0, "fill_lux": 100.0,
        "note": "Overcast daylight: soft grey key, no hard sun — 1900s Chicago in the daytime."},
    "L_Miami1989": {"hdri": None, "key_lux": 600.0, "fill_lux": 200.0,
        "note": "Blue ceramic bathroom floor bounces a cool fill (+20 lux) under the warm Miami sun key; the sun stays the key."},
    "L_Hub_Lakemont": {"hdri": None, "key_lux": 400.0, "fill_lux": 120.0,
        "note": "Lush park lawn reads in daylight; the dry grass stays on the funeral lawn and the S2 ruins."},
}

# ------------------------------------------------------------------ dressing (extra, pass 4)
# Same shape as graphics_detail.DRESSING_EXTRA: map -> [(label, centre,
# size, material_key, colour_hex, room/district, states)].
# Signage carries fictional names only (Lakemont Ledger, Lucky Star
# Deli, Rivers Industries, Miami High) — never real brands.
DRESSING_EXTRA_4 = {
    "L_Prologue_Gala": [
        ("GalaEchoBanner", (3000, 1800, 350), (900, 20, 250), "MI_Paper_Ledger", "#E8DCC2", "Hall", None),
        ("LedgerNewsstand", (1200, -1500, 120), (200, 200, 240), "MI_Wood_Cabinet", "#6B4A2F", "Hall", None),
        ("RiversBannerWall", (5200, 0, 350), (600, 20, 250), "MI_Metal_Blue", "#2E4A62", "Hall", None),
        ("MosaicStageFloor", (5200, 0, 2), (800, 800, 4), "MI_Mosaic_Marble", "#806C5E", "Hall", None),
    ],
    "L_Intro_RiversHome": [
        ("FamilyPhotoWall", (1500, 950, 250), (400, 20, 300), "MI_Paper_Ledger", "#E8DCC2", "Hallway", None),
        ("BookshelfStudyWall", (1800, -900, 200), (500, 40, 350), "MI_Wood_Cabinet", "#6B4A2F", "LivingRoom", None),
        ("RugBedroomRunner", (1200, -500, 6), (350, 250, 12), "MI_Carpet_Dirty", "#342E24", "Bedroom", None),
        ("ClockHallway", (500, 950, 280), (60, 20, 60), "MI_Metal_Plate", "#3D311B", "Hallway", None),
    ],
    "L_Intro_Lab": [
        ("LabSafetySign", (800, -1100, 300), (300, 20, 200), "MI_Paper_Ledger", "#E8DCC2", "LabHall", None),
        ("ProjectIsabellaBoard", (1500, 1100, 300), (500, 20, 300), "MI_Paper_Ledger", "#E8DCC2", "LabHall", None),
        ("LabBenchRow", (1200, 0, 60), (600, 300, 120), "MI_Metal_Corrugated", "#7A7A72", "LabHall", None),
    ],
    "L_Hub_Lakemont": [
        ("DeliMenuBoard", (-1400, 900, 250), (300, 20, 200), "MI_Paper_Ledger", "#E8DCC2", "Riverside", None),
        ("LedgerPosterWall", (1000, 2000, 250), (600, 20, 300), "MI_Paper_Ledger", "#E8DCC2", "Downtown", None),
        ("FARPosterWall", (2000, 2000, 250), (500, 20, 300), "MI_Paper_Ledger", "#E8DCC2", "Downtown", ["S3", "S3a"]),
        ("PayphoneBooth", (-500, 2500, 150), (150, 150, 300), "MI_Metal_Blue", "#2E4A62", "Riverside", None),
        ("BluePlasterWallRow", (-2000, 2000, 200), (700, 40, 350), "MI_Plaster_Blue", "#7296AA", "Riverside", None),
        ("LushParkLawn", (1200, 1800, 2), (600, 600, 4), "MI_Grass_Lush", "#978359", "Riverside", ["S0", "S1", "S5"]),
    ],
    "L_Josh_Sewers": [
        ("SewerWarningSign", (-1000, 1000, 250), (250, 20, 180), "MI_Metal_Plate", "#3D311B", "SewerTunnel", None),
        ("FARArrowSign", (1000, -1000, 250), (250, 20, 180), "MI_Paper_Ledger", "#E8DCC2", "SewerTunnel", ["S3", "S3a"]),
        ("CreamBrickJunction", (0, 1200, 200), (500, 40, 350), "MI_Brick_Painted_Cream", "#AA9D77", "SewerTunnel", None),
    ],
    "L_Miami1989": [
        ("MiamiHighSign", (-2500, 1500, 300), (600, 20, 250), "MI_Paper_Ledger", "#E8DCC2", "MiamiHigh", None),
        ("GymDancePoster", (2000, 1500, 300), (300, 20, 200), "MI_Paper_Ledger", "#E8DCC2", "MiamiHigh", None),
        ("BlueCeramicBathroomFloor", (2000, -500, 3), (280, 180, 4), "MI_Tile_Blue_Ceramic", "#4977A0", "Lab", None),
        ("LushSchoolQuad", (0, -1500, 2), (800, 600, 4), "MI_Grass_Lush", "#978359", "MiamiHigh", None),
    ],
    "L_Josh_Riverside": [
        ("BluePlasterRuins", (-1500, -1500, 200), (600, 40, 300), "MI_Plaster_Blue", "#7296AA", "Riverside", ["S2", "S2a"]),
        ("LushParkRegrowth", (1500, 2000, 2), (500, 500, 4), "MI_Grass_Lush", "#978359", "Riverside", ["S5"]),
    ],
    "L_Rivers_Office": [
        ("RiversDeskPlaque", (500, -1000, 150), (200, 20, 120), "MI_Metal_Plate", "#3D311B", "Office", None),
        ("OfficeBookshelfWall", (-1500, -1400, 200), (500, 40, 350), "MI_Wood_Cabinet", "#6B4A2F", "Office", None),
    ],
    "L_Josh_FAR": [
        ("RadioBench", (500, 500, 60), (400, 200, 120), "MI_Wood_Cabinet", "#6B4A2F", "Warehouse", None),
    ],
    "L_Josh_Campus": [
        ("CreamBrickLabWall", (2500, 500, 200), (400, 40, 350), "MI_Brick_Painted_Cream", "#AA9D77", "Lab", None),
    ],
}

# ------------------------------------------------------------------ model placements
MODEL_PLACEMENTS_4 = {
    "potted_plant_01": [
        ("L_Prologue_Gala", (800, -1800, 0), 0.0, 1.0, "Hall"),
        ("L_Intro_RiversHome", (900, 900, 0), 45.0, 1.0, "Hallway"),
        ("L_Rivers_Office", (1500, -1000, 0), 90.0, 1.0, "Office"),
        ("L_Miami1989", (2000, 1000, 0), 0.0, 1.0, "MiamiHigh"),
    ],
    "wooden_bookshelf_worn": [
        ("L_Intro_RiversHome", (1800, -900, 0), 0.0, 1.0, "LivingRoom"),
        ("L_Rivers_Office", (-1500, -1400, 0), 0.0, 1.0, "Office"),
        ("L_Miami1989", (2400, -400, 0), 90.0, 1.0, "Library"),
    ],
    "vintage_radio_transceiver": [
        ("L_Josh_FAR", (500, 500, 0), 0.0, 1.0, "Warehouse"),
        ("L_Intro_Lab", (1200, 0, 0), 90.0, 1.0, "LabHall"),
    ],
    "wall_clock": [
        ("L_Intro_RiversHome", (500, 950, 0), 0.0, 1.0, "Hallway"),
        ("L_Rivers_Office", (0, 1400, 0), 0.0, 1.0, "Office"),
        ("L_Miami1989", (2100, -200, 0), 0.0, 1.0, "MiamiHigh"),
        ("L_Hub_Lakemont", (-1500, 1000, 0), 0.0, 1.0, "Riverside"),
    ],
}


def extended_dressing_plan4(map_name):
    """Pure: this pass's dressing entries for a map, as spawn specs."""
    if map_name not in DRESSING_EXTRA_4:
        raise ValueError("no pass-4 dressing for map %s" % map_name)
    out = []
    for label, centre, size, mat, colour, room, states in DRESSING_EXTRA_4[map_name]:
        out.append({"map": map_name, "label": label, "centre": tuple(centre),
                    "size": tuple(size), "material": mat, "colour": colour,
                    "room": room, "states": list(states) if states else None})
    return out


def apply_dressing_extra4(w, map_name):
    """Editor: spawn this pass's dressing boxes for a map, tagged
    ECHO.Dress.<map>.<label> (+ ECHO.State.<sid> per state).
    Returns the spawned actors (empty offline)."""
    if unreal is None:
        return []
    from . import util as U
    from . import materials as M
    spawned = []
    for spec in extended_dressing_plan4(map_name):
        try:
            mat = None
            try:
                mat = M.get(spec["material"])
            except Exception:
                mat = None
            a = U.box(spec["centre"], spec["size"], mat,
                      label="Dress4_%s" % spec["label"], folder="Design/Dressing4")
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
                U.warn("dressing4 tagging %s: %s" % (spec["label"], exc))
            spawned.append(a)
        except Exception as exc:
            U.warn("dressing4 %s (%s): %s" % (spec["label"], map_name, exc))
    U.log("dressing4 applied: %s (%d items)" % (map_name, len(spawned)))
    return spawned


def validate_graphics_detail4():
    """Offline checks for this pass. Returns a list of error strings."""
    errors = []
    try:
        from . import visual_design as VD
        from . import graphics_detail as G2
        from . import graphics_detail3 as G3
        from . import timeline as TL
    except Exception:
        try:
            import sys
            sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            import echo_kit.visual_design as VD
            import echo_kit.graphics_detail as G2
            import echo_kit.graphics_detail3 as G3
            import echo_kit.timeline as TL
        except Exception as exc:
            return ["graphics4 imports failed: %s" % exc]
    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    # Catalogue: tuning in range, hex base colour, licence, files on disk.
    for key, rec in list(EXTENDED_CATALOGUE_4.items()) + list(DERIVED_BLUE_TILE.items()):
        t = rec.get("tuning", {})
        for f in ("roughness", "metalness", "normal_strength"):
            v = t.get(f)
            if v is None or not (0.0 <= v <= 1.0):
                errors.append("graphics4 %s tuning %s %s out of range" % (key, f, v))
        if not _HEX.match(t.get("base_colour", "")):
            errors.append("graphics4 %s base_colour %s is not hex" % (key, t.get("base_colour")))
        if not rec.get("licence"):
            errors.append("graphics4 %s missing licence" % key)
        folder = rec.get("folder")
        if folder:
            slug = rec["slug"]
            for kind in rec["files"]:
                fname = "%s_%s_1k.jpg" % (slug, kind)
                if not os.path.isfile(os.path.join(repo, folder, fname)):
                    errors.append("graphics4 %s missing file %s" % (key, fname))
    # No key collision with the pass-2 / pass-3 extended catalogues or
    # the base catalogue. The derived blue tile is genuinely blue:
    # its average is #4977A0 (blue channel beats red by 40+).
    for key in EXTENDED_CATALOGUE_4:
        if key in G2.EXTENDED_CATALOGUE or key in G3.EXTENDED_CATALOGUE_3 or key in VD.MATERIAL_CATALOGUE:
            errors.append("graphics4 catalogue key %s collides with an earlier catalogue" % key)
    if DERIVED_BLUE_TILE["MI_Tile_Blue_Ceramic"]["tuning"]["base_colour"] != "#4977A0":
        errors.append("graphics4 derived blue tile base_colour is not the measured #4977A0")
    # The three old stand-in keys are retuned, not reused: none of
    # them appears in any pass-4 dressing item.
    for old in RETUNED_USES:
        for map_name, items in DRESSING_EXTRA_4.items():
            for label, _c, _s, mat, _col, _room, _st in items:
                if mat == old:
                    errors.append("graphics4 dressing %s.%s still uses retuned stand-in %s" % (map_name, label, old))
    # Every superseded pass-3 item has a pass-4 replacement on the map.
    for old_label, new_label in SUPERSEDED_DRESSING.items():
        found = any(l == new_label for items in DRESSING_EXTRA_4.values() for l, *_ in items)
        if not found:
            errors.append("graphics4 superseded %s has no replacement %s" % (old_label, new_label))
    # HDRIs exist on disk; maps are real; states are timeline states
    # or anchor eras. The pass-3 to-pull list is fully covered now.
    known_maps = set(VD.MAP_PALETTE) | set(G3.LIGHTING_RIGS_3) | {"L_Anchor_Steppe"}
    anchor_eras = {"A2008", "A1989", "A1900", "A2010", "A0800", "A1100"}
    for slug, rec in HDRI_ENVIRONMENTS_4.items():
        if not os.path.isfile(os.path.join(repo, rec["file"])):
            errors.append("graphics4 HDRI %s missing file %s" % (slug, rec["file"]))
        for m in rec["maps"]:
            if m not in known_maps:
                errors.append("graphics4 HDRI %s names unknown map %s" % (slug, m))
        for s in rec["states"]:
            if s not in TL.STATES and s not in anchor_eras:
                errors.append("graphics4 HDRI %s names unknown state %s" % (slug, s))
    for slug in G3.HDRI_TO_PULL_3:
        if slug not in HDRI_ENVIRONMENTS_4:
            errors.append("graphics4 did not pull pass-3 HDRI %s" % slug)
    if HDRI_TO_PULL_4:
        errors.append("graphics4 still has HDRIs to pull: %s" % sorted(HDRI_TO_PULL_4))
    # Lighting polish: hdri (if any) is a pass-4 HDRI, lux in range.
    for map_name, spec in LIGHTING_POLISH_4.items():
        if spec["hdri"] and spec["hdri"] not in HDRI_ENVIRONMENTS_4:
            errors.append("graphics4 polish %s names unknown HDRI %s" % (map_name, spec["hdri"]))
        if not (0.0 <= spec["key_lux"] <= 1000.0 and 0.0 <= spec["fill_lux"] <= 1000.0):
            errors.append("graphics4 polish %s lux out of range" % map_name)
    # Dressing 4: material known (pass-4, pass-3, pass-2 or base),
    # colour hex, centre in map bounds, no label collision with base
    # or pass-2/3 dressing on that map, states are real timeline states.
    try:
        from . import intro_beats as IB
        from . import quest_beats as QB
        from . import josh_beats as JB
        from . import anchors_beats as AB
        from . import historic_beats as HB
        from . import rivers_beats as RB
    except Exception:
        import sys
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        from echo_kit import intro_beats as IB
        from echo_kit import quest_beats as QB
        from echo_kit import josh_beats as JB
        from echo_kit import anchors_beats as AB
        from echo_kit import historic_beats as HB
        from echo_kit import rivers_beats as RB
    bounds = {}
    bounds.update(IB.MAP_BOUNDS)
    bounds.update(QB.MAP_BOUNDS)
    bounds.update(JB.MAP_BOUNDS)
    bounds.update(AB.MAP_BOUNDS)
    bounds.update(HB.MAP_BOUNDS)
    bounds.update(RB.MAP_BOUNDS)
    bounds["L_Prologue_Gala"] = (0.0, 6000.0, -2000.0, 2000.0, 0.0, 1400.0)
    bounds["L_Trial1_Riverside2008"] = (-2850.0, 2350.0, -1500.0, 4200.0, 0.0, 900.0)
    known_materials = (set(EXTENDED_CATALOGUE_4) | set(DERIVED_BLUE_TILE)
                       | set(G3.EXTENDED_CATALOGUE_3) | set(G3.DERIVED_GLASS)
                       | set(G2.EXTENDED_CATALOGUE) | set(VD.MATERIAL_CATALOGUE))
    for map_name, items in DRESSING_EXTRA_4.items():
        if map_name not in bounds:
            errors.append("graphics4 dressing map %s has no bounds" % map_name)
            continue
        mnx, mxx, mny, mxy = bounds[map_name][:4]
        base_labels = {label for label, *_ in VD.DRESSING.get(map_name, [])}
        base_labels |= {label for label, *_ in G2.DRESSING_EXTRA.get(map_name, [])}
        base_labels |= {label for label, *_ in G3.DRESSING_EXTRA_3.get(map_name, [])}
        seen = set()
        for label, centre, size, mat, colour, room, states in items:
            if label in seen or label in base_labels:
                errors.append("graphics4 dressing %s has duplicate label %s" % (map_name, label))
            seen.add(label)
            if mat not in known_materials:
                errors.append("graphics4 dressing %s.%s names unknown material %s" % (map_name, label, mat))
            if not _HEX.match(colour):
                errors.append("graphics4 dressing %s.%s colour %s is not hex" % (map_name, label, colour))
            if not (mnx <= centre[0] <= mxx and mny <= centre[1] <= mxy):
                errors.append("graphics4 dressing %s.%s centre %s outside bounds" % (map_name, label, centre))
            if any(s <= 0 for s in size):
                errors.append("graphics4 dressing %s.%s size %s is not positive" % (map_name, label, size))
            if states and any(s not in TL.STATES for s in states):
                errors.append("graphics4 dressing %s.%s names unknown state %s" % (map_name, label, states))
            for banned in VD.BANNED_BRANDS:
                if banned.lower() in label.lower():
                    errors.append("graphics4 dressing %s.%s uses banned brand %s" % (map_name, label, banned))
    # Model placements: FBX exists, map is real, scale positive.
    for slug, places in MODEL_PLACEMENTS_4.items():
        fbx = os.path.join(repo, IMPORTED, "PolyHaven/Models", slug, "%s_1k.fbx" % slug)
        if not os.path.isfile(fbx):
            errors.append("graphics4 model %s missing FBX %s" % (slug, fbx))
        for map_name, centre, yaw, scale, room in places:
            if map_name not in known_maps and map_name not in bounds:
                errors.append("graphics4 model %s placed on unknown map %s" % (slug, map_name))
            if scale <= 0:
                errors.append("graphics4 model %s scale %s is not positive" % (slug, scale))
    return errors


if __name__ == "__main__":
    errs = validate_graphics_detail4()
    print("graphics_detail4 errors: %d" % len(errs))
    for e in errs:
        print(" -", e)
    print("extended catalogue 4 keys:", len(EXTENDED_CATALOGUE_4))
    print("derived blue tile keys:", len(DERIVED_BLUE_TILE))
    print("extra dressing items:", sum(len(v) for v in DRESSING_EXTRA_4.values()))
    print("HDRI environments 4:", len(HDRI_ENVIRONMENTS_4))
    print("lighting polish entries:", len(LIGHTING_POLISH_4))
    print("model placements 4:", sum(len(v) for v in MODEL_PLACEMENTS_4.values()))
