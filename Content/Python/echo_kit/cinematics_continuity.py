"""Cinematic continuity table — sprint 4 of the seventh 10
(cinematics + set pieces deepening 4).

For each of the 6 new sequences: which earlier sequence it follows,
what it assumes the player has already seen, and which quest it
belongs to.

The rule, enforced by validate_cinematics_continuity():

- A "follows" reference must be a sequence id that actually exists
  in cinematics.SEQUENCES, must be an OLDER sequence (not one of the
  6 new ones — a new sequence cannot lean on another new sequence),
  and its beat must be on the main campaign path (campaign_walk.
  CAMPAIGN_BEATS). The campaign walk is what the player has
  necessarily played, so a follows reference is a guarantee, not a
  hope. A sequence from a side quest — a historic quest, a hub quest,
  a Rivers interlude, a trial detour — can never be a follows
  reference, because the player may never have played that quest.
  That is the whole point of the table: the five H31-H35 arrivals
  all follow LS_Trial1_Arrival (B01), the first jump the player ever
  makes, and the press run follows LS_FAR_Bridge (J12.1), the night
  the player meets FAR. Both beats are on the walk.
- The sequence's own beat is NOT on the walk (all six are side
  content — five historic holds, one hub quest hold). The table
  states that outright, so the premise cannot drift: if a future
  sprint ever puts one of these beats on the main path, the check
  fails and the table has to be re-thought.
- "assumes" is prose, and must be non-empty: what the sequence takes
  as already known, in words a reader can check against the follows
  reference. Nothing about the sequence's own figure or quest is
  assumed known — the beat introduces it.
- "quest" is the quest the sequence belongs to, and must be a real
  quest id: a historic chapter (H31-H35) or a hub quest id.

No sequence here shows Miami or decides Q1. No beat here touches a
fixed point, a trial outcome, or a ripple.
"""

from echo_kit import campaign_walk as CW
from echo_kit import cinematics as CIN
from echo_kit import historic_beats as HB
from echo_kit import quest_beats as QB
from echo_kit import quests as QS

# The 6 new sequences of cinematics deepening 4, in play order
# (the five historic holds, then the hub press run).
NEW_SEQUENCES = ("LS_Historic_Boston1876", "LS_Historic_MenloPark1879",
                 "LS_Historic_KittyHawk1903", "LS_Historic_HarbourGrace1932",
                 "LS_Historic_Moon1969", "LS_Hub_PressRun")

# sequence id -> {"follows": [earlier sequence ids],
#                 "assumes": "...", "quest": quest id}
CONTINUITY = {
    "LS_Historic_Boston1876": {
        "follows": ["LS_Trial1_Arrival"],
        "assumes": "The player has made a time jump before — Trial 1, ch. 6, "
                   "the portal dying behind the trio — and knows the arrival "
                   "pattern: arrive, blend in, the Squad is already there. "
                   "Nothing about Bell is assumed known; the beat introduces him.",
        "quest": "H31",
    },
    "LS_Historic_MenloPark1879": {
        "follows": ["LS_Trial1_Arrival"],
        "assumes": "The player has made a time jump before — Trial 1, ch. 6, "
                   "the portal dying behind the trio — and knows the arrival "
                   "pattern: arrive, blend in, the Squad is already there. "
                   "Nothing about Edison is assumed known; the beat introduces him.",
        "quest": "H32",
    },
    "LS_Historic_KittyHawk1903": {
        "follows": ["LS_Trial1_Arrival"],
        "assumes": "The player has made a time jump before — Trial 1, ch. 6, "
                   "the portal dying behind the trio — and knows the arrival "
                   "pattern: arrive, blend in, the Squad is already there. "
                   "Nothing about the Wright brothers is assumed known; the beat introduces them.",
        "quest": "H33",
    },
    "LS_Historic_HarbourGrace1932": {
        "follows": ["LS_Trial1_Arrival"],
        "assumes": "The player has made a time jump before — Trial 1, ch. 6, "
                   "the portal dying behind the trio — and knows the arrival "
                   "pattern: arrive, blend in, the Squad is already there. "
                   "Nothing about Earhart is assumed known; the beat introduces her.",
        "quest": "H34",
    },
    "LS_Historic_Moon1969": {
        "follows": ["LS_Trial1_Arrival"],
        "assumes": "The player has made a time jump before — Trial 1, ch. 6, "
                   "the portal dying behind the trio — and knows the arrival "
                   "pattern: arrive, blend in, the Squad is already there. "
                   "Nothing about Armstrong is assumed known; the beat introduces him.",
        "quest": "H35",
    },
    "LS_Hub_PressRun": {
        "follows": ["LS_FAR_Bridge"],
        "assumes": "The player has met FAR under the snowy bridge (ch. 12) and "
                   "knows the network runs on quiet hands. The print shop itself "
                   "is introduced by the quest — the player is not assumed to "
                   "have set type before.",
        "quest": "Q_S3_APPRENTICE",
    },
}


def _beat_for(seq_name):
    """The beat a sequence frames, looked up in the historic / hub tables."""
    beat_id = CIN.SEQUENCES[seq_name]["beat"]
    return HB.beat(beat_id) or QB.beat(beat_id)


def validate_cinematics_continuity():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    walk = set(CW.CAMPAIGN_BEATS)
    if set(CONTINUITY) != set(NEW_SEQUENCES):
        errors.append("continuity covers %s, expected the 6 deepening-4 sequences"
                      % sorted(CONTINUITY))
    for name in NEW_SEQUENCES:
        entry = CONTINUITY.get(name)
        if entry is None:
            continue
        if name not in CIN.SEQUENCES:
            errors.append("continuity sequence %s does not exist" % name)
            continue
        if _beat_for(name) is None:
            errors.append("continuity sequence %s frames unknown beat %s"
                          % (name, CIN.SEQUENCES[name]["beat"]))
        # The sequence's own beat is side content, never on the walk —
        # that is the premise the follows rule rests on.
        own_beat = CIN.SEQUENCES[name]["beat"]
        if own_beat in walk:
            errors.append("continuity sequence %s frames %s, which is on the main path — "
                          "the side-content premise is wrong" % (name, own_beat))
        if not entry.get("assumes"):
            errors.append("continuity sequence %s has no assumes text" % name)
        for ref in entry.get("follows", []):
            if ref not in CIN.SEQUENCES:
                errors.append("continuity %s follows unknown sequence %s" % (name, ref))
                continue
            if ref in NEW_SEQUENCES:
                errors.append("continuity %s follows %s, which is itself a new sequence"
                              % (name, ref))
                continue
            ref_beat = CIN.SEQUENCES[ref]["beat"]
            if ref_beat not in walk:
                errors.append("continuity %s follows %s (beat %s), which is not on the main path — "
                              "the player may never have seen it" % (name, ref, ref_beat))
        qid = entry.get("quest")
        if qid in HB.CHAPTERS:
            pass
        elif any(q["id"] == qid for q in QS.QUESTS):
            pass
        else:
            errors.append("continuity %s belongs to unknown quest %s" % (name, qid))
    return errors


if __name__ == "__main__":
    errs = validate_cinematics_continuity()
    if errs:
        print("FAILED (%d):" % len(errs))
        for e in errs:
            print("  - " + e)
        raise SystemExit(1)
    print("PASSED: cinematic continuity (%d sequences, all follows on the main path)"
          % len(CONTINUITY))
