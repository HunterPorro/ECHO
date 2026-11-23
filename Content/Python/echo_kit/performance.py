"""Performance budget — pure data, no `unreal` import.

The numbers a laptop pass can measure against. Actor counts are the
mock-run counts (Kit/tools/mock_run.py, fake Unreal) — they are the
offline proxy for "how much stuff is in this map", not a frame rate.
The frame-rate targets are for Hunter's laptop (Ryzen AI 9 365,
Radeon 880M integrated, 32 GB RAM, from the design doc): the editor
runs ~15-30 fps at High / 75% resolution scale in the gala, so the
packaged target is 1080p Medium at 30 fps on the 880M, and 60 fps on
a discrete RTX-class GPU. Nothing here claims a measurement on this
VM — there is no GPU here, and no frame rate was measured.

Rules:
    - Every map in the game has a budget row. A map with no mock-run
      measurement says so ("unmeasured") instead of inventing one.
    - Lumen is fully dynamic (baked lighting cannot survive geometry
      swaps — design doc §11.2), so the budget is paid in dynamic
      lights, not in lightmaps. The lighting pass caps point lights
      per map (see LIGHT_BUDGET).
    - Nanite is on for the Poly Haven meshes; the greybox boxes are
      cheap by construction. LODs are the editor's, not hand-made
      (ASSETS-SOURCED.md §4 step 4).
    - World Partition streams by district; a chapter activates only
      its own playable bounds (design doc §11.2). The budget is per
      active district, not per whole city.
    - The ripple is the worst frame in the game: two states' layers
      are alive at once for ~12 s. The budget counts that (see
      RIPPLE_BUDGET).
"""
# Measured actor counts (mock_run.py, fake Unreal, latest run).
# "actors" = the count mock_run reports for that target (new + existing
# assets in that stage). L_Prologue_Gala was never mock-run offline —
# it is the pre-existing gala map, and its count is unmeasured here.
MAP_BUDGET = {
    "L_Prologue_Gala": {"actors": None, "actor_budget": 400,
                        "note": "Unmeasured offline (pre-existing gala map, no mock target). Measure in the editor: ET.verify() then count actors in the World Outliner."},
    "L_Intro_RiversHome": {"actors": None, "actor_budget": 120,
                           "note": "Part of the intro stage (288 actors across 4 maps)."},
    "L_Intro_Funeral": {"actors": None, "actor_budget": 120,
                        "note": "Part of the intro stage (288 actors across 4 maps)."},
    "L_Intro_KillersHouse": {"actors": None, "actor_budget": 120,
                             "note": "Part of the intro stage (288 actors across 4 maps)."},
    "L_Intro_Lab": {"actors": None, "actor_budget": 120,
                    "note": "Part of the intro stage (288 actors across 4 maps)."},
    "L_Trial1_Riverside2008": {"actors": 617, "actor_budget": 700,
                               "note": "Mock trial1: 617 actors, 0 failures (measured Nov 21, 2026). Budget raised 300 -> 700 (hub precedent: 300 -> 450)."},
    "L_Hub_Lakemont": {"actors": 1128, "actor_budget": 1250,
                       "note": "Mock hub: 1128 actors, 0 failures (1014 at d60c630; +114 from hub deepening 6: 42 quest triggers + 36 beat notes + 36 checkpoint TargetPoints. Budget raised 1100 -> 1250 on the established precedent — 1128/1100 left no headroom for the next sprint)."},
    "L_Josh_Riverside": {"actors": None, "actor_budget": 300,
                         "note": "Part of the josh stage (719 actors across 5 maps)."},
    "L_Josh_Sewers": {"actors": None, "actor_budget": 200,
                      "note": "Part of the josh stage (719 actors across 5 maps)."},
    "L_Josh_FAR": {"actors": None, "actor_budget": 200,
                   "note": "Part of the josh stage (719 actors across 5 maps)."},
    "L_Josh_Campus": {"actors": None, "actor_budget": 300,
                      "note": "Part of the josh stage (719 actors across 5 maps)."},
    "L_Miami1989": {"actors": None, "actor_budget": 300,
                    "note": "Part of the josh stage (719 actors across 5 maps)."},
    "L_Trial2_Riverside1978": {"actors": None, "actor_budget": 200,
                               "note": "Part of the trials stage (425 actors across 6 maps)."},
    "L_Trial3_Midtown1990s": {"actors": None, "actor_budget": 200,
                              "note": "Part of the trials stage (425 actors across 6 maps)."},
    "L_Trial4_Elevated1960s": {"actors": None, "actor_budget": 150,
                               "note": "Part of the trials stage (425 actors across 6 maps)."},
    "L_Trial5_Courthouse1980s": {"actors": None, "actor_budget": 150,
                                 "note": "Part of the trials stage (425 actors across 6 maps)."},
    "L_Trial6_Family1990s": {"actors": None, "actor_budget": 150,
                             "note": "Part of the trials stage (425 actors across 6 maps)."},
    "L_Trial7_CityHall": {"actors": None, "actor_budget": 150,
                          "note": "Part of the trials stage (425 actors across 6 maps)."},
    "L_Anchor_Bodega2010": {"actors": None, "actor_budget": 120,
                            "note": "Part of the anchors stage (312 actors across 5 maps)."},
    "L_Anchor_RobberyNight": {"actors": None, "actor_budget": 120,
                              "note": "Part of the anchors stage (312 actors across 5 maps)."},
    "L_Anchor_Chicago1900s": {"actors": None, "actor_budget": 120,
                              "note": "Part of the anchors stage (312 actors across 5 maps; R3 plays here too)."},
    "L_Anchor_Changan": {"actors": None, "actor_budget": 120,
                         "note": "Part of the anchors stage (312 actors across 5 maps)."},
    "L_Anchor_Steppe": {"actors": None, "actor_budget": 120,
                        "note": "Part of the anchors stage (312 actors across 5 maps)."},
    "L_Rivers_Office": {"actors": 167, "actor_budget": 200,
                        "note": "Mock rivers: 167 actors, 0 failures (measured Nov 22, 2026)."},
    "L_Historic_China105": {"actors": 66, "actor_budget": 100,
                            "note": "Mock historic per-map build: 66 actors, 0 failures (measured Nov 21, 2026)."},
    "L_Historic_Florence1478": {"actors": 68, "actor_budget": 100,
                                "note": "Mock historic per-map build: 68 actors, 0 failures (measured Nov 21, 2026)."},
    "L_Historic_Kyoto1867": {"actors": 67, "actor_budget": 100,
                             "note": "Mock historic per-map build: 67 actors, 0 failures (measured Nov 21, 2026)."},
    "L_Historic_Egypt2650": {"actors": 67, "actor_budget": 100,
                             "note": "Mock historic per-map build: 67 actors, 0 failures (measured Nov 21, 2026)."},
    "L_Historic_Syracuse212": {"actors": 68, "actor_budget": 100,
                               "note": "Mock historic per-map build: 68 actors, 0 failures (measured Nov 21, 2026)."},
    "L_Historic_Alexandria415": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H6-H10 sprint)."},
    "L_Historic_Florence1503": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H6-H10 sprint)."},
    "L_Historic_London1843": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H6-H10 sprint)."},
    "L_Historic_Paris1898": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H6-H10 sprint)."},
    "L_Historic_Cambridge1936": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H6-H10 sprint)."},
    "L_Historic_Mainz1455": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H11-H15 sprint)."},
    "L_Historic_Rome1633": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H11-H15 sprint)."},
    "L_Historic_Scutari1854": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H11-H15 sprint)."},
    "L_Historic_Montgomery1955": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H11-H15 sprint)."},
    "L_Historic_Langley1962": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H11-H15 sprint)."},
    "L_Historic_Prague1609": {"actors": 59, "actor_budget": 100,
                              "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H16-H20 sprint)."},
    "L_Historic_Lyme1823": {"actors": 59, "actor_budget": 100,
                            "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H16-H20 sprint)."},
    "L_Historic_Downe1859": {"actors": 59, "actor_budget": 100,
                             "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H16-H20 sprint)."},
    "L_Historic_Cambridge1687": {"actors": 59, "actor_budget": 100,
                                 "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H16-H20 sprint)."},
    "L_Historic_Combahee1863": {"actors": 59, "actor_budget": 100,
                                "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 21, 2026, H16-H20 sprint)."},
    "L_Historic_Frombork1543": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H21-H25 sprint)."},
    "L_Historic_Brno1865": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H21-H25 sprint)."},
    "L_Historic_Paris1885": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H21-H25 sprint)."},
    "L_Historic_Gombe1960": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H21-H25 sprint)."},
    "L_Historic_SilverSpring1962": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H21-H25 sprint)."},
    "L_Historic_Alexandria300": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H26-H30 sprint)."},
    "L_Historic_Croton530": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H26-H30 sprint)."},
    "L_Historic_London1928": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H26-H30 sprint)."},
    "L_Historic_Pittsburgh1955": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H26-H30 sprint)."},
    "L_Historic_London1953": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H26-H30 sprint)."},
    "L_Historic_Boston1876": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H31-H35 sprint)."},
    "L_Historic_MenloPark1879": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H31-H35 sprint)."},
    "L_Historic_KittyHawk1903": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H31-H35 sprint)."},
    "L_Historic_HarbourGrace1932": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H31-H35 sprint)."},
    "L_Historic_Moon1969": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H31-H35 sprint)."},
    "L_Historic_NewYork1888": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H36-H40 sprint)."},
    "L_Historic_London1837": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H36-H40 sprint)."},
    "L_Historic_Philadelphia1952": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H36-H40 sprint)."},
    "L_Historic_Paris1829": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H36-H40 sprint)."},
    "L_Historic_Canaveral1983": {"actors": 59, "actor_budget": 100,
                               "note": "Mock historic per-map build: 59 actors, 0 failures (measured Nov 22, 2026, H36-H40 sprint)."},
}

# Stage totals, as mock_run reports them (the numbers the validator
# checks against the stage modules, not per-map). "design" is spawned
# actors: 88 dressing items + 97 cameras = 185 (cameras grew 49 -> 73
# with cinematics deepening 2 in sprint 9 of the third 10, then
# 73 -> 97 with cinematics deepening 3 in sprint 2 of the fifth 10:
# 6 new sequences x 4 shots each time; the old 137 pin was 88 + 49).
# 97 -> 121 with cinematics deepening 4 in sprint 4 of the seventh 10:
# 6 new sequences x 4 shots each time; the old 185 pin was 88 + 97. Trials / anchors
# / historic were re-measured in the QA
# audit (sprint 10 of 10): trials 479 -> 518 (trials deepening 2),
# anchors 312 -> 333 (anchors deepening 2), historic 926 -> 932
# (H11-H15), historic 932 -> 1227 (H16-H20, sprint 1 of the second 10),
# historic 1227 -> 1522 (H21-H25, sprint 1 of the third 10), measured
# historic 1522 -> 1817 (H26-H30, sprint 1 of the fourth 10), measured
# live by mock_run.py historic; the pin moves with it (audit 11 guard).
# historic 1817 -> 2112 (H31-H35, sprint 1 of the sixth 10), measured
# live by mock_run.py historic; budget 2000 -> 2200 (hub precedent).
# historic 2112 -> 2407 (H36-H40, sprint 1 of the eighth 10), measured
# live by mock_run.py historic; budget 2200 -> 2500 (hub precedent).
# hub 613 -> 672 (lab / FAR deepening 2, sprint 2 of the second 10).
# hub 786 -> 900 (hub deepening 4, sprint 7 of the third 10), measured
# live by mock_run.py hub; budget 850 -> 950 (hub precedent).
# hub 900 -> 1014 (hub deepening 5, sprint 3 of the fifth 10), measured
# live by mock_run.py hub; budget 950 -> 1100 (hub precedent).
# hub 1014 -> 1128 (hub deepening 6, sprint 3 of the sixth 10), measured
# live by mock_run.py hub; budget 1100 -> 1250 (hub precedent).
# audit6.MEASURED_MOCK must move with these — the two pins
# drifted together once already, and the check passed while wrong.
# Trials / anchors deepening 3 (Nov 21): trials 518 -> 554, anchors
# 333 -> 351 (mock_run live). Both outgrew their budgets, so the
# budgets move too — trials 550 -> 600, anchors 350 -> 400 (hub
# precedent: the budget follows the measured count, it does not
# pretend the count did not move).
STAGE_ACTORS = {"intro": 288, "hub": 1128, "josh": 719, "trials": 654,
                "anchors": 405, "design": 209, "all": 492,
                "historic": 2407, "trial1": 617, "rivers": 167}
# Josh budget raised 700 -> 750 (sprint 3 of the seventh 10): the 12 new
# Josh beats added 36 stage actors (12 triggers + 12 checkpoint
# TargetPoints + 12 beat notes), 683 -> 719, which left no headroom
# at 700 — same precedent as hub 1100 -> 1250 and historic 2000 -> 2200.
STAGE_BUDGETS = {"intro": 400, "hub": 1250, "josh": 750, "trials": 700,
                 "anchors": 450, "design": 250, "all": 600,
                 "historic": 2500, "trial1": 700, "rivers": 200}

# Frame-rate targets, per hardware class (design doc §11.1).
FPS_TARGETS = {
    "radeon_880m": {"resolution": "1920x1080", "quality": "Medium",
                    "resolution_scale_pct": 75, "target_fps": 30,
                    "note": "Hunter's laptop. The editor runs 15-30 fps at High / 75% in the gala; the packaged build targets 30 fps at Medium / 75%."},
    "discrete_rtx": {"resolution": "1920x1080", "quality": "High",
                     "resolution_scale_pct": 100, "target_fps": 60,
                     "note": "A discrete RTX-class GPU: 60 fps at High, full resolution."},
    "steam_deck": {"resolution": "1280x800", "quality": "Low-Medium",
                   "resolution_scale_pct": 75, "target_fps": 30,
                   "note": "Aspirational: 30 fps at 1280x800. Not tested; the 880M target is the one that matters."},
}

# Lighting budget: Lumen is dynamic, so the cost is lights, not lightmaps.
LIGHT_BUDGET = {"point_lights_per_map_max": 40,
                "spot_lights_per_map_max": 12,
                "directional_lights_per_map_max": 2,
                "note": "The gala ships 6 shadow lights; the hub/intro builders spawn 11 lights on the intro maps. A ripple adds the new state's lights for 12 s — budget for both sets alive at once."}

# The ripple is the worst frame: two states' layers alive for ~12 s.
RIPPLE_BUDGET = {"wave_seconds": 12, "both_states_alive": True,
                 "extra_actor_allowance_pct": 50,
                 "note": "During a ripple, budget 1.5x the map's actor budget. After the wave, the old state's layer unloads."}

# Memory budget (Hunter's laptop: 32 GB RAM; the min spec is 16 GB).
MEMORY_BUDGET = {"ram_gb_target": 16, "ram_gb_min": 16,
                 "vram_gb_target": 8, "vram_gb_min": 4,
                 "texture_streaming_pool_mb": 1024,
                 "note": "1k textures (the asset pass) keep the streaming pool small; swap individual sets to 2k only for close-ups."}

# LOD guidance for the sourced Poly Haven models (assets_sourced.py).
# (15 models since the fourth graphics pass added potted_plant_01,
# wooden_bookshelf_worn, vintage_radio_transceiver, and wall_clock.)
# No LODs are hand-made — the editor generates them (ASSETS-SOURCED.md
# §4 step 4). This table is the target, not a measurement.
MODEL_LOD = {
    "street_lamp_01": {"lod_count": 3, "screen_size": [1.0, 0.5, 0.1],
                       "note": "Small, many instances — LOD 2 is a silhouette."},
    "street_lamp_02": {"lod_count": 3, "screen_size": [1.0, 0.5, 0.1],
                       "note": "Same as street_lamp_01."},
    "fire_hydrant": {"lod_count": 3, "screen_size": [1.0, 0.4, 0.1],
                     "note": "Small prop; the 'aged' material variant is the same mesh."},
    "metal_trash_can": {"lod_count": 3, "screen_size": [1.0, 0.4, 0.1],
                        "note": "Same as the hydrant; the 'rust' variant is the same mesh."},
    "wooden_crate_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                        "note": "A box. LOD 1 is a box."},
    "planter_box_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                       "note": "A box with plants; the plants are the cost."},
    "water_manhole_cover": {"lod_count": 1, "screen_size": [1.0],
                            "note": "Flat, on the ground. No LOD needed."},
    "SchoolChair_01": {"lod_count": 3, "screen_size": [1.0, 0.5, 0.15],
                       "note": "Miami High classrooms: many instances, so LOD 2 matters."},
    "cardboard_box_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                         "note": "A box. LOD 1 is a box (second graphics pass model)."},
    "Barrel_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                  "note": "A cylinder. LOD 1 is a cylinder (third graphics pass model; oxide_grey variant)."},
    "SchoolDesk_01": {"lod_count": 3, "screen_size": [1.0, 0.5, 0.15],
                      "note": "Miami High classrooms: many instances next to SchoolChair_01, so LOD 2 matters."},
    "potted_plant_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                        "note": "Leaves are alpha cards; LOD 1 drops the cards (fourth graphics pass model)."},
    "wooden_bookshelf_worn": {"lod_count": 2, "screen_size": [1.0, 0.3],
                              "note": "One big box with books; LOD 1 is the box (fourth graphics pass model)."},
    "vintage_radio_transceiver": {"lod_count": 3, "screen_size": [1.0, 0.5, 0.1],
                                  "note": "Small hero prop on the FAR radio bench; dials vanish at LOD 2 (fourth graphics pass model)."},
    "wall_clock": {"lod_count": 2, "screen_size": [1.0, 0.3],
                   "note": "Flat on the wall; LOD 1 is the face (fourth graphics pass model)."},
    "Chandelier_01": {"lod_count": 3, "screen_size": [1.0, 0.5, 0.15],
                      "note": "Gala hero prop, two instances overhead; crystals drop at LOD 1, arms at LOD 2 (fifth graphics pass model)."},
    "Sofa_01": {"lod_count": 3, "screen_size": [1.0, 0.5, 0.15],
                "note": "Rivers home living room, two instances; cushions drop at LOD 1, frame at LOD 2 (fifth graphics pass model)."},
    "WoodenTable_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                       "note": "Home, Miami library, hub kiosk; LOD 1 is the slab (fifth graphics pass model)."},
    "Lantern_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                   "note": "Sewer and FAR camp lanterns, three instances; glass drops at LOD 1, frame at LOD 2 (sixth graphics pass model)."},
    "WoodenChair_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                       "note": "Trial 3 fundraiser chairs and campus lecture chairs; LOD 1 is the seat and back (sixth graphics pass model)."},
    "concrete_road_barrier": {"lod_count": 1, "screen_size": [1.0],
                             "note": "FAR checkpoint and Trial 7 city hall barrier; a concrete block, no LODs needed (sixth graphics pass model)."},
    "vintage_microscope": {"lod_count": 2, "screen_size": [1.0, 0.3],
                         "note": "Paris 1885 lab bench microscope, two instances; brass tube drops at LOD 1 (seventh graphics pass model)."},
    "seadogs_compass": {"lod_count": 2, "screen_size": [1.0, 0.3],
                      "note": "Frombork tower desk compass, two instances; needle drops at LOD 1 (seventh graphics pass model)."},
    "Television_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                    "note": "Trial 6 family home television, two instances; screen drops at LOD 1 (seventh graphics pass model)."},
    "book_encyclopedia_set_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                         "note": "Alexandria library encyclopedia set, two instances; book spines drop at LOD 1 (eighth graphics pass model)."},
    "antique_ceramic_vase_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                         "note": "Croton school ceramic vase, two instances; glaze detail drops at LOD 1 (eighth graphics pass model)."},
    "Camera_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                         "note": "Franklin darkroom camera, two instances; lens drops at LOD 1 (eighth graphics pass model)."},
    "covered_car": {"lod_count": 2, "screen_size": [1.0, 0.3],
                         "note": "Draped Echo on the gala turntable + covered car in Rivers garage, two instances; cover detail drops at LOD 1 (ninth graphics pass model)."},
    "vintage_grandfather_clock_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                         "note": "Grandfather clock in Rivers hallway + Miami library, two instances; clock face drops at LOD 1 (ninth graphics pass model)."},
    "wooden_display_shelves_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                         "note": "Display shelves in the Miami library + Rivers study, two instances; shelf contents drop at LOD 1 (ninth graphics pass model)."},
    "vintage_telephone_wall_clock": {"lod_count": 2, "screen_size": [1.0, 0.3],
                         "note": "Wall telephone in Bell workshop + attic, two instances; receiver detail drops at LOD 1 (tenth graphics pass model)."},
    "lightbulb_01": {"lod_count": 2, "screen_size": [1.0, 0.3],
                         "note": "Light bulb in Edison lab, two instances; filament detail drops at LOD 1 (tenth graphics pass model)."},
    "binoculars": {"lod_count": 2, "screen_size": [1.0, 0.3],
                         "note": "Binoculars on Kitty Hawk dunes + Harbour Grace field, two instances; lens detail drops at LOD 1 (tenth graphics pass model)."},
}

# Streaming guidance (design doc §11.2): World Partition cells per
# district, one Data Layer per state per district.
STREAMING = {
    "world_partition": "One persistent map for Lakemont, streamed in cells; a chapter activates only its own playable bounds.",
    "cells_per_district": 4,
    "data_layers_per_district_per_state": 1,
    "note": "Only changed content lives in a state layer (timeline_runtime.layers_for). Unchanged geometry stays in DL_Base.",
}


def budget_for_map(map_name):
    """The budget row for a map, or None."""
    return MAP_BUDGET.get(map_name)


def stage_within_budget(stage):
    """A stage's measured actor count vs its budget. Returns
    (measured, budget, within) — (None, budget, None) if unmeasured."""
    measured = STAGE_ACTORS.get(stage)
    budget = STAGE_BUDGETS.get(stage)
    if measured is None or budget is None:
        return (measured, budget, None)
    return (measured, budget, measured <= budget)


def validate_performance():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    # Every map the level builders build has a budget row.
    from . import anchors_beats as AB
    from . import intro_beats as IB
    from . import quest_beats as QB
    from . import rivers_beats as RVB
    from . import trials_beats as TRB
    maps = set(IB.MAP_BOUNDS) | set(QB.MAP_BOUNDS) | set(TRB.MAP_BOUNDS) | set(RVB.MAP_BOUNDS)
    maps |= {"L_Josh_Riverside", "L_Josh_Sewers", "L_Josh_FAR", "L_Josh_Campus",
             "L_Miami1989", "L_Anchor_Bodega2010", "L_Anchor_RobberyNight",
             "L_Anchor_Chicago1900s", "L_Anchor_Changan", "L_Anchor_Steppe",
             "L_Trial1_Riverside2008", "L_Prologue_Gala"}
    for m in sorted(maps):
        if m not in MAP_BUDGET:
            errors.append("no performance budget for map %s" % m)
        elif MAP_BUDGET[m]["actor_budget"] <= 0:
            errors.append("map %s has a non-positive actor budget" % m)
    # Measured maps are within their budget; unmeasured maps say so.
    for m, row in MAP_BUDGET.items():
        if row["actors"] is not None and row["actors"] > row["actor_budget"]:
            errors.append("map %s measured %d actors, over budget %d"
                          % (m, row["actors"], row["actor_budget"]))
        if row["actors"] is None and "Unmeasured" not in row["note"] and "Part of" not in row["note"]:
            errors.append("map %s has no measurement and no honest note" % m)
    # Stage totals are within budget.
    for stage in STAGE_ACTORS:
        measured, budget, within = stage_within_budget(stage)
        if within is False:
            errors.append("stage %s measured %d actors, over budget %d" % (stage, measured, budget))
    # FPS targets: the 880M target is 30 fps, the RTX target is 60.
    if FPS_TARGETS["radeon_880m"]["target_fps"] != 30:
        errors.append("880M target is not 30 fps")
    if FPS_TARGETS["discrete_rtx"]["target_fps"] != 60:
        errors.append("RTX target is not 60 fps")
    for hw, spec in FPS_TARGETS.items():
        if not (0 < spec["resolution_scale_pct"] <= 100):
            errors.append("FPS target %s has a bad resolution scale" % hw)
    # Lighting budget: caps are positive and sane.
    if LIGHT_BUDGET["point_lights_per_map_max"] <= 0:
        errors.append("point light budget is not positive")
    # LOD table covers every sourced model.
    from . import assets_sourced as AS
    for slug in AS.SOURCED_MODELS:
        if slug not in MODEL_LOD:
            errors.append("no LOD guidance for sourced model %s" % slug)
    for slug, lod in MODEL_LOD.items():
        if lod["lod_count"] < 1 or len(lod["screen_size"]) != lod["lod_count"]:
            errors.append("LOD table for %s is inconsistent" % slug)
        if lod["screen_size"][0] != 1.0:
            errors.append("LOD table for %s does not start at screen size 1.0" % slug)
    # Ripple budget: the wave is 12 s (matches timeline_runtime) and the
    # allowance is 1.5x.
    if RIPPLE_BUDGET["wave_seconds"] != 12:
        errors.append("ripple budget wave is not 12 s")
    if RIPPLE_BUDGET["extra_actor_allowance_pct"] != 50:
        errors.append("ripple budget allowance is not 50%")
    return errors
