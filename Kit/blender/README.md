# ECHO — Blender props (Nov 22, 2026)

Hunter installed Blender on his computer and asked for Blender help
where useful. These are Blender Python (bpy) scripts Cooper wrote on
the VM for Hunter to run locally in Blender — they generate the props
the free asset sites do not cover, and export FBX for Unreal.

## The scripts

| Script | What it builds | Output FBX |
|---|---|---|
| `locker_row.py` | Miami High 1989 locker row — 6 lockers, 0.40 m each, doors with vent slits, handles, number plates, shared plinth | `Content/ECHO/Imported/Blender/locker_row.fbx` |
| `echo_dashboard.py` | Echo car dashboard + centre console — dash slab and cowl, two gauge pods, centre stack with screen, console with shifter, steering wheel (torus, six-spoke bars, hub) on a column | `Content/ECHO/Imported/Blender/echo_dashboard.fbx` |
| `wall_map_frame.py` | Rivers office wall map — 2.40 x 1.60 m framed map with back board, four rails, map panel, 8 pins marking the Squad's posts, legend plate | `Content/ECHO/Imported/Blender/wall_map_frame.fbx` |
| `classroom_desk_1989.py` | 1980s classroom desk with attached chair — desk top, modesty panel, book tray, leg panels, chair seat/back/four legs | `Content/ECHO/Imported/Blender/classroom_desk_1989.fbx` |
| `echo_car_body.py` | Echo car exterior body panels + wheels — 4.60 x 1.90 x 1.35 m low sleek coupe: floor pan, body slab with bevelled nose and tail, glasshouse cabin, hood and trunk lids, front and rear light bars, side skirts, four wheels | `Content/ECHO/Imported/Blender/echo_car_body.fbx` |
| `convoy_truck.py` | Death Squad convoy truck — 7.00 x 2.50 x 3.20 m boxy troop truck: chassis, cab with windshield slab, grille and front bumper, six wheels, roof light bar | `Content/ECHO/Imported/Blender/convoy_truck.fbx` |
| `trophy_case.py` | Miami High 1989 hallway trophy case — 1.80 x 0.50 x 2.00 m: plinth, wood frame, glass front slab, three shelves of trophies | `Content/ECHO/Imported/Blender/trophy_case.fbx` |
| `gala_podium.py` | Gala stage podium — 0.70 x 0.55 x 1.20 m: weighted base, tapered column, slanted reading top, front logo plate, mic head | `Content/ECHO/Imported/Blender/gala_podium.fbx` |
| `wright_flyer.py` | Wright Flyer biplane, simplified — 6.00 m span (the real Flyer spanned 12.3 m; half-scale stand-in so it fits the greybox dune): two wings, struts, canard, rudder, two props | `Content/ECHO/Imported/Blender/wright_flyer.fbx` |
| `telephone_box.py` | 1876 wall telephone box — 0.50 x 0.28 x 0.75 m: wooden box, slanted top, receiver hook, handset, crank | `Content/ECHO/Imported/Blender/telephone_box.fbx` |
| `edison_lab_bench.py` | Edison lab bench with bulb rig — 2.00 x 0.80 x 0.90 m: bench top and legs, glass bulb sphere on a socket, two battery jars | `Content/ECHO/Imported/Blender/edison_lab_bench.fbx` |
| `lunar_module_leg.py` | 1969 lunar module leg section — 2.20 m: ascent stage box, main leg at 30 degrees, secondary strut, footpad disc (leg lower end lands at z = 0.064, the footpad centre) | `Content/ECHO/Imported/Blender/lunar_module_leg.fbx` |

## How to run (on Hunter's computer, Blender installed)

Headless, one at a time, from the ECHO project folder:

```powershell
blender --background --python Kit/blender/locker_row.py
blender --background --python Kit/blender/echo_dashboard.py
blender --background --python Kit/blender/wall_map_frame.py
blender --background --python Kit/blender/classroom_desk_1989.py
blender --background --python Kit/blender/echo_car_body.py
blender --background --python Kit/blender/convoy_truck.py
blender --background --python Kit/blender/trophy_case.py
blender --background --python Kit/blender/gala_podium.py
blender --background --python Kit/blender/wright_flyer.py
blender --background --python Kit/blender/telephone_box.py
blender --background --python Kit/blender/edison_lab_bench.py
blender --background --python Kit/blender/lunar_module_leg.py
```

Each script prints `DONE <name> -> <path>` when the FBX is written.
To write the FBX somewhere else instead, set the env var first:

```powershell
$env:ECHO_BLENDER_OUT="C:/path/to/out"
blender --background --python Kit/blender/locker_row.py
```

To open one in the Blender UI instead (to look at it or tweak it),
open Blender, go to the Scripting workspace, open the `.py` file,
and press Run Script. The FBX is written the same way.

## Import into Unreal

Import each FBX per `Docs/ASSETS-SOURCED.md` §4 (same as the Poly
Haven models). Units: the scripts build in metres (Blender native)
and export with `global_scale=100`, so 1 m becomes 100 cm in Unreal.
If a prop lands 100x too big or too small on first import, the fix
is the FBX import Uniform Scale in Unreal — the geometry itself is
in metres, nothing is baked wrong.

Orientations: the locker row and the desk face +Y (front); the wall
map faces +Z (mount it on the office wall with the front into the
room); the dashboard faces +Y (driver sits at +Y behind the dash).
The four pass-9 props all face +Y: the car body and the convoy truck
with the nose/front at +Y, the trophy case with the glass front at
+Y, the podium with the speaker's side at -Y behind it (front plate
at +Y). Rotate the actor on Z in the editor if a prop faces the wrong
way — that is a placement choice, not a script bug.

The four pass-10 props: the Wright Flyer faces +Y (nose/canard at
+Y, props at the rear); the telephone box faces +Y (receiver and
crank on the front face); the lab bench faces +Y (bulb rig at the
back edge, jars on top); the lunar module leg stands on the floor
with the leg splaying toward +X — rotate on Z so the leg points
away from the player path, it is a section, not a full lander.

## Honest status

**These scripts have never run in Blender.** No Blender is installed
on the VM Cooper works from, so they are syntax-checked only
(`python3 -m py_compile`, which checks the syntax without importing
`bpy`). The first run on Hunter's machine is the real test: run one
script, import its FBX, check the scale and the shape, then run the
rest. If Blender's FBX exporter API differs by version (these were
written against the Blender 4.x `bpy.ops.export_scene.fbx` call with
`global_scale` / `apply_unit_scale`), the error will name the bad
argument — fix that argument, not the geometry.

The props are simple greybox-plus geometry (boxes, cylinders, one
torus, nine spheres — the Edison bulb adds one — plus wing slabs
and a bevelled nose on the Flyer and car body) with bevel modifiers
— good enough to dress the maps and to stand in until a final art
pass. They are NOT textured: assign the sourced materials in Unreal
(dark wood for the desk, painted metal for the lockers, glass for the
dash screen).
