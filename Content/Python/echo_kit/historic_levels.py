"""Historic level builders — greybox v0.1 for the five new maps.

Same pattern as anchors_levels.py: generated geometry + TriggerBoxes +
PlayerStarts + Notes, all tagged ECHO_GEN so a re-run deletes them
first. No binary .uasset is edited. Triggers, marks and checkpoints
come from historic_beats.py (one source of truth — the validator fails
the build if a trigger leaves its map's bounds).

Maps:
    L_Historic_China105       H1 — Luoyang paper workshop, 105 CE
    L_Historic_Florence1478   H2 — the Duomo, Florence 1478
    L_Historic_Kyoto1867      H3 — the Omiya inn, Kyoto 1867
    L_Historic_Egypt2650      H4 — the building site, Saqqara
    L_Historic_Syracuse212    H5 — the courtyard, Syracuse 212 BCE
    L_Historic_Alexandria415  H6 — the library, Alexandria 415 CE
    L_Historic_Florence1503   H7 — the workshop, Florence 1503
    L_Historic_London1843     H8 — the study, London 1843
    L_Historic_Paris1898      H9 — the shed, Paris 1898
    L_Historic_Cambridge1936  H10 — the college, Cambridge 1936
    L_Historic_Mainz1455      H11 — the press room, Mainz 1455
    L_Historic_Rome1633       H12 — the court, Rome 1633
    L_Historic_Scutari1854    H13 — the ward, Scutari 1854
    L_Historic_Montgomery1955 H14 — the bus, Montgomery 1955
    L_Historic_Langley1962    H15 — the office, Langley 1962
    L_Historic_Prague1609     H16 — the study, Prague 1609
    L_Historic_Lyme1823       H17 — the shore, Lyme Regis 1823
    L_Historic_Downe1859      H18 — the study, Down House 1859
    L_Historic_Cambridge1687  H19 — the college, Cambridge 1687
    L_Historic_Combahee1863   H20 — the river, Combahee 1863
    L_Historic_Frombork1543   H21 — the study, Frombork 1543
    L_Historic_Brno1865       H22 — the garden, Brno 1865
    L_Historic_Paris1885      H23 — the lab, Paris 1885
    L_Historic_Gombe1960      H24 — the forest, Gombe 1960
    L_Historic_SilverSpring1962 H25 — the study, Silver Spring 1962
    L_Historic_Alexandria300  H26 — the library, Alexandria c. 300 BCE
    L_Historic_Croton530      H27 — the school, Croton c. 530 BCE
    L_Historic_London1928     H28 — the lab, London 1928
    L_Historic_Pittsburgh1955 H29 — the lab, Pittsburgh 1955
    L_Historic_London1953     H30 — the darkroom, London 1953
    L_Historic_Boston1876     H31 — the workshop, Boston 1876
    L_Historic_MenloPark1879  H32 — the laboratory, Menlo Park 1879
    L_Historic_KittyHawk1903  H33 — the dunes, Kitty Hawk 1903
    L_Historic_HarbourGrace1932 H34 — the field, Harbour Grace 1932
    L_Historic_Moon1969      H35 — the surface, the Moon 1969
    L_Historic_NewYork1888    H36 — the workshop, New York 1888
    L_Historic_London1837     H37 — the study, London 1837
    L_Historic_Philadelphia1952 H38 — the laboratory, Philadelphia 1952
    L_Historic_Paris1829      H39 — the institute, Paris 1829
    L_Historic_Canaveral1983  H40 — the pad, Cape Canaveral 1983

LIGHTS are applied by lighting.py at the end of build_map(), tagged
ECHO.Light.<map>.<label>, retuned per beat by historic_runtime.py.

Run from the editor (Hunter's laptop):  ECHO_STAGES=historic python echo_build_all.py
or in the Output Log Python console:  from echo_kit import historic_levels; historic_levels.build_all()
Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
"""
import unreal

from . import settings as S
from . import util as U
from .util import (box, box_from_min_max, clear_generated_actors, component, log, set_prop,
                   spawn, tag, warn)
from . import historic_beats as HB
from . import lighting as LT

GROUND = HB.GROUND
CEIL = 340.0
WALL = 20.0

DISTRICTS = {
    HB.MAP_H1: [
        ("Workshop", (200, -700, 0), (1400, 700, CEIL)),
        ("Courtyard", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H2: [
        ("Duomo", (200, -700, 0), (1400, 700, CEIL)),
        ("Piazza", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H3: [
        ("Inn", (200, -700, 0), (1400, 700, CEIL)),
        ("Alley", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H4: [
        ("Site", (200, -700, 0), (1400, 700, CEIL)),
        ("Camp", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H5: [
        ("Courtyard", (200, -700, 0), (1400, 700, CEIL)),
        ("Garden", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H6: [
        ("Library", (200, -700, 0), (1400, 700, CEIL)),
        ("Street", (-600, -900, 0), (200, 900, 300)),
        ("Harbor", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H7: [
        ("Workshop", (200, -700, 0), (1400, 700, CEIL)),
        ("Piazza", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H8: [
        ("Study", (200, -700, 0), (1400, 700, CEIL)),
        ("Garden", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H9: [
        ("Shed", (200, -700, 0), (1400, 700, CEIL)),
        ("Yard", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H10: [
        ("College", (200, -700, 0), (1400, 700, CEIL)),
        ("Court", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H11: [
        ("Press", (200, -700, 0), (1400, 700, CEIL)),
        ("Workshop", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H12: [
        ("Court", (200, -700, 0), (1400, 700, CEIL)),
        ("Corridor", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H13: [
        ("Ward", (200, -700, 0), (1400, 700, CEIL)),
        ("Corridor", (-600, -900, 0), (200, 900, 300)),
        ("Yard", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H14: [
        ("Bus", (200, -700, 0), (1400, 700, CEIL)),
        ("Street", (-600, -900, 0), (200, 900, 300)),
        ("Depot", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H15: [
        ("Office", (200, -700, 0), (1400, 700, CEIL)),
        ("Corridor", (-600, -900, 0), (200, 900, 300)),
        ("Hangar", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H16: [
        ("Study", (200, -700, 0), (1400, 700, CEIL)),
        ("Courtyard", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H17: [
        ("Shore", (200, -700, 0), (1400, 700, CEIL)),
        ("Cliff", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H18: [
        ("Study", (200, -700, 0), (1400, 700, CEIL)),
        ("Garden", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H19: [
        ("College", (200, -700, 0), (1400, 700, CEIL)),
        ("Court", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H20: [
        ("River", (200, -700, 0), (1400, 700, CEIL)),
        ("Woods", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H21: [
        ("Study", (200, -700, 0), (1400, 700, CEIL)),
        ("Cathedral", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H22: [
        ("Garden", (200, -700, 0), (1400, 700, CEIL)),
        ("Monastery", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H23: [
        ("Lab", (200, -700, 0), (1400, 700, CEIL)),
        ("Courtyard", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H24: [
        ("Forest", (200, -700, 0), (1400, 700, CEIL)),
        ("Clearing", (-600, -900, 0), (200, 900, 300)),
        ("Trail", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H25: [
        ("Study", (200, -700, 0), (1400, 700, CEIL)),
        ("Garden", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H26: [
        ("Library", (200, -700, 0), (1400, 700, CEIL)),
        ("Gardens", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H27: [
        ("School", (200, -700, 0), (1400, 700, CEIL)),
        ("Courtyard", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H28: [
        ("Lab", (200, -700, 0), (1400, 700, CEIL)),
        ("Courtyard", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H29: [
        ("Lab", (200, -700, 0), (1400, 700, CEIL)),
        ("Ward", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H30: [
        ("Darkroom", (200, -700, 0), (1400, 700, CEIL)),
        ("Courtyard", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H31: [
        ("Workshop", (200, -700, 0), (1400, 700, CEIL)),
        ("Attic", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H32: [
        ("Lab", (200, -700, 0), (1400, 700, CEIL)),
        ("Yard", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H33: [
        ("Dunes", (200, -700, 0), (1400, 700, CEIL)),
        ("Camp", (-600, -900, 0), (200, 900, 300)),
        ("Beach", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H34: [
        ("Field", (200, -700, 0), (1400, 700, CEIL)),
        ("Hangar", (-600, -900, 0), (200, 900, 300)),
        ("Shore", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H35: [
        ("Surface", (200, -700, 0), (1400, 700, CEIL)),
        ("LM", (-600, -900, 0), (200, 900, 300)),
        ("Regolith", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H36: [
        ("Workshop", (200, -700, 0), (1400, 700, CEIL)),
        ("Yard", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H37: [
        ("Study", (200, -700, 0), (1400, 700, CEIL)),
        ("Garden", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H38: [
        ("Lab", (200, -700, 0), (1400, 700, CEIL)),
        ("Yard", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H39: [
        ("Institute", (200, -700, 0), (1400, 700, CEIL)),
        ("Courtyard", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
    HB.MAP_H40: [
        ("Pad", (200, -700, 0), (1400, 700, CEIL)),
        ("Beach", (-600, -900, 0), (200, 900, 300)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
    ],
}

PROPS = {
    HB.MAP_H1: [
        ("PaperVats", (1000, 300, 100), (300, 200, 160), "Workshop", None),
        ("DryingFrames", (600, -300, 100), (300, 60, 200), "Workshop", None),
        ("GateArch", (-1800, 0, 150), (60, 200, 300), "Street", None),
        ("CourtyardWell", (-200, 0, 80), (120, 120, 160), "Courtyard", None),
        # Sprint 4: the inkstone Josh can give Cai Lun.
        ("InkstoneBox", (800, 200, 100), (60, 60, 40), "Workshop", None),
    ],
    HB.MAP_H2: [
        ("AltarBox", (1000, 300, 100), (300, 150, 160), "Duomo", None),
        ("PewRow", (600, -300, 100), (300, 60, 120), "Duomo", None),
        ("SacristyDoor", (1200, 400, 150), (60, 200, 300), "Duomo", None),
        ("PiazzaFountain", (-200, 0, 80), (150, 150, 160), "Piazza", None),
        # Sprint 4: the bell rope, by the sacristy door.
        ("BellRope", (1400, 400, 150), (20, 20, 200), "Duomo", None),
    ],
    HB.MAP_H3: [
        ("InnTable", (800, 0, 100), (250, 120, 120), "Inn", None),
        ("StairBox", (1000, 300, 100), (200, 100, 240), "Inn", None),
        ("BackDoorFrame", (1200, -400, 150), (60, 200, 300), "Inn", None),
        ("StreetLantern", (-1800, 600, 150), (40, 40, 200), "Street", None),
        # Sprint 4: the letter, half-written, on the table's edge.
        ("LetterBox", (1000, -200, 100), (60, 40, 20), "Inn", None),
    ],
    HB.MAP_H4: [
        ("LimestoneBlock", (1000, 300, 100), (300, 200, 200), "Site", None),
        ("RampBox", (1200, 300, 100), (400, 100, 120), "Site", None),
        ("ReedPlanTable", (600, -300, 100), (200, 120, 120), "Site", None),
        ("CampTent", (-200, 0, 100), (250, 200, 200), "Camp", None),
        # Sprint 4: the copper chisel the Squad's man dropped.
        ("ChiselBox", (1200, 100, 100), (40, 40, 30), "Site", None),
    ],
    HB.MAP_H5: [
        ("SandCircle", (1000, 300, 110), (200, 200, 20), "Courtyard", None),
        ("ColumnBox", (600, -300, 150), (80, 80, 300), "Courtyard", None),
        ("WallGate", (-1800, 0, 150), (60, 200, 300), "Street", None),
        ("GardenBench", (-200, 0, 100), (200, 60, 100), "Garden", None),
        # Sprint 4: the frame Josh presses paper to, for the rubbing.
        ("RubbingFrame", (800, 500, 110), (100, 100, 20), "Courtyard", None),
    ],
    HB.MAP_H6: [
        ("ScrollRack", (1000, 300, 100), (300, 200, 160), "Library", None),
        ("ChariotBox", (1200, -200, 100), (200, 120, 120), "Library", None),
        ("HarborArch", (-1800, 800, 150), (60, 200, 300), "Harbor", None),
        ("StreetWell", (-200, 0, 80), (120, 120, 160), "Street", None),
    ],
    HB.MAP_H7: [
        ("EaselBox", (1000, 300, 100), (200, 120, 160), "Workshop", None),
        ("PaintTable", (600, -300, 100), (300, 60, 120), "Workshop", None),
        ("CourtyardFountain", (-200, 0, 80), (150, 150, 160), "Piazza", None),
        ("StreetArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H8: [
        ("EngineBox", (1000, 300, 100), (300, 200, 160), "Study", None),
        ("DeskBox", (600, -300, 100), (200, 120, 120), "Study", None),
        ("GardenBench", (-200, 0, 100), (200, 60, 100), "Garden", None),
        ("StreetLamp1843", (-1800, 600, 150), (40, 40, 200), "Street", None),
    ],
    HB.MAP_H9: [
        ("BenchBox", (1000, 300, 100), (300, 200, 160), "Shed", None),
        ("CrucibleBox", (600, -300, 100), (120, 120, 120), "Shed", None),
        ("YardWell", (-200, 0, 80), (120, 120, 160), "Yard", None),
        ("StreetGate", (-1800, 800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H10: [
        ("DeskBox", (1000, 300, 100), (200, 120, 120), "College", None),
        ("ChalkBoard", (600, -300, 150), (200, 20, 160), "College", None),
        ("CourtBench", (-200, 0, 100), (200, 60, 100), "Court", None),
        ("RiverGate", (-1800, 800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H11: [
        ("PressBox", (1000, 300, 100), (300, 200, 160), "Press", None),
        ("TypeCase", (600, -300, 100), (200, 120, 120), "Press", None),
        ("WorkshopWell", (-200, 0, 80), (120, 120, 160), "Workshop", None),
        ("StreetBench", (-1800, 800, 100), (200, 60, 100), "Street", None),
    ],
    HB.MAP_H12: [
        ("CourtBench", (1000, 300, 100), (300, 200, 160), "Court", None),
        ("TelescopeBox", (600, -300, 100), (200, 120, 120), "Court", None),
        ("CorridorArch", (-200, 0, 80), (150, 150, 160), "Corridor", None),
        ("StreetLamp1633", (-1800, -800, 150), (40, 40, 200), "Street", None),
    ],
    HB.MAP_H13: [
        ("WardBed", (1000, 300, 100), (300, 200, 160), "Ward", None),
        ("LampTable", (600, -300, 100), (200, 120, 120), "Ward", None),
        ("CorridorWell", (-200, 0, 80), (120, 120, 160), "Corridor", None),
        ("YardBench", (-1800, 800, 100), (200, 60, 100), "Yard", None),
    ],
    HB.MAP_H14: [
        ("BusSeat", (1000, 300, 100), (300, 200, 160), "Bus", None),
        ("FareBox", (600, -300, 100), (200, 120, 120), "Bus", None),
        ("StreetSign", (-200, 0, 80), (120, 120, 160), "Street", None),
        ("DepotBench", (-1800, -800, 100), (200, 60, 100), "Depot", None),
    ],
    HB.MAP_H15: [
        ("DeskBox", (1000, 300, 100), (300, 200, 160), "Office", None),
        ("SlideRule", (600, -300, 100), (200, 120, 120), "Office", None),
        ("CorridorGate", (-200, 0, 80), (150, 150, 160), "Corridor", None),
        ("HangarBoard", (-1800, 800, 150), (200, 20, 160), "Hangar", None),
    ],
    HB.MAP_H16: [
        ("MarsTable", (1000, 300, 100), (300, 200, 160), "Study", None),
        ("ChalkEllipse", (600, -300, 100), (200, 120, 120), "Study", None),
        ("CourtyardWell", (-200, 0, 80), (120, 120, 160), "Courtyard", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H17: [
        ("FossilBed", (1000, 300, 100), (300, 200, 160), "Shore", None),
        ("HammerBasket", (600, -300, 100), (200, 120, 120), "Shore", None),
        ("CliffRock", (-200, 0, 80), (150, 150, 160), "Cliff", None),
        ("BeachBench", (-1800, 800, 100), (200, 60, 100), "Street", None),
    ],
    HB.MAP_H18: [
        ("DeskBox", (1000, 300, 100), (300, 200, 160), "Study", None),
        ("PigeonCote", (0, -300, 100), (200, 120, 120), "Garden", None),
        ("SandwalkBench", (-200, 0, 80), (200, 60, 100), "Garden", None),
        ("GateArch", (-1800, 800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H19: [
        ("DeskBox", (1000, 300, 100), (300, 200, 160), "College", None),
        ("PrismSill", (600, -300, 100), (200, 120, 120), "College", None),
        ("CourtWell", (-200, 0, 80), (120, 120, 160), "Court", None),
        ("RiverBench", (-1800, 800, 100), (200, 60, 100), "Street", None),
    ],
    HB.MAP_H20: [
        ("LandingPost", (1000, 300, 100), (300, 200, 160), "River", None),
        ("LanternHook", (600, -300, 100), (200, 120, 120), "River", None),
        ("WoodsStump", (-200, 0, 80), (120, 120, 160), "Woods", None),
        ("DockBench", (-1800, -800, 100), (200, 60, 100), "Street", None),
    ],
    HB.MAP_H21: [
        ("ManuscriptTable", (1000, 300, 100), (300, 200, 160), "Study", None),
        ("BrassAstrolabe", (600, -300, 100), (200, 120, 120), "Study", None),
        ("CathedralDoor", (-200, 0, 80), (150, 150, 160), "Cathedral", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H22: [
        ("PeaBeds", (1000, 300, 100), (300, 200, 160), "Garden", None),
        ("TallyNotebook", (600, -300, 100), (200, 120, 120), "Garden", None),
        ("MonasteryGate", (-200, 0, 80), (150, 150, 160), "Monastery", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H23: [
        ("LabBench", (1000, 300, 100), (300, 200, 160), "Lab", None),
        ("FlaskRack", (600, -300, 100), (200, 120, 120), "Lab", None),
        ("CourtyardWell", (-200, 0, 80), (120, 120, 160), "Courtyard", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H24: [
        ("TermiteMound", (1000, 300, 100), (300, 200, 160), "Forest", None),
        ("GrassBlade", (600, -300, 100), (200, 120, 120), "Forest", None),
        ("CampTable", (-200, 0, 80), (120, 120, 160), "Clearing", None),
        ("TrailMarker", (-1800, -800, 150), (60, 200, 300), "Trail", None),
    ],
    HB.MAP_H25: [
        ("ManuscriptDesk", (1000, 300, 100), (300, 200, 160), "Study", None),
        ("BirdFeeder", (600, -300, 100), (200, 120, 120), "Study", None),
        ("GardenGate", (-200, 0, 80), (150, 150, 160), "Garden", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H26: [
        ("ScrollTable", (1000, 300, 100), (300, 200, 160), "Library", None),
        ("BronzeCompass", (600, -300, 100), (200, 120, 120), "Library", None),
        ("GardenDoor", (-200, 0, 80), (150, 150, 160), "Gardens", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H27: [
        ("SandTable", (1000, 300, 100), (300, 200, 160), "School", None),
        ("LyreString", (600, -300, 100), (200, 120, 120), "School", None),
        ("CourtyardWell", (-200, 0, 80), (150, 150, 160), "Courtyard", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H28: [
        ("LabBench", (1000, 300, 100), (300, 200, 160), "Lab", None),
        ("PetriRack", (600, -300, 100), (200, 120, 120), "Lab", None),
        ("CourtyardWell", (-200, 0, 80), (150, 150, 160), "Courtyard", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H29: [
        ("LabBench", (1000, 300, 100), (300, 200, 160), "Lab", None),
        ("VialRack", (600, -300, 100), (200, 120, 120), "Lab", None),
        ("WardDoor", (-200, 0, 80), (150, 150, 160), "Ward", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H30: [
        ("DarkroomBench", (1000, 300, 100), (300, 200, 160), "Darkroom", None),
        ("XRayCamera", (600, -300, 100), (200, 120, 120), "Darkroom", None),
        ("CourtyardWell", (-200, 0, 80), (150, 150, 160), "Courtyard", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H31: [
        ("Workbench", (1000, 300, 100), (300, 200, 160), "Workshop", None),
        ("TransmitterBox", (600, -300, 100), (200, 120, 120), "Workshop", None),
        ("AtticTrunk", (-200, 0, 80), (150, 150, 160), "Attic", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H32: [
        ("LabBench", (1000, 300, 100), (300, 200, 160), "Lab", None),
        ("BulbRack", (600, -300, 100), (200, 120, 120), "Lab", None),
        ("YardWell", (-200, 0, 80), (150, 150, 160), "Yard", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H33: [
        ("RailBox", (1000, 300, 100), (300, 200, 160), "Dunes", None),
        ("PropellerRack", (600, -300, 100), (200, 120, 120), "Dunes", None),
        ("CampTent", (-200, 0, 80), (250, 200, 200), "Camp", None),
        ("BeachMarker", (-1800, -800, 150), (60, 200, 300), "Beach", None),
    ],
    HB.MAP_H34: [
        ("VegaCrate", (1000, 300, 100), (300, 200, 160), "Field", None),
        ("FuelDrum", (600, -300, 100), (200, 120, 120), "Field", None),
        ("HangarDoor", (-200, 0, 80), (150, 150, 160), "Hangar", None),
        ("ShoreMarker", (-1800, -800, 150), (60, 200, 300), "Shore", None),
    ],
    HB.MAP_H35: [
        ("LadderBox", (1000, 300, 100), (300, 200, 160), "Surface", None),
        ("SampleRack", (600, -300, 100), (200, 120, 120), "Surface", None),
        ("LMDoor", (-200, 0, 80), (150, 150, 160), "LM", None),
        ("RegolithMarker", (-1800, -800, 150), (60, 200, 300), "Regolith", None),
    ],
    HB.MAP_H36: [
        ("Workbench", (1000, 300, 100), (300, 200, 160), "Workshop", None),
        ("MotorCoil", (600, -300, 100), (200, 120, 120), "Workshop", None),
        ("YardTrunk", (-200, 0, 80), (150, 150, 160), "Yard", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H37: [
        ("StudyDesk", (1000, 300, 100), (300, 200, 160), "Study", None),
        ("PlanRack", (600, -300, 100), (200, 120, 120), "Study", None),
        ("GardenBench", (-200, 0, 80), (150, 150, 160), "Garden", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H38: [
        ("LabBench", (1000, 300, 100), (300, 200, 160), "Lab", None),
        ("TapeRack", (600, -300, 100), (200, 120, 120), "Lab", None),
        ("YardWell", (-200, 0, 80), (150, 150, 160), "Yard", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H39: [
        ("InstituteDesk", (1000, 300, 100), (300, 200, 160), "Institute", None),
        ("AwlTray", (600, -300, 100), (200, 120, 120), "Institute", None),
        ("CourtyardWell", (-200, 0, 80), (150, 150, 160), "Courtyard", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
    HB.MAP_H40: [
        ("PadConsole", (1000, 300, 100), (300, 200, 160), "Pad", None),
        ("ChecklistBoard", (600, -300, 100), (200, 120, 120), "Pad", None),
        ("BeachTent", (-200, 0, 80), (250, 200, 200), "Beach", None),
        ("GateArch", (-1800, -800, 150), (60, 200, 300), "Street", None),
    ],
}

NPCS = {
    HB.MAP_H1: [
        ("CaiLun", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("CourtOfficial", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H2: [
        ("Lorenzo", (800, 100, GROUND), 0),
        ("PazziAssassin", (1200, 400, GROUND), 180),
        ("Giuliano", (600, -200, GROUND), 0),
        # Sprint 4: the bell ringer, by the sacristy.
        ("BellRinger", (1000, -300, GROUND), 0),
    ],
    HB.MAP_H3: [
        ("Ryoma", (800, 100, GROUND), 0),
        ("Assassin", (-200, 100, GROUND), 180),
        ("Innkeeper", (1200, -200, GROUND), 0),
        # Sprint 4: the Squad's man, searching the street in the snow.
        ("SquadSearch", (-200, -300, GROUND), 180),
    ],
    HB.MAP_H4: [
        ("Imhotep", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Overseer", (600, -200, GROUND), 0),
        # Sprint 4: a worker, back at the stone after the guard's march.
        ("Worker", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H5: [
        ("Archimedes", (1000, 300, GROUND), 0),
        ("RomanSoldier", (-200, 100, GROUND), 180),
        ("SquadAgent", (800, -300, GROUND), 180),
        # Sprint 4: a Roman guard, walking the street after the failure.
        ("RomanGuard", (1200, -300, GROUND), 180),
    ],
    HB.MAP_H6: [
        ("Hypatia", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Student", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H7: [
        ("Leonardo", (800, 100, GROUND), 0),
        ("PatronsMan", (1200, 400, GROUND), 180),
        ("Apprentice", (600, -200, GROUND), 0),
    ],
    HB.MAP_H8: [
        ("Ada", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Engineer", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H9: [
        ("Marie", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Assistant", (600, -200, GROUND), 0),
    ],
    HB.MAP_H10: [
        ("Turing", (1000, 300, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Fellow", (600, -200, GROUND), 0),
    ],
    HB.MAP_H11: [
        ("Gutenberg", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Printer", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H12: [
        ("Galileo", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Clerk", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H13: [
        ("Nightingale", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Nurse", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H14: [
        ("Rosa", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Passenger", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H15: [
        ("Katherine", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Engineer", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H16: [
        ("Kepler", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Assistant", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H17: [
        ("Mary", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("FossilHunter", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H18: [
        ("Darwin", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Gardener", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H19: [
        ("Newton", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Fellow", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H20: [
        ("Harriet", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Scout", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H21: [
        ("Copernicus", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Canon", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H22: [
        ("Mendel", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Brother", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H23: [
        ("Pasteur", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Assistant", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H24: [
        ("Jane", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Tracker", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H25: [
        ("Rachel", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Neighbour", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H26: [
        ("Euclid", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Librarian", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H27: [
        ("Pythagoras", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Disciple", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H28: [
        ("Fleming", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Assistant", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H29: [
        ("Salk", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Nurse", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H30: [
        ("Franklin", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Gosling", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H31: [
        ("Bell", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Watson", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H32: [
        ("Edison", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Batchelor", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H33: [
        ("Wrights", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Daniels", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H34: [
        ("Earhart", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Balchen", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H35: [
        ("Armstrong", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Aldrin", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H36: [
        ("Tesla", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Peck", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H37: [
        ("Babbage", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Lovelace", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H38: [
        ("Hopper", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Mauchly", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H39: [
        ("Braille", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Barbier", (1200, -200, GROUND), 0),
    ],
    HB.MAP_H40: [
        ("Ride", (800, 100, GROUND), 0),
        ("SquadAgent", (-200, 100, GROUND), 180),
        ("Crippen", (1200, -200, GROUND), 0),
    ],
}

LIGHTS = {
    HB.MAP_H1: [
        ("WorkshopLamp", (800, 0, 300), 2700, 500, 1500),
        ("CourtyardSun", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp105", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H2: [
        ("DuomoCandle", (800, 0, 300), 2200, 500, 1500),
        ("PiazzaSun", (-200, 0, 3000), 5600, 700, 4000),
        ("AlleyLamp", (-1800, -800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H3: [
        ("InnLantern", (800, 0, 300), 2400, 500, 1500),
        ("AlleyMoon", (-200, 0, 3000), 6500, 700, 4000),
        ("StreetLantern", (-1800, 600, 300), 2400, 300, 1000),
    ],
    HB.MAP_H4: [
        ("SiteSun", (800, 0, 3000), 5800, 800, 5000),
        ("CampTorch", (-200, 0, 300), 2200, 400, 1200),
        ("RampLamp", (1200, 300, 300), 2700, 300, 1000),
    ],
    HB.MAP_H5: [
        ("CourtyardSun", (800, 0, 3000), 5800, 800, 5000),
        ("GardenLamp", (-200, 0, 300), 2700, 300, 1000),
        ("StreetLamp212", (-1800, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H6: [
        ("LibraryLamp", (800, 0, 300), 2700, 500, 1500),
        ("LibrarySun", (-200, 0, 3000), 5600, 700, 4000),
        ("HarborLamp", (-1800, 800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H7: [
        ("WorkshopLamp", (800, 0, 300), 2700, 500, 1500),
        ("WorkshopSun", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1503", (-1800, -800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H8: [
        ("StudyLamp", (800, 0, 300), 2700, 500, 1500),
        ("StudySun", (-200, 0, 3000), 5600, 700, 4000),
        ("GardenLamp", (-1800, 600, 300), 2700, 300, 1000),
    ],
    HB.MAP_H9: [
        ("ShedLamp", (800, 0, 300), 2400, 500, 1500),
        ("ShedSun", (-200, 0, 3000), 5800, 700, 4000),
        ("YardLamp", (-1800, 800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H10: [
        ("CollegeLamp", (800, 0, 300), 2700, 500, 1500),
        ("CollegeSun", (-200, 0, 3000), 5600, 700, 4000),
        ("RiverLamp", (-1800, 800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H11: [
        ("PressLamp", (800, 0, 300), 2700, 500, 1500),
        ("MainzSun", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1455", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H12: [
        ("CourtLamp", (800, 0, 300), 2700, 500, 1500),
        ("RomeSun", (-200, 0, 3000), 5600, 700, 4000),
        ("CorridorLamp", (-1800, -800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H13: [
        ("WardLamp", (800, 0, 300), 2400, 500, 1500),
        ("ScutariMoon", (-200, 0, 3000), 6500, 700, 4000),
        ("YardLamp", (-1800, 800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H14: [
        ("BusLamp", (800, 0, 300), 2700, 500, 1500),
        ("MontgomerySun", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1955", (-1800, -800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H15: [
        ("OfficeLamp", (800, 0, 300), 2700, 500, 1500),
        ("LangleySun", (-200, 0, 3000), 5600, 700, 4000),
        ("HangarLamp", (-1800, 800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H16: [
        ("StudyLamp", (800, 0, 300), 2700, 500, 1500),
        ("PragueSun", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1609", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H17: [
        ("ShoreLamp", (800, 0, 300), 2700, 500, 1500),
        ("LymeMoon", (-200, 0, 3000), 6500, 700, 4000),
        ("CliffLamp", (-1800, 800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H18: [
        ("StudyLamp", (800, 0, 300), 2700, 500, 1500),
        ("DowneSun", (-200, 0, 3000), 5600, 700, 4000),
        ("GardenLamp", (-1800, 800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H19: [
        ("CollegeLamp", (800, 0, 300), 2700, 500, 1500),
        ("CambridgeSun1687", (-200, 0, 3000), 5600, 700, 4000),
        ("RiverLamp", (-1800, 800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H20: [
        ("RiverLamp", (800, 0, 300), 2700, 500, 1500),
        ("CombaheeMoon", (-200, 0, 3000), 6500, 700, 4000),
        ("DockLamp", (-1800, -800, 300), 2700, 300, 1000),
    ],
    HB.MAP_H21: [
        ("StudyLamp", (800, 0, 300), 2700, 500, 1500),
        ("FromborkSun", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1543", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H22: [
        ("GardenLamp", (800, 0, 300), 2700, 500, 1500),
        ("BrnoSun", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1865", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H23: [
        ("LabLamp", (800, 0, 300), 2700, 500, 1500),
        ("ParisSun", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1885", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H24: [
        ("ClearingLamp", (800, 0, 300), 2700, 500, 1500),
        ("GombeSun", (-200, 0, 3000), 5600, 700, 4000),
        ("CampLamp", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H25: [
        ("StudyLamp", (800, 0, 300), 2700, 500, 1500),
        ("SilverSpringSun", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1962", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H26: [
        ("LibraryLamp", (800, 0, 300), 2700, 500, 1500),
        ("AlexandriaSun300", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp300", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H27: [
        ("SchoolLamp", (800, 0, 300), 2700, 500, 1500),
        ("CrotonSun", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp530", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H28: [
        ("LabLamp", (800, 0, 300), 2700, 500, 1500),
        ("LondonSun1928", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1928", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H29: [
        ("LabLamp", (800, 0, 300), 2700, 500, 1500),
        ("PittsburghSun", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1955", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H30: [
        ("DarkroomLamp", (800, 0, 300), 2700, 500, 1500),
        ("LondonSun1953", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1953", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H31: [
        ("WorkshopLamp", (800, 0, 300), 2700, 500, 1500),
        ("BostonSun1876", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1876", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H32: [
        ("LabLamp", (800, 0, 300), 2700, 500, 1500),
        ("MenloParkSun", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1879", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H33: [
        ("DunesLamp", (800, 0, 300), 2700, 500, 1500),
        ("KittyHawkSun", (-200, 0, 3000), 5800, 700, 4000),
        ("BeachLamp1903", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H34: [
        ("FieldLamp", (800, 0, 300), 2700, 500, 1500),
        ("HarbourGraceSun", (-200, 0, 3000), 5600, 700, 4000),
        ("ShoreLamp1932", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H35: [
        ("SurfaceLamp", (800, 0, 300), 2700, 500, 1500),
        ("MoonSun", (-200, 0, 3000), 6000, 700, 4000),
        ("RegolithLamp1969", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H36: [
        ("WorkshopLamp", (800, 0, 300), 2700, 500, 1500),
        ("NewYorkSun1888", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1888", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H37: [
        ("StudyLamp", (800, 0, 300), 2700, 500, 1500),
        ("LondonSun1837", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1837", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H38: [
        ("LabLamp", (800, 0, 300), 2700, 500, 1500),
        ("PhiladelphiaSun1952", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1952", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H39: [
        ("InstituteLamp", (800, 0, 300), 2700, 500, 1500),
        ("ParisSun1829", (-200, 0, 3000), 5600, 700, 4000),
        ("StreetLamp1829", (-2200, 0, 300), 2700, 400, 1200),
    ],
    HB.MAP_H40: [
        ("PadLamp", (800, 0, 300), 2700, 500, 1500),
        ("CanaveralSun1983", (-200, 0, 3000), 5800, 700, 4000),
        ("BeachLamp1983", (-2200, 0, 300), 2700, 400, 1200),
    ],
}


def _open_or_create(map_name):
    path = S.MAP_DIR + "/" + map_name
    ls = U.level_sub()
    if unreal.EditorAssetLibrary.does_asset_exist(path):
        log("loading existing level " + path)
        if not ls.load_level(path):
            raise RuntimeError("load_level failed: " + path)
        clear_generated_actors()
    else:
        log("creating level " + path)
        unreal.EditorAssetLibrary.make_directory(S.MAP_DIR)
        try:
            ok = ls.new_level(path, False)
        except TypeError:
            ok = ls.new_level(path)
        if not ok:
            raise RuntimeError("new_level failed: " + path)
    return path


def _add_tags(actor, tags):
    try:
        cur = list(actor.get_editor_property("tags") or [])
        cur += [unreal.Name(t) for t in tags]
        actor.set_editor_property("tags", cur)
    except Exception as exc:
        warn("historic tagging: %s" % exc)


def _state_tags(states):
    if states is None:
        return ["ECHO.StateActor", "ECHO.State.Base"]
    return ["ECHO.StateActor"] + ["ECHO.State." + s for s in states]


def _trigger(tid, kind, c, size, beat, text, extra):
    a = spawn(unreal.TriggerBox, c, (0, 0, 0), tid, "Historic/Gameplay/Triggers")
    comp = component(a, unreal.BoxComponent)
    try:
        comp.set_box_extent(U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), True)
    except Exception:
        set_prop(comp, "box_extent", U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), quiet=True)
    tags = ["H", "H.Trigger", "H.Id.%s" % tid, "H.Kind.%s" % kind]
    if beat:
        tags.append("H.Beat.%s" % beat)
    _add_tags(a, tags)
    return a


def _shell(map_name):
    for label, mn, mx in DISTRICTS[map_name]:
        box_from_min_max((mn[0], mn[1], -20), (mx[0], mx[1], 0), None,
                         label="Historic_%s_Floor" % label, folder="Historic/Environment")
        box_from_min_max((mn[0], mn[1], mx[2]), (mx[0], mx[1], mx[2] + WALL), None,
                         label="Historic_%s_Ceiling" % label, folder="Historic/Environment")
        for (a0, a1, b0, b1, axis) in ((mn[0], mn[0] + WALL, mn[1], mx[1], "x"),
                                       (mx[0] - WALL, mx[0], mn[1], mx[1], "x"),
                                       (mn[1], mn[1] + WALL, mn[0], mx[0], "y"),
                                       (mx[1] - WALL, mx[1], mn[0], mx[0], "y")):
            if axis == "x":
                box_from_min_max((a0, b0, 0), (a1, b1, mx[2]), None,
                                 label="Historic_%s_Wall" % label, folder="Historic/Environment")
            else:
                box_from_min_max((b0, a0, 0), (b1, a1, mx[2]), None,
                                 label="Historic_%s_Wall" % label, folder="Historic/Environment")


def _props(map_name):
    for label, centre, size, _district, states in PROPS[map_name]:
        a = box(centre, size, None, label="Historic_%s" % label, folder="Historic/Props")
        _add_tags(a, _state_tags(states))


def _gameplay(map_name):
    marks = HB.MARKS[map_name]
    ps = marks["PlayerStart"]
    spawn(unreal.PlayerStart, (ps[0], ps[1], ps[2] + 90.0), (0, ps[3], 0),
          "PlayerStart_Historic_%s" % map_name, "Historic/Gameplay")
    beats = [b for b in HB.BEATS if b["map"] == map_name]
    for tid, (kind, c, size, beat, text, extra) in HB.TRIGGERS.items():
        b = HB.beat(beat)
        if b is None or b["map"] != map_name:
            continue
        _trigger(tid, kind, c, size, beat, text, extra)
    for tid, (kind, c, size, beat, text, extra) in HB.TRIGGERS.items():
        if kind != "collectible" or not (extra or {}).get("mesh"):
            continue
        b = HB.beat(beat)
        if b is None or b["map"] != map_name:
            continue
        a = box((c[0], c[1], c[2]), (30, 30, 10), None,
                label="Historic_%s" % extra["mesh"], folder="Historic/Collectibles", movable=True)
        _add_tags(a, ["H", "H.Collectible", "H.Id.%s" % tid])
    for name, (x, y, z, yaw) in marks.items():
        if name == "PlayerStart":
            continue
        tp = spawn(unreal.TargetPoint, (x, y, z + 90.0), (0, yaw, 0),
                   "MARK_%s" % name, "Historic/Gameplay/Marks")
        _add_tags(tp, ["H", "H.Mark", "H.Mark.%s" % name])
    for b in beats:
        x, y, z, yaw = b["checkpoint"]
        tp = spawn(unreal.TargetPoint, (x, y, z + 90.0), (0, yaw, 0),
                   "CHECKPOINT_%s" % b["id"], "Historic/Gameplay/Checkpoints")
        _add_tags(tp, ["H", "H.Checkpoint", "H.Checkpoint.%s" % b["id"]])
    for name, loc, yaw in NPCS.get(map_name, []):
        a = spawn(unreal.StaticMeshActor, loc, (0, yaw, 0), "H_NPC_%s" % name, "Historic/Cast")
        _add_tags(a, ["H", "H.NPC", "H.NPC.%s" % name])
    for b in beats:
        k = HB.TRIGGERS.get(b["trigger"])
        if not k:
            continue
        try:
            n = spawn(unreal.Note, (k[1][0], k[1][1], k[1][2] + 160), (0, 0, 0),
                      "NOTE_%s" % b["id"], "Historic/Gameplay/Notes")
            set_prop(n, "text", "%s %s\nObjective: %s\nMechanic: %s" % (
                b["id"], b["name"], b["objective"], b["mechanic"]), quiet=True)
        except Exception:
            pass
    gm_path = U.find_asset_by_name("BP_ThirdPersonGameMode")
    if not gm_path:
        warn("BP_ThirdPersonGameMode not found - historic maps use the default GameMode")
        return
    try:
        gm = unreal.EditorAssetLibrary.load_blueprint_class(gm_path.split(".")[0])
        ws = U.editor_world().get_world_settings()
        set_prop(ws, "default_game_mode", gm)
        set_prop(ws, "kill_z", -1500.0, quiet=True)
        log("historic GameMode override: " + gm_path)
    except Exception as exc:
        warn("historic game mode override: %s" % exc)


def build_map(map_name):
    with U.step("historic level %s" % map_name, critical=True):
        _open_or_create(map_name)
    with U.step("historic shell %s" % map_name):
        _shell(map_name)
    with U.step("historic props %s" % map_name):
        _props(map_name)
    with U.step("historic gameplay %s" % map_name):
        _gameplay(map_name)
    with U.step("historic lights %s" % map_name):
        LT.apply_lights(U.editor_world(), map_name, LIGHTS[map_name])
    with U.step("save historic level %s" % map_name):
        unreal.EditorAssetLibrary.save_asset(S.MAP_DIR + "/" + map_name)
    log("historic level built: %s (lights applied — see LIGHTS in historic_levels.py)" % map_name)
    return map_name


def build_all():
    for map_name in (HB.MAP_H1, HB.MAP_H2, HB.MAP_H3, HB.MAP_H4, HB.MAP_H5,
                     HB.MAP_H6, HB.MAP_H7, HB.MAP_H8, HB.MAP_H9, HB.MAP_H10,
                     HB.MAP_H11, HB.MAP_H12, HB.MAP_H13, HB.MAP_H14, HB.MAP_H15,
                     HB.MAP_H16, HB.MAP_H17, HB.MAP_H18, HB.MAP_H19, HB.MAP_H20,
                     HB.MAP_H21, HB.MAP_H22, HB.MAP_H23, HB.MAP_H24, HB.MAP_H25,
                     HB.MAP_H26, HB.MAP_H27, HB.MAP_H28, HB.MAP_H29, HB.MAP_H30,
                     HB.MAP_H31, HB.MAP_H32, HB.MAP_H33, HB.MAP_H34, HB.MAP_H35,
                     HB.MAP_H36, HB.MAP_H37, HB.MAP_H38, HB.MAP_H39, HB.MAP_H40):
        build_map(map_name)
    log("historic levels done: %s" % ", ".join((HB.MAP_H1, HB.MAP_H2, HB.MAP_H3, HB.MAP_H4, HB.MAP_H5,
                                                HB.MAP_H6, HB.MAP_H7, HB.MAP_H8, HB.MAP_H9, HB.MAP_H10,
                                                HB.MAP_H11, HB.MAP_H12, HB.MAP_H13, HB.MAP_H14, HB.MAP_H15,
                                                HB.MAP_H16, HB.MAP_H17, HB.MAP_H18, HB.MAP_H19, HB.MAP_H20,
                                                HB.MAP_H21, HB.MAP_H22, HB.MAP_H23, HB.MAP_H24, HB.MAP_H25,
                                                HB.MAP_H26, HB.MAP_H27, HB.MAP_H28, HB.MAP_H29, HB.MAP_H30,
                                                HB.MAP_H31, HB.MAP_H32, HB.MAP_H33, HB.MAP_H34, HB.MAP_H35,
                                                HB.MAP_H36, HB.MAP_H37, HB.MAP_H38, HB.MAP_H39, HB.MAP_H40)))


def export_layout():
    data = {"districts": DISTRICTS, "props": PROPS, "lights": LIGHTS,
            "marks": HB.MARKS, "bounds": HB.MAP_BOUNDS, "npcs": NPCS,
            "triggers": {k: [v[0], list(v[1]), list(v[2]), v[3], v[4]] for k, v in HB.TRIGGERS.items()}}
    try:
        import json
        import os
        saved = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())
        p = os.path.join(saved, "ECHO_historic_layout.json")
        with open(p, "w", encoding="utf-8") as fh:
            json.dump(data, fh)
        log("historic layout -> %s" % p)
    except Exception as exc:
        warn("historic layout export: %s" % exc)
