"""Graphics detail — second asset pass (Nov 21, 2026).

What this is: the realistic-look layer on top of visual_design.py —
30 more Poly Haven CC0 textures, 4 HDRI environment maps, 1 more FBX
model, 4 in-repo derived textures (gold, car paint, chrome, tire),
per-map lighting rigs, volumetric weather, camera specs, and 40 more
dressing items. What it is NOT: an Unreal import. Nothing here ran in
Unreal Editor, no .uasset exists for any of it, and no in-engine
screenshot exists. The import is Hunter's laptop step
(Docs/ASSETS-SOURCED.md §4).

Why a separate module: a concurrent tranche is editing historic /
quest files in this tree. This module only ADDS data; it never rewrites
visual_design.py, settings.py, or echo_validate.py. The parent agent
merges the catalogue records into those files (one-function steps,
listed in Docs/ASSETS-SOURCED.md §5).

Honest stand-ins, recorded here and in Docs/ASSETS-SOURCED.md:
  - Poly Haven has NO gold, chrome, car-paint, tire-rubber, or
    frosted-glass texture. MI_Gold / MI_CarPaint_Pearl / MI_Chrome /
    MI_Tire are in-repo derived textures (see Derived/_generate.py),
    and MI_Glass_Frosted is a material spec only (glass is a
    material, not a texture). The Fab Automotive Materials pack is
    still the better source for the Echo car on the laptop.
  - metal_plate (Poly Haven) reads as weathered/rusty steel, not
    polished chrome — it is catalogued as MI_Metal_Plate, NOT as
    chrome. MI_Chrome is the derived texture.
  - granite_tile (first pass) is dark slate, not black marble;
    marble_tiles (this pass) is the better gala floor.
  - patterned_terracotta_tiling (first pass) is terracotta, not
    pastel art-deco tile.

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
# base_colour (hex, the tint the material instance uses).
# files: which maps exist on disk for this key ("diff"/"rough"/"normal").
EXTENDED_CATALOGUE = {
    # --- the four derived Fab-gap textures (in-repo, see Derived/_generate.py)
    "MI_Gold": {"slug": "gold_brass", "source": "in-repo derived", "licence": "in-repo (made from scratch)",
                "folder": IMPORTED + "/Derived/gold_brass/", "files": ["diff", "rough"],
                "use": "Gala trim, stanchions, chandelier frames",
                "tuning": {"roughness": 0.35, "metalness": 1.0, "normal_strength": 0.3, "base_colour": "#C9A227"},
                "note": "Derived brushed gold. Fab brushed gold/brass is still the better source; swap on the laptop."},
    "MI_CarPaint_Pearl": {"slug": "car_paint_pearl", "source": "in-repo derived", "licence": "in-repo (made from scratch)",
                "folder": IMPORTED + "/Derived/car_paint_pearl/", "files": ["diff", "rough"],
                "use": "Echo car paint (near-black pearl with flakes)",
                "tuning": {"roughness": 0.12, "metalness": 0.9, "normal_strength": 0.0, "base_colour": "#0E0E12"},
                "note": "Derived. Epic Automotive Materials car paint is still the better source; swap on the laptop."},
    "MI_Chrome": {"slug": "chrome", "source": "in-repo derived", "licence": "in-repo (made from scratch)",
                "folder": IMPORTED + "/Derived/chrome/", "files": ["diff", "rough"],
                "use": "Echo trim, portal ring, chrome",
                "tuning": {"roughness": 0.08, "metalness": 1.0, "normal_strength": 0.2, "base_colour": "#D8D8DA"},
                "note": "Derived polished chrome. NOT metal_plate (that is weathered steel). Epic Automotive chrome is still better."},
    "MI_Tire": {"slug": "tire_rubber", "source": "in-repo derived", "licence": "in-repo (made from scratch)",
                "folder": IMPORTED + "/Derived/tire_rubber/", "files": ["diff", "rough"],
                "use": "Echo tires, convoy / ambulance tires",
                "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#1A1A1A"},
                "note": "Derived tread rubber. Epic Automotive tire is still the better source; swap on the laptop."},
    "MI_Glass_Frosted": {"slug": None, "source": "material spec only (no texture)", "licence": "n/a",
                "folder": None, "files": [],
                "use": "Glass cage, elevator glass",
                "tuning": {"roughness": 0.4, "metalness": 0.0, "normal_strength": 0.0, "base_colour": "#BFE3E8"},
                "note": "Glass is a material, not a texture. In Unreal: translucent, roughness 0.4, opacity 0.35, refraction 1.0. No download helps here."},
    # --- 30 new Poly Haven CC0 textures (1k, diff + rough + nor_dx each)
    "MI_Metal_Plate": {"slug": "metal_plate", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/metal_plate/", "files": ["diff", "rough", "normal"],
                "use": "Weathered steel plate — lab, shutters, S2 ruins",
                "tuning": {"roughness": 0.55, "metalness": 0.9, "normal_strength": 0.8, "base_colour": "#3D3121"},
                "note": "Reads as weathered/rusty steel (avg RGB 61,49,27). NOT chrome."},
    "MI_Metal_Blue": {"slug": "blue_metal_plate", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/blue_metal_plate/", "files": ["diff", "rough", "normal"],
                "use": "Blue painted steel — Death Squad / lab panels",
                "tuning": {"roughness": 0.5, "metalness": 0.7, "normal_strength": 0.7, "base_colour": "#2E4A62"}},
    "MI_Metal_Rusted": {"slug": "rusty_metal_04", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/rusty_metal_04/", "files": ["diff", "rough", "normal"],
                "use": "Rusted steel — S2/S4 ruins, sewers, wrecked cars",
                "tuning": {"roughness": 0.85, "metalness": 0.4, "normal_strength": 0.9, "base_colour": "#5A3A28"}},
    "MI_Cobblestone": {"slug": "cobblestone_floor_03", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/cobblestone_floor_03/", "files": ["diff", "rough", "normal"],
                "use": "Wet cobblestone — historic / old-town streets, Chicago 1900s",
                "tuning": {"roughness": 0.7, "metalness": 0.0, "normal_strength": 1.0, "base_colour": "#777161"}},
    "MI_Pavement": {"slug": "pavement_05", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/pavement_05/", "files": ["diff", "rough", "normal"],
                "use": "Pavement slabs — Riverside sidewalks",
                "tuning": {"roughness": 0.8, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#8A8578"}},
    "MI_Stone_Tiles": {"slug": "stone_tiles_03", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/stone_tiles_03/", "files": ["diff", "rough", "normal"],
                "use": "Weathered stone tiles — historic floors, courtyards",
                "tuning": {"roughness": 0.75, "metalness": 0.0, "normal_strength": 0.9, "base_colour": "#9A8F7A"}},
    "MI_Plaster": {"slug": "plastered_wall_04", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/plastered_wall_04/", "files": ["diff", "rough", "normal"],
                "use": "Plastered wall — interiors, Miami High, bodega",
                "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#D9D2C4"}},
    "MI_Stucco_White": {"slug": "white_stucco_02", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/white_stucco_02/", "files": ["diff", "rough", "normal"],
                "use": "White stucco — Miami / Mediterranean walls, chapel",
                "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#E8E4DA"}},
    "MI_Plaster_Grey": {"slug": "grey_plaster_02", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/grey_plaster_02/", "files": ["diff", "rough", "normal"],
                "use": "Grey plaster — hub interiors, Chicago apartments",
                "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#8A8A84"}},
    "MI_Ceiling": {"slug": "ceiling_interior", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/ceiling_interior/", "files": ["diff", "rough", "normal"],
                "use": "Ceilings — gala hall, Rivers home, classrooms",
                "tuning": {"roughness": 0.85, "metalness": 0.0, "normal_strength": 0.4, "base_colour": "#CFC8B8"}},
    "MI_Leather": {"slug": "fabric_leather_02", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/fabric_leather_02/", "files": ["diff", "rough", "normal"],
                "use": "Worn leather upholstery — gala chairs, car seats, lab chairs",
                "tuning": {"roughness": 0.6, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#804D1A"}},
    "MI_Leather_White": {"slug": "leather_white", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/leather_white/", "files": ["diff", "rough", "normal"],
                "use": "White leather — Echo car interior, gala seating",
                "tuning": {"roughness": 0.45, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#E8E2D4"}},
    "MI_Door_Wood": {"slug": "rough_pine_door", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/rough_pine_door/", "files": ["diff", "rough", "normal"],
                "use": "Pine doors — Rivers home, bodega, historic interiors",
                "tuning": {"roughness": 0.75, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#7A5A38"}},
    "MI_Garage_Door": {"slug": "wooden_garage_door", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/wooden_garage_door/", "files": ["diff", "rough", "normal"],
                "use": "Garage doors — killers' house, FAR warehouse",
                "tuning": {"roughness": 0.8, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#6B4A2F"}},
    "MI_Wood_Cabinet": {"slug": "wood_cabinet_worn_long", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/wood_cabinet_worn_long/", "files": ["diff", "rough", "normal"],
                "use": "Worn wood cabinets — lab, bodega shelves, kitchens",
                "tuning": {"roughness": 0.7, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#5C4033"}},
    "MI_Floor_Laminate": {"slug": "laminate_floor_02", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/laminate_floor_02/", "files": ["diff", "rough", "normal"],
                "use": "Laminate floors — apartments, offices, killers' house",
                "tuning": {"roughness": 0.5, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#8C6A44"}},
    "MI_Floor_Parquet": {"slug": "diagonal_parquet", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/diagonal_parquet/", "files": ["diff", "rough", "normal"],
                "use": "Diagonal parquet — gala side rooms, Rivers home",
                "tuning": {"roughness": 0.45, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#7A5230"}},
    "MI_Roof_Slate": {"slug": "roof_slates_02", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/roof_slates_02/", "files": ["diff", "rough", "normal"],
                "use": "Roof slates — Riverside rooftops, Chang'an gate",
                "tuning": {"roughness": 0.8, "metalness": 0.0, "normal_strength": 0.9, "base_colour": "#4A4E54"}},
    "MI_Bark": {"slug": "bark_brown_02", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/bark_brown_02/", "files": ["diff", "rough", "normal"],
                "use": "Tree bark — Riverside / park trees, hub",
                "tuning": {"roughness": 0.95, "metalness": 0.0, "normal_strength": 0.9, "base_colour": "#4A3423"}},
    "MI_Bark_Pine": {"slug": "pine_bark", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/pine_bark/", "files": ["diff", "rough", "normal"],
                "use": "Pine bark — park / steppe posts, historic exteriors",
                "tuning": {"roughness": 0.95, "metalness": 0.0, "normal_strength": 0.9, "base_colour": "#5A4030"}},
    "MI_Concrete_Floor": {"slug": "concrete_floor_worn_001", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/concrete_floor_worn_001/", "files": ["diff", "rough", "normal"],
                "use": "Worn concrete floors — FAR warehouse, sewers",
                "tuning": {"roughness": 0.85, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#7A7A74"}},
    "MI_Concrete_Smooth": {"slug": "smooth_concrete_floor", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/smooth_concrete_floor/", "files": ["diff", "rough", "normal"],
                "use": "Smooth concrete floors — lab, campus, control rooms",
                "tuning": {"roughness": 0.6, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#8C8C86"}},
    "MI_Marble_Tiles": {"slug": "marble_tiles", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/marble_tiles/", "files": ["diff", "rough", "normal"],
                "use": "Marble tiles — gala floor (better than the granite_tile stand-in)",
                "tuning": {"roughness": 0.25, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#8B8071"},
                "note": "Use for the gala floor instead of granite_tile where the camera gets close."},
    "MI_Slate_Floor": {"slug": "slate_floor_03", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/slate_floor_03/", "files": ["diff", "rough", "normal"],
                "use": "Slate floors — funeral chapel, hallways",
                "tuning": {"roughness": 0.7, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#3A3F46"}},
    "MI_Sand": {"slug": "sand_01", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/sand_01/", "files": ["diff", "rough", "normal"],
                "use": "Sand — Saqqara H4, Miami beach, steppe trails",
                "tuning": {"roughness": 1.0, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#C2A878"}},
    "MI_Terracotta_Floor": {"slug": "terracotta_floor_tiles", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/terracotta_floor_tiles/", "files": ["diff", "rough", "normal"],
                "use": "Terracotta floor tiles — historic / Miami interiors",
                "tuning": {"roughness": 0.7, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#A85A38"}},
    "MI_Tatami": {"slug": "tatami_mat_borderless", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/tatami_mat_borderless/", "files": ["diff", "rough", "normal"],
                "use": "Tatami — Kyoto H3 inn",
                "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#918460"}},
    "MI_Wood_Floor_Old": {"slug": "old_wooden_floor_03", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/old_wooden_floor_03/", "files": ["diff", "rough", "normal"],
                "use": "Old wooden floors — historic interiors, FAR bridge",
                "tuning": {"roughness": 0.8, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#5C4033"}},
    "MI_Wood_Floor_02": {"slug": "wooden_floor_02", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/wooden_floor_02/", "files": ["diff", "rough", "normal"],
                "use": "Wooden floors — classrooms, offices, Chicago apartments",
                "tuning": {"roughness": 0.6, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#6B4A2F"}},
    "MI_Plaster_Yellow": {"slug": "yellow_plaster_02", "source": "Poly Haven", "licence": "CC0",
                "folder": IMPORTED + "/PolyHaven/Textures/yellow_plaster_02/", "files": ["diff", "rough", "normal"],
                "use": "Yellow plaster — Miami / Mediterranean facades",
                "tuning": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.5, "base_colour": "#D9B84B"}},
}

# Tuning for the first-pass 24 keys (same shape as above) — the realistic
# material table for the whole game, in one place.
BASE_TUNING = {
    "MI_Floor_BlackMarble": {"roughness": 0.15, "metalness": 0.0, "normal_strength": 0.4, "base_colour": "#111111"},
    "MI_Marble_White": {"roughness": 0.3, "metalness": 0.0, "normal_strength": 0.4, "base_colour": "#E8E4DA"},
    "MI_Wall_Walnut": {"roughness": 0.5, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#5C3A21"},
    "MI_Asphalt_Wet": {"roughness": 0.25, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#1A1D24"},
    "MI_Concrete_Wet": {"roughness": 0.35, "metalness": 0.0, "normal_strength": 0.7, "base_colour": "#3A3F46"},
    "MI_RedCarpet": {"roughness": 0.95, "metalness": 0.0, "normal_strength": 0.3, "base_colour": "#7F1D1D"},
    "MI_Brick_Red": {"roughness": 0.85, "metalness": 0.0, "normal_strength": 0.9, "base_colour": "#7A3B2E"},
    "MI_Brick_Scorched": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.9, "base_colour": "#2B211C"},
    "MI_Wood_Floor": {"roughness": 0.6, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#6B4A2F"},
    "MI_Concrete_Rough": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#4B5563"},
    "MI_Metal_Corrugated": {"roughness": 0.6, "metalness": 0.8, "normal_strength": 0.7, "base_colour": "#374151"},
    "MI_Stone_Cemetery": {"roughness": 0.8, "metalness": 0.0, "normal_strength": 0.8, "base_colour": "#8A8F98"},
    "MI_Snow": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.4, "base_colour": "#E5E7EB"},
    "MI_Asphalt_Cracked": {"roughness": 0.85, "metalness": 0.0, "normal_strength": 0.9, "base_colour": "#2A2D33"},
    "MI_Palm_Trunk": {"roughness": 0.95, "metalness": 0.0, "normal_strength": 0.9, "base_colour": "#8C6A3F"},
    "MI_ArtDeco_Tile": {"roughness": 0.5, "metalness": 0.0, "normal_strength": 0.6, "base_colour": "#FF9F1C"},
    "MI_Paper_Ledger": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.2, "base_colour": "#E8DCC8"},
    "MI_Ripple_Paper": {"roughness": 0.9, "metalness": 0.0, "normal_strength": 0.2, "base_colour": "#E8DCC8"},
    "MI_CarGlass_Dark": {"roughness": 0.05, "metalness": 0.0, "normal_strength": 0.0, "base_colour": "#0F1420"},
}

# ------------------------------------------------------------------ HDRIs
# Poly Haven CC0, 1k .hdr. In Unreal: import as a Texture Cube / use as
# the Sky Light's source cubemap + a blurred copy for reflections.
# 1k is the working resolution; swap individual maps to 2k/4k from the
# same slugs if a close-up needs it.
HDRI_ENVIRONMENTS = {
    "vignaioli_night": {"file": IMPORTED + "/PolyHaven/HDRIs/vignaioli_night/vignaioli_night_1k.hdr",
        "use": "Night rain, Italian square — Trial 1 / Riverside night lighting",
        "maps": ["L_Trial1_Riverside2008", "L_Hub_Lakemont"], "states": ["A2008", "S2"],
        "exposure": 1.0, "rotation_yaw": 0.0, "sky_light_intensity": 0.6,
        "note": "Rain-wet street reflections; pair with the rain volumetric."},
    "cobblestone_street_night": {"file": IMPORTED + "/PolyHaven/HDRIs/cobblestone_street_night/cobblestone_street_night_1k.hdr",
        "use": "Cobblestone street at night — Riverside / hub night",
        "maps": ["L_Hub_Lakemont", "L_Josh_Riverside"], "states": ["S1", "S2a"],
        "exposure": 1.0, "rotation_yaw": 90.0, "sky_light_intensity": 0.5,
        "note": "Cooler night than vignaioli; use for S2a empty streets."},
    "victoria_sunset": {"file": IMPORTED + "/PolyHaven/HDRIs/victoria_sunset/victoria_sunset_1k.hdr",
        "use": "Sunset coastal road — Miami 1989 golden hour",
        "maps": ["L_Miami1989"], "states": ["A1989", "S5"],
        "exposure": 1.2, "rotation_yaw": 0.0, "sky_light_intensity": 1.0,
        "note": "Warm sunset; the S5 restored look keys off this."},
    "cloudy_vondelpark": {"file": IMPORTED + "/PolyHaven/HDRIs/cloudy_vondelpark/cloudy_vondelpark_1k.hdr",
        "use": "Overcast park midday — funeral / daytime overcast",
        "maps": ["L_Intro_Funeral", "L_Anchor_Bodega2010"], "states": ["S0", "A2010"],
        "exposure": 1.0, "rotation_yaw": 0.0, "sky_light_intensity": 0.9,
        "note": "Soft shadowless light; the funeral's overcast look."},
}
# HDRIs NOT downloaded (to-pull on the laptop, same slugs, CC0):
HDRI_TO_PULL = {
    "dikhololo_night": "Night savanna, stars — steppe anchor A1100 sky",
    "preller_drive": "Night suburban street — S3a night streets",
    "st_peters_square_night": "Night square — gala plaza exterior, S0 night",
    "zwinger_night": "Night courtyard — campus / lab exteriors",
    "cobblestone_parish_road": "Overcast old-town street — Chicago 1900s daytime",
}

# ------------------------------------------------------------------ lighting rigs
# Per map: the lights the laptop builds. key/fill are (lux, kelvin, pitch, yaw);
# practicals are (count, kelvin, intensity). fog/rain/snow match the palette.
LIGHTING_RIGS = {
    "L_Prologue_Gala": {"key": (400.0, 3200.0, -35.0, 160.0), "fill": (120.0, 4500.0, -10.0, 340.0),
        "practicals": (24, 2700.0, 1.0), "fog": 0.005, "rain": 0.0, "snow": 0.0,
        "note": "Warm chandeliers + cool stage wash; follow spot on Rivers; Echo turntable rim light."},
    "L_Trial1_Riverside2008": {"key": (26.0, 7800.0, -34.0, 205.0), "fill": (8.0, 6500.0, -5.0, 25.0),
        "practicals": (18, 2700.0, 0.8), "fog": 0.016, "rain": 0.8, "snow": 0.0,
        "note": "Cold rainy night; warm practicals against cool night; wet asphalt reflections carry the neon."},
    "L_Intro_RiversHome": {"key": (150.0, 3200.0, -25.0, 170.0), "fill": (40.0, 4500.0, -10.0, 350.0),
        "practicals": (8, 2700.0, 0.9), "fog": 0.004, "rain": 0.0, "snow": 0.0,
        "note": "Warm domestic evening; the robbery night goes cold blue after 11pm."},
    "L_Intro_Funeral": {"key": (80.0, 6500.0, -40.0, 200.0), "fill": (30.0, 7000.0, -5.0, 20.0),
        "practicals": (4, 3000.0, 0.5), "fog": 0.012, "rain": 0.4, "snow": 0.0,
        "note": "Overcast cool ambience; cloudy_vondelpark HDRI; rain off and on."},
    "L_Intro_KillersHouse": {"key": (60.0, 4000.0, -20.0, 180.0), "fill": (20.0, 6500.0, -5.0, 0.0),
        "practicals": (5, 2700.0, 0.7), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Dim tungsten interior; TV glow is the key practical."},
    "L_Intro_Lab": {"key": (200.0, 6500.0, -30.0, 180.0), "fill": (80.0, 7000.0, -10.0, 0.0),
        "practicals": (12, 6500.0, 1.0), "fog": 0.003, "rain": 0.0, "snow": 0.0,
        "note": "Cold lab white + blue portal glow; portal is the brightest light in the room."},
    "L_Hub_Lakemont": {"key": (120.0, 3800.0, -12.0, 160.0), "fill": (30.0, 6500.0, -5.0, 340.0),
        "practicals": (30, 3000.0, 0.8), "fog": 0.010, "rain": 0.3, "snow": 0.0,
        "note": "Twilight hub; sodium street lamps + bodega neon; per-state fog/rain from the palette."},
    "L_Josh_Riverside": {"key": (26.0, 7800.0, -34.0, 205.0), "fill": (10.0, 6500.0, -5.0, 25.0),
        "practicals": (20, 2700.0, 0.7), "fog": 0.016, "rain": 0.6, "snow": 0.0,
        "note": "Fracture: cold rain + orange fire practicals; desaturated ash."},
    "L_Josh_Sewers": {"key": (15.0, 4000.0, -20.0, 180.0), "fill": (5.0, 6500.0, -5.0, 0.0),
        "practicals": (10, 2700.0, 0.6), "fog": 0.020, "rain": 0.0, "snow": 0.0,
        "note": "Dark tunnel; warm work lights + flashlight; floodwater sheen reflections."},
    "L_Josh_FAR": {"key": (40.0, 6000.0, -25.0, 180.0), "fill": (15.0, 6500.0, -5.0, 0.0),
        "practicals": (8, 3000.0, 0.8), "fog": 0.020, "rain": 0.0, "snow": 0.7,
        "note": "Snow bridge + warehouse tungsten; snow volumetric in S3/S3a."},
    "L_Josh_Campus": {"key": (30.0, 5500.0, -28.0, 195.0), "fill": (12.0, 6500.0, -5.0, 15.0),
        "practicals": (14, 3200.0, 0.9), "fog": 0.024, "rain": 0.0, "snow": 0.0,
        "note": "Lockdown: smoke + ash, orange fire practicals, spider hall dark."},
    "L_Miami1989": {"key": (450.0, 3300.0, -8.0, 145.0), "fill": (120.0, 5500.0, -5.0, 325.0),
        "practicals": (10, 3200.0, 0.8), "fog": 0.005, "rain": 0.0, "snow": 0.0,
        "note": "Golden hour; victoria_sunset HDRI; pastels + palm shadows."},
    "L_Anchor_Bodega2010": {"key": (200.0, 4200.0, -25.0, 160.0), "fill": (60.0, 5500.0, -5.0, 340.0),
        "practicals": (6, 3000.0, 0.9), "fog": 0.008, "rain": 0.0, "snow": 0.0,
        "note": "Clear 2010 afternoon; warm sodium inside the bodega."},
    "L_Anchor_RobberyNight": {"key": (60.0, 4000.0, -25.0, 170.0), "fill": (15.0, 6500.0, -5.0, 350.0),
        "practicals": (6, 2700.0, 0.8), "fog": 0.006, "rain": 0.2, "snow": 0.0,
        "note": "Domestic evening going cold; garden rose bed in moonlight."},
    "L_Anchor_Chicago1900s": {"key": (60.0, 4200.0, -20.0, 170.0), "fill": (20.0, 6500.0, -5.0, 350.0),
        "practicals": (8, 2700.0, 0.8), "fog": 0.014, "rain": 0.0, "snow": 0.0,
        "note": "Sepia noir; gaslight practicals + coal smoke volumetric."},
    "L_Anchor_Changan": {"key": (300.0, 3800.0, -15.0, 150.0), "fill": (80.0, 5500.0, -5.0, 330.0),
        "practicals": (12, 2800.0, 0.9), "fog": 0.010, "rain": 0.0, "snow": 0.0,
        "note": "Lantern-lit dusk; woodsmoke; warm lacquer reds."},
    "L_Anchor_Steppe": {"key": (80.0, 6500.0, -30.0, 190.0), "fill": (20.0, 7000.0, -5.0, 10.0),
        "practicals": (6, 2700.0, 1.0), "fog": 0.006, "rain": 0.0, "snow": 0.0,
        "note": "Cold clear night; campfire is the only warm light; stars."},
}

# ------------------------------------------------------------------ volumetrics
# Volumetric fog / weather per state. Values are the editor's
# ExponentialHeightFog + VolumetricCloud / particle-system settings.
WEATHER_VOLUMETRICS = {
    "rain_trial1": {"states": ["A2008", "S2"], "maps": ["L_Trial1_Riverside2008", "L_Josh_Riverside"],
        "fog_density": 0.016, "rain_rate": 0.8, "rain_size_cm": 30.0, "splash": True,
        "note": "Cold rain; puddles reflect neon; thunder every 20-40s (audio rain_and_thunder.ogg)."},
    "rain_light": {"states": ["S1", "S2a"], "maps": ["L_Hub_Lakemont"],
        "fog_density": 0.010, "rain_rate": 0.3, "rain_size_cm": 20.0, "splash": False,
        "note": "Light drizzle; streets stay wet, no thunder."},
    "snow_martial": {"states": ["S3", "S3a"], "maps": ["L_Hub_Lakemont", "L_Josh_FAR"],
        "fog_density": 0.020, "snow_rate": 0.7, "snow_size_cm": 8.0,
        "note": "Falling snow + ground drifts (MI_Snow); floodlights cut through it."},
    "smoke_lockdown": {"states": ["S4"], "maps": ["L_Josh_Riverside", "L_Josh_Campus"],
        "fog_density": 0.024, "smoke_rate": 0.9, "ember_rate": 0.6,
        "note": "Smoke + ash + embers; orange fire practicals; visibility short."},
    "smoke_chicago": {"states": ["A1900"], "maps": ["L_Anchor_Chicago1900s"],
        "fog_density": 0.014, "smoke_rate": 0.5, "ember_rate": 0.0,
        "note": "Coal smoke; sepia; gaslight halos."},
    "dust_saqqara": {"states": ["H4"], "maps": ["L_Historic_Saqqara"],
        "fog_density": 0.008, "dust_rate": 0.5,
        "note": "Dry dust in sun shafts; sand (MI_Sand) underfoot. Map is a historic-quest map; bounds come from historic_levels."},
    "clear_golden": {"states": ["S5", "A1989"], "maps": ["L_Miami1989"],
        "fog_density": 0.005, "rain_rate": 0.0, "snow_rate": 0.0,
        "note": "Clear humid golden hour; long soft shadows; no weather."},
}

# ------------------------------------------------------------------ cameras
# Per cinematic: focal length, aperture, depth of field, shutter, lens notes.
# 2.39:1 filmback (GALA_SCOPE) for the gala; 16:9 for the rest.
CAMERA_SPECS = {
    "LS_Prologue_Unveiling": {"filmback": "2.39:1", "focal_mm": [24, 35, 50, 50, 35, 24],
        "aperture": "f/2.8 (f/2.0 Rivers, f/1.8 Isabella)", "dof": "shallow on Rivers/Isabella, deep on wide",
        "shutter_deg": 180.0, "note": "CineCamera; focus tracking follows Rivers' mark."},
    "LS_Intro_Funeral": {"filmback": "16:9", "focal_mm": [35, 50, 85, 50],
        "aperture": "f/2.8", "dof": "shallow on casket, deep on procession",
        "shutter_deg": 180.0, "note": "Crane down, dolly with procession; overcast, no hard shadows."},
    "LS_Josh_Elevator": {"filmback": "16:9", "focal_mm": [24, 35, 50, 35, 24],
        "aperture": "f/2.0", "dof": "shallow, handheld shake on duck",
        "shutter_deg": 180.0, "note": "Handheld; muzzle flash is the key light in shot 3."},
    "LS_Miami_Finale": {"filmback": "2.39:1", "focal_mm": [35, 50, 85, 50, 24],
        "aperture": "f/2.8", "dof": "shallow on library, deep on street",
        "shutter_deg": 180.0, "note": "Ends on black by design (Q1 unresolved). Slow-mo on the final shot."},
    "LS_Josh_Convoy": {"filmback": "16:9", "focal_mm": [24, 35, 50, 85],
        "aperture": "f/2.8", "dof": "deep on chase, shallow on defib close-up",
        "shutter_deg": 90.0, "note": "Short shutter for the PIT flip; motion blur off on the slow-mo."},
    "LS_Severed_Line": {"filmback": "16:9", "focal_mm": [24, 35, 50],
        "aperture": "f/2.8", "dof": "deep on girder, shallow on station collapse",
        "shutter_deg": 180.0, "note": "Rain + floodlights; girder walk is a locked-off wide."},
}

# ------------------------------------------------------------------ dressing (extra)
# Same shape as visual_design.DRESSING: map -> [(label, centre, size,
# material_key, colour_hex, room/district, states)]. Centres reuse the
# builders' own prop centres (small offsets), so they cannot drift from
# the geometry. Material keys are the extended catalogue above.
DRESSING_EXTRA = {
    "L_Prologue_Gala": [
        ("GoldStanchionRow", (3000, 600, 90), (4000, 60, 180), "MI_Gold", "#C9A227", "Hall", None),
        ("LeatherChairRow", (2000, -1200, 90), (1200, 400, 180), "MI_Leather", "#5C3A21", "Hall", None),
        ("MarbleTileFloor", (1500, 1000, 1), (2000, 1000, 2), "MI_Marble_Tiles", "#8B8071", "Hall", None),
        ("CeilingCoffers", (3000, 0, 1300), (5000, 3000, 60), "MI_Ceiling", "#CFC8B8", "Hall", None),
    ],
    "L_Trial1_Riverside2008": [
        ("CobblestoneAlley", (500, 2000, 2), (800, 1200, 4), "MI_Cobblestone", "#777161", "Street", None),
        ("RustedShutterRow", (1650, -1100, 200), (800, 30, 300), "MI_Metal_Rusted", "#5A3A28", "Cortaz", None),
        ("PavementSidewalk", (0, 1500, 2), (1000, 2000, 4), "MI_Pavement", "#8A8578", "Street", None),
    ],
    "L_Intro_RiversHome": [
        ("ParquetHallway", (900, 300, 2), (500, 300, 4), "MI_Floor_Parquet", "#7A5230", "Hallway", None),
        ("PineDoorFront", (400, 600, 150), (20, 120, 300), "MI_Door_Wood", "#7A5A38", "Hallway", None),
        ("CabinetKitchen", (1500, -300, 100), (200, 120, 200), "MI_Wood_Cabinet", "#5C4033", "Kitchen", None),
    ],
    "L_Intro_Funeral": [
        ("SlateChapelFloor", (-1700, 0, 2), (500, 1000, 4), "MI_Slate_Floor", "#3A3F46", "Chapel", None),
        ("StuccoChapelWall", (-1700, 800, 250), (500, 40, 400), "MI_Stucco_White", "#E8E4DA", "Chapel", None),
    ],
    "L_Intro_KillersHouse": [
        ("GarageDoorPanel", (1900, 700, 150), (20, 300, 300), "MI_Garage_Door", "#6B4A2F", "Kitchen", None),
        ("LaminateKitchenFloor", (1800, 300, 2), (400, 600, 4), "MI_Floor_Laminate", "#8C6A44", "Kitchen", None),
    ],
    "L_Intro_Lab": [
        ("ChromePortalFrame", (1200, 100, 320), (60, 600, 500), "MI_Chrome", "#D8D8DA", "LabHall", None),
        ("SmoothLabFloor", (500, 0, 2), (1000, 1200, 4), "MI_Concrete_Smooth", "#8C8C86", "LabHall", None),
    ],
    "L_Hub_Lakemont": [
        ("CobblestoneHarbor", (-1900, -400, 2), (500, 500, 4), "MI_Cobblestone", "#777161", "Harbor", None),
        ("BarkParkTree", (1000, 1500, 200), (60, 60, 400), "MI_Bark", "#4A3423", "Riverside", None),
        ("BlueMetalSubstation", (2000, 1900, 110), (300, 300, 220), "MI_Metal_Blue", "#2E4A62", "Downtown", None),
    ],
    "L_Josh_Riverside": [
        ("SandRubble", (1500, 1400, 10), (400, 300, 20), "MI_Sand", "#C2A878", "Downtown", ["S2", "S2a", "S3", "S3a", "S4"]),
        ("RustedCarShell", (500, 1000, 80), (320, 170, 160), "MI_Metal_Rusted", "#5A3A28", "Riverside", ["S2", "S2a", "S3", "S3a", "S4"]),
    ],
    "L_Josh_Sewers": [
        ("ConcreteFloorSewer", (0, 0, 2), (1500, 400, 4), "MI_Concrete_Floor", "#7A7A74", "SewerTunnel", None),
        ("RustedGrate", (750, 0, 30), (200, 200, 10), "MI_Metal_Rusted", "#5A3A28", "SewerTunnel", None),
    ],
    "L_Josh_FAR": [
        ("ConcreteWarehouseFloor", (0, 0, 2), (500, 400, 4), "MI_Concrete_Floor", "#7A7A74", "Warehouse", None),
        ("OldWoodBridgePlanks", (-1500, -1000, 10), (400, 800, 8), "MI_Wood_Floor_Old", "#5C4033", "Bridge", ["S3", "S3a"]),
    ],
    "L_Josh_Campus": [
        ("SmoothCampusFloor", (2500, 0, 2), (400, 300, 4), "MI_Concrete_Smooth", "#8C8C86", "Lab", None),
        ("LeatherLabChair", (2500, 300, 90), (80, 80, 160), "MI_Leather", "#5C3A21", "Lab", None),
    ],
    "L_Miami1989": [
        ("YellowPlasterFacade", (2000, 100, 200), (700, 40, 350), "MI_Plaster_Yellow", "#D9B84B", "MiamiHigh", None),
        ("TerracottaLibraryFloor", (2500, -500, 2), (300, 120, 4), "MI_Terracotta_Floor", "#A85A38", "Library", None),
        ("WhiteLeatherCarSeat", (-1000, -1000, 90), (120, 120, 120), "MI_Leather_White", "#E8E2D4", "Street", None),
    ],
    "L_Anchor_Bodega2010": [
        ("PlasterBodegaWall", (-800, 500, 150), (300, 40, 300), "MI_Plaster", "#D9D2C4", "Bodega", None),
        ("PineDoorBodega", (-800, -400, 150), (20, 120, 300), "MI_Door_Wood", "#7A5A38", "Bodega", None),
    ],
    "L_Anchor_RobberyNight": [
        ("ParquetRobberyHall", (800, 300, 2), (500, 300, 4), "MI_Floor_Parquet", "#7A5230", "House", None),
        ("CeilingRobbery", (800, 0, 400), (500, 500, 40), "MI_Ceiling", "#CFC8B8", "House", None),
    ],
    "L_Anchor_Chicago1900s": [
        ("CobblestoneChicagoStreet", (-2200, 500, 2), (400, 600, 4), "MI_Cobblestone", "#777161", "Street", None),
        ("PlasterChicagoWall", (800, 500, 200), (500, 40, 350), "MI_Plaster_Grey", "#8A8A84", "Apartment", None),
    ],
    "L_Anchor_Changan": [
        ("TatamiObservatory", (-1000, 500, 2), (200, 120, 4), "MI_Tatami", "#918460", "Observatory", None),
        ("RoofSlatesGate", (2000, 0, 400), (60, 200, 200), "MI_Roof_Slate", "#4A4E54", "Gate", None),
    ],
    "L_Anchor_Steppe": [
        ("SandSteppeTrail", (1000, 1000, 3), (400, 400, 6), "MI_Sand", "#C2A878", "Steppe", None),
        ("BarkSteppePosts", (-1000, 500, 150), (40, 40, 300), "MI_Bark_Pine", "#5A4030", "Camp", None),
    ],
}

# ------------------------------------------------------------------ model placements
# Model slug -> [(map, centre, rotation_yaw, scale, room)].
# Centres reuse level-builder prop centres. The FBX files live under
# Content/ECHO/Imported/PolyHaven/Models/<slug>/.
MODEL_PLACEMENTS = {
    "cardboard_box_01": [
        ("L_Josh_FAR", (0, 200, 90), 0.0, 1.0, "Warehouse"),
        ("L_Josh_Sewers", (500, 0, 60), 45.0, 1.0, "SewerTunnel"),
        ("L_Intro_RiversHome", (1500, -500, 90), 90.0, 1.0, "GarageBoard"),
    ],
    "street_lamp_01": [
        ("L_Trial1_Riverside2008", (0, 1000, 0), 0.0, 1.0, "Street"),
        ("L_Prologue_Gala", (1500, -820, 0), 0.0, 1.0, "Hall"),
        ("L_Hub_Lakemont", (-1500, 900, 0), 0.0, 1.0, "Riverside"),
    ],
    "street_lamp_02": [
        ("L_Trial1_Riverside2008", (1000, 800, 0), 180.0, 1.0, "Street"),
        ("L_Hub_Lakemont", (2000, 2000, 0), 90.0, 1.0, "Downtown"),
    ],
    "fire_hydrant": [
        ("L_Trial1_Riverside2008", (500, 2000, 0), 0.0, 1.0, "Street"),
        ("L_Hub_Lakemont", (-1500, 1000, 0), 0.0, 1.0, "Riverside"),
    ],
    "metal_trash_can": [
        ("L_Trial1_Riverside2008", (1700, -1150, 0), 0.0, 1.0, "Cortaz"),
        ("L_Hub_Lakemont", (2470, 300, 0), 0.0, 1.0, "Downtown"),
    ],
    "wooden_crate_01": [
        ("L_Josh_FAR", (0, 0, 90), 0.0, 1.0, "Warehouse"),
        ("L_Josh_Sewers", (-1500, 0, 90), 0.0, 1.0, "PlanningRoom"),
    ],
    "planter_box_01": [
        ("L_Prologue_Gala", (1200, 1200, 0), 0.0, 1.0, "Hall"),
        ("L_Trial1_Riverside2008", (1150, 1250, 0), 0.0, 1.0, "Bodega"),
    ],
    "water_manhole_cover": [
        ("L_Trial1_Riverside2008", (0, 500, 2), 0.0, 1.0, "Street"),
        ("L_Josh_Sewers", (750, 0, 25), 0.0, 1.0, "SewerTunnel"),
    ],
    "SchoolChair_01": [
        ("L_Miami1989", (2500, -500, 0), 0.0, 1.0, "Library"),
        ("L_Miami1989", (2000, 0, 0), 90.0, 1.0, "MiamiHigh"),
    ],
}


def extended_dressing_plan(map_name):
    """Pure: this pass's dressing entries for a map, as spawn specs."""
    if map_name not in DRESSING_EXTRA:
        raise ValueError("no extra dressing for map %s" % map_name)
    out = []
    for label, centre, size, mat, colour, room, states in DRESSING_EXTRA[map_name]:
        out.append({"map": map_name, "label": label, "centre": tuple(centre),
                    "size": tuple(size), "material": mat, "colour": colour,
                    "room": room, "states": list(states) if states else None})
    return out


def apply_dressing_extra(w, map_name):
    """Editor: spawn this pass's dressing boxes for a map, tagged
    ECHO.Dress.<map>.<label> (+ ECHO.State.<sid> per state).
    Returns the spawned actors (empty offline)."""
    if unreal is None:
        return []
    from . import util as U
    from . import materials as M
    spawned = []
    for spec in extended_dressing_plan(map_name):
        try:
            mat = None
            try:
                mat = M.get(spec["material"])
            except Exception:
                mat = None
            a = U.box(spec["centre"], spec["size"], mat,
                      label="Dress2_%s" % spec["label"], folder="Design/Dressing2")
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
                U.warn("dressing2 tagging %s: %s" % (spec["label"], exc))
            spawned.append(a)
        except Exception as exc:
            U.warn("dressing2 %s (%s): %s" % (spec["label"], map_name, exc))
    U.log("dressing2 applied: %s (%d items)" % (map_name, len(spawned)))
    return spawned


def validate_graphics_detail():
    """Offline checks for this pass. Returns a list of error strings."""
    errors = []
    try:
        from . import visual_design as VD
        from . import timeline as TL
    except Exception:
        try:
            import sys
            sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            import echo_kit.visual_design as VD
            import echo_kit.timeline as TL
        except Exception as exc:
            return ["graphics detail imports failed: %s" % exc]
    # Catalogue: every key has a tuning table in range, a hex base colour,
    # and its files exist on disk (except the glass spec, which has none).
    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    for key, rec in EXTENDED_CATALOGUE.items():
        t = rec.get("tuning", {})
        for f in ("roughness", "metalness", "normal_strength"):
            v = t.get(f)
            if v is None or not (0.0 <= v <= 1.0):
                errors.append("graphics %s tuning %s %s out of range" % (key, f, v))
        if not _HEX.match(t.get("base_colour", "")):
            errors.append("graphics %s base_colour %s is not hex" % (key, t.get("base_colour")))
        if not rec.get("licence"):
            errors.append("graphics %s missing licence" % key)
        folder = rec.get("folder")
        if folder:
            slug = rec["slug"]
            for kind in rec["files"]:
                fname = "%s_%s_1k.jpg" % (slug, kind)
                if not os.path.isfile(os.path.join(repo, folder, fname)):
                    errors.append("graphics %s missing file %s" % (key, fname))
    # HDRIs exist on disk.
    for slug, rec in HDRI_ENVIRONMENTS.items():
        if not os.path.isfile(os.path.join(repo, rec["file"])):
            errors.append("graphics HDRI %s missing file %s" % (slug, rec["file"]))
        for m in rec["maps"]:
            if m not in VD.MAP_PALETTE:
                errors.append("graphics HDRI %s names unknown map %s" % (slug, m))
    # Lighting rigs: one per dressed map, values in range.
    for map_name, rig in LIGHTING_RIGS.items():
        if map_name not in VD.MAP_PALETTE:
            errors.append("graphics rig for unknown map %s" % map_name)
        if not (0.0 <= rig["fog"] <= 0.05):
            errors.append("graphics rig %s fog %s out of range" % (map_name, rig["fog"]))
        for f in ("rain", "snow"):
            if not (0.0 <= rig[f] <= 1.0):
                errors.append("graphics rig %s %s %s out of range" % (map_name, f, rig[f]))
    # Cameras: focal lists non-empty, aperture string present.
    for name, spec in CAMERA_SPECS.items():
        if not spec.get("focal_mm") or not spec.get("aperture"):
            errors.append("graphics camera %s missing focal/aperture" % name)
    # Dressing extra: material in extended catalogue, colour hex, centre
    # in map bounds, no label collision with the base dressing on that map,
    # states are real timeline states, no banned brand.
    try:
        try:
            from . import intro_beats as IB
            from . import quest_beats as QB
            from . import josh_beats as JB
            from . import anchors_beats as AB
        except Exception:
            import sys
            sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            from echo_kit import intro_beats as IB
            from echo_kit import quest_beats as QB
            from echo_kit import josh_beats as JB
            from echo_kit import anchors_beats as AB
        bounds = {}
        bounds.update(IB.MAP_BOUNDS)
        bounds.update(QB.MAP_BOUNDS)
        bounds.update(JB.MAP_BOUNDS)
        bounds.update(AB.MAP_BOUNDS)
        bounds["L_Prologue_Gala"] = (0.0, 6000.0, -2000.0, 2000.0, 0.0, 1400.0)
        bounds["L_Trial1_Riverside2008"] = (-2850.0, 2350.0, -1500.0, 4200.0, 0.0, 900.0)
    except Exception as exc:
        errors.append("graphics dressing bounds check failed: %s" % exc)
        bounds = {}
    for map_name, items in DRESSING_EXTRA.items():
        if map_name not in bounds:
            errors.append("graphics dressing map %s has no bounds" % map_name)
            continue
        mnx, mxx, mny, mxy = bounds[map_name][:4]
        base_labels = {label for label, *_ in VD.DRESSING.get(map_name, [])}
        seen = set()
        for label, centre, size, mat, colour, room, states in items:
            if label in seen or label in base_labels:
                errors.append("graphics dressing %s has duplicate label %s" % (map_name, label))
            seen.add(label)
            if mat not in EXTENDED_CATALOGUE and mat not in VD.MATERIAL_CATALOGUE:
                errors.append("graphics dressing %s.%s names unknown material %s" % (map_name, label, mat))
            if not _HEX.match(colour):
                errors.append("graphics dressing %s.%s colour %s is not hex" % (map_name, label, colour))
            if not (mnx <= centre[0] <= mxx and mny <= centre[1] <= mxy):
                errors.append("graphics dressing %s.%s centre %s outside bounds" % (map_name, label, centre))
            if any(s <= 0 for s in size):
                errors.append("graphics dressing %s.%s size %s is not positive" % (map_name, label, size))
            if states and any(s not in TL.STATES for s in states):
                errors.append("graphics dressing %s.%s names unknown state %s" % (map_name, label, states))
            for banned in VD.BANNED_BRANDS:
                if banned.lower() in label.lower():
                    errors.append("graphics dressing %s.%s uses banned brand %s" % (map_name, label, banned))
    # Model placements: FBX exists, map is real, scale positive.
    for slug, places in MODEL_PLACEMENTS.items():
        fbx = os.path.join(repo, IMPORTED, "PolyHaven/Models", slug, "%s_1k.fbx" % slug)
        if not os.path.isfile(fbx):
            errors.append("graphics model %s missing FBX %s" % (slug, fbx))
        for map_name, centre, yaw, scale, room in places:
            if map_name not in VD.MAP_PALETTE:
                errors.append("graphics model %s placed on unknown map %s" % (slug, map_name))
            if scale <= 0:
                errors.append("graphics model %s scale %s is not positive" % (slug, scale))
    return errors


if __name__ == "__main__":
    errs = validate_graphics_detail()
    print("graphics_detail errors: %d" % len(errs))
    for e in errs:
        print(" -", e)
    print("extended catalogue keys:", len(EXTENDED_CATALOGUE))
    print("extra dressing items:", sum(len(v) for v in DRESSING_EXTRA.values()))
    print("HDRI environments:", len(HDRI_ENVIRONMENTS))
    print("model placements:", sum(len(v) for v in MODEL_PLACEMENTS.values()))
