"""Graphics detail — third asset pass (Nov 21, 2026).

What this is: the realism layer on top of graphics_detail.py —
13 more Poly Haven CC0 textures, 2 more HDRI environment maps,
2 more FBX models, 2 in-repo derived glass textures (which take the
base 24-key catalogue from 21/24 texture-sourced to 23/24 — the only
key left unsourced is MI_Ripple_Paper, a torn-paper edge effect, not
a surface, so no texture can cover it), lighting rigs for the 10
historic maps + the Rivers office, time-of-day rigs for the three
outdoor maps, and 32 more dressing items so the bare maps read less
like greybox.

What it is NOT: an Unreal import. Nothing here ran in Unreal Editor,
no .uasset exists for any of it, and no in-engine screenshot exists.
The import is Hunter's laptop step (Docs/ASSETS-SOURCED.md §4).

Honest stand-ins, recorded here and in Docs/ASSETS-SOURCED.md:
  - blue_floor_tiles_01 averages beige (#958B71), not blue — the blue
    is a pattern on a cream field. It reads as period tile, not a blue
    floor; swap for a real blue tile later if a close-up needs it.
  - grass_ground averages dry brown (#6D603D), not lush green — dry /
    withered grass. It reads as a neglected lawn, which suits the
    funeral grounds and the S2 ruins; it is NOT a green park lawn.
  - painted_brick averages blue-grey (#779EAA) — a painted brick,
    blue-grey, not red brick. That is what it is; use it where a
    painted wall belongs.
  - Barrel_01 ships four material variants; the oxide_grey variant
    is the one downloaded (sewers/lab). The 'explosive' hazard
    variant was deliberately NOT taken.
  - MI_CarGlass_Dark / MI_Glass_Frosted are in-repo derived textures
    (Derived/_generate.py, dark_glass / frosted_glass) — Poly Haven
    has no glass texture, glass is a material. Same honest-derived
    approach as chrome/gold in pass 2.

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
EXTENDED_CATALOGUE_3 = {
    "MI_Wallpaper": {"slug": "decrepit_wallpaper", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/decrepit_wallpaper/", "files": ["diff", "rough", "normal"],
        "use": "Decrepit wallpaper — Rivers home, killers' house, Rivers office",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.4, "base_colour": "#766A5D"}},
    "MI_Carpet_Dirty": {"slug": "dirty_carpet", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/dirty_carpet/", "files": ["diff", "rough", "normal"],
        "use": "Dirty carpet — home living room, gala side rooms, office rug",
        "tuning": {"roughness": 1.0, "metalness": 0.0, "normal_strength": 0.3, "base_colour": "#342E24"}},
    "MI_Metal_Grate": {"slug": "metal_grate_rusty", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/metal_grate_rusty/", "files": ["diff", "rough", "normal"],
        "use": "Rusty metal grate — lab floor, sewer walkways",
        "tuning": {"roughness": 0.7, "metalness": 0.8, "normal_strength": 0.9, "base_colour": "#815332"}},
    "MI_Sandstone_Blocks": {"slug": "large_sandstone_blocks", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/large_sandstone_blocks/", "files": ["diff", "rough", "normal"],
        "use": "Large sandstone blocks — Saqqara H4 pyramid base, historic stone",
        "tuning": {"roughness": 0.85, "metalness": 0.0, "normal_strength": 0.9, "base_colour": "#55534A"}},
    "MI_Mosaic_Marble": {"slug": "marble_mosaic_tiles", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/marble_mosaic_tiles/", "files": ["diff", "rough", "normal"],
        "use": "Marble mosaic tiles — gala entry, Miami courtyard, Syracuse H5",
        "tuning": {"roughness": 0.4, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#806C5E"}},
    "MI_Brick_Painted": {"slug": "painted_brick", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/painted_brick/", "files": ["diff", "rough", "normal"],
        "use": "Painted brick, blue-grey — hub walls, bodega, Riverside ruins",
        "tuning": {"roughness": 0.8, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#779EAA"},
        "note": "Averages blue-grey, not red — a painted wall, used as one."},
    "MI_Floor_Herringbone": {"slug": "herringbone_parquet", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/herringbone_parquet/", "files": ["diff", "rough", "normal"],
        "use": "Herringbone parquet — gala side rooms, Rivers home, office",
        "tuning": {"roughness": 0.5, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#926F4D"}},
    "MI_Roof_Clay": {"slug": "clay_roof_tiles", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/clay_roof_tiles/", "files": ["diff", "rough", "normal"],
        "use": "Clay roof tiles — Miami, Riverside rooftops",
        "tuning": {"roughness": 0.8, "metalness": 0.0, "normal_strength": 0.9, "base_colour": "#59331B"}},
    "MI_Gravel": {"slug": "gravel", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/gravel/", "files": ["diff", "rough", "normal"],
        "use": "Gravel — hub alleys, sewer beds, historic courtyards",
        "tuning": {"roughness": 1.0, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#503E2B"}},
    "MI_Stone_Wall_Old": {"slug": "old_stone_wall", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/old_stone_wall/", "files": ["diff", "rough", "normal"],
        "use": "Old stone wall — Chicago 1900s, historic interiors",
        "tuning": {"roughness": 0.85, "metalness": 0.0, "normal_strength": 0.9, "base_colour": "#867663"}},
    "MI_Concrete_Block": {"slug": "concrete_block_wall", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/concrete_block_wall/", "files": ["diff", "rough", "normal"],
        "use": "Concrete block wall — FAR warehouse, campus, lab server rooms",
        "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#453D32"}},
    "MI_Tile_Blue": {"slug": "blue_floor_tiles_01", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/blue_floor_tiles_01/", "files": ["diff", "rough", "normal"],
        "use": "Blue-pattern floor tiles — Miami High bathrooms, pool deck",
        "tuning": {"roughness": 0.5, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#958B71"},
        "note": "Averages beige (#958B71) — blue pattern on a cream field, not a blue floor."},
    "MI_Grass": {"slug": "grass_ground", "source": "Poly Haven", "licence": "CC0",
        "folder": IMPORTED + "/PolyHaven/Textures/grass_ground/", "files": ["diff", "rough", "normal"],
        "use": "Dry grass ground — funeral lawn, park, hub lawns, Kyoto garden",
        "tuning": {"roughness": 1.0, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#6D603D"},
        "note": "Averages dry brown (#6D603D) — neglected lawn, not lush green."},
}

# The two derived glass textures (in-repo, Derived/_generate.py).
# These complete the base 24-key catalogue: 21/24 was the texture
# ceiling in pass 2; with these it is 23/24. MI_Ripple_Paper is the
# only key left — a torn-paper edge effect, not a surface.
DERIVED_GLASS = {
    "MI_CarGlass_Dark": {"slug": "dark_glass", "source": "in-repo derived", "licence": "in-repo (made from scratch)",
        "folder": IMPORTED + "/Derived/dark_glass/", "files": ["diff", "rough"],
        "use": "Echo car glass, neon signs, bodega windows",
        "tuning": {"roughness": 0.05, "metalness": 0.0, "normal_strength": 0.0, "base_colour": "#0F1420"},
        "note": "Derived dark glass. In Unreal: roughness 0.05, metalness 0.0."},
    "MI_Glass_Frosted": {"slug": "frosted_glass", "source": "in-repo derived", "licence": "in-repo (made from scratch)",
        "folder": IMPORTED + "/Derived/frosted_glass/", "files": ["diff", "rough"],
        "use": "Glass cage, elevator glass",
        "tuning": {"roughness": 0.4, "metalness": 0.0, "normal_strength": 0.0, "base_colour": "#BFE3E8"},
        "note": "Derived frosted glass. In Unreal: translucent, roughness 0.4, opacity 0.35, refraction 1.0."},
}

# ------------------------------------------------------------------ HDRIs
HDRI_ENVIRONMENTS_3 = {
    "dikhololo_night": {"file": IMPORTED + "/PolyHaven/HDRIs/dikhololo_night/dikhololo_night_1k.hdr",
        "use": "Night savanna, stars — steppe anchor A1100 sky",
        "maps": ["L_Anchor_Steppe"], "states": ["A1100"],
        "exposure": 1.0, "rotation_yaw": 0.0, "sky_light_intensity": 0.4,
        "note": "Star field is the key light here; campfire is the only warm practical."},
    "preller_drive": {"file": IMPORTED + "/PolyHaven/HDRIs/preller_drive/preller_drive_1k.hdr",
        "use": "Night suburban street — S3a night streets",
        "maps": ["L_Hub_Lakemont", "L_Josh_Riverside"], "states": ["S3a"],
        "exposure": 1.0, "rotation_yaw": 180.0, "sky_light_intensity": 0.5,
        "note": "Cooler, emptier night than cobblestone_street_night; use for S3a."},
}
# HDRIs still to pull (same slugs, CC0, 1k):
HDRI_TO_PULL_3 = {
    "st_peters_square_night": "Night square — gala plaza exterior, S0 night",
    "zwinger_night": "Night courtyard — campus / lab exteriors",
    "cobblestone_parish_road": "Overcast old-town street — Chicago 1900s daytime",
}

# ------------------------------------------------------------------ lighting rigs
# Rigs the pass-2 module did not cover: the 15 historic maps + the
# Rivers office. Same shape as graphics_detail.LIGHTING_RIGS.
LIGHTING_RIGS_3 = {
    "L_Historic_China105": {"key": (220.0, 3800.0, -20.0, 150.0), "fill": (60.0, 5500.0, -5.0, 330.0),
        "practicals": (10, 2800.0, 0.9), "fog": 0.008, "rain": 0.0, "snow": 0.0,
        "note": "Luoyang paper workshop: warm lanterns + daylight through paper screens."},
    "L_Historic_Florence1478": {"key": (300.0, 4000.0, -15.0, 150.0), "fill": (80.0, 5500.0, -5.0, 330.0),
        "practicals": (8, 3000.0, 0.9), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Duomo square at dusk: warm stone, cool sky, candle practicals."},
    "L_Historic_Kyoto1867": {"key": (180.0, 4200.0, -25.0, 160.0), "fill": (50.0, 5500.0, -5.0, 340.0),
        "practicals": (10, 2800.0, 1.0), "fog": 0.010, "rain": 0.2, "snow": 0.0,
        "note": "Inn at dusk: paper-lantern warm against blue evening; light rain."},
    "L_Historic_Egypt2650": {"key": (500.0, 3500.0, -10.0, 140.0), "fill": (150.0, 5500.0, -5.0, 320.0),
        "practicals": (6, 3000.0, 0.8), "fog": 0.008, "rain": 0.0, "snow": 0.0,
        "note": "Saqqara midday: hard sun, sandstone glare, dust in sun shafts."},
    "L_Historic_Syracuse212": {"key": (450.0, 3600.0, -12.0, 145.0), "fill": (120.0, 5500.0, -5.0, 325.0),
        "practicals": (6, 3000.0, 0.8), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Syracuse afternoon: warm marble, sea glare off-frame."},
    "L_Historic_Alexandria415": {"key": (280.0, 4000.0, -18.0, 150.0), "fill": (70.0, 5500.0, -5.0, 330.0),
        "practicals": (10, 2800.0, 0.9), "fog": 0.008, "rain": 0.0, "snow": 0.0,
        "note": "Library at dusk: lamp warm, marble cool, scroll-room shadows."},
    "L_Historic_Florence1503": {"key": (320.0, 3800.0, -15.0, 150.0), "fill": (90.0, 5500.0, -5.0, 330.0),
        "practicals": (8, 3000.0, 0.9), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Leonardo's workshop: north-light cool + candle warm; flying-machine shadows."},
    "L_Historic_London1843": {"key": (120.0, 6500.0, -30.0, 190.0), "fill": (40.0, 7000.0, -5.0, 10.0),
        "practicals": (8, 2700.0, 0.9), "fog": 0.014, "rain": 0.3, "snow": 0.0,
        "note": "London overcast + drizzle: grey sky, warm interior lamps (Ada's study)."},
    "L_Historic_Paris1898": {"key": (200.0, 4200.0, -20.0, 160.0), "fill": (60.0, 5500.0, -5.0, 340.0),
        "practicals": (10, 3000.0, 0.9), "fog": 0.010, "rain": 0.0, "snow": 0.0,
        "note": "Curie lab: gaslight warm, bench lamps, ore glow practical."},
    "L_Historic_Cambridge1936": {"key": (150.0, 6000.0, -28.0, 190.0), "fill": (50.0, 6500.0, -5.0, 10.0),
        "practicals": (8, 3000.0, 0.9), "fog": 0.012, "rain": 0.2, "snow": 0.0,
        "note": "Cambridge overcast: soft grey daylight, desk-lamp warm (Turing's rooms)."},
    "L_Historic_Mainz1455": {"key": (220.0, 3800.0, -20.0, 150.0), "fill": (60.0, 5500.0, -5.0, 330.0),
        "practicals": (10, 2800.0, 0.9), "fog": 0.008, "rain": 0.0, "snow": 0.0,
        "note": "Mainz press room: warm lamp + daylight through workshop windows; ink is the dark."},
    "L_Historic_Rome1633": {"key": (280.0, 4000.0, -18.0, 150.0), "fill": (70.0, 5500.0, -5.0, 330.0),
        "practicals": (8, 3000.0, 0.9), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Roman court at dusk: warm stone, candle practicals, cold corridor."},
    "L_Historic_Scutari1854": {"key": (180.0, 4200.0, -25.0, 160.0), "fill": (50.0, 5500.0, -5.0, 340.0),
        "practicals": (10, 2800.0, 1.0), "fog": 0.010, "rain": 0.0, "snow": 0.0,
        "note": "Scutari ward at night: lamp warm against blue dark; the lamp is the key."},
    "L_Historic_Montgomery1955": {"key": (300.0, 4000.0, -15.0, 150.0), "fill": (80.0, 5500.0, -5.0, 330.0),
        "practicals": (8, 3000.0, 0.9), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Montgomery bus at dusk: warm interior, cold street, window light."},
    "L_Historic_Langley1962": {"key": (320.0, 3800.0, -15.0, 150.0), "fill": (90.0, 5500.0, -5.0, 330.0),
        "practicals": (8, 3000.0, 0.9), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Langley office: fluorescent cool + desk-lamp warm; the paper is the bright object."},
    "L_Historic_Prague1609": {"key": (200.0, 4000.0, -18.0, 150.0), "fill": (60.0, 5500.0, -5.0, 330.0),
        "practicals": (10, 2800.0, 0.9), "fog": 0.008, "rain": 0.0, "snow": 0.0,
        "note": "Kepler's study at dusk: candle warm against blue evening; ink and paper are the bright objects."},
    "L_Historic_Lyme1823": {"key": (320.0, 5500.0, -20.0, 170.0), "fill": (100.0, 7000.0, -5.0, 10.0),
        "practicals": (4, 3000.0, 0.7), "fog": 0.012, "rain": 0.2, "snow": 0.0,
        "note": "Lyme shore, grey sea light + drizzle; the fossil is the warm centre against cold stone."},
    "L_Historic_Downe1859": {"key": (280.0, 4000.0, -15.0, 150.0), "fill": (80.0, 5500.0, -5.0, 330.0),
        "practicals": (10, 2800.0, 0.9), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Down House study: lamp warm, garden cool through the window; the manuscript is the bright object."},
    "L_Historic_Cambridge1687": {"key": (220.0, 4000.0, -18.0, 150.0), "fill": (60.0, 5500.0, -5.0, 330.0),
        "practicals": (8, 2800.0, 0.9), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "College room at dusk: candle warm, stone cool; the proof is the bright object."},
    "L_Historic_Combahee1863": {"key": (80.0, 6500.0, -35.0, 200.0), "fill": (30.0, 7000.0, -5.0, 20.0),
        "practicals": (6, 2700.0, 1.0), "fog": 0.016, "rain": 0.0, "snow": 0.0,
        "note": "River at night: lantern warm against black water; the lantern is the only warm light."},
    "L_Historic_Frombork1543": {"key": (220.0, 4000.0, -18.0, 150.0), "fill": (60.0, 5500.0, -5.0, 330.0),
        "practicals": (10, 2800.0, 0.9), "fog": 0.008, "rain": 0.0, "snow": 0.0,
        "note": "Copernicus's study at dusk: candle warm against blue evening; the manuscript is the bright object."},
    "L_Historic_Brno1865": {"key": (280.0, 4500.0, -12.0, 160.0), "fill": (90.0, 6000.0, -5.0, 340.0),
        "practicals": (6, 3000.0, 0.8), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Brno garden at noon: sun warm on the pea beds; the notebook is the bright object."},
    "L_Historic_Paris1885": {"key": (300.0, 4200.0, -15.0, 150.0), "fill": (80.0, 5500.0, -5.0, 330.0),
        "practicals": (8, 3000.0, 0.9), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Paris laboratory at dusk: gaslight warm, street cool through the window; the vial is the bright object."},
    "L_Historic_Gombe1960": {"key": (340.0, 5000.0, -25.0, 180.0), "fill": (120.0, 7000.0, -5.0, 20.0),
        "practicals": (4, 3000.0, 0.7), "fog": 0.012, "rain": 0.0, "snow": 0.0,
        "note": "Gombe clearing at noon: sun hard through the canopy; the termite mound is the bright object."},
    "L_Historic_SilverSpring1962": {"key": (260.0, 4200.0, -15.0, 150.0), "fill": (70.0, 5500.0, -5.0, 330.0),
        "practicals": (8, 2800.0, 0.9), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Silver Spring study at dusk: lamp warm, garden cool through the window; the manuscript is the bright object."},
    "L_Historic_Alexandria300": {"key": (200.0, 4200.0, -16.0, 150.0), "fill": (60.0, 5500.0, -5.0, 330.0),
        "practicals": (10, 2800.0, 0.9), "fog": 0.008, "rain": 0.0, "snow": 0.0,
        "note": "Alexandria library at dusk: lamp warm, scroll bright; the sea light cool through the colonnade."},
    "L_Historic_Croton530": {"key": (210.0, 4300.0, -17.0, 150.0), "fill": (65.0, 5600.0, -5.0, 330.0),
        "practicals": (9, 2800.0, 0.9), "fog": 0.007, "rain": 0.0, "snow": 0.0,
        "note": "Croton school at dusk: lamp warm on the sand drawings; the courtyard cool behind."},
    "L_Historic_London1928": {"key": (230.0, 4100.0, -14.0, 150.0), "fill": (55.0, 5400.0, -5.0, 330.0),
        "practicals": (11, 2800.0, 0.9), "fog": 0.009, "rain": 0.0, "snow": 0.0,
        "note": "St Mary's laboratory at dusk: lamp warm on the bench; the green plate is the bright object."},
    "L_Historic_Pittsburgh1955": {"key": (240.0, 4000.0, -15.0, 150.0), "fill": (60.0, 5500.0, -5.0, 330.0),
        "practicals": (10, 2800.0, 0.9), "fog": 0.008, "rain": 0.0, "snow": 0.0,
        "note": "Pittsburgh laboratory at dusk: lamp warm on the bench; the three vials are the bright object."},
    "L_Historic_London1953": {"key": (250.0, 4100.0, -13.0, 150.0), "fill": (65.0, 5400.0, -5.0, 330.0),
        "practicals": (9, 2800.0, 0.9), "fog": 0.007, "rain": 0.0, "snow": 0.0,
        "note": "King's darkroom at dusk: red lamp warm, the X-ray film is the bright object."},
    "L_Historic_Boston1876": {"key": (260.0, 3800.0, -18.0, 150.0), "fill": (70.0, 5400.0, -5.0, 330.0),
        "practicals": (9, 2800.0, 0.9), "fog": 0.007, "rain": 0.0, "snow": 0.0,
        "note": "Boston workshop at dusk: gaslight warm, the receiver is the bright object."},
    "L_Historic_MenloPark1879": {"key": (280.0, 4000.0, -12.0, 150.0), "fill": (80.0, 5500.0, -5.0, 330.0),
        "practicals": (10, 2800.0, 1.0), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Menlo Park laboratory at night: the bulb is the key light, cotton thread glowing."},
    "L_Historic_KittyHawk1903": {"key": (400.0, 4200.0, -10.0, 140.0), "fill": (150.0, 5600.0, -5.0, 320.0),
        "practicals": (4, 3000.0, 0.8), "fog": 0.004, "rain": 0.0, "snow": 0.0,
        "note": "Kitty Hawk midday: hard coastal sun, sand glare, the Flyer on its rail."},
    "L_Historic_HarbourGrace1932": {"key": (240.0, 3900.0, -20.0, 155.0), "fill": (60.0, 5400.0, -5.0, 335.0),
        "practicals": (8, 2800.0, 0.9), "fog": 0.010, "rain": 0.1, "snow": 0.0,
        "note": "Harbour Grace morning: cold fog off the water, the red Vega is the bright object."},
    "L_Historic_Moon1969": {"key": (500.0, 6000.0, -5.0, 120.0), "fill": (20.0, 6500.0, -2.0, 300.0),
        "practicals": (2, 4000.0, 1.0), "fog": 0.0, "rain": 0.0, "snow": 0.0,
        "note": "The Moon: hard sun, black sky, no air — the Eagle casts the only long shadow."},
    "L_Historic_NewYork1888": {"key": (270.0, 3900.0, -16.0, 150.0), "fill": (75.0, 5450.0, -5.0, 330.0),
        "practicals": (9, 2800.0, 0.9), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "New York workshop at dusk: gaslight warm, the motor is the bright object."},
    "L_Historic_London1837": {"key": (250.0, 3800.0, -20.0, 155.0), "fill": (65.0, 5400.0, -5.0, 335.0),
        "practicals": (8, 2700.0, 0.9), "fog": 0.008, "rain": 0.1, "snow": 0.0,
        "note": "London study at dusk: lamplight warm, the plans are the bright object."},
    "L_Historic_Philadelphia1952": {"key": (290.0, 4100.0, -14.0, 150.0), "fill": (85.0, 5500.0, -5.0, 330.0),
        "practicals": (10, 3000.0, 1.0), "fog": 0.005, "rain": 0.0, "snow": 0.0,
        "note": "Philadelphia laboratory at night: the tape reels are the bright object."},
    "L_Historic_Paris1829": {"key": (240.0, 3900.0, -18.0, 155.0), "fill": (60.0, 5400.0, -5.0, 335.0),
        "practicals": (8, 2800.0, 0.9), "fog": 0.007, "rain": 0.0, "snow": 0.0,
        "note": "Paris institute morning: cold light, the book is the bright object."},
    "L_Historic_Canaveral1983": {"key": (420.0, 4300.0, -8.0, 140.0), "fill": (160.0, 5600.0, -5.0, 320.0),
        "practicals": (5, 3000.0, 0.8), "fog": 0.003, "rain": 0.0, "snow": 0.0,
        "note": "Cape Canaveral morning: hard Florida sun, the shuttle on the pad is the bright object."},
    "L_Rivers_Office": {"key": (180.0, 3200.0, -25.0, 170.0), "fill": (50.0, 4500.0, -10.0, 350.0),
        "practicals": (10, 2700.0, 1.0), "fog": 0.004, "rain": 0.0, "snow": 0.0,
        "note": "Rivers' office: warm desk lamps, city night through the window; the wall goes cold in S3."},
}

# ------------------------------------------------------------------ time of day
# The three outdoor maps change across the day. key/fill are
# (lux, kelvin, pitch, yaw); the director picks the slot by chapter.
TIME_OF_DAY_RIGS = {
    "L_Hub_Lakemont": {
        "dawn": {"key": (90.0, 3800.0, -6.0, 120.0), "fill": (30.0, 6000.0, -5.0, 300.0), "fog": 0.014},
        "day": {"key": (400.0, 5500.0, -45.0, 180.0), "fill": (120.0, 6500.0, -5.0, 0.0), "fog": 0.006},
        "dusk": {"key": (120.0, 3800.0, -12.0, 160.0), "fill": (30.0, 6500.0, -5.0, 340.0), "fog": 0.010},
        "night": {"key": (26.0, 7800.0, -34.0, 205.0), "fill": (8.0, 6500.0, -5.0, 25.0), "fog": 0.016}},
    "L_Josh_Riverside": {
        "dawn": {"key": (60.0, 4200.0, -6.0, 120.0), "fill": (20.0, 6000.0, -5.0, 300.0), "fog": 0.018},
        "day": {"key": (300.0, 5500.0, -45.0, 180.0), "fill": (100.0, 6500.0, -5.0, 0.0), "fog": 0.010},
        "dusk": {"key": (80.0, 4000.0, -12.0, 160.0), "fill": (25.0, 6500.0, -5.0, 340.0), "fog": 0.016},
        "night": {"key": (26.0, 7800.0, -34.0, 205.0), "fill": (10.0, 6500.0, -5.0, 25.0), "fog": 0.016}},
    "L_Miami1989": {
        "dawn": {"key": (200.0, 3500.0, -4.0, 110.0), "fill": (60.0, 5500.0, -5.0, 290.0), "fog": 0.008},
        "day": {"key": (600.0, 5500.0, -50.0, 180.0), "fill": (180.0, 6500.0, -5.0, 0.0), "fog": 0.004},
        "dusk": {"key": (450.0, 3300.0, -8.0, 145.0), "fill": (120.0, 5500.0, -5.0, 325.0), "fog": 0.005},
        "night": {"key": (40.0, 7000.0, -30.0, 200.0), "fill": (15.0, 6500.0, -5.0, 20.0), "fog": 0.008}},
}

# ------------------------------------------------------------------ volumetrics (extra)
WEATHER_VOLUMETRICS_3 = {
    "dust_steppe": {"states": ["A1100"], "maps": ["L_Anchor_Steppe"],
        "fog_density": 0.006, "dust_rate": 0.4,
        "note": "Dry steppe dust in moonlight; campfire smoke column."},
    "drizzle_suburban": {"states": ["S3a"], "maps": ["L_Hub_Lakemont", "L_Josh_Riverside"],
        "fog_density": 0.012, "rain_rate": 0.25, "rain_size_cm": 15.0, "splash": False,
        "note": "Cold drizzle on empty S3a streets; preller_drive HDRI; no thunder."},
    "dust_saqqara_night": {"states": ["H4"], "maps": ["L_Historic_Egypt2650"],
        "fog_density": 0.008, "dust_rate": 0.5,
        "note": "Night dust over the pyramid site; torch practicals cut through it."},
}

# ------------------------------------------------------------------ establishing shots
# Per historic map: the one wide shot that sells the era. Not a
# LevelSequence — a camera spec for the laptop's shot list.
ESTABLISHING_SHOTS = {
    "L_Historic_China105": {"focal_mm": 35, "aperture": "f/4.0", "dof": "deep on workshop, shallow on paper",
        "note": "Low wide through the paper screens; Cai Lun's bench is the warm centre."},
    "L_Historic_Florence1478": {"focal_mm": 24, "aperture": "f/5.6", "dof": "deep",
        "note": "Wide from the square; Duomo dome over the crowd, Lorenzo centre-frame."},
    "L_Historic_Kyoto1867": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Ryoma, deep on inn",
        "note": "Through the doorway; lanterns frame Ryoma, street cold behind him."},
    "L_Historic_Egypt2650": {"focal_mm": 24, "aperture": "f/8.0", "dof": "deep",
        "note": "High wide on the pyramid base; Imhotep small against the stone."},
    "L_Historic_Syracuse212": {"focal_mm": 35, "aperture": "f/4.0", "dof": "deep on circles, shallow on Archimedes",
        "note": "Low on the sand circles; Archimedes kneeling, sea light behind."},
    "L_Historic_Alexandria415": {"focal_mm": 35, "aperture": "f/2.8", "dof": "shallow on Hypatia, deep on shelves",
        "note": "Down the scroll aisle; Hypatia lit, the library dark around her."},
    "L_Historic_Florence1503": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on the sketch, deep on workshop",
        "note": "Over Leonardo's shoulder; the flying-machine sketch is the bright object."},
    "L_Historic_London1843": {"focal_mm": 50, "aperture": "f/2.0", "dof": "shallow on Ada, deep on rain window",
        "note": "Desk lamp is the key; rain on the window is the cold fill."},
    "L_Historic_Paris1898": {"focal_mm": 35, "aperture": "f/2.8", "dof": "shallow on the ores, deep on lab",
        "note": "Bench-level; the ore samples glow, Marie in silhouette."},
    "L_Historic_Cambridge1936": {"focal_mm": 50, "aperture": "f/2.0", "dof": "shallow on Turing, deep on blackboard",
        "note": "Desk lamp key; the universal-machine table on the blackboard behind him."},
    "L_Historic_Mainz1455": {"focal_mm": 35, "aperture": "f/4.0", "dof": "deep on press, shallow on type",
        "note": "Low wide through the press room; Gutenberg's type case is the warm centre."},
    "L_Historic_Rome1633": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Galileo, deep on court",
        "note": "Through the corridor doorway; candlelight frames Galileo, court cold behind him."},
    "L_Historic_Scutari1854": {"focal_mm": 35, "aperture": "f/2.8", "dof": "shallow on Nightingale, deep on ward",
        "note": "Down the ward aisle; Nightingale lit by her lamp, the ward dark around her."},
    "L_Historic_Montgomery1955": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Rosa, deep on bus",
        "note": "Through the bus door; Rosa centre-frame by the window, street cold behind."},
    "L_Historic_Langley1962": {"focal_mm": 50, "aperture": "f/2.0", "dof": "shallow on Katherine, deep on office",
        "note": "Desk lamp key; the trajectory sheet on the desk behind her."},
    "L_Historic_Prague1609": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Kepler, deep on study",
        "note": "Over Kepler's shoulder; the ellipse drawn in chalk is the bright object."},
    "L_Historic_Lyme1823": {"focal_mm": 35, "aperture": "f/4.0", "dof": "deep on shore, shallow on fossil",
        "note": "Low on the shore; Mary kneeling at the fossil, grey sea behind her."},
    "L_Historic_Downe1859": {"focal_mm": 50, "aperture": "f/2.0", "dof": "shallow on Darwin, deep on study",
        "note": "Desk lamp key; the manuscript on the desk behind him."},
    "L_Historic_Cambridge1687": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Newton, deep on room",
        "note": "Candle key; the proof on the desk behind him, the prism on the sill."},
    "L_Historic_Combahee1863": {"focal_mm": 35, "aperture": "f/2.0", "dof": "shallow on Harriet, deep on river",
        "note": "Lantern key; Harriet on the bank, the boats on black water behind her."},
    "L_Historic_Frombork1543": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Copernicus, deep on study",
        "note": "Over Copernicus's shoulder; the diagram of the Sun at the centre is the bright object."},
    "L_Historic_Brno1865": {"focal_mm": 35, "aperture": "f/4.0", "dof": "deep on garden, shallow on notebook",
        "note": "Low in the garden; Mendel kneeling at the pea beds, the monastery behind him."},
    "L_Historic_Paris1885": {"focal_mm": 50, "aperture": "f/2.0", "dof": "shallow on Pasteur, deep on laboratory",
        "note": "Over Pasteur's shoulder; the vial on the bench is the bright object."},
    "L_Historic_Gombe1960": {"focal_mm": 35, "aperture": "f/4.0", "dof": "deep on clearing, shallow on mound",
        "note": "Low in the clearing; Jane watching David Greybeard at the mound, forest behind."},
    "L_Historic_SilverSpring1962": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Rachel, deep on study",
        "note": "Over Rachel's shoulder; the manuscript on the desk is the bright object."},
    "L_Historic_Alexandria300": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Euclid, deep on library",
        "note": "Over Euclid's shoulder; the scroll of the Elements is the bright object."},
    "L_Historic_Croton530": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Pythagoras, deep on school",
        "note": "Over Pythagoras's shoulder; the triangle in the sand is the bright object."},
    "L_Historic_London1928": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Fleming, deep on laboratory",
        "note": "Over Fleming's shoulder; the green plate is the bright object."},
    "L_Historic_Pittsburgh1955": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Salk, deep on laboratory",
        "note": "Over Salk's shoulder; the three vials are the bright object."},
    "L_Historic_London1953": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Franklin, deep on darkroom",
        "note": "Over Franklin's shoulder; Photo 51 is the bright object."},
    "L_Historic_Boston1876": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Bell, deep on workshop",
        "note": "Over Bell's shoulder; the receiver is the bright object."},
    "L_Historic_MenloPark1879": {"focal_mm": 50, "aperture": "f/2.0", "dof": "shallow on Edison, deep on laboratory",
        "note": "Bench-level; the bulb glows, Edison in silhouette."},
    "L_Historic_KittyHawk1903": {"focal_mm": 24, "aperture": "f/8.0", "dof": "deep",
        "note": "Low wide on the dunes; the Flyer on its rail, the brothers small against the sky."},
    "L_Historic_HarbourGrace1932": {"focal_mm": 35, "aperture": "f/4.0", "dof": "deep on field, shallow on Vega",
        "note": "Wide from the field; the red Vega centre-frame, fog behind it."},
    "L_Historic_Moon1969": {"focal_mm": 35, "aperture": "f/5.6", "dof": "deep",
        "note": "Low on the grey dust; the Eagle behind, Armstrong on the ladder."},
    "L_Historic_NewYork1888": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Tesla, deep on workshop",
        "note": "Over Tesla's shoulder; the motor is the bright object."},
    "L_Historic_London1837": {"focal_mm": 50, "aperture": "f/2.0", "dof": "shallow on Babbage, deep on study",
        "note": "Desk-level; the plans glow, Babbage in silhouette."},
    "L_Historic_Philadelphia1952": {"focal_mm": 35, "aperture": "f/4.0", "dof": "deep on lab, shallow on tape",
        "note": "Wide from the lab; the tape reels centre-frame, UNIVAC behind them."},
    "L_Historic_Paris1829": {"focal_mm": 50, "aperture": "f/2.8", "dof": "shallow on Braille, deep on institute",
        "note": "Over Braille's shoulder; the book is the bright object."},
    "L_Historic_Canaveral1983": {"focal_mm": 24, "aperture": "f/8.0", "dof": "deep",
        "note": "Low wide on the pad; the shuttle on its gantry, the crew small against the sky."},
}

# ------------------------------------------------------------------ dressing (extra, pass 3)
# Same shape as graphics_detail.DRESSING_EXTRA: map -> [(label, centre,
# size, material_key, colour_hex, room/district, states)].
DRESSING_EXTRA_3 = {
    "L_Prologue_Gala": [
        ("HerringboneSideRoom", (4500, -1500, 2), (800, 600, 4), "MI_Floor_Herringbone", "#926F4D", "Hall", None),
        ("MosaicEntryFloor", (800, 0, 2), (600, 1200, 4), "MI_Mosaic_Marble", "#806C5E", "Hall", None),
        ("WallpaperGreenRoom", (5500, 1500, 250), (400, 40, 400), "MI_Wallpaper", "#766A5D", "Hall", None),
    ],
    "L_Intro_RiversHome": [
        ("WallpaperHall", (900, 500, 250), (600, 40, 400), "MI_Wallpaper", "#766A5D", "Hallway", None),
        ("DirtyCarpetLiving", (900, 0, 6), (400, 400, 12), "MI_Carpet_Dirty", "#342E24", "LivingRoom", None),
        ("HerringboneBedroom", (900, -800, 2), (400, 300, 4), "MI_Floor_Herringbone", "#926F4D", "Bedroom", None),
    ],
    "L_Intro_Funeral": [
        ("GrassCemeteryLawn", (0, -500, 2), (2000, 1000, 4), "MI_Grass", "#6D603D", "Cemetery", None),
        ("StoneWallChapel", (-1700, -800, 250), (600, 40, 400), "MI_Stone_Wall_Old", "#867663", "Chapel", None),
    ],
    "L_Intro_KillersHouse": [
        ("WallpaperKitchen", (1800, 600, 250), (400, 40, 400), "MI_Wallpaper", "#766A5D", "Kitchen", None),
        ("DirtyCarpetStairs", (1200, 0, 6), (300, 200, 12), "MI_Carpet_Dirty", "#342E24", "Kitchen", None),
        ("GravelDriveway", (2000, 800, 2), (500, 400, 4), "MI_Gravel", "#503E2B", "Kitchen", None),
    ],
    "L_Intro_Lab": [
        ("MetalGrateFloor", (500, 600, 2), (600, 600, 4), "MI_Metal_Grate", "#815332", "LabHall", None),
        ("ConcreteBlockServerWall", (200, -800, 250), (800, 40, 400), "MI_Concrete_Block", "#453D32", "LabHall", None),
    ],
    "L_Hub_Lakemont": [
        ("PaintedBrickRow", (-1500, 1500, 200), (800, 40, 350), "MI_Brick_Painted", "#779EAA", "Riverside", None),
        ("GravelAlley", (500, -1000, 2), (400, 600, 4), "MI_Gravel", "#503E2B", "Downtown", None),
        ("GrassParkLawn", (1000, 1500, 2), (600, 600, 4), "MI_Grass", "#6D603D", "Riverside", None),
        ("ConcreteBlockCheckpoint", (2000, 1000, 150), (300, 200, 300), "MI_Concrete_Block", "#453D32", "Downtown", ["S3", "S3a"]),
    ],
    "L_Josh_Riverside": [
        ("PaintedBrickRuins", (1000, 500, 200), (600, 40, 300), "MI_Brick_Painted", "#779EAA", "Riverside", ["S2", "S2a", "S3", "S3a", "S4"]),
        ("GravelRubble", (1500, 1000, 4), (400, 400, 8), "MI_Gravel", "#503E2B", "Downtown", ["S2", "S2a", "S3", "S3a", "S4"]),
    ],
    "L_Josh_Sewers": [
        ("MetalGrateWalkway", (0, 0, 4), (1200, 300, 8), "MI_Metal_Grate", "#815332", "SewerTunnel", None),
        ("ConcreteBlockSewerWall", (0, -200, 200), (1500, 40, 400), "MI_Concrete_Block", "#453D32", "SewerTunnel", None),
        ("GravelSewerBed", (750, 0, 2), (400, 300, 4), "MI_Gravel", "#503E2B", "SewerTunnel", None),
    ],
    "L_Josh_FAR": [
        ("ConcreteBlockWarehouse", (0, -200, 200), (500, 40, 400), "MI_Concrete_Block", "#453D32", "Warehouse", None),
        ("GravelYard", (300, 200, 2), (400, 300, 4), "MI_Gravel", "#503E2B", "Warehouse", None),
    ],
    "L_Josh_Campus": [
        ("BlueTileBathroom", (2000, -500, 2), (300, 200, 4), "MI_Tile_Blue", "#958B71", "Lab", None),
        ("ConcreteBlockLabWall", (2500, -200, 200), (400, 40, 400), "MI_Concrete_Block", "#453D32", "Lab", None),
    ],
    "L_Miami1989": [
        ("ClayRoofLibrary", (2500, -500, 450), (300, 200, 60), "MI_Roof_Clay", "#59331B", "Library", None),
        ("BlueTilePoolDeck", (1500, 800, 2), (400, 300, 4), "MI_Tile_Blue", "#958B71", "MiamiHigh", None),
        ("MosaicCourtyard", (2000, 0, 2), (500, 500, 4), "MI_Mosaic_Marble", "#806C5E", "MiamiHigh", None),
        ("GrassSchoolLawn", (1000, -1000, 2), (800, 600, 4), "MI_Grass", "#6D603D", "MiamiHigh", None),
    ],
    "L_Anchor_Bodega2010": [
        ("PaintedBrickBodega", (-800, -800, 200), (300, 40, 300), "MI_Brick_Painted", "#779EAA", "Bodega", None),
    ],
    "L_Anchor_Chicago1900s": [
        ("StoneWallAlley", (-1500, 500, 200), (400, 40, 350), "MI_Stone_Wall_Old", "#867663", "Street", None),
        ("GravelChicagoStreet", (-2200, 0, 2), (400, 600, 4), "MI_Gravel", "#503E2B", "Street", None),
    ],
    "L_Historic_China105": [
        ("StoneWallWorkshop", (0, -1500, 250), (800, 40, 400), "MI_Stone_Wall_Old", "#867663", "Workshop", None),
        ("GravelCourtyard", (1000, 1000, 2), (600, 600, 4), "MI_Gravel", "#503E2B", "Courtyard", None),
    ],
    "L_Historic_Egypt2650": [
        ("SandstonePyramidBase", (0, 0, 100), (1000, 1000, 200), "MI_Sandstone_Blocks", "#55534A", "Site", None),
        ("GravelSiteGround", (1500, 1500, 2), (800, 800, 4), "MI_Gravel", "#503E2B", "Site", None),
    ],
    "L_Historic_Kyoto1867": [
        ("GrassInnGarden", (-1000, -1000, 2), (600, 600, 4), "MI_Grass", "#6D603D", "Garden", None),
        ("StoneWallInn", (0, 1500, 250), (800, 40, 400), "MI_Stone_Wall_Old", "#867663", "Inn", None),
    ],
    "L_Historic_Syracuse212": [
        ("MosaicCircleFloor", (0, 0, 2), (500, 500, 4), "MI_Mosaic_Marble", "#806C5E", "Courtyard", None),
        ("StoneWallSyracuse", (1500, 0, 250), (600, 40, 400), "MI_Stone_Wall_Old", "#867663", "Courtyard", None),
    ],
    "L_Rivers_Office": [
        ("WallpaperOffice", (0, -1400, 250), (2000, 40, 400), "MI_Wallpaper", "#766A5D", "Office", None),
        ("DirtyCarpetOfficeRug", (0, 0, 6), (500, 400, 12), "MI_Carpet_Dirty", "#342E24", "Office", None),
        ("HerringboneOfficeFloor", (1000, 500, 2), (600, 500, 4), "MI_Floor_Herringbone", "#926F4D", "Office", None),
    ],
}

# ------------------------------------------------------------------ model placements
MODEL_PLACEMENTS_3 = {
    "Barrel_01": [
        ("L_Intro_Lab", (300, 800, 0), 0.0, 1.0, "LabHall"),
        ("L_Josh_Sewers", (-500, 100, 0), 45.0, 1.0, "SewerTunnel"),
        ("L_Hub_Lakemont", (2200, 1500, 0), 90.0, 1.0, "Downtown"),
        ("L_Intro_KillersHouse", (2000, 500, 0), 0.0, 1.0, "Kitchen"),
    ],
    "SchoolDesk_01": [
        ("L_Miami1989", (2400, -400, 0), 0.0, 1.0, "Library"),
        ("L_Miami1989", (2100, -200, 0), 90.0, 1.0, "MiamiHigh"),
        ("L_Miami1989", (2600, -600, 0), 180.0, 1.0, "Library"),
    ],
}


def extended_dressing_plan3(map_name):
    """Pure: this pass's dressing entries for a map, as spawn specs."""
    if map_name not in DRESSING_EXTRA_3:
        raise ValueError("no pass-3 dressing for map %s" % map_name)
    out = []
    for label, centre, size, mat, colour, room, states in DRESSING_EXTRA_3[map_name]:
        out.append({"map": map_name, "label": label, "centre": tuple(centre),
                    "size": tuple(size), "material": mat, "colour": colour,
                    "room": room, "states": list(states) if states else None})
    return out


def apply_dressing_extra3(w, map_name):
    """Editor: spawn this pass's dressing boxes for a map, tagged
    ECHO.Dress.<map>.<label> (+ ECHO.State.<sid> per state).
    Returns the spawned actors (empty offline)."""
    if unreal is None:
        return []
    from . import util as U
    from . import materials as M
    spawned = []
    for spec in extended_dressing_plan3(map_name):
        try:
            mat = None
            try:
                mat = M.get(spec["material"])
            except Exception:
                mat = None
            a = U.box(spec["centre"], spec["size"], mat,
                      label="Dress3_%s" % spec["label"], folder="Design/Dressing3")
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
                U.warn("dressing3 tagging %s: %s" % (spec["label"], exc))
            spawned.append(a)
        except Exception as exc:
            U.warn("dressing3 %s (%s): %s" % (spec["label"], map_name, exc))
    U.log("dressing3 applied: %s (%d items)" % (map_name, len(spawned)))
    return spawned


def validate_graphics_detail3():
    """Offline checks for this pass. Returns a list of error strings."""
    errors = []
    try:
        from . import visual_design as VD
        from . import graphics_detail as G2
        from . import timeline as TL
    except Exception:
        try:
            import sys
            sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            import echo_kit.visual_design as VD
            import echo_kit.graphics_detail as G2
            import echo_kit.timeline as TL
        except Exception as exc:
            return ["graphics3 imports failed: %s" % exc]
    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    # Catalogue: tuning in range, hex base colour, licence, files on disk.
    for key, rec in list(EXTENDED_CATALOGUE_3.items()) + list(DERIVED_GLASS.items()):
        t = rec.get("tuning", {})
        for f in ("roughness", "metalness", "normal_strength"):
            v = t.get(f)
            if v is None or not (0.0 <= v <= 1.0):
                errors.append("graphics3 %s tuning %s %s out of range" % (key, f, v))
        if not _HEX.match(t.get("base_colour", "")):
            errors.append("graphics3 %s base_colour %s is not hex" % (key, t.get("base_colour")))
        if not rec.get("licence"):
            errors.append("graphics3 %s missing licence" % key)
        folder = rec.get("folder")
        if folder:
            slug = rec["slug"]
            for kind in rec["files"]:
                fname = "%s_%s_1k.jpg" % (slug, kind)
                if not os.path.isfile(os.path.join(repo, folder, fname)):
                    errors.append("graphics3 %s missing file %s" % (key, fname))
    # No key collision with the pass-2 extended catalogue or the base catalogue.
    for key in EXTENDED_CATALOGUE_3:
        if key in G2.EXTENDED_CATALOGUE or key in VD.MATERIAL_CATALOGUE:
            errors.append("graphics3 catalogue key %s collides with an earlier catalogue" % key)
    # Derived glass completes the base catalogue: CarGlass + Frosted now
    # have files; only MI_Ripple_Paper is left without a texture.
    for key in ("MI_CarGlass_Dark", "MI_Glass_Frosted"):
        if key not in DERIVED_GLASS:
            errors.append("graphics3 derived glass missing %s" % key)
    # HDRIs exist on disk; maps are real (base palette + historic + office).
    known_maps = set(VD.MAP_PALETTE) | set(LIGHTING_RIGS_3) | {"L_Anchor_Steppe"}
    # HDRI states are timeline states (S0-S5) or anchor eras (the
    # palette eras: A2008/A1989/A1900/A2010/A0800/A1100). The steppe
    # anchor is an era, not a timeline state — same as pass 2's A2008.
    anchor_eras = {"A2008", "A1989", "A1900", "A2010", "A0800", "A1100"}
    for slug, rec in HDRI_ENVIRONMENTS_3.items():
        if not os.path.isfile(os.path.join(repo, rec["file"])):
            errors.append("graphics3 HDRI %s missing file %s" % (slug, rec["file"]))
        for m in rec["maps"]:
            if m not in known_maps:
                errors.append("graphics3 HDRI %s names unknown map %s" % (slug, m))
        for s in rec["states"]:
            if s not in TL.STATES and s not in anchor_eras:
                errors.append("graphics3 HDRI %s names unknown state %s" % (slug, s))
    # Lighting rigs 3: values in range, fog in range.
    for map_name, rig in LIGHTING_RIGS_3.items():
        if not (0.0 <= rig["fog"] <= 0.05):
            errors.append("graphics3 rig %s fog %s out of range" % (map_name, rig["fog"]))
        for f in ("rain", "snow"):
            if not (0.0 <= rig[f] <= 1.0):
                errors.append("graphics3 rig %s %s %s out of range" % (map_name, f, rig[f]))
    # Time-of-day rigs: four slots, key/fill in range, fog in range.
    for map_name, slots in TIME_OF_DAY_RIGS.items():
        if set(slots) != {"dawn", "day", "dusk", "night"}:
            errors.append("graphics3 time-of-day %s slots %s" % (map_name, sorted(slots)))
        for slot, rig in slots.items():
            if not (0.0 <= rig["fog"] <= 0.05):
                errors.append("graphics3 time-of-day %s.%s fog out of range" % (map_name, slot))
            if not (0.0 <= rig["key"][0] <= 1000.0 and 0.0 <= rig["fill"][0] <= 1000.0):
                errors.append("graphics3 time-of-day %s.%s lux out of range" % (map_name, slot))
    # Establishing shots: one per historic map, focal + aperture present.
    for map_name, spec in ESTABLISHING_SHOTS.items():
        if map_name not in LIGHTING_RIGS_3:
            errors.append("graphics3 establishing shot %s has no lighting rig" % map_name)
        if not spec.get("focal_mm") or not spec.get("aperture"):
            errors.append("graphics3 establishing shot %s missing focal/aperture" % map_name)
    # Dressing 3: material known (pass-3, pass-2 or base catalogue),
    # colour hex, centre in map bounds, no label collision with base or
    # pass-2 dressing on that map, states are real timeline states.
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
    known_materials = (set(EXTENDED_CATALOGUE_3) | set(DERIVED_GLASS)
                       | set(G2.EXTENDED_CATALOGUE) | set(VD.MATERIAL_CATALOGUE))
    for map_name, items in DRESSING_EXTRA_3.items():
        if map_name not in bounds:
            errors.append("graphics3 dressing map %s has no bounds" % map_name)
            continue
        mnx, mxx, mny, mxy = bounds[map_name][:4]
        base_labels = {label for label, *_ in VD.DRESSING.get(map_name, [])}
        base_labels |= {label for label, *_ in G2.DRESSING_EXTRA.get(map_name, [])}
        seen = set()
        for label, centre, size, mat, colour, room, states in items:
            if label in seen or label in base_labels:
                errors.append("graphics3 dressing %s has duplicate label %s" % (map_name, label))
            seen.add(label)
            if mat not in known_materials:
                errors.append("graphics3 dressing %s.%s names unknown material %s" % (map_name, label, mat))
            if not _HEX.match(colour):
                errors.append("graphics3 dressing %s.%s colour %s is not hex" % (map_name, label, colour))
            if not (mnx <= centre[0] <= mxx and mny <= centre[1] <= mxy):
                errors.append("graphics3 dressing %s.%s centre %s outside bounds" % (map_name, label, centre))
            if any(s <= 0 for s in size):
                errors.append("graphics3 dressing %s.%s size %s is not positive" % (map_name, label, size))
            if states and any(s not in TL.STATES for s in states):
                errors.append("graphics3 dressing %s.%s names unknown state %s" % (map_name, label, states))
            for banned in VD.BANNED_BRANDS:
                if banned.lower() in label.lower():
                    errors.append("graphics3 dressing %s.%s uses banned brand %s" % (map_name, label, banned))
    # Model placements: FBX exists, map is real, scale positive.
    for slug, places in MODEL_PLACEMENTS_3.items():
        fbx = os.path.join(repo, IMPORTED, "PolyHaven/Models", slug, "%s_1k.fbx" % slug)
        if not os.path.isfile(fbx):
            errors.append("graphics3 model %s missing FBX %s" % (slug, fbx))
        for map_name, centre, yaw, scale, room in places:
            if map_name not in known_maps and map_name not in bounds:
                errors.append("graphics3 model %s placed on unknown map %s" % (slug, map_name))
            if scale <= 0:
                errors.append("graphics3 model %s scale %s is not positive" % (slug, scale))
    return errors


if __name__ == "__main__":
    errs = validate_graphics_detail3()
    print("graphics_detail3 errors: %d" % len(errs))
    for e in errs:
        print(" -", e)
    print("extended catalogue 3 keys:", len(EXTENDED_CATALOGUE_3))
    print("derived glass keys:", len(DERIVED_GLASS))
    print("extra dressing items:", sum(len(v) for v in DRESSING_EXTRA_3.values()))
    print("HDRI environments 3:", len(HDRI_ENVIRONMENTS_3))
    print("lighting rigs 3:", len(LIGHTING_RIGS_3))
    print("model placements 3:", sum(len(v) for v in MODEL_PLACEMENTS_3.values()))
