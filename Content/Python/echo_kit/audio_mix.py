"""Audio mixing — the mix table (data, no `unreal` import).

What this is: the per-map mix the laptop's MetaSounds read, in one
place, so the mix can never drift from the sound design. Two tables:

- MIX_TABLE: one row per map this sprint mixes (the five H31-H35
  historic maps + the safe house). ambient_level is a relative design
  value — low / medium / high — not a dB number: nothing here was
  measured in a room, and no dB figure is claimed. ducking is a key
  of audio.MIX_DUCKING: the rule the map's dialogue uses.
- CUE_LOUDNESS: one label per music cue, quiet / moderate / loud.
  The cues are library music to be sourced, not files on disk, so
  there is no recorded peak to measure the label against — the label
  is the design intent (a loud cue is one the mix lets dominate the
  scene), and the validator pins only that the label is one of the
  three and that no map carries two loud cues at once. The two loud
  cues are the convoy chase (engine + rotor) and lockdown (alarms +
  a pulse that never stops), on different maps.
- CUE_MAP: the map each cue's trigger beat plays on, so the loud
  rule can be checked per map. Maps come from game_state.CHAPTER_MAP
  (Josh / intro beats), the trial maps (Trials beats), the historic
  maps (HnB beats), the anchor maps (A4B), the Rivers office (RVnB),
  and the hub (the safehouse cue's quest beat).

No audio was played or heard here — this is a table, not a mix
session. The laptop's MS_ECHO_Music reads CUE_LOUDNESS and
MIX_TABLE alongside audio.MUSIC_CUES.
"""
from . import audio as AU

LOUDNESS_LABELS = ("quiet", "moderate", "loud")
AMBIENT_LEVELS = ("low", "medium", "high")

# Cue -> loudness label. Quiet is the default for the historic and
# story cues (one instrument, one voice, a held breath); moderate is
# a full scene that still leaves room for dialogue; loud is reserved
# for the two scenes the mix lets dominate.
CUE_LOUDNESS = {
    # Base pass (17).
    "gala": "moderate",
    "funeral": "quiet",
    "investigation": "quiet",
    "trial1": "moderate",
    "ripple": "quiet",
    "hope": "quiet",
    "surveillance": "moderate",
    "war": "moderate",
    "martial": "moderate",
    "no_home": "quiet",
    "lockdown": "loud",
    "convoy": "loud",
    "spider": "quiet",
    "elevator": "quiet",
    "miami": "moderate",
    "epilogue": "quiet",
    "noir": "quiet",
    # Audio deepening 2 (6).
    "historic": "quiet",
    "rivers": "quiet",
    "trial2": "quiet",
    "march": "moderate",
    "confrontation": "moderate",
    "memorial": "quiet",
    # Audio deepening 3 (6).
    "copernicus": "quiet",
    "mendel": "quiet",
    "pasteur": "quiet",
    "goodall": "quiet",
    "carson": "quiet",
    "courthouse": "quiet",
    # Audio deepening 4 (6).
    "euclid": "quiet",
    "pythagoras": "quiet",
    "fleming": "quiet",
    "salk": "moderate",
    "franklin": "quiet",
    "wallmap": "quiet",
    # Audio deepening 5 (6).
    "bell": "quiet",
    "edison": "moderate",
    "wrights": "quiet",
    "earhart": "moderate",
    "armstrong": "quiet",
    "safehouse": "quiet",
}

# Cue -> the map its trigger beat plays on.
CUE_MAP = {
    "gala": "L_Prologue_Gala",
    "funeral": "L_Intro_Funeral",
    "investigation": "L_Intro_KillersHouse",
    "trial1": "L_Trial1_Riverside2008",
    "ripple": "L_Trial1_Riverside2008",
    "hope": "L_Trial2_Riverside1978",
    "surveillance": "L_Trial3_Midtown1990s",
    "war": "L_Josh_Riverside",
    "martial": "L_Josh_FAR",
    "no_home": "L_Josh_Riverside",
    "lockdown": "L_Josh_Campus",
    "convoy": "L_Josh_Riverside",
    "spider": "L_Josh_Campus",
    "elevator": "L_Josh_Campus",
    "miami": "L_Miami1989",
    "epilogue": "L_Prologue_Gala",
    "noir": "L_Anchor_Chicago1900s",
    "historic": "L_Historic_China105",
    "rivers": "L_Rivers_Office",
    "trial2": "L_Trial2_Riverside1978",
    "march": "L_Josh_Sewers",
    "confrontation": "L_Josh_Campus",
    "memorial": "L_Prologue_Gala",
    "copernicus": "L_Historic_Frombork1543",
    "mendel": "L_Historic_Brno1865",
    "pasteur": "L_Historic_Paris1885",
    "goodall": "L_Historic_Gombe1960",
    "carson": "L_Historic_SilverSpring1962",
    "courthouse": "L_Trial5_Courthouse1980s",
    "euclid": "L_Historic_Alexandria300",
    "pythagoras": "L_Historic_Croton530",
    "fleming": "L_Historic_London1928",
    "salk": "L_Historic_Pittsburgh1955",
    "franklin": "L_Historic_London1953",
    "wallmap": "L_Rivers_Office",
    "bell": "L_Historic_Boston1876",
    "edison": "L_Historic_MenloPark1879",
    "wrights": "L_Historic_KittyHawk1903",
    "earhart": "L_Historic_HarbourGrace1932",
    "armstrong": "L_Historic_Moon1969",
    "safehouse": "L_Hub_Lakemont",
}

# Per-map mix. ambient_level is relative (low / medium / high), not
# dB. ducking is a key of audio.MIX_DUCKING.
MIX_TABLE = {
    "L_Historic_Boston1876": {
        "ambient_level": "medium", "ducking": "dialogue_choice_open",
        "note": "The workshop: street murmur through the walls, the bench quiet. The telephone ring sits above the bed."},
    "L_Historic_MenloPark1879": {
        "ambient_level": "medium", "ducking": "dialogue_choice_open",
        "note": "The laboratory: the steam plant hums under the floor; the bed never drops to silence while the dynamo runs."},
    "L_Historic_KittyHawk1903": {
        "ambient_level": "low", "ducking": "dialogue_choice_open",
        "note": "The dunes: open air, wind bed only. The quietest historic map — nothing competes with the breeze."},
    "L_Historic_HarbourGrace1932": {
        "ambient_level": "medium", "ducking": "dialogue_choice_open",
        "note": "The field: harbour wind and the cabin drone. The engine is the bed; the dialogue ducks it."},
    "L_Historic_Moon1969": {
        "ambient_level": "low", "ducking": "dialogue_choice_open",
        "note": "The surface: near-silence by design — no air, no ambience bed. The only sound is the radio beeps; the mix stays out of the way."},
    "L_Josh_FAR": {
        "ambient_level": "low", "ducking": "dialogue_line_playing",
        "note": "The safe house: a fire crackle and a paper read aloud. No choice is open here, so only the line ducking applies."},
}


def loud_cues():
    """Cues labelled loud, sorted — the only cues the mix lets dominate."""
    return sorted(k for k, v in CUE_LOUDNESS.items() if v == "loud")


def mix_for_map(map_name):
    """The mix row for a map. Raises on an unmixed map."""
    if map_name not in MIX_TABLE:
        raise ValueError("no mix row for map %s" % map_name)
    return MIX_TABLE[map_name]


def validate_audio_mix():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    # Every cue has a loudness label, and it is one of the three.
    for key in AU.MUSIC_CUES:
        if key not in CUE_LOUDNESS:
            errors.append("music cue %s has no loudness label" % key)
        elif CUE_LOUDNESS[key] not in LOUDNESS_LABELS:
            errors.append("music cue %s loudness %r is not quiet / moderate / loud"
                          % (key, CUE_LOUDNESS[key]))
    for key in CUE_LOUDNESS:
        if key not in AU.MUSIC_CUES:
            errors.append("loudness names unknown cue %s" % key)
    # Every cue has a map, and it is a real map the builders build.
    from . import historic_beats as HB
    from . import intro_beats as IB
    from . import quest_beats as QB
    from . import rivers_beats as RVB
    from . import trials_beats as TRB
    known_maps = (set(AU.FOOTSTEP_SURFACES) | set(IB.MAP_BOUNDS)
                  | set(QB.MAP_BOUNDS) | set(TRB.MAP_BOUNDS)
                  | set(RVB.MAP_BOUNDS) | set(HB.MAP_BOUNDS)
                  | {"L_Josh_Riverside", "L_Josh_Sewers", "L_Josh_FAR",
                     "L_Josh_Campus", "L_Miami1989",
                     "L_Anchor_Bodega2010", "L_Anchor_RobberyNight",
                     "L_Anchor_Chicago1900s", "L_Trial1_Riverside2008",
                     "L_Prologue_Gala"})
    for key in AU.MUSIC_CUES:
        if key not in CUE_MAP:
            errors.append("music cue %s has no map" % key)
        elif CUE_MAP[key] not in known_maps:
            errors.append("music cue %s maps to unknown map %s" % (key, CUE_MAP[key]))
    for key in CUE_MAP:
        if key not in AU.MUSIC_CUES:
            errors.append("cue map names unknown cue %s" % key)
    # No map carries two loud cues at once.
    loud_by_map = {}
    for key, label in CUE_LOUDNESS.items():
        if label == "loud":
            loud_by_map.setdefault(CUE_MAP[key], []).append(key)
    for map_name, cues in loud_by_map.items():
        if len(cues) > 1:
            errors.append("map %s has two loud cues at once: %s"
                          % (map_name, sorted(cues)))
    # The mix table: real maps, a level in the set, a ducking rule
    # that exists, and at least one cue on every mixed map.
    for map_name, row in MIX_TABLE.items():
        if map_name not in known_maps:
            errors.append("mix table names unknown map %s" % map_name)
        if row["ambient_level"] not in AMBIENT_LEVELS:
            errors.append("mix table %s ambient level %r is not low / medium / high"
                          % (map_name, row["ambient_level"]))
        if row["ducking"] not in AU.MIX_DUCKING:
            errors.append("mix table %s ducking %r is not a MIX_DUCKING context"
                          % (map_name, row["ducking"]))
        if not row.get("note"):
            errors.append("mix table %s has no note" % map_name)
        if not [k for k, m in CUE_MAP.items() if m == map_name]:
            errors.append("mix table %s has no cue on it" % map_name)
    return errors
