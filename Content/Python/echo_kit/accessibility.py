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
    # Josh arc.
    "J08.5": "Squad Leader", "J09.1": "Dylan", "J09.3": "Ava",
    "J10.8": "Squad Medic", "J11.3": "FAR Leader", "J12.3": "FAR Leader",
    "J13.3": "FAR Leader", "J17.1": "Rivers", "J19.2": "Josh",
    "JE.2": "Josh", "JE.3": "Ava",
    # Trials.
    "T2B.6": "Rivers", "T3B.12": "Rivers", "T3B.3": "Councilman",
    "T3B.7": "Rivers", "T4B.4": "Unit 14", "T5B.4": "Unit 14",
    "T6B.4": "Unit 14", "T7B.3": "Unit 14",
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
                        "Squad Leader": "#B0C8D8", "Squad Medic": "#B0C8D8",
                        "Councilman": "#D8C8A0", "Unit 14": "#B0C8D8",
                        "Tip Caller": "#D8D8A0", "Investor": "#C9A227",
                        "Survivor": "#A0D8A0",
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
}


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
    # Narration beats are real beats in the beat tables.
    from . import rivers_beats as RVB
    from . import trial1_beats as TB
    all_beats = set()
    for mod in (IB, QB, JB, TRB, AB, TB, RVB):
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
