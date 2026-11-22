"""Cinematics — shot lists for the set-piece sequences, as data.

The gala reveal and the Trial 1 shift already exist (sequence.py /
trial1_sequence.py own them — this module references them, it does
not rebuild them).

Each sequence is pure data: shots with frame ranges, camera start/end
positions and targets, focal length, f-stop, move type, focus actor
and the lighting cue the shot needs. The editor builder turns a shot
list into a real LevelSequence with sequence.make_camera /
sequence.add_transform (the same helpers sequence.build_main uses),
plus a camera-cut track. Nothing here renders anything — MRQ presets
for these sequences are a laptop step (render.build_presets only
knows gala / ripple / trial1 targets today; see editor_tools.py).

The five sequences here are NEW, and they are the ones Hunter's
mockups point at (plus the two set-piece boards added later):

    LS_Intro_Funeral     ch. 2, R02 — the rainy funeral (mockup 01)
    LS_Josh_Elevator     ch. 16 — the glass elevator under fire (mockup 05)
    LS_Miami_Finale      ch. 19 + E — Miami High library, ending on
                         black, then the epilogue gala mirror (mockup 06)
    LS_Josh_Convoy       ch. 10 — the Code Red Convoy chase (mockup 04)
    LS_Severed_Line      ch. 11b — the L-train erasure set piece

Shot rules the validator enforces: shots are contiguous from frame 0
(no gaps, no overlaps), every camera and target sits inside the
map's bounds, focal 14-200 mm, f-stop 1.2-16, and the last shot of
the Miami finale ends on black (the final-shot outcome is design-doc
Q1 — UNRESOLVED, Hunter's call, not decided here).
"""
try:
    import unreal
except ImportError:  # offline / validator
    unreal = None

FPS = 24

# Existing sequences — referenced, not rebuilt here.
EXISTING = {
    "LS_Prologue_Unveiling": {"map": "L_Prologue_Gala", "built_by": "sequence.py",
                              "frames": 768, "note": "Gala reveal, 6 shots (settings.GALA_SHOTS)."},
    "LS_Trial1_Shift": {"map": "L_Trial1_Riverside2008", "built_by": "trial1_sequence.py",
                        "frames": 264, "note": "History-edit swap A -> B, 11 s."},
    "LS_Trial1_Flythrough": {"map": "L_Trial1_Riverside2008", "built_by": "trial1_sequence.py",
                             "frames": 480, "note": "Establishing flythrough, 4 shots."},
    "LS_Ripple_Demo": {"map": "L_Riverside_Ripple", "built_by": "ripple.py",
                       "frames": 480, "note": "Ripple tech demo."},
}

# New sequences. A shot is:
#   (label, (f0, f1), cam_start, cam_end, target_start, target_end,
#    focal_mm, fstop, move, focus_actor, lighting_cue)
# cam/target are (x, y, z) in the map's coordinates. move is one of
# static / dolly / crane / arc / handheld.
SEQUENCES = {
    "LS_Intro_Funeral": {
        "map": "L_Intro_Funeral", "chapter": "2", "beat": "R02",
        "mockup": "01-rainy-funeral.png",
        "note": "Rainy funeral, 11:00 AM. Overcast diffuse light, black "
                "umbrellas, white lilies, chapel in fog. No dialogue in "
                "the sequence — the eulogy choices are gameplay (R02).",
        "shots": [
            ("wide", (0, 96), (-1800, -900, 400), (-1200, -600, 300),
             (0, 0, 100), (0, 0, 100), 24, 2.8, "crane", None, "Overcast 1.0"),
            ("procession", (96, 192), (1200, 600, 220), (600, 300, 180),
             (0, 0, 100), (0, 0, 100), 35, 2.8, "dolly", None, "Overcast 1.0"),
            ("casket", (192, 288), (400, -300, 220), (200, -150, 180),
             (0, 0, 80), (0, 0, 80), 50, 1.8, "static", None, "ChapelGlow 1.3"),
            ("rivers", (288, 360), (-400, 300, 220), (-200, 150, 190),
             (0, 0, 160), (0, 0, 160), 50, 2.0, "static", "Rivers", "Overcast 0.8"),
        ]},
    "LS_Josh_Elevator": {
        "map": "L_Josh_Campus", "chapter": "16", "beat": "J16.2",
        "mockup": "05-glass-elevator-shootout.png",
        "note": "Glass elevator under fire, elevator music only. Three "
                "kids low and moving; duck the waves, pick a floor — "
                "Lab 5 only advances (combat.py ElevatorShootout).",
        "shots": [
            ("doors", (0, 72), (1000, -400, 200), (1100, -200, 220),
             (1000, 0, 150), (1000, 0, 150), 35, 2.8, "static", None, "ElevatorGlow 1.0"),
            ("duck", (72, 192), (900, 300, 250), (1100, 200, 200),
             (1000, 0, 120), (1000, 0, 120), 24, 2.8, "handheld", "Josh", "ElevatorGlow 1.6"),
            ("muzzle", (192, 312), (1300, -300, 300), (1200, 100, 250),
             (1000, 0, 150), (1000, 0, 150), 50, 2.0, "static", None, "ElevatorGlow 2.0"),
            ("floor", (312, 408), (1100, 400, 220), (1000, 200, 200),
             (1000, 0, 300), (1000, 0, 300), 35, 2.8, "crane", "Josh", "ElevatorGlow 1.2"),
            ("out", (408, 480), (800, -200, 220), (1000, 0, 200),
             (1500, 0, 150), (1500, 0, 150), 24, 2.8, "dolly", None, "LabGlow 1.0"),
        ]},
    "LS_Miami_Finale": {
        "map": "L_Miami1989", "chapter": "19 + E", "beat": "J19.4",
        "mockup": "06-miami-high-1989.png",
        "note": "Miami High library, slow motion, ending on black. "
                "UNRESOLVED (design-doc Q1): who fires the final shot, "
                "and is young Rivers killed or spared, is Hunter's call. "
                "The last shot is black by design — no outcome is staged.",
        "shots": [
            ("street", (0, 120), (-2000, 1000, 300), (-1200, 600, 250),
             (-1000, -1000, 100), (-1000, -1000, 100), 24, 2.8, "dolly", None, "MiamiSun 1.2"),
            ("hallway", (120, 264), (1500, 800, 250), (2000, 400, 220),
             (2500, -500, 160), (2500, -500, 160), 35, 2.8, "dolly", "Josh", "MiamiSun 1.0"),
            ("library", (264, 408), (2000, -800, 280), (2400, -600, 250),
             (2500, -500, 160), (2500, -500, 160), 50, 2.0, "static", "YoungRivers", "LibraryLamp 0.5"),
            ("slowmo", (408, 552), (2200, -700, 260), (2300, -600, 240),
             (2500, -500, 160), (2500, -500, 160), 85, 2.0, "static", "Josh", "MiamiSun 0.6"),
            ("black", (552, 600), (2300, -600, 240), (2300, -600, 240),
             (2500, -500, 160), (2500, -500, 160), 50, 2.0, "static", None, "MiamiSun 0.0"),
        ]},
    "LS_Josh_Convoy": {
        "map": "L_Josh_Riverside", "chapter": "10", "beat": "J10.1",
        "mockup": "04-death-squad-convoy.png",
        "note": "Code Red Convoy, ch. 10: the armored ambulance down the "
                "convoy road, the ram, the PIT flip in slow motion, the "
                "defib in Rivers' blurry first-person view, the gates.",
        "shots": [
            ("wheel", (0, 96), (0, -1400, 300), (0, -1200, 250),
             (0, -1000, 120), (0, -1000, 120), 35, 2.8, "dolly", "Josh", "ConvoyHeadlights 1.0"),
            ("ram", (96, 192), (200, -1400, 300), (500, -1200, 250),
             (500, -1000, 120), (500, -1000, 120), 50, 2.0, "handheld", None, "ConvoyHeadlights 1.5"),
            ("flip", (192, 288), (500, -1400, 350), (750, -1200, 300),
             (750, -1000, 150), (750, -1000, 150), 35, 2.8, "crane", None, "HelicopterSpot 1.0"),
            ("defib", (288, 384), (1000, -1200, 250), (1000, -1100, 200),
             (1000, -1000, 120), (1000, -1000, 120), 50, 1.8, "static", "Rivers", "HelicopterSpot 1.8"),
            ("gates", (384, 480), (1200, -1400, 300), (1500, -1200, 250),
             (1500, -1000, 120), (1500, -1000, 120), 24, 2.8, "dolly", None, "HelicopterSpot 1.6"),
        ]},
    "LS_Severed_Line": {
        "map": "L_Josh_Riverside", "chapter": "11b", "beat": "J11B.7",
        "mockup": "11b-severed-line.png (no mockup yet — set-piece board)",
        "note": "The Severed Line, ch. 11b: the L train rides while the "
                "track tears ahead of it, Josh climbs outside, walks the "
                "girder under fire, and the station erases behind him.",
        "shots": [
            ("train", (0, 96), (0, -2400, 400), (500, -2400, 350),
             (0, -2000, 200), (500, -2000, 200), 35, 2.8, "dolly", "Josh", "TrainSparks 1.0"),
            ("tear", (96, 192), (500, -2400, 400), (1000, -2400, 350),
             (1000, -2000, 200), (1000, -2000, 200), 50, 2.0, "crane", None, "TrainSparks 1.6"),
            ("girder", (192, 288), (1250, -2400, 400), (1500, -2400, 350),
             (1500, -2000, 300), (1500, -2000, 300), 35, 2.8, "handheld", "Josh", "GirderWorkLamp 1.5"),
            ("collapse", (288, 360), (1750, -2400, 400), (2000, -2400, 350),
             (2000, -2000, 120), (2000, -2000, 120), 24, 2.8, "crane", None, "TrainSparks 0.3"),
        ]},
    "LS_Intro_Board": {
        "map": "L_Intro_RiversHome", "chapter": "2", "beat": "R03",
        "mockup": "03-investigation-board (mockup 03, Rivers at the board)",
        "note": "The investigation board, ch. 2: red string, CCTV stills, "
                "the tip-line number on the news. No dialogue in the "
                "sequence — the deduction puzzle is gameplay (R03).",
        "shots": [
            ("wide", (0, 72), (-200, -600, 300), (200, -400, 250),
             (1600, -650, 100), (1600, -650, 100), 24, 2.8, "crane", None, "BoardLamp 1.0"),
            ("board", (72, 168), (1200, -300, 220), (1400, -500, 200),
             (1600, -650, 120), (1600, -650, 120), 35, 2.8, "dolly", None, "BoardLamp 1.3"),
            ("stills", (168, 240), (1400, -800, 200), (1500, -700, 180),
             (1600, -650, 120), (1600, -650, 120), 85, 2.0, "static", None, "BoardLamp 1.6"),
            ("address", (240, 312), (1000, 0, 250), (1200, -300, 220),
             (1600, -650, 100), (1600, -650, 100), 35, 2.8, "dolly", "Rivers", "BoardLamp 1.0"),
        ]},
    "LS_Trial2_Fire": {
        "map": "L_Trial2_Riverside1978", "chapter": "6b", "beat": "T2B.6",
        "mockup": "none yet — Trial 2 tenement fire (set-piece board)",
        "note": "Trial 2, ch. 6b: the tenement before the fire, the hall "
                "in smoke, the child asleep in the back room, the can in "
                "the hall. The save choice is gameplay (T2B.6), not staged.",
        "shots": [
            ("street", (0, 96), (-2000, -1000, 300), (-1500, -500, 250),
             (-1500, 0, 120), (-1500, 0, 120), 24, 2.8, "dolly", None, "TenementDusk 1.0"),
            ("tenement", (96, 192), (-1800, 500, 250), (-1500, 200, 220),
             (-1500, 0, 150), (-1500, 0, 150), 35, 2.8, "crane", None, "TenementDusk 1.2"),
            ("hall", (192, 288), (-1700, -200, 220), (-1500, -100, 200),
             (-1500, 500, 120), (-1500, 500, 120), 50, 2.0, "static", None, "HallSmoke 1.0"),
            ("child", (288, 384), (-1600, 800, 220), (-1500, 600, 200),
             (-1500, 500, 100), (-1500, 500, 100), 85, 2.0, "static", None, "HallSmoke 0.6"),
            ("choice", (384, 456), (-1200, 300, 250), (-1500, 500, 220),
             (-1500, 500, 120), (-1500, 500, 120), 35, 2.8, "dolly", "Rivers", "HallSmoke 1.0"),
        ]},
    "LS_Josh_Strangers": {
        "map": "L_Josh_Riverside", "chapter": "9", "beat": "J09.1",
        "mockup": "none yet — Josh meets Dylan, Charlie and Ava, who do not know him",
        "note": "Ch. 9: strangers who should be his friends. Memory "
                "persuasion is gameplay (J09.1) — the sequence holds on "
                "the faces while Josh proves he knows them.",
        "shots": [
            ("street", (0, 96), (1000, 1000, 300), (1200, 1200, 250),
             (1500, 1500, 120), (1500, 1500, 120), 24, 2.8, "dolly", None, "StreetOvercast 1.0"),
            ("faces", (96, 192), (1300, 1300, 220), (1400, 1400, 200),
             (1500, 1500, 150), (1500, 1500, 150), 50, 2.0, "static", "Josh", "StreetOvercast 1.0"),
            ("ava", (192, 264), (1600, 1200, 220), (1500, 1300, 200),
             (1500, 1500, 150), (1500, 1500, 150), 85, 2.0, "static", "Ava", "StreetOvercast 0.8"),
            ("believe", (264, 336), (1200, 1700, 250), (1400, 1600, 220),
             (1500, 1500, 120), (1500, 1500, 120), 35, 2.8, "dolly", None, "StreetOvercast 1.2"),
        ]},
    "LS_FAR_Bridge": {
        "map": "L_Josh_FAR", "chapter": "12", "beat": "J12.1",
        "mockup": "none yet — the snowy bridge, the van, the F.A.R. pickup",
        "note": "Ch. 12: under the snowy bridge, with comms. The van "
                "stops, the doors open. Snow, headlights, breath in the cold.",
        "shots": [
            ("snow", (0, 96), (-1800, -1300, 300), (-1600, -1100, 250),
             (-1500, -1000, 120), (-1500, -1000, 120), 24, 2.8, "dolly", None, "BridgeSnow 1.0"),
            ("bridge", (96, 192), (-1700, -800, 250), (-1500, -900, 220),
             (-1500, -1000, 120), (-1500, -1000, 120), 35, 2.8, "crane", None, "BridgeSnow 1.0"),
            ("van", (192, 288), (-1200, -1200, 300), (-1400, -1000, 250),
             (-1500, -1000, 120), (-1500, -1000, 120), 50, 2.0, "static", None, "VanHeadlights 1.5"),
            ("doors", (288, 384), (-1600, -700, 220), (-1500, -900, 200),
             (-1500, -1000, 100), (-1500, -1000, 100), 35, 2.8, "dolly", "Dylan", "VanHeadlights 1.0"),
        ]},
    "LS_Sewer_Rise": {
        "map": "L_Josh_Sewers", "chapter": "14", "beat": "J14.2",
        "mockup": "none yet — down the manhole, the water rising",
        "note": "Ch. 14: down the manhole, guided by Charlie's friend. "
                "The crowd is above, the water is rising below.",
        "shots": [
            ("manhole", (0, 96), (1200, -500, 300), (1400, -200, 250),
             (1500, 0, 100), (1500, 0, 100), 24, 2.8, "crane", None, "SewerLamp 1.0"),
            ("water", (96, 192), (1600, 300, 220), (1500, 100, 200),
             (1500, 0, 80), (1500, 0, 80), 35, 2.8, "dolly", None, "SewerLamp 0.8"),
            ("guide", (192, 288), (1300, 500, 220), (1500, 200, 200),
             (1500, 0, 120), (1500, 0, 120), 50, 2.0, "static", "Charlie", "SewerLamp 1.2"),
            ("rise", (288, 360), (1700, -300, 250), (1500, -100, 220),
             (1500, 0, 60), (1500, 0, 60), 24, 2.8, "handheld", "Josh", "SewerLamp 0.6"),
        ]},
    "LS_Portal_Jump": {
        "map": "L_Josh_Campus", "chapter": "17", "beat": "J17.4",
        "mockup": "none yet — the portal spins up, the jump to 1989",
        "note": "Ch. 17: the portal spins up on 1992 Jan 1 (as written, "
                "dates flagged not reconciled), Dylan is pushed in, "
                "Charlie hesitates, Josh jumps. Ends on white portal "
                "light — it never shows Miami, and never decides Q1.",
        "shots": [
            ("lab", (0, 96), (2000, -500, 300), (2200, -200, 250),
             (2500, 0, 150), (2500, 0, 150), 24, 2.8, "dolly", None, "LabGlow 1.0"),
            ("portal", (96, 192), (2300, 300, 250), (2400, 100, 220),
             (2500, 0, 200), (2500, 0, 200), 35, 2.8, "crane", None, "PortalCore 1.5"),
            ("push", (192, 288), (2400, -300, 220), (2500, -100, 200),
             (2500, 0, 120), (2500, 0, 120), 50, 2.0, "static", "Dylan", "PortalCore 1.8"),
            ("jump", (288, 384), (2500, 500, 250), (2500, 200, 220),
             (2500, 0, 150), (2500, 0, 150), 35, 2.8, "handheld", "Josh", "PortalCore 2.0"),
            ("white", (384, 480), (2500, 0, 220), (2500, 0, 220),
             (2500, 0, 150), (2500, 0, 150), 50, 2.0, "static", None, "PortalCore 2.0"),
        ]},
    "LS_Historic_Frombork": {
        "map": "L_Historic_Frombork1543", "chapter": "13b", "beat": "H21B.1",
        "mockup": "none yet — Frombork 1543, the tower study (H21 arrival)",
        "note": "H21, ch. 13b: Frombork, 1543. The tower, the study, the "
                "manuscript, the astrolabe. The book is the reason the "
                "Squad is here — a printed book is a target.",
        "shots": [
            ("tower", (0, 96), (-2000, -1500, 400), (-1500, -1000, 300),
             (0, 0, 150), (0, 0, 150), 24, 2.8, "crane", None, "TowerMoon 1.0"),
            ("study", (96, 192), (1200, -800, 250), (1000, -400, 220),
             (800, 0, 150), (800, 0, 150), 35, 2.8, "dolly", None, "StudyCandle 1.2"),
            ("manuscript", (192, 288), (1000, 200, 220), (900, 100, 200),
             (800, 0, 120), (800, 0, 120), 85, 2.0, "static", "Copernicus", "StudyCandle 1.6"),
            ("astrolabe", (288, 384), (600, -200, 220), (800, 0, 200),
             (800, 0, 150), (800, 0, 150), 50, 2.0, "static", None, "StudyCandle 1.0"),
        ]},
    "LS_Historic_Brno": {
        "map": "L_Historic_Brno1865", "chapter": "13b", "beat": "H22B.1",
        "mockup": "none yet — Brno 1865, the monastery garden (H22 arrival)",
        "note": "H22, ch. 13b: Brno, 1865. The garden, the pea beds, the "
                "notebook, the ratio. A notebook, counted by hand, is a target.",
        "shots": [
            ("garden", (0, 96), (-2000, 1500, 400), (-1500, 1000, 300),
             (0, 0, 100), (0, 0, 100), 24, 2.8, "crane", None, "GardenSun 1.0"),
            ("beds", (96, 192), (1200, 800, 250), (1000, 400, 220),
             (800, 0, 100), (800, 0, 100), 35, 2.8, "dolly", None, "GardenSun 1.2"),
            ("notebook", (192, 288), (1000, -200, 220), (900, 0, 200),
             (800, 0, 120), (800, 0, 120), 85, 2.0, "static", "Mendel", "GardenSun 1.0"),
            ("ratio", (288, 384), (600, 200, 220), (800, 0, 200),
             (800, 0, 100), (800, 0, 100), 50, 2.0, "static", None, "GardenSun 0.8"),
        ]},
    "LS_Historic_Paris": {
        "map": "L_Historic_Paris1885", "chapter": "13b", "beat": "H23B.1",
        "mockup": "none yet — Paris 1885, the laboratory (H23 arrival)",
        "note": "H23, ch. 13b: Paris, 1885. The laboratory, the vial, the "
                "flask, the needle. The boy (Joseph Meister, 9) is never "
                "shown and never in danger on camera — the cinematic holds "
                "on Pasteur and the glass, never on him.",
        "shots": [
            ("lab", (0, 96), (-2000, -1500, 400), (-1500, -1000, 300),
             (0, 0, 150), (0, 0, 150), 24, 2.8, "crane", None, "LabGlow 1.0"),
            ("vial", (96, 192), (1200, 800, 250), (1000, 400, 220),
             (800, 0, 120), (800, 0, 120), 50, 2.0, "static", "Pasteur", "LabGlow 1.5"),
            ("flask", (192, 288), (1000, -400, 220), (900, -100, 200),
             (800, 0, 100), (800, 0, 100), 85, 2.0, "static", None, "LabGlow 1.2"),
            ("needle", (288, 384), (600, 200, 220), (800, 0, 200),
             (800, 0, 120), (800, 0, 120), 35, 2.8, "dolly", None, "LabGlow 1.0"),
        ]},
    "LS_Historic_Gombe": {
        "map": "L_Historic_Gombe1960", "chapter": "13b", "beat": "H24B.1",
        "mockup": "none yet — Gombe 1960, the forest clearing (H24 arrival)",
        "note": "H24, ch. 13b: Gombe, 1960. The forest, the clearing, the "
                "mound, the blade of grass. A tool, stripped, is a target.",
        "shots": [
            ("forest", (0, 96), (-2000, 1500, 400), (-1500, 1000, 300),
             (0, 0, 150), (0, 0, 150), 24, 2.8, "crane", None, "ForestDusk 1.0"),
            ("clearing", (96, 192), (1200, -800, 250), (1000, -400, 220),
             (800, 0, 100), (800, 0, 100), 35, 2.8, "dolly", None, "ForestDusk 1.2"),
            ("mound", (192, 288), (1000, 200, 220), (900, 100, 200),
             (800, 0, 80), (800, 0, 80), 50, 2.0, "static", "Jane", "ForestDusk 1.0"),
            ("grass", (288, 384), (600, -200, 220), (800, 0, 200),
             (800, 0, 100), (800, 0, 100), 85, 2.0, "static", None, "ForestDusk 0.8"),
        ]},
    "LS_Historic_SilverSpring": {
        "map": "L_Historic_SilverSpring1962", "chapter": "13b", "beat": "H25B.1",
        "mockup": "none yet — Silver Spring 1962, the study (H25 arrival)",
        "note": "H25, ch. 13b: Silver Spring, 1962. The study, the desk, "
                "the manuscript, the robin on the lawn. The robin is a "
                "found object from the beat data (H25B.3 flicker), shown "
                "still — never a staged killing.",
        "shots": [
            ("study", (0, 96), (-2000, -1500, 400), (-1500, -1000, 300),
             (0, 0, 150), (0, 0, 150), 24, 2.8, "crane", None, "StudyLamp 1.0"),
            ("desk", (96, 192), (1200, 800, 250), (1000, 400, 220),
             (800, 0, 120), (800, 0, 120), 35, 2.8, "dolly", None, "StudyLamp 1.3"),
            ("manuscript", (192, 288), (1000, -200, 220), (900, 0, 200),
             (800, 0, 120), (800, 0, 120), 85, 2.0, "static", "Carson", "StudyLamp 1.6"),
            ("robin", (288, 384), (600, 200, 220), (800, 0, 200),
             (800, 0, 100), (800, 0, 100), 50, 2.0, "static", None, "StudyLamp 0.8"),
        ]},
    "LS_Rivers_Ledger": {
        "map": "L_Rivers_Office", "chapter": "18", "beat": "RV7B.3",
        "mockup": "none yet — the office, the ledger, the last night (RV7)",
        "note": "RV7, ch. 18: the office, the desk, the ledger, the "
                "window. The burn-or-keep choice is gameplay (RV7B.3) — "
                "the sequence holds on the ledger, never on a fire, and "
                "it never shows Miami and never decides Q1. RV7B.8's "
                "return to ch. 18 is gameplay, not staged here.",
        "shots": [
            ("office", (0, 96), (-1800, -1200, 400), (-1400, -800, 300),
             (0, 0, 150), (0, 0, 150), 24, 2.8, "crane", None, "OfficeNight 1.0"),
            ("desk", (96, 192), (1200, 600, 250), (1000, 300, 220),
             (800, 0, 120), (800, 0, 120), 35, 2.8, "dolly", None, "OfficeNight 1.2"),
            ("ledger", (192, 288), (1000, -200, 220), (900, 0, 200),
             (800, 0, 120), (800, 0, 120), 85, 2.0, "static", "Rivers", "OfficeNight 1.6"),
            ("window", (288, 384), (-800, 800, 250), (-1000, 600, 220),
             (-1000, 600, 150), (-1000, 600, 150), 50, 2.0, "static", None, "OfficeNight 0.8"),
        ]},
    "LS_Trial1_Arrival": {
        "map": "L_Trial1_Riverside2008", "chapter": "6", "beat": "B01",
        "mockup": "none yet — Trial 1, the alley, the portal dying behind you",
        "note": "Trial 1, ch. 6: January 22, 2008. The portal folds shut "
                "behind the trio, the suits go in the dumpster, the caps "
                "go on. Three guys in an alley — that is the whole cover.",
        "shots": [
            ("portal", (0, 96), (-2000, 3200, 400), (-2300, 3400, 300),
             (-2550, 3600, 100), (-2550, 3650, 100), 24, 2.8, "crane", None, "PortalCore 1.0"),
            ("alley", (96, 192), (-2400, 2900, 250), (-2600, 3100, 220),
             (-2640, 3150, 120), (-2640, 3150, 120), 35, 2.8, "dolly", None, "AlleyMoon 1.0"),
            ("suits", (192, 288), (-2500, 3300, 220), (-2600, 3200, 200),
             (-2640, 3150, 100), (-2640, 3150, 100), 50, 2.0, "static", "Josh", "AlleyMoon 1.2"),
            ("caps", (288, 384), (-2200, 3600, 250), (-2400, 3500, 220),
             (-2550, 3650, 120), (-2550, 3650, 120), 35, 2.8, "dolly", None, "AlleyMoon 0.8"),
        ]},
    "LS_Hub_Ferry": {
        "map": "L_Hub_Lakemont", "chapter": "7", "beat": "Q_S1_FERRY.B1",
        "mockup": "none yet — the hub after the first ripple, the river crossing",
        "note": "Ch. 7, hub S1: the pier after the first ripple. The river "
                "is still there, the fare has changed, the Ferryman still "
                "takes you across. The crossing stays open in S1a.",
        "shots": [
            ("pier", (0, 96), (1000, -2800, 400), (500, -2600, 300),
             (0, -2500, 120), (0, -2500, 120), 24, 2.8, "crane", None, "RiverDusk 1.0"),
            ("river", (96, 192), (-1000, -2000, 250), (-500, -2300, 220),
             (0, -2500, 100), (0, -2500, 100), 35, 2.8, "dolly", None, "RiverDusk 1.2"),
            ("ferryman", (192, 288), (200, -2200, 220), (100, -2400, 200),
             (0, -2500, 120), (0, -2500, 120), 85, 2.0, "static", "Ferryman", "RiverDusk 1.0"),
            ("crossing", (288, 384), (-1500, -2800, 300), (-800, -2600, 250),
             (0, -2500, 100), (0, -2500, 100), 35, 2.8, "dolly", None, "RiverDusk 0.8"),
        ]},
    "LS_Rivers_Crackdown": {
        "map": "L_Rivers_Office", "chapter": "16", "beat": "RV5B.3",
        "mockup": "none yet — the office, the crackdown order, the signature",
        "note": "RV5, ch. 16: the crackdown order, on the desk. Sign it or "
                "delay it — the choice is gameplay (RV5B.3), not staged: "
                "the sequence holds on the order, never on the sweep, "
                "which is never staged, only signed.",
        "shots": [
            ("office", (0, 96), (-1800, -1200, 400), (-1400, -800, 300),
             (0, 0, 150), (0, 0, 150), 24, 2.8, "crane", None, "OfficeNight 1.0"),
            ("desk", (96, 192), (1200, 600, 250), (1000, 300, 220),
             (800, 0, 120), (800, 0, 120), 35, 2.8, "dolly", None, "OfficeNight 1.2"),
            ("order", (192, 288), (1000, -200, 220), (900, 0, 200),
             (800, 0, 120), (800, 0, 120), 85, 2.0, "static", "Rivers", "OfficeNight 1.6"),
            ("window", (288, 384), (-800, 800, 250), (-1000, 600, 220),
             (-1000, 600, 150), (-1000, 600, 150), 50, 2.0, "static", None, "OfficeNight 0.8"),
        ]},
    "LS_Historic_Alexandria": {
        "map": "L_Historic_Alexandria300", "chapter": "13b", "beat": "H26B.1",
        "mockup": "none yet — Alexandria c. 300 BCE, the library (H26 arrival)",
        "note": "H26, ch. 13b: Alexandria, c. 300 BCE. The harbour, the "
                "library, the proof, the Elements. A proof, once written, "
                "is a target — the Squad is here for the book.",
        "shots": [
            ("harbour", (0, 96), (-2000, -1500, 400), (-1500, -1000, 300),
             (0, 0, 150), (0, 0, 150), 24, 2.8, "crane", None, "HarbourSun 1.0"),
            ("library", (96, 192), (1200, -800, 250), (1000, -400, 220),
             (800, 0, 150), (800, 0, 150), 35, 2.8, "dolly", None, "LibraryLamp 1.2"),
            ("proof", (192, 288), (1000, 200, 220), (900, 100, 200),
             (800, 0, 120), (800, 0, 120), 85, 2.0, "static", "Euclid", "LibraryLamp 1.6"),
            ("elements", (288, 384), (600, -200, 220), (800, 0, 200),
             (800, 0, 150), (800, 0, 150), 50, 2.0, "static", None, "LibraryLamp 1.0"),
        ]},
    "LS_Josh_Unit14": {
        "map": "L_Josh_Riverside", "chapter": "8", "beat": "J08.5",
        "mockup": "none yet — ch. 8, the first real choice as Unit 14",
        "note": "Ch. 8: the first real choice as Unit 14 — tell him what "
                "you saw, or stay cold. The choice is gameplay (J08.5); "
                "the sequence holds on the faces while Josh decides.",
        "shots": [
            ("street", (0, 96), (1000, 1000, 300), (1200, 1200, 250),
             (1500, 1500, 120), (1500, 1500, 120), 24, 2.8, "dolly", None, "StreetOvercast 1.0"),
            ("unit", (96, 192), (1300, 1300, 220), (1400, 1400, 200),
             (1500, 1500, 150), (1500, 1500, 150), 50, 2.0, "static", "Josh", "StreetOvercast 1.0"),
            ("choice", (192, 288), (1600, 1200, 220), (1500, 1300, 200),
             (1500, 1500, 150), (1500, 1500, 150), 85, 2.0, "static", "Josh", "StreetOvercast 0.8"),
            ("cold", (288, 384), (1200, 1700, 250), (1400, 1600, 220),
             (1500, 1500, 120), (1500, 1500, 120), 35, 2.8, "dolly", None, "StreetOvercast 1.2"),
        ]},
    "LS_Epilogue_Morning": {
        "map": "L_Josh_Riverside", "chapter": "E", "beat": "JE.9",
        "mockup": "none yet — the restored morning, the unveiling again",
        "note": "Epilogue, ch. E: the restored morning (S5). The same "
                "speech, the same podium — Josh's now. It never shows "
                "Miami and never decides Q1: the finale is behind him, "
                "the unveiling is the morning after.",
        "shots": [
            ("morning", (0, 96), (1500, 1000, 400), (2000, 500, 300),
             (2500, 0, 150), (2500, 0, 150), 24, 2.8, "crane", None, "MorningSun 1.0"),
            ("street", (96, 192), (2000, -800, 250), (2200, -400, 220),
             (2500, 0, 120), (2500, 0, 120), 35, 2.8, "dolly", None, "MorningSun 1.2"),
            ("podium", (192, 288), (2300, 400, 220), (2400, 200, 200),
             (2500, 0, 120), (2500, 0, 120), 85, 2.0, "static", "Josh", "MorningSun 1.6"),
            ("unveiling", (288, 384), (2000, 800, 250), (2200, 400, 220),
             (2500, 0, 150), (2500, 0, 150), 50, 2.0, "static", None, "MorningSun 1.0"),
        ]},
    "LS_Historic_Boston1876": {
        "map": "L_Historic_Boston1876", "chapter": "13b", "beat": "H31B.7",
        "mockup": "none yet — Boston 1876, the workshop (H31 hold)",
        "note": "H31, ch. 13b: Boston, 1876. The workshop, the transmitter, "
                "the receiver, the first call. The call going through is "
                "the hold itself (H31B.7) — gameplay, not staged: the "
                "sequence holds on the receiver while Bell finishes it, "
                "and the notebook will say so.",
        "shots": [
            ("workshop", (0, 96), (-2000, -1500, 400), (-1500, -1000, 300),
             (800, 0, 150), (800, 0, 150), 24, 2.8, "crane", None, "WorkshopLamp 1.0"),
            ("transmitter", (96, 192), (1200, -800, 250), (1000, -400, 220),
             (1000, 300, 150), (1000, 300, 150), 35, 2.8, "dolly", None, "WorkshopLamp 1.2"),
            ("receiver", (192, 288), (1000, 200, 220), (900, 100, 200),
             (800, 0, 120), (800, 0, 120), 85, 2.0, "static", "Bell", "WorkshopLamp 1.6"),
            ("call", (288, 384), (600, -200, 220), (800, 0, 200),
             (800, 0, 150), (800, 0, 150), 50, 2.0, "dolly", None, "WorkshopLamp 1.0"),
        ]},
    "LS_Historic_MenloPark1879": {
        "map": "L_Historic_MenloPark1879", "chapter": "13b", "beat": "H32B.7",
        "mockup": "none yet — Menlo Park 1879, the laboratory (H32 hold)",
        "note": "H32, ch. 13b: Menlo Park, 1879. The laboratory, the bench, "
                "the bulb, the cotton thread. The bulb burning is the hold "
                "itself (H32B.7) — gameplay, not staged: the sequence holds "
                "on the bulb while it burns thirteen and a half hours, "
                "and the notebook will say so.",
        "shots": [
            ("lab", (0, 96), (-2000, -1500, 400), (-1500, -1000, 300),
             (800, 0, 150), (800, 0, 150), 24, 2.8, "crane", None, "LabGlow 1.0"),
            ("bench", (96, 192), (1200, 800, 250), (1000, 400, 220),
             (1000, 300, 120), (1000, 300, 120), 35, 2.8, "dolly", None, "LabGlow 1.2"),
            ("bulb", (192, 288), (1000, -200, 220), (900, 0, 200),
             (800, 0, 120), (800, 0, 120), 85, 2.0, "static", "Edison", "LabGlow 1.6"),
            ("glow", (288, 384), (600, 200, 220), (800, 0, 200),
             (800, 0, 150), (800, 0, 150), 50, 2.0, "dolly", None, "LabGlow 1.0"),
        ]},
    "LS_Historic_KittyHawk1903": {
        "map": "L_Historic_KittyHawk1903", "chapter": "13b", "beat": "H33B.7",
        "mockup": "none yet — Kitty Hawk 1903, the dunes (H33 hold)",
        "note": "H33, ch. 13b: Kitty Hawk, 1903. The dunes, the rail, the "
                "propeller, the Flyer. The liftoff is the hold itself "
                "(H33B.7) — gameplay, not staged: the sequence holds on "
                "the propeller while they bolt it on, and the photograph "
                "will say so.",
        "shots": [
            ("dunes", (0, 96), (-2000, 1500, 400), (-1500, 1000, 300),
             (800, 0, 100), (800, 0, 100), 24, 2.8, "crane", None, "DuneSun 1.0"),
            ("rail", (96, 192), (1200, 800, 250), (1000, 400, 220),
             (1000, 300, 100), (1000, 300, 100), 35, 2.8, "dolly", None, "DuneSun 1.2"),
            ("propeller", (192, 288), (1000, -200, 220), (900, 0, 200),
             (800, 0, 120), (800, 0, 120), 85, 2.0, "static", "Wright", "DuneSun 1.0"),
            ("liftoff", (288, 384), (600, 200, 220), (800, 0, 200),
             (1000, 300, 100), (1000, 300, 100), 35, 2.8, "crane", None, "DuneSun 1.0"),
        ]},
    "LS_Historic_HarbourGrace1932": {
        "map": "L_Historic_HarbourGrace1932", "chapter": "13b", "beat": "H34B.7",
        "mockup": "none yet — Harbour Grace 1932, the field (H34 hold)",
        "note": "H34, ch. 13b: Harbour Grace, 1932. The field, the red "
                "Vega, the logbook, the course. The takeoff is the hold "
                "itself (H34B.7) — gameplay, not staged: the sequence "
                "holds on the logbook while she checks the course, and "
                "the logbook will say so.",
        "shots": [
            ("field", (0, 96), (-2000, 1500, 400), (-1500, 1000, 300),
             (800, 0, 100), (800, 0, 100), 24, 2.8, "crane", None, "FieldOvercast 1.0"),
            ("vega", (96, 192), (1200, -800, 250), (1000, -400, 220),
             (1000, 300, 120), (1000, 300, 120), 35, 2.8, "dolly", None, "FieldOvercast 1.2"),
            ("logbook", (192, 288), (1000, 200, 220), (900, 100, 200),
             (800, 0, 120), (800, 0, 120), 85, 2.0, "static", "Earhart", "FieldOvercast 1.0"),
            ("takeoff", (288, 384), (600, -200, 220), (800, 0, 200),
             (1000, 300, 100), (1000, 300, 100), 50, 2.8, "crane", None, "FieldOvercast 0.8"),
        ]},
    "LS_Historic_Moon1969": {
        "map": "L_Historic_Moon1969", "chapter": "13b", "beat": "H35B.7",
        "mockup": "none yet — the Moon 1969, the surface (H35 hold)",
        "note": "H35, ch. 13b: the Moon, 1969. The surface, the Eagle, "
                "the ladder, the flight plan. The step is the hold itself "
                "(H35B.7) — gameplay, not staged: the sequence holds on "
                "the flight plan while he reads the descent, and the plan "
                "will say so. Lit by the sun only — no atmosphere, "
                "shadows black (graphics pass 10).",
        "shots": [
            ("surface", (0, 96), (-2000, -1500, 400), (-1500, -1000, 300),
             (800, 0, 150), (800, 0, 150), 24, 2.8, "crane", None, "MoonSun 1.0"),
            ("eagle", (96, 192), (1200, 800, 250), (1000, 400, 220),
             (1000, 300, 120), (1000, 300, 120), 35, 2.8, "dolly", None, "MoonSun 1.2"),
            ("ladder", (192, 288), (1000, -200, 220), (900, 0, 200),
             (800, 0, 120), (800, 0, 120), 85, 2.0, "static", "Armstrong", "MoonSun 1.6"),
            ("step", (288, 384), (600, 200, 220), (800, 0, 200),
             (800, 0, 150), (800, 0, 150), 50, 2.0, "dolly", None, "MoonSun 1.0"),
        ]},
    "LS_Hub_PressRun": {
        "map": "L_Hub_Lakemont", "chapter": "7", "beat": "Q_S3_APPRENTICE.B3",
        "mockup": "none yet — the print shop, at night (hub quest)",
        "note": "S3, hub: the print shop, at night. The press runs while "
                "the Squad van is out — Squad posters by day, FAR's by "
                "night. The run is the hold itself (Q_S3_APPRENTICE.B3) "
                "— gameplay, not staged: the sequence holds on the press "
                "while the first sheet prints, and never on the van's "
                "search, which is never staged.",
        "shots": [
            ("shop", (0, 96), (-1500, 1500, 400), (-1000, 1800, 300),
             (500, 2200, 120), (500, 2200, 120), 24, 2.8, "crane", None, "PressLamp 1.0"),
            ("press", (96, 192), (1200, 2800, 250), (900, 2500, 220),
             (500, 2200, 120), (500, 2200, 120), 35, 2.8, "dolly", None, "PressLamp 1.2"),
            ("type", (192, 288), (700, 1900, 220), (600, 2100, 200),
             (500, 2200, 120), (500, 2200, 120), 85, 2.0, "static", "Apprentice", "PressLamp 1.6"),
            ("van", (288, 384), (1000, 1700, 250), (700, 2000, 220),
             (700, 2000, 100), (700, 2000, 100), 50, 2.8, "dolly", None, "PressLamp 0.8"),
        ]},
}

# Per-sequence presentation: the music cue (audio.MUSIC_CUES), the
# narration subtitle beat (accessibility.NARRATION), and the MRQ
# preset spec to create on the laptop. Presets do NOT exist yet for
# any of the 29 sequences in SEQUENCES — the spec is the build
# instruction (copy MRQ_Gala_1080p_Draft, point it at the sequence,
# same 1080p / 24 fps / EXR settings). render_shot() in editor_tools
# already prints the exact command once the preset is created.
CINE_META = {
    "LS_Intro_Funeral": {"music_cue": "funeral", "subtitle_beat": "R02"},
    "LS_Josh_Elevator": {"music_cue": "elevator", "subtitle_beat": "J16.2"},
    "LS_Miami_Finale": {"music_cue": "miami", "subtitle_beat": "J19.4"},
    "LS_Josh_Convoy": {"music_cue": "convoy", "subtitle_beat": "J10.1"},
    "LS_Severed_Line": {"music_cue": "war", "subtitle_beat": "J11B.7"},
    "LS_Intro_Board": {"music_cue": "investigation", "subtitle_beat": "R03"},
    "LS_Trial2_Fire": {"music_cue": "war", "subtitle_beat": "T2B.6"},
    "LS_Josh_Strangers": {"music_cue": "hope", "subtitle_beat": "J09.1"},
    "LS_FAR_Bridge": {"music_cue": "martial", "subtitle_beat": "J12.1"},
    "LS_Sewer_Rise": {"music_cue": "noir", "subtitle_beat": "J14.2"},
    "LS_Portal_Jump": {"music_cue": "ripple", "subtitle_beat": "J17.4"},
    "LS_Historic_Frombork": {"music_cue": "copernicus", "subtitle_beat": "H21B.1"},
    "LS_Historic_Brno": {"music_cue": "mendel", "subtitle_beat": "H22B.1"},
    "LS_Historic_Paris": {"music_cue": "pasteur", "subtitle_beat": "H23B.1"},
    "LS_Historic_Gombe": {"music_cue": "goodall", "subtitle_beat": "H24B.1"},
    "LS_Historic_SilverSpring": {"music_cue": "carson", "subtitle_beat": "H25B.1"},
    "LS_Rivers_Ledger": {"music_cue": "rivers", "subtitle_beat": "RV7B.3"},
    "LS_Trial1_Arrival": {"music_cue": "trial1", "subtitle_beat": "B01"},
    "LS_Hub_Ferry": {"music_cue": "hope", "subtitle_beat": "Q_S1_FERRY.B1"},
    "LS_Rivers_Crackdown": {"music_cue": "rivers", "subtitle_beat": "RV5B.3"},
    "LS_Historic_Alexandria": {"music_cue": "euclid", "subtitle_beat": "H26B.1"},
    "LS_Josh_Unit14": {"music_cue": "confrontation", "subtitle_beat": "J08.5"},
    "LS_Epilogue_Morning": {"music_cue": "epilogue", "subtitle_beat": "JE.9"},
    "LS_Historic_Boston1876": {"music_cue": "bell", "subtitle_beat": "H31B.7"},
    "LS_Historic_MenloPark1879": {"music_cue": "edison", "subtitle_beat": "H32B.7"},
    "LS_Historic_KittyHawk1903": {"music_cue": "wrights", "subtitle_beat": "H33B.7"},
    "LS_Historic_HarbourGrace1932": {"music_cue": "earhart", "subtitle_beat": "H34B.7"},
    "LS_Historic_Moon1969": {"music_cue": "armstrong", "subtitle_beat": "H35B.7"},
    "LS_Hub_PressRun": {"music_cue": "surveillance", "subtitle_beat": "Q_S3_APPRENTICE.B3"},
}

MRQ_PRESET_SPECS = {
    name: {"preset": "MRQ_%s_1080p_Draft" % name, "resolution": (1920, 1080),
           "fps": 24, "format": "EXR", "burn_in": True,
           "note": "Copy MRQ_Gala_1080p_Draft, point it at /Game/ECHO/Cinematics/%s" % name}
    for name in SEQUENCES
}

MOVES = {"static", "dolly", "crane", "arc", "handheld"}


def sequence_frames(name):
    """Total frames of a sequence (last shot's end)."""
    shots = SEQUENCES[name]["shots"]
    return max(f1 for _l, (f0, f1), *_r in shots)


def shot_list(name):
    """Pure: the shot list for a sequence, as dicts."""
    if name not in SEQUENCES:
        raise ValueError("unknown cinematic %s" % name)
    out = []
    for label, (f0, f1), cs, ce, ts, te, focal, fstop, move, focus, light in SEQUENCES[name]["shots"]:
        out.append({"label": label, "frames": (f0, f1), "cam_start": tuple(cs),
                    "cam_end": tuple(ce), "target_start": tuple(ts),
                    "target_end": tuple(te), "focal": focal, "fstop": fstop,
                    "move": move, "focus": focus, "lighting_cue": light,
                    "seconds": round((f1 - f0) / float(FPS), 2)})
    return out


def build_sequence(name):
    """Editor: build a LevelSequence from the shot list, with a camera
    per shot and a camera-cut track. Returns the sequence asset (None
    offline). Cameras are made with sequence.make_camera and keyed with
    sequence.add_transform / sequence.sample_move, the same helpers
    sequence.build_main uses for the gala."""
    if unreal is None:
        return None
    from . import sequence as SQ
    from . import util as U
    if name not in SEQUENCES:
        raise ValueError("unknown cinematic %s" % name)
    spec = SEQUENCES[name]
    seq = SQ._new_sequence(name)
    end = sequence_frames(name)
    SQ._setup_range(seq, end)
    cut_track = SQ._add_track(seq, unreal.MovieSceneCameraCutTrack)
    for shot in shot_list(name):
        f0, f1 = shot["frames"]
        cam = SQ.make_camera("CAM_%s_%s" % (name, shot["label"]),
                             shot["cam_start"], shot["target_start"],
                             shot["focal"], shot["fstop"])
        binding = seq.add_possessable(cam)
        keys = SQ.sample_move(f0, f1, [shot["cam_start"], shot["cam_end"]],
                              [shot["target_start"], shot["target_end"]],
                              ease=0.6 if shot["move"] != "static" else 0.0)
        SQ.add_transform(seq, binding, f0, f1 + 1, keys)
        sec = cut_track.add_section()
        sec.set_range(int(f0), int(f1))
        U.log("cinematic %s shot %s: frames %d-%d, %dmm f/%.1f, %s"
              % (name, shot["label"], f0, f1, shot["focal"], shot["fstop"], shot["move"]))
    try:
        unreal.EditorAssetLibrary.save_asset("/Game/ECHO/Cinematics/" + name)
    except Exception as exc:
        U.warn("cinematic save %s: %s" % (name, exc))
    U.log("cinematic built: %s (%d frames, %d shots)" % (name, end, len(spec["shots"])))
    return seq


def validate_cinematics():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    try:
        from . import historic_beats as HB
        from . import intro_beats as IB
        from . import josh_beats as JB
        from . import quest_beats as QB
        from . import rivers_beats as RVB
        from . import trials_beats as TRB
        bounds = {}
        bounds.update(HB.MAP_BOUNDS)
        bounds.update(IB.MAP_BOUNDS)
        bounds.update(JB.MAP_BOUNDS)
        bounds.update(QB.MAP_BOUNDS)
        bounds.update(RVB.MAP_BOUNDS)
        bounds.update(TRB.MAP_BOUNDS)
        # Trial 1 has no MAP_BOUNDS table of its own: the measured
        # extent of its triggers/checkpoints (x -2640..2150,
        # y -1440..3650), rounded out.
        bounds["L_Trial1_Riverside2008"] = (-2700, 2200, -1500, 3700)
    except Exception as exc:
        errors.append("cinematic bounds check failed: %s" % exc)
        bounds = {}
    try:
        from . import accessibility as AC
        from . import audio as AU
    except Exception as exc:
        errors.append("cinematic meta check failed: %s" % exc)
        AC = AU = None
    for name, spec in SEQUENCES.items():
        if name not in CINE_META:
            errors.append("cinematic %s has no CINE_META entry" % name)
        else:
            meta = CINE_META[name]
            if AU is not None and meta["music_cue"] not in AU.MUSIC_CUES:
                errors.append("cinematic %s music cue %s unknown"
                              % (name, meta["music_cue"]))
            if AC is not None and meta["subtitle_beat"] not in AC.NARRATION:
                errors.append("cinematic %s subtitle beat %s has no narration caption"
                              % (name, meta["subtitle_beat"]))
        if name not in MRQ_PRESET_SPECS:
            errors.append("cinematic %s has no MRQ preset spec" % name)
        else:
            pspec = MRQ_PRESET_SPECS[name]
            if pspec["preset"] != "MRQ_%s_1080p_Draft" % name or pspec["fps"] != FPS:
                errors.append("cinematic %s MRQ preset spec is wrong" % name)
    for name, spec in SEQUENCES.items():
        if spec["map"] not in bounds:
            errors.append("cinematic %s names unknown map %s" % (name, spec["map"]))
            continue
        mnx, mxx, mny, mxy = bounds[spec["map"]][:4]
        prev_end = 0
        for shot in shot_list(name):
            f0, f1 = shot["frames"]
            if f0 != prev_end:
                errors.append("cinematic %s shot %s starts at %d, expected %d (gap/overlap)"
                              % (name, shot["label"], f0, prev_end))
            prev_end = f1
            if f1 <= f0:
                errors.append("cinematic %s shot %s has no frames" % (name, shot["label"]))
            if not (14 <= shot["focal"] <= 200):
                errors.append("cinematic %s shot %s focal %s out of range"
                              % (name, shot["label"], shot["focal"]))
            if not (1.2 <= shot["fstop"] <= 16.0):
                errors.append("cinematic %s shot %s f-stop %s out of range"
                              % (name, shot["label"], shot["fstop"]))
            if shot["move"] not in MOVES:
                errors.append("cinematic %s shot %s move %s unknown"
                              % (name, shot["label"], shot["move"]))
            for pt, what in ((shot["cam_start"], "camera start"), (shot["cam_end"], "camera end"),
                             (shot["target_start"], "target start"), (shot["target_end"], "target end")):
                if not (mnx <= pt[0] <= mxx and mny <= pt[1] <= mxy):
                    errors.append("cinematic %s shot %s %s %s outside %s bounds"
                                  % (name, shot["label"], what, pt, spec["map"]))
        if name == "LS_Miami_Finale":
            last = shot_list(name)[-1]
            if last["label"] != "black" or "0.0" not in last["lighting_cue"]:
                errors.append("Miami finale does not end on black")
    for name, spec in EXISTING.items():
        if spec["frames"] <= 0:
            errors.append("existing cinematic %s has no frames" % name)
    return errors
