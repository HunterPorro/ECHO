"""Graphics detail — fifth pass, hero maps at higher resolution (Nov 21, 2026).

What this is: the hero-map pass. The five maps the player spends
the most time looking at — the gala, Rivers' home, the lab, the hub,
Miami High — get 2k textures where it matters, three real prop
models (a chandelier for the gala, a sofa for the home, a wooden
table for the home / library / kiosk), a golden-hour HDRI for Miami,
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

Honest measurements (64x64 downsample average RGB of the diff):
  - MI_Walnut_Black (black_walnut_veneer_01) averages #AB947E —
    pale tan, NOT dark walnut despite the name. Use it as pale
    walnut trim (stage, desk, bar), never where dark wood is the
    point. There is no dark walnut veneer on Poly Haven that is
    actually dark at 2k; the dark-wood need stays open.
  - MI_Plaster_Blue_Weathered (blue_plaster_weathered) averages
    #87A49F — teal-grey-green, not blue. Use it as a weathered
    Miami / hub wall, never as a blue wall (MI_Plaster_Blue is
    the blue wall).
  - MI_Metal_Plate_2 (metal_plate_02) averages #54483D — warm
    dark metal, not bright steel. Use it for lab benches and the
    portal base, never as polished steel (MI_Chrome is the chrome).
The other five new keys measure as advertised: brown leather
#502D0F genuinely dark brown, checkered pavement #564B3E,
painted concrete #504A3F, brick pavement #4F4841, clay plaster
#72593B warm brown.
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
# res is the downloaded resolution: 2k for the hero textures, 1k elsewhere.
EXTENDED_CATALOGUE_5 = {
    "MI_Walnut_Black": {"slug": "black_walnut_veneer_01", "res": "2k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/black_walnut_veneer_01/", "files": ["diff", "rough", "normal"],
        "use": "Pale walnut veneer - gala stage trim, Rivers home desk, bar counter",
        "tuning": {"roughness": 0.5, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#AB947E"},
        "note": "Averages pale tan (#AB947E), NOT dark walnut despite the name - pale trim only."},
    "MI_Leather_Brown": {"slug": "brown_leather", "res": "2k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/brown_leather/", "files": ["diff", "rough", "normal"],
        "use": "Dark brown leather - gala seating, Rivers home armchairs and sofa",
        "tuning": {"roughness": 0.7, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#502D0F"},
        "note": "Genuinely dark brown (#502D0F) - the gala seats finally read as leather, not cloth."},
    "MI_Pavement_Checkered": {"slug": "checkered_pavement_tiles", "res": "2k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/checkered_pavement_tiles/", "files": ["diff", "rough", "normal"],
        "use": "Checkered pavement - Miami plaza, hub square, gala entry inlay",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#564B3E"},
        "note": "Checker pattern reads at 2k; at 1k it would mush into grey."},
    "MI_Concrete_Painted": {"slug": "concrete_floor_painted", "res": "2k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/concrete_floor_painted/", "files": ["diff", "rough", "normal"],
        "use": "Painted concrete floor - Project Isabella lab floors",
        "tuning": {"roughness": 0.6, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#504A3F"},
        "note": "The lab floor stops being smooth grey - painted concrete with wear."},
    "MI_Plaster_Blue_Weathered": {"slug": "blue_plaster_weathered", "res": "2k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/blue_plaster_weathered/", "files": ["diff", "rough", "normal"],
        "use": "Weathered plaster - Miami walls, hub walls in torn states",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#87A49F"},
        "note": "Averages teal-grey-green (#87A49F), not blue - weathered wall only, never a blue wall."},
    "MI_Brick_Pavement": {"slug": "brick_pavement_02", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/brick_pavement_02/", "files": ["diff", "rough", "normal"],
        "use": "Brick pavement - hub streets and plazas, Miami street",
        "tuning": {"roughness": 0.95, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#4F4841"},
        "note": "Hub streets stop being asphalt everywhere - brick underfoot in Riverside and Downtown."},
    "MI_Metal_Plate_2": {"slug": "metal_plate_02", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/metal_plate_02/", "files": ["diff", "rough", "normal"],
        "use": "Brushed metal plate - lab benches, portal base",
        "tuning": {"roughness": 0.45, "metalness": 0.8, "normal_strength": 0.6, "base_colour": "#54483D"},
        "note": "Warm dark metal (#54483D), not bright steel - lab benches, never polished steel."},
    "MI_Plaster_Clay": {"slug": "clay_plaster", "res": "1k", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/clay_plaster/", "files": ["diff", "rough", "normal"],
        "use": "Warm clay plaster - Rivers home hallway, lab wall, Miami classrooms",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#72593B"},
        "note": "Warm brown plaster (#72593B) - the home stops being all white stucco."},
}

# ------------------------------------------------------------------ HDRI
HDRI_ENVIRONMENTS_5 = {
    "venice_sunset": {"file": IMPORTED + "/PolyHaven/HDRIs/venice_sunset/venice_sunset_1k.hdr",
        "use": "Golden-hour sunset - Miami 1989 sky",
        "maps": ["L_Miami1989"], "states": ["S5"],
        "exposure": 1.0, "rotation_yaw": 270.0, "sky_light_intensity": 0.7,
        "note": "Miami finally has a sunset sky: warm key, long shadows, the 1989 golden hour the script asks for."},
}
HDRI_TO_PULL_5 = {}

# ------------------------------------------------------------------ lighting polish
LIGHTING_POLISH_5 = {
    "L_Prologue_Gala": {"hdri": None, "key_lux": 45.0, "fill_lux": 14.0,
        "note": "Walnut stage trim and leather seats under the warm gala key; the chandelier model is the practical."},
    "L_Intro_RiversHome": {"hdri": None, "key_lux": 30.0, "fill_lux": 10.0,
        "note": "Warm evening interior: walnut desk and leather armchairs read in lamplight, clay plaster hall behind."},
    "L_Intro_Lab": {"hdri": None, "key_lux": 35.0, "fill_lux": 12.0,
        "note": "Painted concrete floor bounces a cool fill under the portal key; metal benches catch the rim."},
    "L_Hub_Lakemont": {"hdri": None, "key_lux": 420.0, "fill_lux": 130.0,
        "note": "Daylight hub: brick pavement streets read under the sun key, checkered square in the plaza."},
    "L_Miami1989": {"hdri": "venice_sunset", "key_lux": 650.0, "fill_lux": 220.0,
        "note": "Golden-hour sunset key from the Venice HDRI; weathered plaster walls go warm, the plaza checker glows."},
}

# ------------------------------------------------------------------ dressing (extra, pass 5)
# Same shape as graphics_detail.DRESSING_EXTRA: map -> [(label, centre,
# size, material_key, colour_hex, room/district, states)].
# Fictional names only (Lakemont Ledger, Lucky Star Deli, Rivers
# Industries, Miami High) — never real brands.
DRESSING_EXTRA_5 = {
    "L_Prologue_Gala": [
        ("WalnutStageTrim", (5200, 0, 300), (700, 30, 200), "MI_Walnut_Black", "#AB947E", "Hall", None),
        ("LeatherSeatRow", (3000, 1200, 60), (900, 400, 120), "MI_Leather_Brown", "#502D0F", "Hall", None),
        ("WalnutPodiumFront", (4700, 0, 120), (300, 200, 240), "MI_Walnut_Black", "#AB947E", "Hall", None),
        ("LeatherPressChairs", (1500, -1200, 60), (600, 300, 120), "MI_Leather_Brown", "#502D0F", "Hall", None),
        ("WalnutBarCounter", (800, 1500, 100), (500, 150, 200), "MI_Walnut_Black", "#AB947E", "Hall", None),
        ("CheckeredEntryInlay", (1000, 0, 3), (800, 600, 4), "MI_Pavement_Checkered", "#564B3E", "Hall", None),
    ],
    "L_Intro_RiversHome": [
        ("WalnutDeskTop", (1800, -800, 90), (400, 200, 10), "MI_Walnut_Black", "#AB947E", "LivingRoom", None),
        ("LeatherArmchairPair", (1000, 500, 60), (350, 350, 120), "MI_Leather_Brown", "#502D0F", "LivingRoom", None),
        ("ClayPlasterHall", (0, 900, 200), (500, 30, 350), "MI_Plaster_Clay", "#72593B", "Hallway", None),
        ("WalnutBookshelfTrim", (300, -900, 200), (400, 30, 300), "MI_Walnut_Black", "#AB947E", "Study", None),
        ("LeatherSofaRow", (1200, -500, 60), (500, 250, 120), "MI_Leather_Brown", "#502D0F", "LivingRoom", None),
        ("WalnutDoorFrame", (-200, 0, 200), (40, 200, 300), "MI_Walnut_Black", "#AB947E", "Hallway", None),
    ],
    "L_Intro_Lab": [
        ("PaintedConcreteLabFloor", (1200, 0, 3), (1200, 1200, 4), "MI_Concrete_Painted", "#504A3F", "LabHall", None),
        ("MetalBenchTops", (1200, 600, 90), (600, 200, 10), "MI_Metal_Plate_2", "#54483D", "LabHall", None),
        ("MetalPortalBase", (2000, 0, 60), (400, 400, 120), "MI_Metal_Plate_2", "#54483D", "LabHall", None),
        ("PaintedConcreteServerFloor", (2000, -800, 3), (600, 400, 4), "MI_Concrete_Painted", "#504A3F", "LabHall", None),
        ("ClayPlasterLabWall", (0, 1100, 200), (400, 30, 350), "MI_Plaster_Clay", "#72593B", "LabHall", None),
        ("WalnutControlDesk", (800, -600, 90), (400, 200, 10), "MI_Walnut_Black", "#AB947E", "LabHall", None),
    ],
    "L_Hub_Lakemont": [
        ("BrickPavementStreet", (0, 0, 3), (1500, 800, 4), "MI_Brick_Pavement", "#4F4841", "Riverside", None),
        ("BrickPavementPlaza", (1500, 1500, 3), (800, 800, 4), "MI_Brick_Pavement", "#4F4841", "Downtown", None),
        ("CheckeredHubSquare", (-1500, -1500, 3), (700, 700, 4), "MI_Pavement_Checkered", "#564B3E", "Riverside", None),
        ("ClayPlasterBodegaWall", (-2000, 500, 200), (500, 30, 350), "MI_Plaster_Clay", "#72593B", "Riverside", None),
        ("WeatheredBlueHubWall", (2000, -2000, 200), (600, 30, 350), "MI_Plaster_Blue_Weathered", "#87A49F", "Downtown", ["S2", "S2a"]),
        ("WalnutKioskCounter", (500, 2500, 100), (300, 200, 200), "MI_Walnut_Black", "#AB947E", "Downtown", None),
    ],
    "L_Miami1989": [
        ("WeatheredBlueMiamiWall", (-2000, 1000, 200), (600, 30, 350), "MI_Plaster_Blue_Weathered", "#87A49F", "MiamiHigh", None),
        ("CheckeredMiamiPlaza", (0, 0, 3), (900, 900, 4), "MI_Pavement_Checkered", "#564B3E", "MiamiHigh", None),
        ("ClayPlasterClassroom", (1500, -1000, 200), (500, 30, 350), "MI_Plaster_Clay", "#72593B", "MiamiHigh", None),
        ("WalnutLibraryDesk", (2400, -400, 90), (400, 200, 10), "MI_Walnut_Black", "#AB947E", "Library", None),
        ("LeatherGymBleacher", (2000, 1200, 60), (600, 300, 120), "MI_Leather_Brown", "#502D0F", "MiamiHigh", None),
        ("BrickPavementMiamiStreet", (-1500, -1500, 3), (1000, 600, 4), "MI_Brick_Pavement", "#4F4841", "MiamiHigh", None),
    ],
}

# ------------------------------------------------------------------ model placements
MODEL_PLACEMENTS_5 = {
    "Chandelier_01": [
        ("L_Prologue_Gala", (3000, 0, 0), 0.0, 1.0, "Hall"),
        ("L_Prologue_Gala", (5200, 0, 0), 0.0, 1.2, "Hall"),
    ],
    "Sofa_01": [
        ("L_Intro_RiversHome", (1000, 500, 0), 45.0, 1.0, "LivingRoom"),
        ("L_Intro_RiversHome", (1200, -500, 0), 0.0, 1.0, "LivingRoom"),
    ],
    "WoodenTable_01": [
        ("L_Intro_RiversHome", (1500, 0, 0), 0.0, 1.0, "LivingRoom"),
        ("L_Miami1989", (2400, -400, 0), 90.0, 1.0, "Library"),
        ("L_Hub_Lakemont", (500, 2500, 0), 0.0, 1.0, "Downtown"),
    ],
}


def extended_dressing_plan5(map_name):
    """Pure: this pass's dressing entries for a map, as spawn specs."""
    if map_name not in DRESSING_EXTRA_5:
        raise ValueError("no pass-5 dressing for map %s" % map_name)
    out = []
    for label, centre, size, mat, colour, room, states in DRESSING_EXTRA_5[map_name]:
        out.append({"map": map_name, "label": label, "centre": tuple(centre),
                    "size": tuple(size), "material": mat, "colour": colour,
                    "room": room, "states": list(states) if states else None})
    return out


def apply_dressing_extra5(w, map_name):
    """Editor: spawn this pass's dressing boxes for a map, tagged
    ECHO.Dress.<map>.<label> (+ ECHO.State.<sid> per state).
    Returns the spawned actors (empty offline)."""
    if unreal is None:
        return []
    from . import util as U
    from . import materials as M
    spawned = []
    for spec in extended_dressing_plan5(map_name):
        try:
            mat = None
            try:
                mat = M.get(spec["material"])
            except Exception:
                mat = None
            a = U.box(spec["centre"], spec["size"], mat,
                      label="Dress5_%s" % spec["label"], folder="Design/Dressing5")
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
                U.warn("dressing5 tagging %s: %s" % (spec["label"], exc))
            spawned.append(a)
        except Exception as exc:
            U.warn("dressing5 %s (%s): %s" % (spec["label"], map_name, exc))
    U.log("dressing5 applied: %s (%d items)" % (map_name, len(spawned)))
    return spawned


def validate_graphics_detail5():
    """Offline checks for this pass. Returns a list of error strings."""
    errors = []
    try:
        from . import visual_design as VD
        from . import graphics_detail as G2
        from . import graphics_detail3 as G3
        from . import graphics_detail4 as G4
        from . import timeline as TL
    except Exception:
        try:
            import sys
            sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            import echo_kit.visual_design as VD
            import echo_kit.graphics_detail as G2
            import echo_kit.graphics_detail3 as G3
            import echo_kit.graphics_detail4 as G4
            import echo_kit.timeline as TL
        except Exception as exc:
            return ["graphics5 imports failed: %s" % exc]
    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    # Catalogue: tuning in range, hex base colour, licence, files on disk
    # (res-aware: <slug>_<kind>_<res>.jpg, normal saved from nor_dx).
    for key, rec in EXTENDED_CATALOGUE_5.items():
        t = rec.get("tuning", {})
        for f in ("roughness", "metalness", "normal_strength"):
            v = t.get(f)
            if v is None or not (0.0 <= v <= 1.0):
                errors.append("graphics5 %s tuning %s %s out of range" % (key, f, v))
        if not _HEX.match(t.get("base_colour", "")):
            errors.append("graphics5 %s base_colour %s is not hex" % (key, t.get("base_colour")))
        if not rec.get("licence"):
            errors.append("graphics5 %s missing licence" % key)
        if rec.get("res") not in ("1k", "2k"):
            errors.append("graphics5 %s res %s is not 1k or 2k" % (key, rec.get("res")))
        folder = rec.get("folder")
        if folder:
            slug = rec["slug"]
            for kind in rec["files"]:
                fname = "%s_%s_%s.jpg" % (slug, kind, rec["res"])
                if not os.path.isfile(os.path.join(repo, folder, fname)):
                    errors.append("graphics5 %s missing file %s" % (key, fname))
    # No key collision with the pass-2/3/4 extended catalogues, the
    # derived keys, or the base catalogue.
    for key in EXTENDED_CATALOGUE_5:
        if (key in G2.EXTENDED_CATALOGUE or key in G3.EXTENDED_CATALOGUE_3
                or key in G4.EXTENDED_CATALOGUE_4 or key in G4.DERIVED_BLUE_TILE
                or key in G3.DERIVED_GLASS or key in VD.MATERIAL_CATALOGUE):
            errors.append("graphics5 catalogue key %s collides with an earlier catalogue" % key)
    # Honest measurements: the two keys whose names lie about their colour
    # must keep their measured averages (the validator pins them so a
    # later pass cannot silently re-tint them in the docs).
    if EXTENDED_CATALOGUE_5["MI_Walnut_Black"]["tuning"]["base_colour"] != "#AB947E":
        errors.append("graphics5 walnut base_colour is not the measured #AB947E")
    if EXTENDED_CATALOGUE_5["MI_Plaster_Blue_Weathered"]["tuning"]["base_colour"] != "#87A49F":
        errors.append("graphics5 weathered blue plaster base_colour is not the measured #87A49F")
    # HDRIs exist on disk; maps are real; states are timeline states
    # or anchor eras. No HDRI left to pull.
    known_maps = set(VD.MAP_PALETTE) | set(G3.LIGHTING_RIGS_3) | {"L_Anchor_Steppe"}
    anchor_eras = {"A2008", "A1989", "A1900", "A2010", "A0800", "A1100"}
    for slug, rec in HDRI_ENVIRONMENTS_5.items():
        if not os.path.isfile(os.path.join(repo, rec["file"])):
            errors.append("graphics5 HDRI %s missing file %s" % (slug, rec["file"]))
        for m in rec["maps"]:
            if m not in known_maps:
                errors.append("graphics5 HDRI %s names unknown map %s" % (slug, m))
        for s in rec["states"]:
            if s not in TL.STATES and s not in anchor_eras:
                errors.append("graphics5 HDRI %s names unknown state %s" % (slug, s))
    if HDRI_TO_PULL_5:
        errors.append("graphics5 still has HDRIs to pull: %s" % sorted(HDRI_TO_PULL_5))
    # Lighting polish: hdri (if any) is a pass-5 HDRI, lux in range.
    for map_name, spec in LIGHTING_POLISH_5.items():
        if spec["hdri"] and spec["hdri"] not in HDRI_ENVIRONMENTS_5:
            errors.append("graphics5 polish %s names unknown HDRI %s" % (map_name, spec["hdri"]))
        if not (0.0 <= spec["key_lux"] <= 1000.0 and 0.0 <= spec["fill_lux"] <= 1000.0):
            errors.append("graphics5 polish %s lux out of range" % map_name)
    # Dressing 5: material known (pass-5, pass-4, pass-3, pass-2 or base),
    # colour hex, centre in map bounds, no label collision with base or
    # pass-2/3/4 dressing on that map, states are real timeline states.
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
    known_materials = (set(EXTENDED_CATALOGUE_5)
                       | set(G4.EXTENDED_CATALOGUE_4) | set(G4.DERIVED_BLUE_TILE)
                       | set(G3.EXTENDED_CATALOGUE_3) | set(G3.DERIVED_GLASS)
                       | set(G2.EXTENDED_CATALOGUE) | set(VD.MATERIAL_CATALOGUE))
    for map_name, items in DRESSING_EXTRA_5.items():
        if map_name not in bounds:
            errors.append("graphics5 dressing map %s has no bounds" % map_name)
            continue
        mnx, mxx, mny, mxy = bounds[map_name][:4]
        base_labels = {label for label, *_ in VD.DRESSING.get(map_name, [])}
        base_labels |= {label for label, *_ in G2.DRESSING_EXTRA.get(map_name, [])}
        base_labels |= {label for label, *_ in G3.DRESSING_EXTRA_3.get(map_name, [])}
        base_labels |= {label for label, *_ in G4.DRESSING_EXTRA_4.get(map_name, [])}
        seen = set()
        for label, centre, size, mat, colour, room, states in items:
            if label in seen or label in base_labels:
                errors.append("graphics5 dressing %s has duplicate label %s" % (map_name, label))
            seen.add(label)
            if mat not in known_materials:
                errors.append("graphics5 dressing %s.%s names unknown material %s" % (map_name, label, mat))
            if not _HEX.match(colour):
                errors.append("graphics5 dressing %s.%s colour %s is not hex" % (map_name, label, colour))
            if not (mnx <= centre[0] <= mxx and mny <= centre[1] <= mxy):
                errors.append("graphics5 dressing %s.%s centre %s outside bounds" % (map_name, label, centre))
            if any(s <= 0 for s in size):
                errors.append("graphics5 dressing %s.%s size %s is not positive" % (map_name, label, size))
            if states and any(s not in TL.STATES for s in states):
                errors.append("graphics5 dressing %s.%s names unknown state %s" % (map_name, label, states))
            for banned in VD.BANNED_BRANDS:
                if banned.lower() in label.lower():
                    errors.append("graphics5 dressing %s.%s uses banned brand %s" % (map_name, label, banned))
    # Model placements: FBX exists, map is real, scale positive.
    for slug, places in MODEL_PLACEMENTS_5.items():
        fbx = os.path.join(repo, IMPORTED, "PolyHaven/Models", slug, "%s_1k.fbx" % slug)
        if not os.path.isfile(fbx):
            errors.append("graphics5 model %s missing FBX %s" % (slug, fbx))
        for map_name, centre, yaw, scale, room in places:
            if map_name not in known_maps and map_name not in bounds:
                errors.append("graphics5 model %s placed on unknown map %s" % (slug, map_name))
            if scale <= 0:
                errors.append("graphics5 model %s scale %s is not positive" % (slug, scale))
    return errors


if __name__ == "__main__":
    errs = validate_graphics_detail5()
    print("graphics_detail5 errors: %d" % len(errs))
    for e in errs:
        print(" -", e)
    print("extended catalogue 5 keys:", len(EXTENDED_CATALOGUE_5))
    print("HDRI environments 5:", len(HDRI_ENVIRONMENTS_5))
    print("lighting polish entries:", len(LIGHTING_POLISH_5))
    print("extra dressing items:", sum(len(v) for v in DRESSING_EXTRA_5.values()))
    print("model placements 5:", sum(len(v) for v in MODEL_PLACEMENTS_5.values()))
