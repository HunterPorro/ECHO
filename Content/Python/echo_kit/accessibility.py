"""Accessibility + difficulty + photosensitivity — pure data, no `unreal` import.

Four things, kept together because they all change how the same beat
plays for a different player:

    1. Subtitles / captions: every dialogue beat in the game (built
       from the dialogue tables, so the captions can never drift from
       the script), plus narration captions for the beats that have no
       dialogue — the scripted losses, the flashes, the ripples.
       Subtitles are ON by default (PlayerSettings.subtitles).
    2. Colour-blind-safe HUD: the HUD never carries information by
       colour alone. Every colour cue has a text / shape twin, and the
       three colour-blind modes remap the palette (protan / deutan /
       tritan) without changing what the colours mean.
    3. Photosensitivity: every flash event in the game, with a reduced
       version (fade instead of flash, max one flash per 3 s, no
       strobe). The photosensitivity setting swaps the reduced version
       in; nothing in the game strobes by design.
    4. Difficulty: Story / Standard / Hard as multipliers on the
       tunables the other systems already own — suspicion rate
       (combat), grip drain (traversal), timed dialogue seconds
       (dialogue), spider sweep time, ammo. The base values stay in
       their home modules; this module only returns the effective
       value for a difficulty, so a difficulty change never edits a
       tunable.

The headache meter is an accessibility feature too: the vignette
strength is a setting (PlayerSettings.headache_vignette), the ring
is a setting (audio headphone ring level), and at 80+ the game
suggests resting instead of forcing a blackout.
"""
from . import combat as CB
from . import dialogue as DLG
from . import traversal as TRV

# ---------------------------------------------------------------------------
# Speakers, by dialogue beat. Defaults are per-module; the named beats
# are the ones where the speaker is not the viewpoint character.
# ---------------------------------------------------------------------------
SPEAKERS = {
    # Intro (Rivers, unless named).
    "P02": "Rivers", "P04": "Assistant", "P05": "Isabella",
    "R02": "Rivers", "S02": "Assistant", "T03": "Witmore",
    # Intro deepening (Sprint 1): the board chair, the driver, the
    # detective, Aunt Celia, the lab crew.
    "P02a": "Marlow", "I01a": "Eddie", "R01a": "Okafor",
    "R02a": "Celia", "S01a": "Priya",
    # Trial 1 deepening (Sprint 1): the beat cop.
    "B03a": "Officer",
    # Quests.
    "Q_FAR_CONVOY.B2": "FAR Commander",
    "Q_HUB_RECRUIT.B2": "FAR Recruiter",
    "Q_HUB_SURVIVORS.B2": "Survivor",  # the survivor answers, not Dylan (VO script fix)
    # Hub side content (quest_beats.py): the tip caller, Witmore, the
    # investor, the survivor, the caravan commander.
    "Q_S0_TIPLINE.B1": "Tip Caller",
    "Q_S0_WITMORE.B3": "Witmore",
    "Q_S0_INVESTOR.B2": "Investor",
    "Q_S1A_FAMILIES.B2": "Survivor",
    "Q_S3_CARAVAN.B2": "FAR Commander",
    # Lab / FAR deepening 2 (sprint 2 of the second 10): the new
    # dialogue beats are spoken by the person Josh is talking to —
    # the commander, the medic, the quartermaster, the guard, the chemist.
    "Q_HUB_RECRUIT.B5": "FAR Commander",
    "Q_HUB_RESCUE.B5": "FAR Medic",
    "Q_S3_CARAVAN.B5": "FAR Quartermaster",
    "Q_S3_CHECKPOINT.B5": "Checkpoint Guard",
    "Q_LAB_SEWER.B3": "Chemist",
    # Hub deepening 3 (Nov 21, sprint 8 of the second 10).
    "Q_S0_BANNERS.B5": "Sign Painter",
    "Q_S1_MARKET.B5": "Stallholder",
    "Q_S2_BRIDGE.B5": "Bridge Keeper",
    "Q_S3_WIRE.B5": "Wire-Runner",
    "Q_S4_SHOP.B5": "Shopkeeper",
    "Q_S5_ARCHIVE.B5": "Archivist",
    "Q_S0_FLOWERS.B5": "Florist",
    "Q_S1_PHOTOS.B5": "Photographer",
    "Q_S2_DOCTOR.B5": "Doctor",
    "Q_S3_BAKER.B5": "Baker",
    "Q_S4_GARDENER.B5": "Gardener",
    "Q_S5_CLOCK.B5": "Clockmaker",
    # Hub deepening 5 (Nov 22, sprint 3 of the fifth 10).
    "Q_S0_POSTMAN.B5": "Postman",
    "Q_S1_SEAMSTRESS.B5": "Seamstress",
    "Q_S2_LIGHTHOUSE.B5": "Lighthouse Keeper",
    "Q_S3_RUNNER.B5": "Runner",
    "Q_S4_BOOKSELLER.B5": "Bookseller",
    "Q_S5_BEEKEEPER.B5": "Beekeeper",
    # Hub deepening 6 (Nov 22, sprint 3 of the sixth 10).
    "Q_S0_UNDERTAKER.B5": "Undertaker",
    "Q_S1A_CLOCKMAKER.B5": "Harbour Clockmaker",
    "Q_S2_CAPTAIN.B5": "Ferry Captain",
    "Q_S3_APPRENTICE.B5": "Print Apprentice",
    "Q_S4_ICEHOUSE.B5": "Icehouse Keeper",
    "Q_S5_DAUGHTER.B5": "Keeper's Daughter",
    # Josh arc.
    "J08.5": "Squad Leader", "J09.1": "Dylan", "J09.3": "Ava",
    "J10.8": "Squad Medic", "J11.3": "FAR Leader", "J12.3": "FAR Leader",
    "J12.1a": "Dylan",
    "J13.3": "FAR Leader", "J13.3a": "Squad Leader", "J17.1": "Rivers", "J19.2": "Josh",
    "JE.2": "Josh", "JE.3": "Ava",
    # Josh deepening 2 (Sprint 8 of 10): the new dialogue beats are
    # spoken by the person Josh is talking to — the leader, Ava,
    # Dylan, Charlie, the FAR leader, Rivers.
    "J08.5a": "Squad Leader", "J11.2b": "Ava", "J11.3a": "Dylan",
    "J11.3b": "Charlie", "J13.1b": "Dylan", "J13.2a": "Dylan",
    "J13.3b": "FAR Leader", "J16.1b": "Charlie", "J16.2a": "Charlie",
    "J17.1b": "Rivers",
    # Josh deepening 3 (Sprint 6 of the second 10): the new dialogue
    # beats are spoken by the person Josh is talking to — the
    # neighbour, the sewer guide, the FAR leader, Charlie, the marcher,
    # Ava, the cashier, Dylan.
    "J07.3a": "Neighbour", "J9B.2a": "Sewer Guide", "J12.3a": "FAR Leader",
    "J13B.1b": "Charlie", "J14.1a": "Marcher", "J15.2a": "Ava",
    "J16.3a": "Charlie", "J17.3a": "Charlie", "J18.3a": "Cashier",
    "J19.2a": "Dylan",
    # Josh deepening 4 (Sprint 5 of the third 10): the new dialogue
    # beats are spoken by the person Josh is talking to — the
    # survivor, Ava, the medic, the FAR leader, the cashier, Dylan,
    # and mom.
    "J07.4a": "Survivor", "J09.4a": "Ava", "J9B.3a": "Survivor",
    "J10.8a": "Squad Medic", "J12.3b": "FAR Leader",
    "J13B.2a": "Ava", "J14.4a": "Dylan", "J18.3b": "Cashier",
    "J19.1a": "Dylan", "JE.1b": "Mom",
    # Josh deepening 5 (Sprint 5 of the fourth 10): the new dialogue
    # beats are spoken by the person Josh is talking to — the
    # neighbour, the leader, Charlie, Dylan, the medic, Ava, the FAR
    # leader. Every speaker already has a subtitle colour.
    "J07.5a": "Neighbour", "J08.6a": "Squad Leader", "J09.4b": "Charlie",
    "J9B.3b": "Dylan", "J10.8b": "Squad Medic", "J11.2c": "Ava",
    "J12.3c": "FAR Leader", "J13.3c": "Charlie", "J14.4b": "Dylan",
    "J17.2b": "Dylan",
    # Josh deepening 6 (sprint 3 of the seventh 10): the new dialogue
    # beats are spoken by the person Josh is talking to — Ava, Dylan,
    # Charlie, and the FAR leader. Every speaker already has a subtitle colour.
    "J09.4c": "Charlie", "J12.3d": "FAR Leader", "J13B.2b": "Ava", "J13B.2c": "Dylan",
    "J13B.2d": "Charlie", "J13B.2e": "Charlie", "J13C.3a": "Ava", "J13C.3b": "Dylan",
    "J13C.3c": "FAR Leader", "J13C.3d": "Dylan", "J13C.3e": "Charlie", "J18.3c": "Charlie",
    # Trials.
    "T2B.6": "Rivers", "T3B.12": "Rivers", "T3B.3": "Councilman",
    "T3B.7": "Rivers", "T4B.4": "Unit 14", "T5B.4": "Unit 14",
    "T6B.4": "Unit 14", "T7B.3": "Unit 14",
    # Trials / anchors deepening 2 (Nov 21): the post-snap-back
    # choices are spoken by the trial's player (Rivers / Unit 14)
    # and the anchor choices by Josh.
    "T2B.12c": "Rivers", "T3B.12c": "Rivers", "T4B.7b": "Unit 14",
    "T5B.7b": "Unit 14", "T6B.7b": "Unit 14", "T7B.7b": "Unit 14",
    "A2B.7d": "Josh", "A3B.6d": "Josh", "A4B.7d": "Josh",
    # Trials / anchors deepening 3 (Nov 21): the morning-after
    # choices are spoken by the trial's player (Rivers / Unit 14)
    # and the anchor choices by Josh.
    "T2B.12e": "Rivers", "T3B.12e": "Rivers", "T4B.7d": "Unit 14",
    "T5B.7d": "Unit 14", "T6B.7d": "Unit 14", "T7B.7d": "Unit 14",
    "A2B.7f": "Josh", "A3B.6f": "Josh", "A4B.7f": "Josh",
    # Trials / anchors deepening 4 (Nov 22): 9 new dialogue speakers.
    "T2B.12g": "Rivers", "T3B.12g": "Rivers", "T4B.7f": "Unit 14",
    "T5B.7f": "Unit 14", "T6B.7f": "Unit 14", "T7B.7f": "Unit 14",
    "A2B.7h": "Josh", "A3B.6h": "Josh", "A4B.7h": "Josh",
    # Trials / anchors deepening 5 (Nov 22): 9 new dialogue speakers.
    "T2B.12i": "Rivers", "T3B.12i": "Rivers", "T4B.7h": "Unit 14",
    "T5B.7h": "Unit 14", "T6B.7h": "Unit 14", "T7B.7h": "Unit 14",
    "A2B.7j": "Josh", "A3B.6j": "Josh", "A4B.7j": "Josh",
    # Trials / anchors deepening 6 (Nov 22): 3 new dialogue speakers.
    "A2B.7l": "Josh", "A3B.6l": "Josh", "A4B.7l": "Josh",
    # Anchors.
    "A2B.5": "Josh", "A3B.4": "Josh", "A4B.6": "Josh",
}
_DEFAULT_SPEAKER = {"intro": "Rivers", "quest": "FAR", "josh": "Josh",
                    "trials": "Rivers", "anchors": "Josh", "rivers": "Rivers"}

# Narration captions for beats with no dialogue — the scripted losses,
# the flashes, the ripples. These are captions, not new story: each one
# restates what the beat already does.
NARRATION = {
    "I03": "[Isabella hides. The robbers find her. She cannot be saved — not yet.]",
    "B11": "[The snap-back: headache, nosebleed, the building explodes behind you.]",
    "J08.4": "[A Timeline Sight flash. Shown, never played.]",
    "J08.8": "[Isabella comes home, takes her medicine, and lives.]",
    "J10.5": "[Rivers' vision clears, beat by beat: 0.2, 0.4, 0.6, 0.8, 1.0.]",
    "J11B.7": "[The station erases behind you.]",
    "J15.4": "[Ava's voice goes quiet over comms. 'I love you.']",
    "J17.2": "[Rivers remembers. 'I caused all of this.']",
    "JE.3": "[Black. Then, ten years later, the same speech.]",
    "A3B.7": "[You try to warn her. The fixed point snaps you back.]",
    "RV3B.6": "[The shot, heard through the window. That is all this memory shows of it.]",
    # Cinematic narration (cinematics.CINE_META): one caption per sequence.
    "R02": "[Rain on the roof. Black umbrellas. The chapel, in fog.]",
    "R03": "[Red string, CCTV stills. The board is the brightest thing in the room.]",
    "T2B.6": "[A child, asleep in the back room. The can, in the hall.]",
    "J09.1": "[Strangers who should be his friends. He has to prove he knows them.]",
    "J10.1": "[The armored ambulance, down the convoy road. The ram is coming.]",
    "J12.1": "[Snow. A bridge. The van stops, the doors open.]",
    "J14.2": "[Down the manhole. The crowd is above. The water is rising.]",
    "J16.2": "[The glass elevator, under fire. Duck the waves, pick a floor.]",
    "J17.4": "[The portal spins up. Dylan in, Charlie hesitating, Josh jumping.]",
    "J19.4": "[The library, in slow motion. Then black. The outcome is not decided.]",
    # Cinematics deepening 2 (sprint 9 of the third 10): one caption per
    # new sequence (6), plus one per new set piece (3), plus RV7B.6.
    "H21B.1": "[Frombork, 1543. A tower, a book, and a canon who has moved the Earth.]",
    "H22B.1": "[Brno, 1865. A garden, a notebook, and a monk who has counted the world.]",
    "H23B.1": "[Paris, 1885. A laboratory, a vial, and a chemist who has tamed a disease.]",
    "H24B.1": "[Gombe, 1960. A forest, a mound, and a woman who watches chimpanzees.]",
    "H25B.1": "[Silver Spring, 1962. A study, a manuscript, and a woman who has counted the silence.]",
    "RV7B.3": "[The files. Burn them, and the names are ash. Keep the ledger, and the names stay on paper.]",
    "H24B.4": "[What the chimps do, and what it proves. The tool is the reason the Squad is here.]",
    "T5B.3": "[Two files. The ruling, and her notes. Swap both.]",
    "RV7B.4": "[Pick the file that must not survive. The roster is set aside. The names are the file that matters.]",
    "RV7B.6": "[Timeline Sight. The Squad, on the wall — the ones you disbanded, or kept.]",
    # Cinematics deepening 3 (sprint 2 of the fifth 10): one caption per
    # new sequence (6), plus one per new set piece (3), plus RV1B.1.
    "B01": "[January 22, 2008. The portal folds shut behind you. Hide the suits.]",
    "B06": "[Three seconds at the lock. Tyler and John screen you. Click.]",
    "Q_S1_FERRY.B1": "[The pier, after the first ripple. The river is still there. The fare has changed.]",
    "Q_S4_WINDOW.B3": "[The window, before. Look — but do not touch. Nothing here can be saved.]",
    "RV1B.1": "[The office, after the gala. The board is already waiting.]",
    "RV5B.3": "[The crackdown order, on the desk. Sign it, or delay it. Either way, it is his signature.]",
    "H26B.1": "[Alexandria, c. 300 BCE. A library, a geometer, and a proof the Squad wants erased.]",
    "H26B.4": "[The axioms, in order. A proof is a target too.]",
    "J08.5": "[Unit 14. Tell him what you saw — or stay cold.]",
    "JE.9": "[Ten years later. The same speech, the same podium. Yours now.]",
    # Cinematics deepening 4 (sprint 4 of the seventh 10): one caption per
    # new sequence (6). The three new set pieces share their cinematic's
    # beat — the piece is the scripted moment inside the beat the
    # cinematic frames — so they need no extra captions.
    "H31B.7": "[Boston, 1876. The receiver, in the light. 'Mr. Watson, come here, I want you.']",
    "H32B.7": "[Menlo Park, 1879. A cotton thread, glowing. Thirteen and a half hours.]",
    "H33B.7": "[Kitty Hawk, 1903. Twelve seconds in the air, and the world after it.]",
    "H34B.7": "[Harbour Grace, 1932. A red aeroplane, on the grass. Two thousand and twenty-six miles, alone.]",
    "H35B.7": "[The Moon, 1969. One small step, at 10:56 at night.]",
    "Q_S3_APPRENTICE.B3": "[The press, at night. The Squad's posters by day — FAR's by night.]",
}

# Caption style. Speaker colours are chosen to survive the three
# colour-blind modes (see HUD_COLOURS): they differ in lightness and
# in the speaker NAME, which is always printed — colour is never the
# only way to tell who is speaking.
SUBTITLE_STYLE = {
    "default_size_pct": 100,
    "size_range_pct": (75, 150),
    "background": "dark, 60% opacity, behind the text",
    "speaker_colours": {"Rivers": "#E8C86A", "Isabella": "#E8A0A0", "Josh": "#9AC8E8",
                        "Ava": "#C8A0E8", "Dylan": "#A0D8A0", "Witmore": "#D8D8D8",
                        "FAR Leader": "#E8B060", "FAR Commander": "#E8B060",
                        "FAR": "#E8B060", "Marlow": "#C9A227", "Eddie": "#9AC8E8", "Okafor": "#B0C8D8",
                        "Celia": "#E8A0A0", "Priya": "#A0D8A0", "Officer": "#B0C8D8",
                        "FAR Recruiter": "#E8B060", "Assistant": "#B0B0B0",
                        "FAR Medic": "#E8B060", "FAR Quartermaster": "#E8B060",
                        "Checkpoint Guard": "#B0C8D8", "Chemist": "#A0D8A0",
                        # Hub deepening 3 speakers (Nov 21, sprint 8
                        # of the second 10; colours reuse values
                        # already used for other speakers).
                        "Sign Painter": "#E8B060", "Stallholder": "#A0D8A0",
                        "Bridge Keeper": "#E8C8A0", "Wire-Runner": "#A0D8A0",
                        "Shopkeeper": "#E8C8A0", "Archivist": "#C9A227",
                        # Hub deepening 4 speakers (Nov 22, sprint 7
                        # of the third 10; colours reuse values
                        # already used for other speakers).
                        "Florist": "#E8A0A0", "Photographer": "#B0B0B0",
                        "Doctor": "#9AC8E8", "Baker": "#E8C8A0",
                        "Gardener": "#A0D8A0", "Clockmaker": "#C9A227",
                        # Hub deepening 5 speakers (Nov 22, sprint 3
                        # of the fifth 10; colours reuse values
                        # already used for other speakers).
                        "Postman": "#D8D8A0", "Seamstress": "#E8A0A0",
                        "Lighthouse Keeper": "#9AC8E8", "Runner": "#A0D8A0",
                        "Bookseller": "#C9A227", "Beekeeper": "#E8B060",
                        # Hub deepening 6 speakers (Nov 22, sprint 3
                        # of the sixth 10; colours reuse values
                        # already used for other speakers).
                        "Undertaker": "#B0B0B0", "Harbour Clockmaker": "#C9A227",
                        "Ferry Captain": "#9AC8E8", "Print Apprentice": "#D8D8A0",
                        "Icehouse Keeper": "#A0D8A0", "Keeper's Daughter": "#E8B060",
                        "Squad Leader": "#B0C8D8", "Squad Medic": "#B0C8D8",
                        "Councilman": "#D8C8A0", "Unit 14": "#B0C8D8",
                        "Tip Caller": "#D8D8A0", "Investor": "#C9A227",
                        "Survivor": "#A0D8A0", "Charlie": "#E8C8A0",
                        "Sewer Guide": "#B0C8D8", "Marcher": "#A0D8A0",
                        "Cashier": "#D8D8A0", "Neighbour": "#D8C8A0",
                        "Mom": "#E8A0A0",
                        "narrator": "#FFFFFF"},
    "note": "The speaker NAME is always printed. Colour is decoration, never information.",
}

# ---------------------------------------------------------------------------
# Colour-blind-safe HUD. Each mode remaps the three HUD colours; every
# entry carries a text twin, so the information survives any mode.
# ---------------------------------------------------------------------------
HUD_COLOURS = {
    "none": {"objective": "#E8C86A", "suspicion": "#E86A5A", "state": "#9AC8E8",
             "note": "Default: gold objective, red suspicion, blue state."},
    "protan": {"objective": "#E8C86A", "suspicion": "#5A8AE8", "state": "#E8A0D8",
               "note": "Protanopia: suspicion moves red -> blue, state moves blue -> magenta."},
    "deutan": {"objective": "#E8C86A", "suspicion": "#5A8AE8", "state": "#E8A0D8",
               "note": "Deuteranopia: same remap as protan — red/green confusion is the risk."},
    "tritan": {"objective": "#E8C86A", "suspicion": "#E85A5A", "state": "#5AD8A0",
               "note": "Tritanopia: state moves blue -> green, suspicion stays red."},
}

# What the colour means, in words — the text twin that is always shown.
HUD_TEXT_TWINS = {
    "objective": "OBJECTIVE — <name> (torn-paper note, top left)",
    "suspicion": "Suspicion <n>% — calm / suspicious / alerted / hunting (number + word)",
    "state": "<state name> — <era> (shown only during Timeline Sight)",
    "headache": "Headache <n>/100 as a vignette + pulse; at 80+ the game says 'rest'",
}


def hud_colours(mode):
    """The HUD palette for a colour-blind mode."""
    if mode not in HUD_COLOURS:
        raise ValueError("unknown colour-blind mode %s" % mode)
    return dict(HUD_COLOURS[mode])


# ---------------------------------------------------------------------------
# Contrast + colour-blind-safe palettes. The HUD never carries
# information by colour alone (see HUD_TEXT_TWINS), and the same rule
# holds for the 16 visual-design palettes: their three accent swatches
# are decoration (practicals, signage, emissives), never the only way
# to tell two things apart — so the check below measures, per palette
# and per colour-blind mode, how far apart the accents stay after the
# simulation, and the validator pins the measured minimum.
# Machado et al. (2009) simulation matrices, RGB 0..1.
# ---------------------------------------------------------------------------
CVD_MATRICES = {
    "protan": [[0.567, 0.433, 0.0], [0.558, 0.442, 0.0], [0.0, 0.242, 0.758]],
    "deutan": [[0.625, 0.375, 0.0], [0.7, 0.3, 0.0], [0.0, 0.3, 0.7]],
    "tritan": [[0.95, 0.05, 0.0], [0.0, 0.433, 0.567], [0.0, 0.475, 0.525]],
}


def _hex_rgb(hexcol):
    """'#E8C86A' -> (0.91, 0.78, 0.42), RGB 0..1."""
    return tuple(int(hexcol[i:i + 2], 16) / 255.0 for i in (1, 3, 5))


def _relative_luminance(rgb):
    """WCAG relative luminance for an RGB 0..1 tuple."""
    def f(v):
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = [f(v) for v in rgb]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(hex_a, hex_b):
    """WCAG contrast ratio between two hex colours (1..21)."""
    la, lb = _relative_luminance(_hex_rgb(hex_a)), _relative_luminance(_hex_rgb(hex_b))
    hi, lo = max(la, lb), min(la, lb)
    return round((hi + 0.05) / (lo + 0.05), 2)


def _simulate_cvd(rgb, mode):
    """The colour as a viewer with protan/deutan/tritanopia sees it."""
    m = CVD_MATRICES[mode]
    return tuple(sum(m[i][j] * rgb[j] for j in range(3)) for i in range(3))


def _rgb_distance(a, b):
    """Euclidean distance between two RGB 0..1 colours (0..1.73)."""
    return (sum((x - y) ** 2 for x, y in zip(a, b))) ** 0.5


def palette_colourblind_report():
    """Per palette, per colour-blind mode: the smallest distance between
    any two accent swatches after the simulation. Returns
    {palette_id: {mode: min_distance}}. Measured minimum across all 16
    palettes and all four modes is 0.151 (tritan); the validator pins
    0.10, so a later palette edit that collapses two accents is caught.
    Lazy import: visual_design is data-only, but the import stays local
    to match the other table builders in this module."""
    from . import visual_design as VD
    report = {}
    for sid, p in sorted(VD.PALETTES.items()):
        accents = [_hex_rgb(h) for h in p["accents"]]
        per_mode = {}
        for mode in ("none", "protan", "deutan", "tritan"):
            ds = []
            for i in range(3):
                for j in range(i + 1, 3):
                    a = accents[i] if mode == "none" else _simulate_cvd(accents[i], mode)
                    b = accents[j] if mode == "none" else _simulate_cvd(accents[j], mode)
                    ds.append(_rgb_distance(a, b))
            per_mode[mode] = round(min(ds), 3)
        report[sid] = per_mode
    return report


# ---------------------------------------------------------------------------
# High-contrast mode. Same speaker colours as the subtitle style — every
# one measures at least 7.8:1 against the dark background, so they pass
# the 7:1 high-contrast bar already — what the mode changes is the
# backing (60% -> 100% opaque), a 2 px outline, and filled icons with
# words, so nothing is carried by colour or by a thin line alone.
# ---------------------------------------------------------------------------
HIGH_CONTRAST = {
    "subtitle_background": "black, 100% opacity",
    "subtitle_outline_px": 2,
    "objective_icon": "filled diamond + the word OBJECTIVE",
    "suspicion_icon": "filled triangle + the number",
    "state_icon": "filled circle + the state name",
    "note": "High contrast: opaque backing, 2 px outline, filled icons with words. Speaker colours unchanged — all already 7:1+.",
}


def high_contrast_style(enabled):
    """The subtitle style for a high-contrast setting. Off returns the
    base style (60% backing, no outline); on returns the opaque,
    outlined style. The speaker colours are the same either way."""
    if not enabled:
        return {"background": SUBTITLE_STYLE["background"], "outline_px": 0,
                "speaker_colours": dict(SUBTITLE_STYLE["speaker_colours"])}
    return {"background": HIGH_CONTRAST["subtitle_background"],
            "outline_px": HIGH_CONTRAST["subtitle_outline_px"],
            "speaker_colours": dict(SUBTITLE_STYLE["speaker_colours"])}


# ---------------------------------------------------------------------------
# Photosensitivity — every flash event, and its reduced version.
# Nothing in the game strobes by design; the reduced version is a fade.
# ---------------------------------------------------------------------------
FLASH_EVENTS = {
    "ripple_wave": {"flash": "paper-tear wave, white flash 0.5 s at the leading edge",
                    "reduced": "fade in over 1.5 s, no white flash",
                    "max_per_3s": 1},
    "portal_launch": {"flash": "portal core flares white on launch",
                      "reduced": "portal brightens over 1.5 s, no flare",
                      "max_per_3s": 1},
    "snap_back": {"flash": "white flash + screen tear on the pull back",
                  "reduced": "fade to black, 1 s, then the new state",
                  "max_per_3s": 1},
    "muzzle_flash": {"flash": "muzzle flash per shot (firefights, elevator)",
                     "reduced": "no muzzle flash; the shot is a sound + a hit marker",
                     "max_per_3s": 3},
    "defib_shock": {"flash": "defib shock: a white pulse per beat (5 beats)",
                    "reduced": "a soft pulse, no white, one per beat",
                    "max_per_3s": 1},
    "sight_flicker": {"flash": "Timeline Sight flicker on toggle",
                      "reduced": "a crossfade, 0.5 s, no flicker",
                      "max_per_3s": 2},
    "slowmo_flash": {"flash": "slow-motion entry: a brief white edge",
                     "reduced": "no edge; the slow motion starts with a fade",
                     "max_per_3s": 1},
    "portal_surge": {"flash": "portal surge: white flash as the portal peaks",
                     "reduced": "portal brightens over 2 s, no flash",
                     "max_per_3s": 1},
    "siren_wail": {"flash": "lockdown siren light: red strobe with the wail (S4)",
                   "reduced": "steady red light, no strobe, no flash",
                   "max_per_3s": 1},
}


# Photosensitivity modes. The old boolean setting maps to "reduce"
# (see photosensitivity_mode_for); "strict" is the stronger mode for
# players who need no flashes at all — it also kills camera shake,
# so the portal and siren sequences play as fades.
PHOTOSENSITIVITY_MODES = {
    "off": {"shake_mult": 1.0, "flash_policy": "flash", "max_flashes_per_3s": 3,
            "note": "Off: the game as staged. Nothing strobes by design, but flashes play."},
    "reduce": {"shake_mult": 0.5, "flash_policy": "reduced", "max_flashes_per_3s": 1,
               "note": "Reduce: every flash event plays its reduced version, at most one flash per 3 s, half shake."},
    "strict": {"shake_mult": 0.0, "flash_policy": "reduced", "max_flashes_per_3s": 0,
               "note": "Strict: no flashes at all, no camera shake. Portal and siren sequences play as fades."},
}


def photosafe_profile(mode):
    """The effective flash/shake profile for a photosensitivity mode.
    Returns {mode, shake_mult, events: {event: 'flash'|'reduced'},
    max_flashes_per_3s}. Strict is the only mode with a 0 cap."""
    if mode not in PHOTOSENSITIVITY_MODES:
        raise ValueError("unknown photosensitivity mode %s" % mode)
    m = PHOTOSENSITIVITY_MODES[mode]
    reduced = m["flash_policy"] == "reduced"
    return {"mode": mode, "shake_mult": m["shake_mult"],
            "events": {e: photosafe_event(e, reduced)[0] for e in FLASH_EVENTS},
            "max_flashes_per_3s": m["max_flashes_per_3s"]}


def photosensitivity_mode_for(photosensitivity_on, mode="reduce"):
    """The old boolean setting plus a mode choice. Off stays off;
    on defaults to reduce; strict is chosen explicitly in Settings."""
    if not photosensitivity_on:
        return "off"
    if mode not in PHOTOSENSITIVITY_MODES:
        raise ValueError("unknown photosensitivity mode %s" % mode)
    return mode


def photosafe_event(event, photosensitivity_on):
    """The event spec to play. With photosensitivity on, the reduced
    version. Returns (kind, spec) where kind is 'flash' or 'reduced'."""
    if event not in FLASH_EVENTS:
        raise ValueError("unknown flash event %s" % event)
    if photosensitivity_on:
        return ("reduced", FLASH_EVENTS[event]["reduced"])
    return ("flash", FLASH_EVENTS[event]["flash"])


# ---------------------------------------------------------------------------
# Difficulty — multipliers on the tunables the other systems own.
# Story is easier, Hard is harder; Standard is the base values.
# ---------------------------------------------------------------------------
DIFFICULTY = {
    "story": {"suspicion_rate_mult": 0.6, "grip_drain_mult": 0.6,
              "timed_seconds_mult": 1.5, "spider_sweep_mult": 1.5,
              "ammo_mult": 2.0, "detection_range_mult": 0.8,
              "shake_mult": 0.5,
              "note": "Story: the game is a story. Stealth and climbs are forgiving; timed beats give you half as long again."},
    "standard": {"suspicion_rate_mult": 1.0, "grip_drain_mult": 1.0,
                 "timed_seconds_mult": 1.0, "spider_sweep_mult": 1.0,
                 "ammo_mult": 1.0, "detection_range_mult": 1.0,
                 "shake_mult": 1.0,
                 "note": "Standard: the base tunables, as the directors were written."},
    "hard": {"suspicion_rate_mult": 1.4, "grip_drain_mult": 1.4,
             "timed_seconds_mult": 0.75, "spider_sweep_mult": 0.75,
             "ammo_mult": 0.75, "detection_range_mult": 1.1,
             "shake_mult": 1.0,
             "note": "Hard: faster suspicion, faster grip drain, shorter timers, less ammo. Timed beats never go below 5 s."},
}

MIN_TIMED_SECONDS = 5.0


def difficulty_for(name):
    if name not in DIFFICULTY:
        raise ValueError("unknown difficulty %s" % name)
    return dict(DIFFICULTY[name])


def effective_suspicion_rate(difficulty):
    """Suspicion %/s for a difficulty (base: combat.SUSPICION_RATE 45)."""
    return round(CB.SUSPICION_RATE * difficulty_for(difficulty)["suspicion_rate_mult"], 1)


def effective_grip_drain(difficulty, under_fire=False):
    """Grip drain per second on a traversal route (base: under-fire
    drain 2.0/s; calm routes drain only on node moves, not per second)."""
    base = TRV.UNDER_FIRE_DRAIN_PER_SEC if under_fire else 0.0
    return round(base * difficulty_for(difficulty)["grip_drain_mult"], 2)


def effective_timed_seconds(beat_id, difficulty):
    """Timed dialogue seconds for a difficulty. Never below 5 s, so
    Hard never makes a timed beat unanswerable."""
    base = DLG.TIMED_SECONDS.get(beat_id)
    if base is None:
        return None
    return max(MIN_TIMED_SECONDS,
               round(base * difficulty_for(difficulty)["timed_seconds_mult"], 1))


def effective_spider_sweep(difficulty):
    """Spider sweep seconds (base: combat.SPIDER_SWEEP_SECONDS 8)."""
    return round(CB.SPIDER_SWEEP_SECONDS * difficulty_for(difficulty)["spider_sweep_mult"], 1)


def effective_ammo(shooter, difficulty):
    """Ammo for a shooter (base: combat.SHOOTERS). Story doubles it;
    Hard quarters it — then floors at 1, so you are never out before
    the first shot."""
    base = CB.SHOOTERS[shooter]["ammo"]
    return max(1, int(base * difficulty_for(difficulty)["ammo_mult"]))


# ---------------------------------------------------------------------------
# Subtitles — built from the dialogue tables, so they can never drift.
# ---------------------------------------------------------------------------
def subtitle_for(beat_id):
    """Captions for a dialogue beat: [{speaker, text, response}].
    Returns [] for a beat with no dialogue (use narration_for)."""
    from . import anchors_beats as AB
    from . import epilogue as EP
    from . import historic_beats as HB
    from . import intro_beats as IB
    from . import josh_beats as JB
    from . import quest_beats as QB
    from . import rescue_anchors as RB
    from . import rivers_beats as RVB
    from . import trial1_beats as T1B
    from . import trials_beats as TRB
    for source, order, default in ((IB.DIALOGUE, "text_response_tag", _DEFAULT_SPEAKER["intro"]),
                                   (QB.DIALOGUE, "tag_text_response", _DEFAULT_SPEAKER["quest"]),
                                   (JB.DIALOGUE, "tag_text_response", _DEFAULT_SPEAKER["josh"]),
                                   (TRB.DIALOGUE, "tag_text_response", _DEFAULT_SPEAKER["trials"]),
                                   (AB.DIALOGUE, "tag_text_response", _DEFAULT_SPEAKER["anchors"]),
                                   (RB.DIALOGUE, "tag_text_response", _DEFAULT_SPEAKER["anchors"]),
                                   (HB.DIALOGUE, "tag_text_response", _DEFAULT_SPEAKER["anchors"]),
                                   (EP.DIALOGUE, "tag_text_response", _DEFAULT_SPEAKER["josh"]),
                                   (RVB.DIALOGUE, "tag_text_response", _DEFAULT_SPEAKER["rivers"]),
                                   (T1B.DIALOGUE, "tag_text_response", _DEFAULT_SPEAKER["trials"])):
        if beat_id in source:
            choices = DLG.normalize_choices(beat_id, source[beat_id], order)
            speaker = SPEAKERS.get(beat_id, default)
            return [{"speaker": speaker, "text": c["text"], "response": c["response"],
                     "choice_id": c["id"]} for c in choices]
    return []


# ---------------------------------------------------------------------------
# Text-to-speech narration hook. Reads what the captions show, in play
# order: the narration caption first (for beats with no dialogue), then
# each subtitle line as "Speaker: line", then the response the game
# shows back. Em dashes are spoken as pauses, and the "(Flag: ...)"
# metadata suffixes in the dialogue tables are stripped — they are
# never spoken. The voice itself is the system default; the game only
# supplies the text, the rate (0.5..2.0) and the pitch.
# ---------------------------------------------------------------------------
TTS = {"enabled": False, "rate": 1.0, "rate_range": (0.5, 2.0), "pitch": 1.0,
       "reads": ("narration", "subtitles", "objectives", "journal"),
       "voice": "system default",
       "note": "Reads captions aloud. Objectives and journal entries call tts_say on their own text."}


def tts_say(text):
    """The speakable form of a caption: em dashes become pauses, flag
    metadata is stripped, and the text is trimmed. Never empty in,
    never empty out for a real caption."""
    if not text:
        return ""
    return text.split(" (Flag:", 1)[0].replace(" \u2014 ", ", ").replace("\u2014", ", ").replace("  ", " ").strip()


def tts_queue(beat_id):
    """The ordered lines TTS reads for a beat: [{kind, text}]. Empty
    for a beat with no captions at all (use tts_say for objectives /
    journal text instead)."""
    out = []
    n = narration_for(beat_id)
    if n:
        out.append({"kind": "narration", "text": tts_say(n.strip("[]"))})
    for c in subtitle_for(beat_id):
        out.append({"kind": "subtitle",
                    "text": tts_say("%s: %s" % (c["speaker"], c["text"]))})
        if c["response"]:
            out.append({"kind": "subtitle", "text": tts_say(c["response"])})
    return out


def narration_for(beat_id):
    """The narration caption for a non-dialogue beat, or None."""
    return NARRATION.get(beat_id)


def all_subtitled_beats():
    """Every beat with a caption — dialogue beats + narration beats."""
    from . import anchors_beats as AB
    from . import epilogue as EP
    from . import historic_beats as HB
    from . import intro_beats as IB
    from . import josh_beats as JB
    from . import quest_beats as QB
    from . import rescue_anchors as RB
    from . import rivers_beats as RVB
    from . import trial1_beats as T1B
    from . import trials_beats as TRB
    beats = set(IB.DIALOGUE) | set(QB.DIALOGUE) | set(JB.DIALOGUE) | set(TRB.DIALOGUE) | set(AB.DIALOGUE) | set(RB.DIALOGUE) | set(T1B.DIALOGUE) | set(HB.DIALOGUE) | set(EP.DIALOGUE) | set(RVB.DIALOGUE)
    return sorted(beats | set(NARRATION))


def validate_accessibility():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    # Subtitles cover every dialogue beat in the game, with a speaker
    # and a non-empty line, and every caption's speaker is named.
    from . import anchors_beats as AB
    from . import epilogue as EP
    from . import historic_beats as HB
    from . import intro_beats as IB
    from . import josh_beats as JB
    from . import quest_beats as QB
    from . import rescue_anchors as RB
    from . import rivers_beats as RVB
    from . import trial1_beats as T1B
    from . import trials_beats as TRB
    total_dialogue = (len(IB.DIALOGUE) + len(QB.DIALOGUE) + len(JB.DIALOGUE)
                      + len(TRB.DIALOGUE) + len(AB.DIALOGUE) + len(RB.DIALOGUE) + len(T1B.DIALOGUE)
                      + len(HB.DIALOGUE) + len(EP.DIALOGUE) + len(RVB.DIALOGUE))
    covered = 0
    for source in (IB.DIALOGUE, QB.DIALOGUE, JB.DIALOGUE, TRB.DIALOGUE, AB.DIALOGUE, RB.DIALOGUE, T1B.DIALOGUE, HB.DIALOGUE, EP.DIALOGUE, RVB.DIALOGUE):
        for bid in source:
            caps = subtitle_for(bid)
            if not caps:
                errors.append("no subtitles for dialogue beat %s" % bid)
                continue
            covered += 1
            for c in caps:
                if not c["speaker"] or not c["text"] or not c["response"]:
                    errors.append("subtitle for %s has an empty field" % bid)
    if covered != total_dialogue:
        errors.append("subtitles cover %d dialogue beats, expected %d" % (covered, total_dialogue))
    # Every subtitle speaker has a colour in the caption style (the
    # name is always printed too — colour is never the only cue).
    speakers = set()
    for bid in all_subtitled_beats():
        for c in subtitle_for(bid):
            speakers.add(c["speaker"])
    for sp in sorted(speakers):
        if sp not in SUBTITLE_STYLE["speaker_colours"] and sp != "narrator":
            errors.append("speaker %s has no subtitle colour" % sp)
    # Narration beats are real beats in the beat tables. (Historic,
    # rescue and epilogue beats count too — the check previously only
    # listed IB/QB/JB/TRB/AB/TB/RVB, so the H21-H25 captions failed it.)
    from . import rivers_beats as RVB
    from . import trial1_beats as TB
    all_beats = set()
    for mod in (IB, QB, JB, TRB, AB, TB, RVB, HB, RB, EP):
        beats = getattr(mod, "BEATS", None)
        if beats:
            all_beats |= {b["id"] for b in beats}
    for bid in NARRATION:
        if bid not in all_beats:
            errors.append("narration names unknown beat %s" % bid)
    # Colour-blind modes: all four exist, all remap the three HUD
    # colours, and every colour has a text twin.
    for mode in ("none", "protan", "deutan", "tritan"):
        if mode not in HUD_COLOURS:
            errors.append("no HUD colours for colour-blind mode %s" % mode)
            continue
        for key in ("objective", "suspicion", "state"):
            if key not in HUD_COLOURS[mode]:
                errors.append("HUD colours %s lack %s" % (mode, key))
            if key not in HUD_TEXT_TWINS:
                errors.append("HUD colour %s has no text twin" % key)
    try:
        hud_colours("no_such_mode")
        errors.append("hud_colours accepted an unknown mode")
    except ValueError:
        pass
    # Photosensitivity: every flash event has a reduced version that
    # is not a flash, and a max-per-3s cap.
    for event, spec in FLASH_EVENTS.items():
        reduced = spec["reduced"].lower()
        if "flash" in reduced and "no " not in reduced and "no flash" not in reduced:
            errors.append("flash event %s reduced version still flashes" % event)
        if not (1 <= spec["max_per_3s"] <= 3):
            errors.append("flash event %s max_per_3s %s out of range" % (event, spec["max_per_3s"]))
    kind, _spec = photosafe_event("ripple_wave", True)
    if kind != "reduced":
        errors.append("photosensitivity did not reduce the ripple wave")
    kind, _spec = photosafe_event("ripple_wave", False)
    if kind != "flash":
        errors.append("photosensitivity off still reduced the ripple wave")
    try:
        photosafe_event("no_such_flash", True)
        errors.append("photosafe_event accepted an unknown event")
    except ValueError:
        pass
    # High contrast: on, the backing is opaque with a 2 px outline;
    # off, it is the base 60% backing with no outline. Every speaker
    # colour measures at least 7:1 against black in both modes.
    off_style = high_contrast_style(False)
    on_style = high_contrast_style(True)
    if off_style["outline_px"] != 0 or "60%" not in off_style["background"]:
        errors.append("high contrast off is not the base subtitle style")
    if on_style["outline_px"] < 2 or "100%" not in on_style["background"]:
        errors.append("high contrast on lacks the opaque backing / 2 px outline")
    for sp, col in on_style["speaker_colours"].items():
        if contrast_ratio(col, "#000000") < 7.0:
            errors.append("high-contrast speaker %s (%s) is below 7:1 vs black" % (sp, col))
    # Subtitle colours in normal mode: every speaker colour at least
    # 4.5:1 against the dark subtitle backing (#111111).
    for sp, col in SUBTITLE_STYLE["speaker_colours"].items():
        if contrast_ratio(col, "#111111") < 4.5:
            errors.append("subtitle speaker %s (%s) is below 4.5:1 vs the dark backing" % (sp, col))
    # Palette colour-blind report: all 16 palettes, all four modes, and
    # no two accents collapse (min pair distance 0.151 measured, pin 0.10).
    report = palette_colourblind_report()
    from . import visual_design as VD
    if set(report) != set(VD.PALETTES):
        errors.append("palette colour-blind report does not cover every palette")
    for sid, per_mode in report.items():
        for mode, d in per_mode.items():
            if d < 0.10:
                errors.append("palette %s accents collapse under %s (min distance %s)" % (sid, mode, d))
    # HUD colours: the three information colours stay distinguishable
    # under every colour-blind simulation (min 0.266 measured, pin 0.20).
    for mode in ("none", "protan", "deutan", "tritan"):
        cols = {k: _hex_rgb(v) for k, v in HUD_COLOURS[mode].items()
                if k in ("objective", "suspicion", "state")}
        keys = sorted(cols)
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                a = cols[keys[i]] if mode == "none" else _simulate_cvd(cols[keys[i]], mode)
                b = cols[keys[j]] if mode == "none" else _simulate_cvd(cols[keys[j]], mode)
                if _rgb_distance(a, b) < 0.20:
                    errors.append("HUD colours %s / %s collapse under %s" % (keys[i], keys[j], mode))
    # TTS: every subtitled beat has a non-empty queue, nothing in the
    # queue carries an em dash or a flag suffix, and the rate is in range.
    if not (TTS["rate_range"][0] <= TTS["rate"] <= TTS["rate_range"][1]):
        errors.append("TTS rate %s is outside %s" % (TTS["rate"], TTS["rate_range"]))
    for bid in all_subtitled_beats():
        q = tts_queue(bid)
        if not q:
            errors.append("TTS queue is empty for subtitled beat %s" % bid)
        for entry in q:
            if "\u2014" in entry["text"] or "(Flag:" in entry["text"]:
                errors.append("TTS queue for %s still carries an em dash or flag" % bid)
    if tts_say("Hello \u2014 world (Flag: x)") != "Hello, world":
        errors.append("tts_say did not sanitise an em dash / flag suffix")
    # Photosensitivity modes: off plays flashes, reduce and strict play
    # reduced, strict has a 0 flash cap and no shake; the new portal /
    # siren events are in the profile too.
    for mode, want_kind, want_cap, want_shake in (("off", "flash", 3, 1.0),
                                                  ("reduce", "reduced", 1, 0.5),
                                                  ("strict", "reduced", 0, 0.0)):
        prof = photosafe_profile(mode)
        if prof["max_flashes_per_3s"] != want_cap or prof["shake_mult"] != want_shake:
            errors.append("photosensitivity %s has the wrong cap / shake" % mode)
        for event, kind in prof["events"].items():
            if kind != want_kind:
                errors.append("photosensitivity %s plays %s as %s" % (mode, event, kind))
    if "portal_surge" not in FLASH_EVENTS or "siren_wail" not in FLASH_EVENTS:
        errors.append("portal surge / siren wail flash events are missing")
    if photosensitivity_mode_for(False) != "off" or photosensitivity_mode_for(True) != "reduce":
        errors.append("photosensitivity boolean did not map to off / reduce")
    if photosensitivity_mode_for(True, "strict") != "strict":
        errors.append("photosensitivity strict mode did not map")
    try:
        photosafe_profile("no_such_mode")
        errors.append("photosafe_profile accepted an unknown mode")
    except ValueError:
        pass
    # Difficulty: Story < Standard < Hard on every rate that matters,
    # timed beats never below 5 s, ammo never below 1.
    for name in ("story", "standard", "hard"):
        difficulty_for(name)
    if not (effective_suspicion_rate("story") < effective_suspicion_rate("standard")
            < effective_suspicion_rate("hard")):
        errors.append("suspicion rate does not order story < standard < hard")
    if effective_timed_seconds("P02", "hard") < MIN_TIMED_SECONDS:
        errors.append("Hard P02 timed seconds below the 5 s floor")
    if effective_timed_seconds("P02", "story") <= effective_timed_seconds("P02", "hard"):
        errors.append("Story P02 is not longer than Hard P02")
    if effective_timed_seconds("J07.1", "standard") is not None:
        errors.append("an untimed beat got timed seconds")
    if effective_ammo("josh", "hard") < 1 or effective_ammo("josh", "story") <= effective_ammo("josh", "hard"):
        errors.append("ammo does not order story > hard, or floors below 1")
    if effective_spider_sweep("story") <= effective_spider_sweep("hard"):
        errors.append("spider sweep does not order story > hard")
    if effective_grip_drain("hard", under_fire=True) <= effective_grip_drain("story", under_fire=True):
        errors.append("grip drain does not order hard > story")
    try:
        difficulty_for("impossible")
        errors.append("difficulty_for accepted an unknown difficulty")
    except ValueError:
        pass
    return errors
