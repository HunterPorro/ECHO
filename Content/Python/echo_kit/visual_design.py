"""Visual design — palettes, materials, dressing, weather, post-process.

The look of ECHO as DATA, not final art. Nothing here is a rendered
image, a .uasset, or a claim that Unreal ran: this module is the art
direction the laptop pass applies in the editor, in the same pattern as
lighting.py (data -> spawn spec -> editor apply).

Sources, kept honest:
    - Palettes are derived from the tunables already in settings.py
      (gala sky, ripple State A/B sky, Trial 1 night/morning looks) and
      design-doc ch. 10.1: bright states warm gold, torn states
      desaturated ash-grey with orange fire / smoke / snow, 1989 Miami
      golden-hour pastels, 2008 cold rainy night.
    - Materials are the Fab / Megascans / Epic free packs in
      Kit/ASSETS.md. Every entry names its Fab search, the settings
      MATERIAL_OVERRIDES hook it fills, and its licence — check the
      price and licence on the listing before building around it
      (ASSETS.md). Nothing here downloads anything.
    - Dressing reuses the level builders' own geometry: every dressing
      item sits inside a room / district the builders already own, at
      a centre the validator checks against the beat modules' bounds.
      Dressing is boxes with a material + a colour until the Fab
      meshes land on the laptop; it never invents a new room.
    - Mockup direction is Hunter's six frames in Docs/concept-art/
      (01 rainy funeral, 02 FAR protest wall, 03 portal lab,
      04 convoy, 05 elevator, 06 Miami High 1989). Two things from
      those frames must NEVER ship, and the validator enforces it:
      the GTA / Red Dead-style HUD, and real brands (Budweiser,
      Chicago Tribune, Dolphins). Fictional brands only:
      Lakemont Ledger, Lucky Star Deli, Rivers Industries, Echo,
      Joshua Industries, Lakemont Lager.

Editor use (Hunter's laptop):
    from echo_kit import visual_design as VD
    VD.dressing_plan("L_Intro_Funeral")          # pure: what spawns
    VD.apply_dressing(world, "L_Intro_Funeral")  # editor: spawn it
    VD.palette_for("S3")                          # pure: the look spec
"""
import re

try:
    import unreal
except ImportError:  # offline / validator
    unreal = None

# Real marks that appear in Hunter's mockups as reference only.
# They must never appear in a dressing label, a note, or a HUD string.
BANNED_BRANDS = ["Budweiser", "Chicago Tribune", "Red Dead Redemption",
                 "Grand Theft Auto", "GTA", "Dolphins", "Miami Dolphins"]
FICTIONAL_BRANDS = ["Lakemont Ledger", "Lucky Star Deli", "Echo",
                    "Rivers Industries", "Joshua Industries",
                    "Lakemont Lager", "Delancey Deli", "The Lakemont Post"]

_HEX = re.compile(r"^#[0-9a-fA-F]{6}$")

# ------------------------------------------------------------------ palettes
# sky: horizon / mid / zenith linear colours + strength (settings.py shape).
# fog: (r, g, b) + density. sun: (lux, kelvin, pitch, yaw).
# ev: (min, max) EV100 for play. accents: three hex swatches the art
# pass uses for practicals, signage and emissives in that state.
PALETTES = {
    "S0": {"name": "Origin", "era": "2026",
           "sky": {"Horizon": (0.30, 0.25, 0.30), "Mid": (0.07, 0.09, 0.18),
                   "Zenith": (0.02, 0.045, 0.11), "Strength": 4.0},
           "fog": ((0.05, 0.07, 0.085), 0.022), "sun": (0.6, 7500.0, -30.0, 168.0),
           "practical_kelvin": 2700.0, "saturation": 1.0, "grain": 0.08,
           "ev": (4.5, 7.5), "accents": ["#C9A227", "#E8DCC8", "#1E3A5F"],
           "weather": "clear evening, blue hour", "mood": "warm, gold, alive",
           "mockup": None},
    "S1": {"name": "Ripple", "era": "2026, after Trial 1",
           "sky": {"Horizon": (1.25, 0.42, 0.10), "Mid": (0.62, 0.16, 0.32),
                   "Zenith": (0.035, 0.045, 0.16), "Strength": 16.0},
           "fog": ((0.32, 0.16, 0.12), 0.005), "sun": (380.0, 3200.0, -6.0, 150.0),
           "practical_kelvin": 3200.0, "saturation": 1.1, "grain": 0.08,
           "ev": (5.0, 6.0), "accents": ["#D94F30", "#F2C14E", "#2E4A62"],
           "weather": "twilight, last light", "mood": "same streets, one shop different",
           "mockup": None},
    "S1a": {"name": "Saved Block", "era": "2026",
            "sky": {"Horizon": (0.55, 0.38, 0.22), "Mid": (0.18, 0.14, 0.20),
                    "Zenith": (0.03, 0.05, 0.12), "Strength": 8.0},
            "fog": ((0.10, 0.10, 0.12), 0.010), "sun": (120.0, 3800.0, -12.0, 160.0),
            "practical_kelvin": 3000.0, "saturation": 1.05, "grain": 0.08,
            "ev": (5.0, 6.5), "accents": ["#E8B84B", "#7A9B6D", "#8C5A2B"],
           "weather": "clear evening", "mood": "hopeful, uneasy",
           "mockup": None},
    "S1b": {"name": "Rivers' City", "era": "2026",
            "sky": {"Horizon": (0.20, 0.35, 0.45), "Mid": (0.08, 0.12, 0.20),
                    "Zenith": (0.02, 0.04, 0.10), "Strength": 6.0},
            "fog": ((0.06, 0.08, 0.10), 0.012), "sun": (90.0, 6500.0, -20.0, 170.0),
            "practical_kelvin": 4500.0, "saturation": 0.95, "grain": 0.06,
            "ev": (5.0, 7.0), "accents": ["#2EC4B6", "#E8E8E8", "#1B2A4A"],
            "weather": "clear evening", "mood": "sleek, branded, watched",
            "mockup": None},
    "S2": {"name": "Fracture", "era": "2027",
           "sky": {"Horizon": (0.46, 0.25, 0.13), "Mid": (0.10, 0.08, 0.11),
                   "Zenith": (0.010, 0.014, 0.034), "Strength": 10.0},
           "fog": ((0.13, 0.15, 0.21), 0.016), "sun": (26.0, 7800.0, -34.0, 205.0),
           "practical_kelvin": 2700.0, "saturation": 0.86, "grain": 0.22,
           "ev": (4.1, 4.9), "accents": ["#FF6B35", "#5A5A5A", "#8C1D18"],
           "weather": "rain, off and on", "mood": "cold, contradictory",
           "mockup": "04-death-squad-convoy.png"},
    "S2a": {"name": "The Severed Line", "era": "2027",
            "sky": {"Horizon": (0.30, 0.28, 0.32), "Mid": (0.08, 0.08, 0.12),
                    "Zenith": (0.015, 0.015, 0.03), "Strength": 6.0},
            "fog": ((0.14, 0.14, 0.16), 0.018), "sun": (18.0, 7000.0, -30.0, 200.0),
            "practical_kelvin": 3000.0, "saturation": 0.80, "grain": 0.22,
            "ev": (4.1, 5.0), "accents": ["#6B7280", "#3A3A3A", "#B45309"],
           "weather": "rain", "mood": "empty houses, unanswered phones",
           "mockup": None},
    "S3": {"name": "Martial Law", "era": "2028",
           "sky": {"Horizon": (0.35, 0.32, 0.30), "Mid": (0.10, 0.10, 0.12),
                   "Zenith": (0.02, 0.02, 0.03), "Strength": 5.0},
           "fog": ((0.16, 0.15, 0.14), 0.020), "sun": (40.0, 6000.0, -25.0, 180.0),
           "practical_kelvin": 5000.0, "saturation": 0.75, "grain": 0.18,
           "ev": (4.5, 6.0), "accents": ["#9CA3AF", "#DC2626", "#F59E0B"],
           "weather": "smoke, dust, snow", "mood": "grey, loudspeakers, fear",
           "mockup": "02-far-protest-wall.png"},
    "S3a": {"name": "No Home", "era": "2028",
            "sky": {"Horizon": (0.25, 0.22, 0.28), "Mid": (0.07, 0.07, 0.10),
                    "Zenith": (0.015, 0.015, 0.03), "Strength": 4.0},
            "fog": ((0.12, 0.12, 0.14), 0.018), "sun": (15.0, 6500.0, -30.0, 190.0),
            "practical_kelvin": 2700.0, "saturation": 0.78, "grain": 0.20,
            "ev": (4.0, 5.5), "accents": ["#F59E0B", "#92400E", "#1F2937"],
           "weather": "rain at night", "mood": "whispers, candles, hidden doors",
           "mockup": None},
    "S4": {"name": "Lockdown", "era": "2029",
           "sky": {"Horizon": (0.60, 0.20, 0.08), "Mid": (0.15, 0.06, 0.05),
                   "Zenith": (0.02, 0.01, 0.02), "Strength": 8.0},
           "fog": ((0.20, 0.12, 0.08), 0.024), "sun": (30.0, 5500.0, -28.0, 195.0),
           "practical_kelvin": 3200.0, "saturation": 0.70, "grain": 0.25,
           "ev": (4.0, 5.5), "accents": ["#EA580C", "#111111", "#7F1D1D"],
           "weather": "smoke, ash", "mood": "burning, sirens",
           "mockup": "04-death-squad-convoy.png"},
    "S5": {"name": "Restored", "era": "1989 / 2026",
           "sky": {"Horizon": (1.10, 0.55, 0.20), "Mid": (0.55, 0.30, 0.35),
                   "Zenith": (0.05, 0.08, 0.18), "Strength": 14.0},
           "fog": ((0.30, 0.20, 0.14), 0.006), "sun": (400.0, 3400.0, -10.0, 150.0),
           "practical_kelvin": 3200.0, "saturation": 1.15, "grain": 0.06,
           "ev": (5.5, 7.0), "accents": ["#F2C14E", "#2EC4B6", "#E07A5F"],
           "weather": "clear, humid, golden hour", "mood": "golden hour, 1989 Miami",
           "mockup": "06-miami-high-1989.png"},
    # Anchor eras (design doc ch. 5) — fixed, hand-built looks, not hub states.
    "A2008": {"name": "Anchor 2008", "era": "Jan 22, 2008",
              "sky": {"Horizon": (0.46, 0.25, 0.13), "Mid": (0.10, 0.08, 0.11),
                      "Zenith": (0.010, 0.014, 0.034), "Strength": 10.0},
              "fog": ((0.13, 0.15, 0.21), 0.016), "sun": (26.0, 7800.0, -34.0, 205.0),
              "practical_kelvin": 2700.0, "saturation": 0.86, "grain": 0.22,
              "ev": (4.1, 4.9), "accents": ["#FF3B30", "#2E86AB", "#F2C14E"],
              "weather": "cold rainy night, wet asphalt", "mood": "neon on wet streets",
              "mockup": "01-rainy-funeral.png"},
    "A1989": {"name": "Anchor 1989 Miami", "era": "Jan 3, 1989",
              "sky": {"Horizon": (1.25, 0.60, 0.25), "Mid": (0.60, 0.35, 0.40),
                      "Zenith": (0.06, 0.09, 0.20), "Strength": 16.0},
              "fog": ((0.32, 0.22, 0.16), 0.005), "sun": (450.0, 3300.0, -8.0, 145.0),
              "practical_kelvin": 3200.0, "saturation": 1.2, "grain": 0.05,
              "ev": (6.0, 7.5), "accents": ["#FF9F1C", "#2EC4B6", "#FF6B9D"],
              "weather": "sun-bleached golden hour, humid, dirty streets",
              "mood": "pastels, palm trees, a different world",
              "mockup": "06-miami-high-1989.png"},
    "A1900": {"name": "Anchor early-1900s Chicago", "era": "early 1900s",
              "sky": {"Horizon": (0.45, 0.35, 0.20), "Mid": (0.15, 0.12, 0.10),
                      "Zenith": (0.02, 0.02, 0.03), "Strength": 5.0},
              "fog": ((0.18, 0.15, 0.12), 0.014), "sun": (60.0, 4200.0, -20.0, 170.0),
              "practical_kelvin": 2700.0, "saturation": 0.65, "grain": 0.30,
              "ev": (4.5, 6.0), "accents": ["#8C6A3F", "#3B2F2F", "#D9C7A7"],
              "weather": "sepia noir, coal smoke", "mood": "noir, gaslight",
              "mockup": None},
    "A2010": {"name": "Anchor 2010", "era": "Jan 22, 2010",
              "sky": {"Horizon": (0.55, 0.45, 0.30), "Mid": (0.20, 0.18, 0.25),
                      "Zenith": (0.05, 0.08, 0.16), "Strength": 8.0},
              "fog": ((0.10, 0.10, 0.12), 0.008), "sun": (200.0, 4200.0, -25.0, 160.0),
              "practical_kelvin": 3000.0, "saturation": 1.0, "grain": 0.08,
              "ev": (5.0, 7.0), "accents": ["#E8B84B", "#2E86AB", "#8C5A2B"],
              "weather": "clear afternoon, 2010", "mood": "alive, ordinary, before",
              "mockup": None},
    "A0800": {"name": "Rescue anchor Tang Chang'an", "era": "8th century",
              "sky": {"Horizon": (0.90, 0.55, 0.25), "Mid": (0.35, 0.22, 0.15),
                      "Zenith": (0.05, 0.07, 0.15), "Strength": 10.0},
              "fog": ((0.25, 0.18, 0.12), 0.010), "sun": (300.0, 3800.0, -15.0, 150.0),
              "practical_kelvin": 2800.0, "saturation": 1.05, "grain": 0.10,
              "ev": (5.0, 7.0), "accents": ["#C0392B", "#E8B84B", "#2E5A3B"],
              "weather": "lantern-lit dusk, woodsmoke", "mood": "ink and lacquer, quiet streets",
              "mockup": None},
    "A1100": {"name": "Rescue anchor Mongolia steppe", "era": "1100s",
              "sky": {"Horizon": (0.70, 0.60, 0.45), "Mid": (0.25, 0.22, 0.20),
                      "Zenith": (0.02, 0.03, 0.08), "Strength": 7.0},
              "fog": ((0.15, 0.14, 0.12), 0.006), "sun": (80.0, 6500.0, -30.0, 190.0),
              "practical_kelvin": 2700.0, "saturation": 0.75, "grain": 0.18,
              "ev": (4.5, 6.5), "accents": ["#8C6A3F", "#D9C7A7", "#5B1F1F"],
              "weather": "cold clear night, felt and firelight", "mood": "wide dark, small warm fires",
              "mockup": None},
}


def palette_for(sid):
    """Palette dict for a timeline state or anchor id. Raises on unknown."""
    if sid not in PALETTES:
        raise ValueError("unknown palette %s" % sid)
    return PALETTES[sid]


def post_process_for(sid):
    """Palette -> post-process spec the editor applies to a level's
    PostProcessVolume (saturation / grain / vignette / bloom / temp)."""
    p = palette_for(sid)
    return {"saturation": p["saturation"], "grain": p["grain"],
            "vignette": 0.25 if p["saturation"] < 0.9 else 0.15,
            "bloom": 0.9 if sid in ("S1", "S5", "A1989") else 0.3,
            "white_temp_kelvin": p["practical_kelvin"],
            "exposure_ev": p["ev"], "fog_density": p["fog"][1],
            "fog_color": p["fog"][0], "sky_strength": p["sky"]["Strength"]}


# ------------------------------------------------------------------ materials
# key -> {fab_search, hook, replaces, licence, priority, note}
# hook is the settings.MATERIAL_OVERRIDES key it fills; licence is what
# ASSETS.md says to check on the listing (Fab Standard = commercial use,
# no resale of the raw asset; CC-BY = credit the author).
MATERIAL_CATALOGUE = {
    "MI_Floor_BlackMarble": {"fab_search": "black marble / polished marble floor",
        "hook": "MI_Floor_BlackMarble", "replaces": "glossy dark hall floor",
        "licence": "Fab Standard", "priority": 1,
        "note": "Gala hall floor; 2K is plenty on the 880M.",
        "sourced": {"source": "Poly Haven", "slug": "granite_tile", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/granite_tile/"}},
    "MI_Marble_White": {"fab_search": "white marble / Calacatta marble",
        "hook": "MI_Marble_White", "replaces": "columns, back wall",
        "licence": "Fab Standard", "priority": 1, "note": "Gala columns.",
        "sourced": {"source": "Poly Haven", "slug": "marble_01", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/marble_01/"}},
    "MI_Wall_Walnut": {"fab_search": "walnut wood panel / wood veneer",
        "hook": "MI_Wall_Walnut", "replaces": "side walls",
        "licence": "Fab Standard", "priority": 2, "note": "Gala side walls.",
        "sourced": {"source": "Poly Haven", "slug": "american_walnut_veneer", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/american_walnut_veneer/"}},
    "MI_Asphalt_Wet": {"fab_search": "wet asphalt + puddle decals",
        "hook": "MI_Asphalt_Wet", "replaces": "street",
        "licence": "Fab Standard", "priority": 1,
        "note": "Trial 1 / Riverside streets; puddles carry the neon.",
        "sourced": {"source": "Poly Haven", "slug": "asphalt_01", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/asphalt_01/"}},
    "MI_Concrete_Wet": {"fab_search": "concrete pavement wet",
        "hook": "MI_Concrete_Wet", "replaces": "plaza",
        "licence": "Fab Standard", "priority": 2, "note": "Gala plaza.",
        "sourced": {"source": "Poly Haven", "slug": "concrete_pavement_02", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/concrete_pavement_02/"}},
    "MI_RedCarpet": {"fab_search": "carpet / velvet fabric",
        "hook": "MI_RedCarpet", "replaces": "red carpet, ropes",
        "licence": "Fab Standard", "priority": 2, "note": "Gala aisle.",
        "sourced": {"source": "Poly Haven", "slug": "velour_velvet", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/velour_velvet/"}},
    "MI_Gold": {"fab_search": "brushed gold metal / brass",
        "hook": "MI_Gold", "replaces": "trims, stanchions, chandelier frames",
        "licence": "in-repo (made from scratch)", "priority": 2, "note": "Gala trim.",
        "sourced": {"source": "in-repo derived", "slug": "gold_brass", "licence": "in-repo (made from scratch)",
                    "folder": "Content/ECHO/Imported/Derived/gold_brass/",
                    "files": ["gold_brass_diff_1k.jpg", "gold_brass_rough_1k.jpg"],
                    "note": "Derived brass (avg RGB 203,164,43). Fab gold is still better."}},
    "MI_CarPaint_Pearl": {"fab_search": "Automotive Materials (Epic, Fab)",
        "hook": "MI_CarPaint_Pearl", "replaces": "Echo car paint",
        "licence": "in-repo (made from scratch)", "priority": 1,
        "note": "Single best upgrade for the Echo reveal.",
        "sourced": {"source": "in-repo derived", "slug": "car_paint_pearl", "licence": "in-repo (made from scratch)",
                    "folder": "Content/ECHO/Imported/Derived/car_paint_pearl/",
                    "files": ["car_paint_pearl_diff_1k.jpg", "car_paint_pearl_rough_1k.jpg"],
                    "note": "Derived near-black pearl (avg RGB 14,13,18, flakes). Epic Automotive paint is still better."}},
    "MI_CarGlass_Dark": {"fab_search": "Automotive Materials (Epic, Fab)",
        "hook": "MI_CarGlass_Dark", "replaces": "Echo car glass",
        "licence": "in-repo (made from scratch)", "priority": 1, "note": "Echo glass.",
        "sourced": {"source": "in-repo derived", "slug": "dark_glass", "licence": "in-repo (made from scratch)",
                    "folder": "Content/ECHO/Imported/Derived/dark_glass/",
                    "files": ["dark_glass_diff_1k.jpg", "dark_glass_rough_1k.jpg"],
                    "note": "Derived dark glass (near-black blue-grey, sheen). Epic Automotive glass is still better."}},
    "MI_Chrome": {"fab_search": "Automotive Materials (Epic, Fab)",
        "hook": "MI_Chrome", "replaces": "Echo trim, chrome",
        "licence": "in-repo (made from scratch)", "priority": 2, "note": "Echo trim.",
        "sourced": {"source": "in-repo derived", "slug": "chrome", "licence": "in-repo (made from scratch)",
                    "folder": "Content/ECHO/Imported/Derived/chrome/",
                    "files": ["chrome_diff_1k.jpg", "chrome_rough_1k.jpg"],
                    "note": "Derived polished chrome (avg RGB 216,216,218). NOT metal_plate (weathered steel, MI_Metal_Plate)."}},
    "MI_Tire": {"fab_search": "Automotive Materials (Epic, Fab)",
        "hook": "MI_Tire", "replaces": "Echo tires",
        "licence": "in-repo (made from scratch)", "priority": 3, "note": "Echo tires.",
        "sourced": {"source": "in-repo derived", "slug": "tire_rubber", "licence": "in-repo (made from scratch)",
                    "folder": "Content/ECHO/Imported/Derived/tire_rubber/",
                    "files": ["tire_rubber_diff_1k.jpg", "tire_rubber_rough_1k.jpg"],
                    "note": "Derived tire rubber with tread grooves (avg RGB 25,25,25)."}},
    "MI_Brick_Red": {"fab_search": "red brick wall (Megascans)",
        "hook": "MI_Brick_Red", "replaces": "Riverside row houses, Cortaz building",
        "licence": "Fab Standard", "priority": 1, "note": "Trial 1 brick.",
        "sourced": {"source": "Poly Haven", "slug": "red_brick", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/red_brick/"}},
    "MI_Brick_Scorched": {"fab_search": "scorched / burnt brick (Megascans)",
        "hook": "MI_Brick_Scorched", "replaces": "burned Cortaz building, S2 ruins",
        "licence": "Fab Standard", "priority": 2, "note": "State B / S2 ruins.",
        "sourced": {"source": "in-repo derived (Poly Haven red_brick, CC0)", "slug": "scorched_brick", "licence": "in-repo (CC0-derived)",
                    "folder": "Content/ECHO/Imported/Derived/scorched_brick/"}},
    "MI_Wood_Floor": {"fab_search": "worn wood floor planks (Megascans)",
        "hook": "MI_Wood_Floor", "replaces": "Rivers home, killers' house floors",
        "licence": "Fab Standard", "priority": 2, "note": "Intro home floors.",
        "sourced": {"source": "Poly Haven", "slug": "dark_wooden_planks", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/dark_wooden_planks/"}},
    "MI_Concrete_Rough": {"fab_search": "rough concrete wall (Megascans)",
        "hook": "MI_Concrete_Rough", "replaces": "sewers, FAR warehouse, campus",
        "licence": "Fab Standard", "priority": 1, "note": "Sewers / warehouse / campus.",
        "sourced": {"source": "Poly Haven", "slug": "concrete_wall_001", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/concrete_wall_001/"}},
    "MI_Metal_Corrugated": {"fab_search": "corrugated metal (Megascans)",
        "hook": "MI_Metal_Corrugated", "replaces": "lab server racks, shutters",
        "licence": "Fab Standard", "priority": 2, "note": "Lab / shutters.",
        "sourced": {"source": "Poly Haven", "slug": "corrugated_iron", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/corrugated_iron/"}},
    "MI_Glass_Frosted": {"fab_search": "frosted glass (Megascans)",
        "hook": "MI_Glass_Frosted", "replaces": "glass cage, elevator glass",
        "licence": "in-repo (made from scratch)", "priority": 2, "note": "Cage / elevator.",
        "sourced": {"source": "in-repo derived", "slug": "frosted_glass", "licence": "in-repo (made from scratch)",
                    "folder": "Content/ECHO/Imported/Derived/frosted_glass/",
                    "files": ["frosted_glass_diff_1k.jpg", "frosted_glass_rough_1k.jpg"],
                    "note": "Derived frosted glass (pale blue-grey, blurred blotches). In Unreal: translucent, opacity 0.35."}},
    "MI_Stone_Cemetery": {"fab_search": "weathered stone / granite (Megascans)",
        "hook": "MI_Stone_Cemetery", "replaces": "headstones, chapel stone",
        "licence": "Fab Standard", "priority": 2, "note": "Funeral cemetery.",
        "sourced": {"source": "Poly Haven", "slug": "granite_wall", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/granite_wall/"}},
    "MI_Snow": {"fab_search": "snow ground (Megascans)",
        "hook": "MI_Snow", "replaces": "FAR bridge snow, S3 ground",
        "licence": "Fab Standard", "priority": 3, "note": "S3 snow.",
        "sourced": {"source": "Poly Haven", "slug": "snow_01", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/snow_01/"}},
    "MI_Asphalt_Cracked": {"fab_search": "cracked asphalt (Megascans)",
        "hook": "MI_Asphalt_Cracked", "replaces": "S2/S4 ruined streets",
        "licence": "Fab Standard", "priority": 3, "note": "War streets.",
        "sourced": {"source": "Poly Haven", "slug": "asphalt_06", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/asphalt_06/"}},
    "MI_Palm_Trunk": {"fab_search": "palm tree trunk / bark (Megascans)",
        "hook": "MI_Palm_Trunk", "replaces": "Miami palms",
        "licence": "Fab Standard", "priority": 3, "note": "Miami street.",
        "sourced": {"source": "Poly Haven", "slug": "palm_bark", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/palm_bark/"}},
    "MI_ArtDeco_Tile": {"fab_search": "art deco tile / pastel plaster",
        "hook": "MI_ArtDeco_Tile", "replaces": "Miami High facade, storefronts",
        "licence": "Fab Standard", "priority": 2, "note": "1989 Miami.",
        "sourced": {"source": "Poly Haven", "slug": "patterned_terracotta_tiling", "licence": "CC0",
                    "folder": "Content/ECHO/Imported/PolyHaven/Textures/patterned_terracotta_tiling/"}},
    "MI_Paper_Ledger": {"fab_search": "aged paper (Megascans)",
        "hook": "MI_Paper_Ledger", "replaces": "Lakemont Ledger pages, notes",
        "licence": "Fab Standard", "priority": 3,
        "note": "Newspapers / notes — fictional masthead only.",
        "sourced": {"source": "in-repo procedural", "slug": "aged_paper", "licence": "in-repo (made from scratch)",
                    "folder": "Content/ECHO/Imported/Derived/aged_paper/"}},
    "MI_Ripple_Paper": {"fab_search": "burnt paper edge (procedural, in-repo)",
        "hook": "MI_Ripple_Paper", "replaces": "ripple tear edge",
        "licence": "in-repo (procedural)", "priority": 1,
        "note": "The paper-tear look; MPC_Ripple already drives it."},
}

# The ripple look, as a spec (values from settings.py RIPPLE_*).
RIPPLE_LOOK = {"edge_color": (1.0, 0.36, 0.08), "edge_strength_nits": 320.0,
               "shell_color": (0.72, 0.95, 1.25), "shell_strength_nits": 260.0,
               "rim_color": (0.80, 0.95, 1.0), "rim_strength_nits": 180.0,
               "edge_width_cm": 110.0, "tear_amp_cm": 32.0, "tear_scale": 0.008,
               "shred_count": 40, "ember_count": 100,
               "note": "Time is like paper: the wave tears reality along a "
                       "burning paper edge, embers and shreds trailing it."}

# ------------------------------------------------------------------- dressing
# map -> [(label, centre, size, material_key, colour_hex, room/district, states)]
# states None = every state; otherwise the dressing only exists in those
# states (same tagging as the level builders' PROPS). Centres reuse the
# builders' own prop centres where possible, so they cannot drift from
# the geometry they dress. Colour is the dressing tint until the Fab
# mesh lands; material_key must be in MATERIAL_CATALOGUE.
DRESSING = {
    "L_Prologue_Gala": [
        ("RedCarpetRunner", (3000, 0, 5), (6000, 640, 10), "MI_RedCarpet", "#7F1D1D", "Hall", None),
        ("ChandelierRow", (3000, 0, 1100), (4000, 200, 200), "MI_Gold", "#C9A227", "Hall", None),
        ("MarbleFloorInlay", (3000, 0, 2), (6000, 4000, 4), "MI_Floor_BlackMarble", "#111111", "Hall", None),
        ("WalnutWallPanels", (3000, -1980, 700), (6000, 40, 1400), "MI_Wall_Walnut", "#5C3A21", "Hall", None),
        ("LedgerStand", (1500, -820, 90), (120, 80, 180), "MI_Paper_Ledger", "#E8DCC8", "Hall", None),
        ("VelvetRopeLine", (4700, 320, 110), (400, 40, 220), "MI_RedCarpet", "#7F1D1D", "Hall", None),
        ("PressPitRunner", (1200, 1200, 5), (400, 400, 10), "MI_RedCarpet", "#7F1D1D", "Hall", None),
    ],
    "L_Trial1_Riverside2008": [
        ("WetAsphaltDelancey", (0, 1000, 2), (1400, 5000, 4), "MI_Asphalt_Wet", "#1A1D24", "Street", None),
        ("BrickCortazFacade", (1700, -1150, 200), (1100, 40, 400), "MI_Brick_Red", "#7A3B2E", "Cortaz", None),
        ("ScorchedCortazWall", (1700, -1150, 200), (1100, 40, 400), "MI_Brick_Scorched", "#2B211C", "Cortaz", ["S1"]),
        ("NeonLuckyStar", (1150, 1250, 300), (20, 300, 120), "MI_CarGlass_Dark", "#FF3B30", "Bodega", None),
        ("LedgerNewsStand", (1000, 800, 90), (120, 80, 180), "MI_Paper_Ledger", "#E8DCC8", "Street", None),
        ("PuddleDecalRow", (0, 500, 3), (1200, 2000, 2), "MI_Asphalt_Wet", "#0F1420", "Street", None),
        ("ShoeShopSign", (1800, -630, 300), (300, 20, 80), "MI_Wood_Floor", "#3B2F2F", "Cortaz", None),
        ("PhotoFrame", (1700, -1150, 200), (60, 40, 80), "MI_Wood_Floor", "#6B4A2F", "Cortaz", None),
        ("LedgerChanged", (1100, 850, 100), (100, 80, 20), "MI_Paper_Ledger", "#E8DCC8", "Street", None),
    ],
    "L_Intro_RiversHome": [
        ("WoodFloorLiving", (900, 0, 2), (600, 600, 4), "MI_Wood_Floor", "#6B4A2F", "LivingRoom", None),
        ("RugLiving", (900, -150, 8), (300, 200, 16), "MI_RedCarpet", "#5B1F1F", "LivingRoom", None),
        ("LedgerOnTable", (400, 0, 185), (60, 40, 10), "MI_Paper_Ledger", "#E8DCC8", "Hallway", None),
        ("BoardString", (1600, -650, 220), (20, 380, 240), "MI_Paper_Ledger", "#C9A227", "GarageBoard", None),
        ("CurtainsBedroom", (900, -980, 200), (200, 20, 280), "MI_RedCarpet", "#1E3A5F", "Bedroom", None),
        ("HeelsPair", (600, 200, 20), (40, 30, 15), "MI_Metal_Corrugated", "#111111", "Hallway", None),
        ("PhoneStand", (400, 300, 110), (40, 30, 20), "MI_Wood_Floor", "#3B2F2F", "Hallway", None),
        ("DrawerFront", (1500, -500, 90), (120, 60, 180), "MI_Wood_Floor", "#5C4033", "GarageBoard", None),
        ("VoicemailBox", (900, -650, 110), (40, 30, 20), "MI_Metal_Corrugated", "#374151", "Bedroom", None),
    ],
    "L_Intro_Funeral": [
        ("HeadstoneRow", (-800, 0, 80), (80, 1200, 160), "MI_Stone_Cemetery", "#8A8F98", "Cemetery", None),
        ("LilyBeds", (0, 150, 30), (120, 200, 60), "MI_Stone_Cemetery", "#F5F5F0", "Cemetery", None),
        ("ChapelStone", (-1700, 0, 250), (600, 1200, 500), "MI_Stone_Cemetery", "#6E6A63", "Chapel", None),
        ("WetStonePath", (600, 0, 2), (2400, 400, 4), "MI_Concrete_Wet", "#3A3F46", "Cemetery", None),
        ("UmbrellaStand", (600, 600, 100), (100, 100, 200), "MI_Metal_Corrugated", "#111111", "Cemetery", None),
        ("MournerBenchDress", (600, 400, 60), (200, 80, 120), "MI_Wood_Floor", "#3B2F2F", "Cemetery", None),
    ],
    "L_Intro_KillersHouse": [
        ("WoodFloorHouse", (1800, 0, 2), (600, 2000, 4), "MI_Wood_Floor", "#5C4033", "House", None),
        ("TVStand", (1850, -150, 60), (120, 160, 120), "MI_Wood_Floor", "#3B2F2F", "LivingRoom", None),
        ("GasCan", (1900, 700, 60), (40, 40, 120), "MI_Metal_Corrugated", "#B45309", "Kitchen", None),
        ("LedgerTVGuide", (1600, 0, 130), (60, 40, 10), "MI_Paper_Ledger", "#E8DCC8", "LivingRoom", None),
        ("CashRollDress", (1900, 700, 60), (30, 20, 15), "MI_Paper_Ledger", "#C9A227", "Kitchen", None),
        ("BackWindowFrame", (1300, -700, 200), (20, 200, 160), "MI_Wood_Floor", "#3B2F2F", "House", None),
    ],
    "L_Intro_Lab": [
        ("PortalRingTrim", (1200, 0, 320), (90, 820, 660), "MI_Chrome", "#9CA3AF", "LabHall", None),
        ("ServerRackFaces", (0, -900, 150), (420, 110, 320), "MI_Metal_Corrugated", "#1F2937", "LabHall", None),
        ("GlassCagePanels", (1900, 900, 180), (250, 250, 370), "MI_Glass_Frosted", "#BFE3E8", "LabHall", None),
        ("ControlDeskTops", (500, 900, 215), (320, 620, 10), "MI_Metal_Corrugated", "#111827", "ControlRoom", None),
        ("LedgerLabNotes", (500, 900, 230), (80, 60, 10), "MI_Paper_Ledger", "#E8DCC8", "ControlRoom", None),
        ("CrewDeskDress", (800, 900, 110), (300, 400, 220), "MI_Metal_Corrugated", "#111827", "LabHall", None),
    ],
    "L_Hub_Lakemont": [
        ("BodegaAwning", (-1500, 900, 320), (400, 200, 20), "MI_RedCarpet", "#2E86AB", "Riverside", None),
        ("LedgerStack", (-1500, 1000, 130), (100, 80, 60), "MI_Paper_Ledger", "#E8DCC8", "Riverside", None),
        ("WallPosters", (2470, 300, 200), (20, 600, 300), "MI_Paper_Ledger", "#DC2626", "Downtown", ["S3", "S3a"]),
        ("SnowDriftHarbor", (-2000, -500, 30), (600, 400, 60), "MI_Snow", "#E5E7EB", "Harbor", ["S3", "S3a"]),
        ("SubstationGrime", (2000, 2000, 110), (320, 320, 240), "MI_Metal_Corrugated", "#374151", "Downtown", None),
        ("GhostLabGlass", (-2800, -2500, 180), (220, 120, 360), "MI_Glass_Frosted", "#BFE3E8", "GhostLab", None),
    ],
    "L_Josh_Riverside": [
        ("RuinedSchoolRubble", (1500, 1500, 40), (600, 400, 80), "MI_Brick_Scorched", "#2B211C", "Downtown", ["S2", "S2a", "S3", "S3a", "S4"]),
        ("SandbagLine", (0, 1500, 50), (300, 100, 100), "MI_Concrete_Rough", "#6B7280", "Riverside", ["S2", "S2a", "S3"]),
        ("BillboardPaper", (-500, 2000, 200), (420, 30, 320), "MI_Paper_Ledger", "#E8DCC8", "Riverside", None),
        ("WetAsphaltRiverside", (0, 1000, 2), (1400, 4000, 4), "MI_Asphalt_Wet", "#1A1D24", "Riverside", None),
    ],
    "L_Josh_Sewers": [
        ("SewerGrimeWalls", (0, 0, 150), (2000, 400, 300), "MI_Concrete_Rough", "#4B5563", "SewerTunnel", None),
        ("FloodWaterSheen", (750, 0, 25), (1500, 400, 10), "MI_Glass_Frosted", "#2E4A62", "SewerTunnel", None),
        ("PlanningMap", (-1500, 0, 185), (200, 120, 10), "MI_Paper_Ledger", "#E8DCC8", "PlanningRoom", None),
    ],
    "L_Josh_FAR": [
        ("SnowBridge", (-1500, -1000, 5), (500, 1000, 10), "MI_Snow", "#E5E7EB", "Bridge", ["S3", "S3a"]),
        ("WarehouseCrates", (0, 0, 90), (600, 400, 180), "MI_Wood_Floor", "#6B4A2F", "Warehouse", None),
        ("FARPosters", (0, -1400, 200), (400, 20, 300), "MI_Paper_Ledger", "#DC2626", "Warehouse", None),
    ],
    "L_Josh_Campus": [
        ("SpiderNestGrime", (0, 0, 100), (300, 300, 200), "MI_Metal_Corrugated", "#111111", "SpiderHall", ["S4"]),
        ("ElevatorGlass", (1000, 0, 150), (220, 220, 320), "MI_Glass_Frosted", "#BFE3E8", "ElevatorShaft", None),
        ("LabBenchSteel", (2500, 0, 90), (420, 170, 180), "MI_Metal_Corrugated", "#374151", "Lab", None),
        ("PortalRingTrimCampus", (2500, 0, 200), (110, 110, 420), "MI_Chrome", "#9CA3AF", "Lab", None),
    ],
    "L_Miami1989": [
        ("ArtDecoFacade", (2000, 0, 200), (800, 60, 400), "MI_ArtDeco_Tile", "#FF9F1C", "MiamiHigh", None),
        ("PalmRow", (-2000, 500, 200), (60, 800, 400), "MI_Palm_Trunk", "#8C6A3F", "Street", None),
        ("PeriodCarPaint", (-1000, -1000, 80), (320, 170, 160), "MI_CarPaint_Pearl", "#2EC4B6", "Street", None),
        ("StoreAwning", (-500, 500, 300), (400, 200, 20), "MI_ArtDeco_Tile", "#FF6B9D", "ClothingStore", None),
        ("LibraryWood", (2500, -500, 120), (320, 120, 240), "MI_Wood_Floor", "#6B4A2F", "Library", None),
    ],
    "L_Anchor_Bodega2010": [
        ("BodegaCounter", (-800, 0, 100), (300, 80, 200), "MI_Wood_Floor", "#6B4A2F", "Bodega", None),
        ("ShelfStock", (-600, 400, 100), (400, 60, 200), "MI_Paper_Ledger", "#E8DCC8", "Bodega", None),
        ("LedgerMenu", (-600, 400, 210), (60, 40, 10), "MI_Paper_Ledger", "#E8DCC8", "Bodega", None),
        ("WetStreet2010", (-1800, 0, 2), (400, 3000, 4), "MI_Asphalt_Wet", "#1A1D24", "Street", None),
    ],
    "L_Anchor_RobberyNight": [
        ("WoodFloorHouse", (800, 0, 2), (600, 600, 4), "MI_Wood_Floor", "#5C4033", "House", None),
        ("RugHouse", (800, -150, 8), (300, 200, 16), "MI_RedCarpet", "#5B1F1F", "House", None),
        ("GardenRoseBed", (-1500, -600, 30), (200, 200, 60), "MI_Stone_Cemetery", "#8A8F98", "Garden", None),
        ("LedgerOnTable", (800, 0, 185), (60, 40, 10), "MI_Paper_Ledger", "#E8DCC8", "House", None),
    ],
    "L_Anchor_Chicago1900s": [
        ("DeskWood", (1000, 300, 100), (200, 120, 160), "MI_Wood_Floor", "#3B2F2F", "Apartment", None),
        ("BrickChicago", (800, 0, 200), (600, 40, 400), "MI_Brick_Red", "#7A3B2E", "Apartment", None),
        ("LedgerFile", (1000, 300, 185), (80, 60, 10), "MI_Paper_Ledger", "#D9C7A7", "Apartment", None),
        ("CoalSmoke", (-2200, 0, 150), (400, 400, 300), "MI_Concrete_Rough", "#4B5563", "Street", None),
    ],
    "L_Anchor_Changan": [
        ("ObservatoryWood", (-1000, 500, 100), (200, 120, 160), "MI_Wood_Floor", "#5C4033", "Observatory", None),
        ("StarChart", (-1000, 500, 185), (120, 80, 10), "MI_Paper_Ledger", "#E8DCC8", "Observatory", None),
        ("LanternRow", (500, -500, 150), (40, 40, 200), "MI_Metal_Corrugated", "#C0392B", "Street", None),
        ("GateStone", (2000, 0, 150), (60, 200, 300), "MI_Stone_Cemetery", "#6E6A63", "Gate", None),
    ],
    "L_Anchor_Steppe": [
        ("FeltTentCloth", (-1000, 500, 100), (300, 200, 200), "MI_RedCarpet", "#8C6A3F", "Camp", None),
        ("CampFireStones", (-1500, 0, 40), (120, 120, 40), "MI_Stone_Cemetery", "#6E6A63", "Camp", None),
        ("TrailDust", (1000, 1000, 2), (400, 400, 4), "MI_Concrete_Rough", "#8C6A3F", "Steppe", None),
        ("RidgeGrass", (1500, -1000, 30), (300, 300, 60), "MI_Concrete_Rough", "#5B6B3A", "Steppe", None),
    ],
}

# Map -> palette id the level is lit / graded in by default.
MAP_PALETTE = {
    "L_Prologue_Gala": "S0", "L_Trial1_Riverside2008": "A2008",
    "L_Intro_RiversHome": "S0", "L_Intro_Funeral": "S0",
    "L_Intro_KillersHouse": "S0", "L_Intro_Lab": "S0",
    "L_Hub_Lakemont": "S1", "L_Josh_Riverside": "S2",
    "L_Josh_Sewers": "S3", "L_Josh_FAR": "S3",
    "L_Josh_Campus": "S4", "L_Miami1989": "A1989",
    "L_Anchor_Bodega2010": "A2010", "L_Anchor_RobberyNight": "S0",
    "L_Anchor_Chicago1900s": "A1900",
    "L_Anchor_Changan": "A0800", "L_Anchor_Steppe": "A1100",
}


def dressing_plan(map_name):
    """Pure: dressing entries for a map, as spawn specs."""
    if map_name not in DRESSING:
        raise ValueError("no dressing for map %s" % map_name)
    out = []
    for label, centre, size, mat, colour, room, states in DRESSING[map_name]:
        out.append({"map": map_name, "label": label, "centre": tuple(centre),
                    "size": tuple(size), "material": mat, "colour": colour,
                    "room": room, "states": list(states) if states else None})
    return out


def apply_dressing(w, map_name):
    """Editor: spawn the dressing boxes for a map, tagged
    ECHO.Dress.<map>.<label> (+ ECHO.State.<sid> per state).
    Materials come from materials.get() — a missing Fab override
    falls back to the generated material (None = greybox box).
    Returns the spawned actors (empty offline)."""
    if unreal is None:
        return []
    from . import util as U
    from . import materials as M
    spawned = []
    for spec in dressing_plan(map_name):
        try:
            mat = None
            try:
                mat = M.get(spec["material"])
            except Exception:
                mat = None
            a = U.box(spec["centre"], spec["size"], mat,
                      label="Dress_%s" % spec["label"], folder="Design/Dressing")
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
                U.warn("dressing tagging %s: %s" % (spec["label"], exc))
            spawned.append(a)
        except Exception as exc:
            U.warn("dressing %s (%s): %s" % (spec["label"], map_name, exc))
    U.log("dressing applied: %s (%d items)" % (map_name, len(spawned)))
    return spawned


def validate_visual_design():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    # Palettes: every state in timeline.py has one, every anchor too.
    try:
        from . import timeline as TL
        for sid in TL.STATES:
            if sid not in PALETTES:
                errors.append("no palette for timeline state %s" % sid)
    except Exception as exc:
        errors.append("palette state check failed: %s" % exc)
    for sid, p in PALETTES.items():
        for key in ("sky", "fog", "sun", "practical_kelvin", "saturation",
                    "grain", "ev", "accents", "weather", "mood"):
            if key not in p:
                errors.append("palette %s missing %s" % (sid, key))
        if not (0.0 < p.get("saturation", 0) <= 1.5):
            errors.append("palette %s saturation %s out of range" % (sid, p.get("saturation")))
        if not (0.0 <= p.get("grain", -1) <= 0.5):
            errors.append("palette %s grain %s out of range" % (sid, p.get("grain")))
        ev = p.get("ev", (0, 0))
        if not (ev[0] < ev[1]):
            errors.append("palette %s ev range %s is inverted" % (sid, ev))
        for acc in p.get("accents", []):
            if not _HEX.match(acc):
                errors.append("palette %s accent %s is not a hex colour" % (sid, acc))
        if p.get("mockup") and not p["mockup"].endswith(".png"):
            errors.append("palette %s mockup %s is not a frame" % (sid, p["mockup"]))
        try:
            post_process_for(sid)
        except Exception as exc:
            errors.append("palette %s post-process failed: %s" % (sid, exc))
    # Materials: hooks unique, licences named, priorities 1-3.
    hooks = {}
    for key, m in MATERIAL_CATALOGUE.items():
        if m["hook"] in hooks:
            errors.append("material hook %s used by %s and %s" % (m["hook"], hooks[m["hook"]], key))
        hooks[m["hook"]] = key
        if m["priority"] not in (1, 2, 3):
            errors.append("material %s priority %s out of range" % (key, m["priority"]))
        if not m.get("licence") or not m.get("fab_search"):
            errors.append("material %s missing licence / fab search" % key)
    # Dressing: material exists, colour is hex, centre in map bounds,
    # states are real, no banned brand in any label.
    try:
        from . import intro_beats as IB
        from . import quest_beats as QB
        from . import josh_beats as JB
        from . import anchors_beats as AB
        from . import timeline as TL
        bounds = {}
        bounds.update(IB.MAP_BOUNDS)
        bounds.update(QB.MAP_BOUNDS)
        bounds.update(JB.MAP_BOUNDS)
        bounds.update(AB.MAP_BOUNDS)
        bounds["L_Prologue_Gala"] = (0.0, 6000.0, -2000.0, 2000.0, 0.0, 1400.0)
        bounds["L_Trial1_Riverside2008"] = (-2850.0, 2350.0, -1500.0, 4200.0, 0.0, 900.0)
    except Exception as exc:
        errors.append("dressing bounds check failed: %s" % exc)
        bounds = {}
    for map_name, items in DRESSING.items():
        if map_name not in bounds:
            errors.append("dressing map %s has no bounds to check against" % map_name)
            continue
        if map_name not in MAP_PALETTE:
            errors.append("dressing map %s has no default palette" % map_name)
        mnx, mxx, mny, mxy = bounds[map_name][:4]
        seen = set()
        for label, centre, size, mat, colour, room, states in items:
            if label in seen:
                errors.append("dressing %s has two items called %s" % (map_name, label))
            seen.add(label)
            if mat not in MATERIAL_CATALOGUE:
                errors.append("dressing %s.%s names unknown material %s" % (map_name, label, mat))
            if not _HEX.match(colour):
                errors.append("dressing %s.%s colour %s is not hex" % (map_name, label, colour))
            if not (mnx <= centre[0] <= mxx and mny <= centre[1] <= mxy):
                errors.append("dressing %s.%s centre %s outside bounds" % (map_name, label, centre))
            if any(s <= 0 for s in size):
                errors.append("dressing %s.%s size %s is not positive" % (map_name, label, size))
            if states and any(s not in TL.STATES for s in states):
                errors.append("dressing %s.%s names unknown state %s" % (map_name, label, states))
            for banned in BANNED_BRANDS:
                if banned.lower() in label.lower():
                    errors.append("dressing %s.%s uses banned brand %s" % (map_name, label, banned))
    return errors
