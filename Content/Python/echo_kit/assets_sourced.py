"""Sourced assets — what is actually on disk in Content/ECHO/Imported/.

Generated from Content/ECHO/Imported/MANIFEST.json (Nov 21, 2026):
15 Poly Haven CC0 textures + 8 Poly Haven CC0 FBX models + 2 in-repo
derived textures. This module is the wiring record: every sourced
file, the catalogue key it fills, its licence, and the /Game/... path
it will have once Hunter imports it in Unreal Editor.

Nothing here claims an import happened — no .uasset exists for any
of this yet. The import checklist is Docs/ASSETS-SOURCED.md §4.

    python3 assets_sourced.py        # run the on-disk check standalone
"""
import os

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# REPO resolves to the ECHO project root (…/echo_kit -> …/Content/Python -> ECHO).

SOURCED_ASSETS = {'MI_ArtDeco_Tile': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/patterned_terracotta_tiling/patterned_terracotta_tiling_diff_1k.jpg',
                               'normal': 'Content/ECHO/Imported/PolyHaven/Textures/patterned_terracotta_tiling/patterned_terracotta_tiling_normal_1k.jpg',
                               'rough': 'Content/ECHO/Imported/PolyHaven/Textures/patterned_terracotta_tiling/patterned_terracotta_tiling_rough_1k.jpg'},
                     'licence': 'CC0',
                     'slug': 'patterned_terracotta_tiling',
                     'source': 'Poly Haven',
                     'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/patterned_terracotta_tiling/T_patterned_terracotta_tiling_Diff',
                                      'normal': '/Game/ECHO/Imported/PolyHaven/Textures/patterned_terracotta_tiling/T_patterned_terracotta_tiling_Normal',
                                      'rough': '/Game/ECHO/Imported/PolyHaven/Textures/patterned_terracotta_tiling/T_patterned_terracotta_tiling_Rough'}},
 'MI_Asphalt_Cracked': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/asphalt_06/asphalt_06_diff_1k.jpg',
                                  'normal': 'Content/ECHO/Imported/PolyHaven/Textures/asphalt_06/asphalt_06_normal_1k.jpg',
                                  'rough': 'Content/ECHO/Imported/PolyHaven/Textures/asphalt_06/asphalt_06_rough_1k.jpg'},
                        'licence': 'CC0',
                        'slug': 'asphalt_06',
                        'source': 'Poly Haven',
                        'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/asphalt_06/T_asphalt_06_Diff',
                                         'normal': '/Game/ECHO/Imported/PolyHaven/Textures/asphalt_06/T_asphalt_06_Normal',
                                         'rough': '/Game/ECHO/Imported/PolyHaven/Textures/asphalt_06/T_asphalt_06_Rough'}},
 'MI_Asphalt_Wet': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/asphalt_01/asphalt_01_diff_1k.jpg',
                              'normal': 'Content/ECHO/Imported/PolyHaven/Textures/asphalt_01/asphalt_01_normal_1k.jpg',
                              'rough': 'Content/ECHO/Imported/PolyHaven/Textures/asphalt_01/asphalt_01_rough_1k.jpg'},
                    'licence': 'CC0',
                    'slug': 'asphalt_01',
                    'source': 'Poly Haven',
                    'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/asphalt_01/T_asphalt_01_Diff',
                                     'normal': '/Game/ECHO/Imported/PolyHaven/Textures/asphalt_01/T_asphalt_01_Normal',
                                     'rough': '/Game/ECHO/Imported/PolyHaven/Textures/asphalt_01/T_asphalt_01_Rough'}},
 'MI_Brick_Red': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/red_brick/red_brick_diff_1k.jpg',
                            'normal': 'Content/ECHO/Imported/PolyHaven/Textures/red_brick/red_brick_normal_1k.jpg',
                            'rough': 'Content/ECHO/Imported/PolyHaven/Textures/red_brick/red_brick_rough_1k.jpg'},
                  'licence': 'CC0',
                  'slug': 'red_brick',
                  'source': 'Poly Haven',
                  'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/red_brick/T_red_brick_Diff',
                                   'normal': '/Game/ECHO/Imported/PolyHaven/Textures/red_brick/T_red_brick_Normal',
                                   'rough': '/Game/ECHO/Imported/PolyHaven/Textures/red_brick/T_red_brick_Rough'}},
 'MI_Brick_Scorched': {'files': {'diff': 'Content/ECHO/Imported/Derived/scorched_brick/scorched_brick_diff_1k.jpg'},
                       'licence': 'in-repo (CC0-derived)',
                       'shared_maps': 'rough + normal shared with red_brick',
                       'slug': 'scorched_brick',
                       'source': 'in-repo derived (Poly Haven red_brick, CC0)',
                       'unreal_paths': {'diff': '/Game/ECHO/Imported/Derived/scorched_brick/T_scorched_brick_Diff'}},
 'MI_Concrete_Rough': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/concrete_wall_001/concrete_wall_001_diff_1k.jpg',
                                 'normal': 'Content/ECHO/Imported/PolyHaven/Textures/concrete_wall_001/concrete_wall_001_normal_1k.jpg',
                                 'rough': 'Content/ECHO/Imported/PolyHaven/Textures/concrete_wall_001/concrete_wall_001_rough_1k.jpg'},
                       'licence': 'CC0',
                       'slug': 'concrete_wall_001',
                       'source': 'Poly Haven',
                       'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/concrete_wall_001/T_concrete_wall_001_Diff',
                                        'normal': '/Game/ECHO/Imported/PolyHaven/Textures/concrete_wall_001/T_concrete_wall_001_Normal',
                                        'rough': '/Game/ECHO/Imported/PolyHaven/Textures/concrete_wall_001/T_concrete_wall_001_Rough'}},
 'MI_Concrete_Wet': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/concrete_pavement_02/concrete_pavement_02_diff_1k.jpg',
                               'normal': 'Content/ECHO/Imported/PolyHaven/Textures/concrete_pavement_02/concrete_pavement_02_normal_1k.jpg',
                               'rough': 'Content/ECHO/Imported/PolyHaven/Textures/concrete_pavement_02/concrete_pavement_02_rough_1k.jpg'},
                     'licence': 'CC0',
                     'slug': 'concrete_pavement_02',
                     'source': 'Poly Haven',
                     'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/concrete_pavement_02/T_concrete_pavement_02_Diff',
                                      'normal': '/Game/ECHO/Imported/PolyHaven/Textures/concrete_pavement_02/T_concrete_pavement_02_Normal',
                                      'rough': '/Game/ECHO/Imported/PolyHaven/Textures/concrete_pavement_02/T_concrete_pavement_02_Rough'}},
 'MI_Floor_BlackMarble': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/granite_tile/granite_tile_diff_1k.jpg',
                                    'normal': 'Content/ECHO/Imported/PolyHaven/Textures/granite_tile/granite_tile_normal_1k.jpg',
                                    'rough': 'Content/ECHO/Imported/PolyHaven/Textures/granite_tile/granite_tile_rough_1k.jpg'},
                          'licence': 'CC0',
                          'slug': 'granite_tile',
                          'source': 'Poly Haven',
                          'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/granite_tile/T_granite_tile_Diff',
                                           'normal': '/Game/ECHO/Imported/PolyHaven/Textures/granite_tile/T_granite_tile_Normal',
                                           'rough': '/Game/ECHO/Imported/PolyHaven/Textures/granite_tile/T_granite_tile_Rough'}},
 'MI_Marble_White': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/marble_01/marble_01_diff_1k.jpg',
                               'normal': 'Content/ECHO/Imported/PolyHaven/Textures/marble_01/marble_01_normal_1k.jpg',
                               'rough': 'Content/ECHO/Imported/PolyHaven/Textures/marble_01/marble_01_rough_1k.jpg'},
                     'licence': 'CC0',
                     'slug': 'marble_01',
                     'source': 'Poly Haven',
                     'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/marble_01/T_marble_01_Diff',
                                      'normal': '/Game/ECHO/Imported/PolyHaven/Textures/marble_01/T_marble_01_Normal',
                                      'rough': '/Game/ECHO/Imported/PolyHaven/Textures/marble_01/T_marble_01_Rough'}},
 'MI_Metal_Corrugated': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/corrugated_iron/corrugated_iron_diff_1k.jpg',
                                   'normal': 'Content/ECHO/Imported/PolyHaven/Textures/corrugated_iron/corrugated_iron_normal_1k.jpg',
                                   'rough': 'Content/ECHO/Imported/PolyHaven/Textures/corrugated_iron/corrugated_iron_rough_1k.jpg'},
                         'licence': 'CC0',
                         'slug': 'corrugated_iron',
                         'source': 'Poly Haven',
                         'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/corrugated_iron/T_corrugated_iron_Diff',
                                          'normal': '/Game/ECHO/Imported/PolyHaven/Textures/corrugated_iron/T_corrugated_iron_Normal',
                                          'rough': '/Game/ECHO/Imported/PolyHaven/Textures/corrugated_iron/T_corrugated_iron_Rough'}},
 'MI_Palm_Trunk': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/palm_bark/palm_bark_diff_1k.jpg',
                             'normal': 'Content/ECHO/Imported/PolyHaven/Textures/palm_bark/palm_bark_normal_1k.jpg',
                             'rough': 'Content/ECHO/Imported/PolyHaven/Textures/palm_bark/palm_bark_rough_1k.jpg'},
                   'licence': 'CC0',
                   'slug': 'palm_bark',
                   'source': 'Poly Haven',
                   'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/palm_bark/T_palm_bark_Diff',
                                    'normal': '/Game/ECHO/Imported/PolyHaven/Textures/palm_bark/T_palm_bark_Normal',
                                    'rough': '/Game/ECHO/Imported/PolyHaven/Textures/palm_bark/T_palm_bark_Rough'}},
 'MI_Paper_Ledger': {'files': {'diff': 'Content/ECHO/Imported/Derived/aged_paper/aged_paper_diff_1k.jpg',
                               'rough': 'Content/ECHO/Imported/Derived/aged_paper/aged_paper_rough_1k.jpg'},
                     'licence': 'in-repo (made from scratch)',
                     'slug': 'aged_paper',
                     'source': 'in-repo procedural',
                     'unreal_paths': {'diff': '/Game/ECHO/Imported/Derived/aged_paper/T_aged_paper_Diff',
                                      'rough': '/Game/ECHO/Imported/Derived/aged_paper/T_aged_paper_Rough'}},
 'MI_RedCarpet': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/velour_velvet/velour_velvet_diff_1k.jpg',
                            'normal': 'Content/ECHO/Imported/PolyHaven/Textures/velour_velvet/velour_velvet_normal_1k.jpg',
                            'rough': 'Content/ECHO/Imported/PolyHaven/Textures/velour_velvet/velour_velvet_rough_1k.jpg'},
                  'licence': 'CC0',
                  'slug': 'velour_velvet',
                  'source': 'Poly Haven',
                  'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/velour_velvet/T_velour_velvet_Diff',
                                   'normal': '/Game/ECHO/Imported/PolyHaven/Textures/velour_velvet/T_velour_velvet_Normal',
                                   'rough': '/Game/ECHO/Imported/PolyHaven/Textures/velour_velvet/T_velour_velvet_Rough'}},
 'MI_Snow': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/snow_01/snow_01_diff_1k.jpg',
                       'normal': 'Content/ECHO/Imported/PolyHaven/Textures/snow_01/snow_01_normal_1k.jpg',
                       'rough': 'Content/ECHO/Imported/PolyHaven/Textures/snow_01/snow_01_rough_1k.jpg'},
             'licence': 'CC0',
             'slug': 'snow_01',
             'source': 'Poly Haven',
             'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/snow_01/T_snow_01_Diff',
                              'normal': '/Game/ECHO/Imported/PolyHaven/Textures/snow_01/T_snow_01_Normal',
                              'rough': '/Game/ECHO/Imported/PolyHaven/Textures/snow_01/T_snow_01_Rough'}},
 'MI_Stone_Cemetery': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/granite_wall/granite_wall_diff_1k.jpg',
                                 'normal': 'Content/ECHO/Imported/PolyHaven/Textures/granite_wall/granite_wall_normal_1k.jpg',
                                 'rough': 'Content/ECHO/Imported/PolyHaven/Textures/granite_wall/granite_wall_rough_1k.jpg'},
                       'licence': 'CC0',
                       'slug': 'granite_wall',
                       'source': 'Poly Haven',
                       'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/granite_wall/T_granite_wall_Diff',
                                        'normal': '/Game/ECHO/Imported/PolyHaven/Textures/granite_wall/T_granite_wall_Normal',
                                        'rough': '/Game/ECHO/Imported/PolyHaven/Textures/granite_wall/T_granite_wall_Rough'}},
 'MI_Wall_Walnut': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/american_walnut_veneer/american_walnut_veneer_diff_1k.jpg',
                              'normal': 'Content/ECHO/Imported/PolyHaven/Textures/american_walnut_veneer/american_walnut_veneer_normal_1k.jpg',
                              'rough': 'Content/ECHO/Imported/PolyHaven/Textures/american_walnut_veneer/american_walnut_veneer_rough_1k.jpg'},
                    'licence': 'CC0',
                    'slug': 'american_walnut_veneer',
                    'source': 'Poly Haven',
                    'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/american_walnut_veneer/T_american_walnut_veneer_Diff',
                                     'normal': '/Game/ECHO/Imported/PolyHaven/Textures/american_walnut_veneer/T_american_walnut_veneer_Normal',
                                     'rough': '/Game/ECHO/Imported/PolyHaven/Textures/american_walnut_veneer/T_american_walnut_veneer_Rough'}},
 'MI_Wood_Floor': {'files': {'diff': 'Content/ECHO/Imported/PolyHaven/Textures/dark_wooden_planks/dark_wooden_planks_diff_1k.jpg',
                             'normal': 'Content/ECHO/Imported/PolyHaven/Textures/dark_wooden_planks/dark_wooden_planks_normal_1k.jpg',
                             'rough': 'Content/ECHO/Imported/PolyHaven/Textures/dark_wooden_planks/dark_wooden_planks_rough_1k.jpg'},
                   'licence': 'CC0',
                   'slug': 'dark_wooden_planks',
                   'source': 'Poly Haven',
                   'unreal_paths': {'diff': '/Game/ECHO/Imported/PolyHaven/Textures/dark_wooden_planks/T_dark_wooden_planks_Diff',
                                    'normal': '/Game/ECHO/Imported/PolyHaven/Textures/dark_wooden_planks/T_dark_wooden_planks_Normal',
                                    'rough': '/Game/ECHO/Imported/PolyHaven/Textures/dark_wooden_planks/T_dark_wooden_planks_Rough'}}}


SOURCED_MODELS = {'SchoolChair_01': {'fbx': 'Content/ECHO/Imported/PolyHaven/Models/SchoolChair_01/SchoolChair_01_1k.fbx',
                    'files': ['Content/ECHO/Imported/PolyHaven/Models/SchoolChair_01/SchoolChair_01_1k.fbx',
                              'Content/ECHO/Imported/PolyHaven/Models/SchoolChair_01/textures/SchoolChair_01_diff_1k.jpg',
                              'Content/ECHO/Imported/PolyHaven/Models/SchoolChair_01/textures/SchoolChair_01_metallic_1k.exr',
                              'Content/ECHO/Imported/PolyHaven/Models/SchoolChair_01/textures/SchoolChair_01_nor_gl_1k.exr',
                              'Content/ECHO/Imported/PolyHaven/Models/SchoolChair_01/textures/SchoolChair_01_roughness_1k.jpg'],
                    'licence': 'CC0',
                    'source': 'Poly Haven',
                    'unreal_path': '/Game/ECHO/Imported/PolyHaven/Models/SchoolChair_01/SM_SchoolChair_01',
                    'use': 'Miami High 1989 classrooms'},
 'fire_hydrant': {'fbx': 'Content/ECHO/Imported/PolyHaven/Models/fire_hydrant/fire_hydrant_1k.fbx',
                  'files': ['Content/ECHO/Imported/PolyHaven/Models/fire_hydrant/fire_hydrant_1k.fbx',
                            'Content/ECHO/Imported/PolyHaven/Models/fire_hydrant/textures/fire_hydrant_aged_diff_1k.png',
                            'Content/ECHO/Imported/PolyHaven/Models/fire_hydrant/textures/fire_hydrant_aged_metal_1k.png',
                            'Content/ECHO/Imported/PolyHaven/Models/fire_hydrant/textures/fire_hydrant_aged_nor_gl_1k.png',
                            'Content/ECHO/Imported/PolyHaven/Models/fire_hydrant/textures/fire_hydrant_aged_rough_1k.png',
                            'Content/ECHO/Imported/PolyHaven/Models/fire_hydrant/textures/fire_hydrant_diff_1k.jpg',
                            'Content/ECHO/Imported/PolyHaven/Models/fire_hydrant/textures/fire_hydrant_metal_1k.exr',
                            'Content/ECHO/Imported/PolyHaven/Models/fire_hydrant/textures/fire_hydrant_nor_gl_1k.exr',
                            'Content/ECHO/Imported/PolyHaven/Models/fire_hydrant/textures/fire_hydrant_rough_1k.exr'],
                  'licence': 'CC0',
                  'source': 'Poly Haven',
                  'unreal_path': '/Game/ECHO/Imported/PolyHaven/Models/fire_hydrant/SM_fire_hydrant',
                  'use': 'Riverside streets'},
 'metal_trash_can': {'fbx': 'Content/ECHO/Imported/PolyHaven/Models/metal_trash_can/metal_trash_can_1k.fbx',
                     'files': ['Content/ECHO/Imported/PolyHaven/Models/metal_trash_can/metal_trash_can_1k.fbx',
                               'Content/ECHO/Imported/PolyHaven/Models/metal_trash_can/textures/metal_trash_can_diff_1k.jpg',
                               'Content/ECHO/Imported/PolyHaven/Models/metal_trash_can/textures/metal_trash_can_metal_1k.exr',
                               'Content/ECHO/Imported/PolyHaven/Models/metal_trash_can/textures/metal_trash_can_nor_gl_1k.exr',
                               'Content/ECHO/Imported/PolyHaven/Models/metal_trash_can/textures/metal_trash_can_rough_1k.exr',
                               'Content/ECHO/Imported/PolyHaven/Models/metal_trash_can/textures/metal_trash_can_rust_diff_1k.png',
                               'Content/ECHO/Imported/PolyHaven/Models/metal_trash_can/textures/metal_trash_can_rust_metal_1k.png',
                               'Content/ECHO/Imported/PolyHaven/Models/metal_trash_can/textures/metal_trash_can_rust_nor_gl_1k.png',
                               'Content/ECHO/Imported/PolyHaven/Models/metal_trash_can/textures/metal_trash_can_rust_rough_1k.png'],
                     'licence': 'CC0',
                     'source': 'Poly Haven',
                     'unreal_path': '/Game/ECHO/Imported/PolyHaven/Models/metal_trash_can/SM_metal_trash_can',
                     'use': 'Trial 1 alley, hub alleys'},
 'planter_box_01': {'fbx': 'Content/ECHO/Imported/PolyHaven/Models/planter_box_01/planter_box_01_1k.fbx',
                    'files': ['Content/ECHO/Imported/PolyHaven/Models/planter_box_01/planter_box_01_1k.fbx',
                              'Content/ECHO/Imported/PolyHaven/Models/planter_box_01/textures/planter_box_01_diff_1k.jpg',
                              'Content/ECHO/Imported/PolyHaven/Models/planter_box_01/textures/planter_box_01_metal_1k.exr',
                              'Content/ECHO/Imported/PolyHaven/Models/planter_box_01/textures/planter_box_01_nor_gl_1k.exr',
                              'Content/ECHO/Imported/PolyHaven/Models/planter_box_01/textures/planter_box_01_rough_1k.exr'],
                    'licence': 'CC0',
                    'source': 'Poly Haven',
                    'unreal_path': '/Game/ECHO/Imported/PolyHaven/Models/planter_box_01/SM_planter_box_01',
                    'use': 'Gala plaza, Riverside stoops'},
 'street_lamp_01': {'fbx': 'Content/ECHO/Imported/PolyHaven/Models/street_lamp_01/street_lamp_01_1k.fbx',
                    'files': ['Content/ECHO/Imported/PolyHaven/Models/street_lamp_01/street_lamp_01_1k.fbx',
                              'Content/ECHO/Imported/PolyHaven/Models/street_lamp_01/textures/street_lamp_01_diff_1k.jpg',
                              'Content/ECHO/Imported/PolyHaven/Models/street_lamp_01/textures/street_lamp_01_metal_1k.exr',
                              'Content/ECHO/Imported/PolyHaven/Models/street_lamp_01/textures/street_lamp_01_nor_gl_1k.exr',
                              'Content/ECHO/Imported/PolyHaven/Models/street_lamp_01/textures/street_lamp_01_opacity_1k.png',
                              'Content/ECHO/Imported/PolyHaven/Models/street_lamp_01/textures/street_lamp_01_rough_1k.exr'],
                    'licence': 'CC0',
                    'source': 'Poly Haven',
                    'unreal_path': '/Game/ECHO/Imported/PolyHaven/Models/street_lamp_01/SM_street_lamp_01',
                    'use': 'Trial 1 / Riverside streets, gala plaza'},
 'street_lamp_02': {'fbx': 'Content/ECHO/Imported/PolyHaven/Models/street_lamp_02/street_lamp_02_1k.fbx',
                    'files': ['Content/ECHO/Imported/PolyHaven/Models/street_lamp_02/street_lamp_02_1k.fbx',
                              'Content/ECHO/Imported/PolyHaven/Models/street_lamp_02/textures/street_lamp_02_diff_1k.jpg',
                              'Content/ECHO/Imported/PolyHaven/Models/street_lamp_02/textures/street_lamp_02_metal_1k.exr',
                              'Content/ECHO/Imported/PolyHaven/Models/street_lamp_02/textures/street_lamp_02_nor_gl_1k.exr',
                              'Content/ECHO/Imported/PolyHaven/Models/street_lamp_02/textures/street_lamp_02_opacity_1k.png',
                              'Content/ECHO/Imported/PolyHaven/Models/street_lamp_02/textures/street_lamp_02_rough_1k.exr'],
                    'licence': 'CC0',
                    'source': 'Poly Haven',
                    'unreal_path': '/Game/ECHO/Imported/PolyHaven/Models/street_lamp_02/SM_street_lamp_02',
                    'use': 'Riverside / hub streets'},
 'water_manhole_cover': {'fbx': 'Content/ECHO/Imported/PolyHaven/Models/water_manhole_cover/water_manhole_cover_1k.fbx',
                         'files': ['Content/ECHO/Imported/PolyHaven/Models/water_manhole_cover/water_manhole_cover_1k.fbx',
                                   'Content/ECHO/Imported/PolyHaven/Models/water_manhole_cover/textures/water_manhole_cover_diff_1k.jpg',
                                   'Content/ECHO/Imported/PolyHaven/Models/water_manhole_cover/textures/water_manhole_cover_metal_1k.exr',
                                   'Content/ECHO/Imported/PolyHaven/Models/water_manhole_cover/textures/water_manhole_cover_nor_gl_1k.exr',
                                   'Content/ECHO/Imported/PolyHaven/Models/water_manhole_cover/textures/water_manhole_cover_rough_1k.exr'],
                         'licence': 'CC0',
                         'source': 'Poly Haven',
                         'unreal_path': '/Game/ECHO/Imported/PolyHaven/Models/water_manhole_cover/SM_water_manhole_cover',
                         'use': 'Sewer infiltration, Riverside streets'},
 'wooden_crate_01': {'fbx': 'Content/ECHO/Imported/PolyHaven/Models/wooden_crate_01/wooden_crate_01_1k.fbx',
                     'files': ['Content/ECHO/Imported/PolyHaven/Models/wooden_crate_01/wooden_crate_01_1k.fbx',
                               'Content/ECHO/Imported/PolyHaven/Models/wooden_crate_01/textures/wooden_crate_01_diff_1k.jpg',
                               'Content/ECHO/Imported/PolyHaven/Models/wooden_crate_01/textures/wooden_crate_01_metal_1k.exr',
                               'Content/ECHO/Imported/PolyHaven/Models/wooden_crate_01/textures/wooden_crate_01_nor_gl_1k.exr',
                               'Content/ECHO/Imported/PolyHaven/Models/wooden_crate_01/textures/wooden_crate_01_rough_1k.exr'],
                     'licence': 'CC0',
                     'source': 'Poly Haven',
                     'unreal_path': '/Game/ECHO/Imported/PolyHaven/Models/wooden_crate_01/SM_wooden_crate_01',
                     'use': 'FAR warehouse, sewers'}}


def validate_sourced_assets():
    """Offline checks. Returns a list of error strings (empty = ok):
    every recorded file exists on disk, is non-empty, is a readable
    JPEG (magic bytes) or FBX (Kaydara header), and every entry names
    a licence. No banned brands anywhere in the record."""
    errors = []
    banned = ["Budweiser", "Chicago Tribune", "Red Dead Redemption",
              "Grand Theft Auto", "Dolphins"]
    for key, rec in SOURCED_ASSETS.items():
        if not rec.get("licence"):
            errors.append("%s has no licence record" % key)
        for kind, rel in rec.get("files", {}).items():
            p = os.path.join(REPO, rel)
            if not os.path.exists(p):
                errors.append("%s %s missing on disk: %s" % (key, kind, rel))
                continue
            if os.path.getsize(p) == 0:
                errors.append("%s %s is empty: %s" % (key, kind, rel))
            if rel.endswith(".jpg"):
                with open(p, "rb") as fh:
                    if fh.read(3) != b"\xff\xd8\xff":
                        errors.append("%s %s is not a JPEG: %s" % (key, kind, rel))
        blob = str(rec)
        for b in banned:
            if b.lower() in blob.lower():
                errors.append("%s record uses banned brand %s" % (key, b))
    for slug, rec in SOURCED_MODELS.items():
        if not rec.get("licence"):
            errors.append("model %s has no licence record" % slug)
        fbx = os.path.join(REPO, rec["fbx"])
        if not os.path.exists(fbx):
            errors.append("model %s FBX missing on disk" % slug)
        else:
            with open(fbx, "rb") as fh:
                if not fh.read(20).startswith(b"Kaydara FBX Binary"):
                    errors.append("model %s FBX header is not FBX" % slug)
        for rel in rec.get("files", []):
            p = os.path.join(REPO, rel)
            if not os.path.exists(p):
                errors.append("model %s file missing: %s" % (slug, rel))
            elif os.path.getsize(p) == 0:
                errors.append("model %s file empty: %s" % (slug, rel))
    return errors


def coverage():
    """(sourced catalogue keys, total catalogue keys) — needs
    visual_design.MATERIAL_CATALOGUE, imported lazily so this module
    stays importable without the rest of the kit."""
    try:
        from . import visual_design as VD
        return len(SOURCED_ASSETS), len(VD.MATERIAL_CATALOGUE)
    except Exception:
        return len(SOURCED_ASSETS), None


if __name__ == "__main__":
    errs = validate_sourced_assets()
    got, total = coverage()
    if errs:
        print("FAILED (%d):" % len(errs))
        for e in errs:
            print("  - " + e)
        raise SystemExit(1)
    print("PASSED: %d sourced textures/models on disk, %d/%s catalogue keys covered"
          % (len(SOURCED_ASSETS) + len(SOURCED_MODELS), got, total))
