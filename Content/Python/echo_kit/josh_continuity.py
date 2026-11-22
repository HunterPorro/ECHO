"""Josh arc continuity table — sprint 3 of the seventh 10
(Josh deepening 6).

For each of the 12 new Josh beats: which earlier Josh beat it
references, what it assumes the player already knows, and which
historic / hub quest it retells.

The rule, enforced by validate_josh_continuity():

- A "reference" must be an earlier Josh beat on the main path — in
  the full-campaign walk (CAMPAIGN_BEATS) — in an earlier chapter, or
  earlier in the same chapter's BEATS order. Chapters play in order,
  and beats inside a chapter play in BEATS order, so the player has
  necessarily played it. No forward references, no side-quest
  assumptions.
- A "retell" is a historic quest (H31-H35) or a hub quest
  (Q_S0_UNDERTAKER and friends) whose story the new beat TELLS Josh
  in its own dialogue — a companion brings the news, or Josh asks
  about it. The beat never assumes the player did the quest. The
  validator proves the telling happened: the retold figure / giver
  name must appear in the beat's own on_start or objective text.
  Retells may be empty (the scrip beat retells no quest — it
  introduces scrip itself).
- "assumes" is prose, and must be non-empty: what the beat takes as
  already known, in words a reader can check against the references.

No beat here touches a fixed point, a trial outcome, or a ripple.
"""

from echo_kit import campaign_walk as CW
from echo_kit import historic_beats as HB
from echo_kit import josh_beats as JB
from echo_kit import quests as QS

# The 12 new beats of Josh deepening 6, in play order.
NEW_BEATS = ("J09.4c", "J12.3d", "J13B.2b", "J13B.2c", "J13B.2d",
             "J13B.2e", "J13C.3a", "J13C.3b", "J13C.3c", "J13C.3d",
             "J13C.3e", "J18.3c")

# beat id -> {"references": [earlier Josh beat ids],
#             "assumes": "...", "retells": [quest ids]}
CONTINUITY = {
    "J09.4c": {
        "references": ["J09.4", "J09.4b"],
        "assumes": "Josh has shown Charlie the changed textbook and the old-world radio, and Charlie trusts Josh's memory of the original timeline.",
        "retells": ["Q_S2_CAPTAIN"],
    },
    "J12.3d": {
        "references": ["J12.3", "J12.3c"],
        "assumes": "Josh is inside FAR's warehouse, the crew trusts him enough to hand him a key, and he has seen the warehouse light choice.",
        "retells": ["Q_S1A_CLOCKMAKER"],
    },
    "J13B.2b": {
        "references": ["J13B.2", "J13B.2a"],
        "assumes": "The rig works, Ava and Charlie are at the rig, and Josh has promised to come back before the first jump.",
        "retells": ["H31"],
    },
    "J13B.2c": {
        "references": ["J13B.2", "J13B.2a"],
        "assumes": "The rig works, Ava and Charlie are at the rig, and Josh has promised to come back before the first jump.",
        "retells": ["H32"],
    },
    "J13B.2d": {
        "references": ["J13B.2", "J13B.1b"],
        "assumes": "Charlie and Ava argued over the rig's crossed wiring and Josh picked whose hands to trust.",
        "retells": ["H33"],
    },
    "J13B.2e": {
        "references": ["J13B.2", "J13B.1"],
        "assumes": "The rig is built and the crew is together at the field rig.",
        "retells": ["Q_S0_UNDERTAKER"],
    },
    "J13C.3a": {
        "references": ["J13C.3", "J13C.2"],
        "assumes": "Josh has watched his street rewrite itself and escaped over the rooftops.",
        "retells": ["H34"],
    },
    "J13C.3b": {
        "references": ["J13C.3", "J13C.1"],
        "assumes": "Josh has gone home with the new portal rig and escaped over the rooftops.",
        "retells": ["H35"],
    },
    "J13C.3c": {
        "references": ["J13C.3", "J12.3c"],
        "assumes": "Josh has worked with FAR in the warehouse and escaped over the rooftops; FAR trusts him enough to pay him. The beat introduces scrip itself — it assumes no earlier scrip knowledge.",
        "retells": [],
    },
    "J13C.3d": {
        "references": ["J13C.3", "J12.3c"],
        "assumes": "Josh has worked with FAR in the warehouse and escaped over the rooftops; FAR's print network is a thing he has heard of.",
        "retells": ["Q_S3_APPRENTICE"],
    },
    "J13C.3e": {
        "references": ["J13C.3", "J13C.2"],
        "assumes": "Josh has watched his street rewrite itself and escaped over the rooftops.",
        "retells": ["Q_S4_ICEHOUSE"],
    },
    "J18.3c": {
        "references": ["J18.3", "J18.3b"],
        "assumes": "Josh, Charlie and Dylan are in 1989 Miami, in the shop, after the Commander questioned the cashier.",
        "retells": ["Q_S5_DAUGHTER"],
    },
}

# Retold quest id -> name that must appear in the new beat's own
# on_start / objective text (the proof the story is told in-beat).
RETELL_NAMES = {
    "H31": "Bell", "H32": "Edison", "H33": "Wright", "H34": "Earhart",
    "H35": "Armstrong", "Q_S0_UNDERTAKER": "undertaker",
    "Q_S1A_CLOCKMAKER": "clockmaker", "Q_S2_CAPTAIN": "captain",
    "Q_S3_APPRENTICE": "apprentice", "Q_S4_ICEHOUSE": "icehouse",
    "Q_S5_DAUGHTER": "lighthouse",
}

# Chapter order for the "earlier chapter" check: the campaign's
# P -> E play order.
CHAPTER_ORDER = list(CW.CAMPAIGN_CHAPTERS)


def validate_josh_continuity():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    walk = set(CW.CAMPAIGN_BEATS)
    beat_index = {b["id"]: i for i, b in enumerate(JB.BEATS)}
    if set(CONTINUITY) != set(NEW_BEATS):
        errors.append("continuity covers %s, expected the 12 deepening-6 beats"
                      % sorted(CONTINUITY))
    for bid in NEW_BEATS:
        entry = CONTINUITY.get(bid)
        if entry is None:
            continue
        beat = JB.beat(bid)
        if beat is None:
            errors.append("continuity beat %s has no beat data" % bid)
            continue
        if not entry.get("assumes"):
            errors.append("continuity beat %s has no assumes text" % bid)
        for ref in entry.get("references", []):
            ref_beat = JB.beat(ref)
            if ref_beat is None:
                errors.append("continuity %s references unknown Josh beat %s"
                              % (bid, ref))
                continue
            if ref not in walk:
                errors.append("continuity %s references %s, which is not on the main path (campaign walk)"
                              % (bid, ref))
            # Order: an earlier chapter, or earlier in the same chapter.
            ref_ch, new_ch = ref_beat["chapter"], beat["chapter"]
            if CHAPTER_ORDER.index(ref_ch) > CHAPTER_ORDER.index(new_ch):
                errors.append("continuity %s references %s from a later chapter (%s after %s)"
                              % (bid, ref, ref_ch, new_ch))
            elif ref_ch == new_ch and beat_index[ref] > beat_index[bid]:
                errors.append("continuity %s references %s, which plays after it in ch. %s"
                              % (bid, ref, new_ch))
        for qid in entry.get("retells", []):
            if qid in HB.CHAPTERS:
                pass
            elif any(q["id"] == qid for q in QS.QUESTS):
                pass
            else:
                errors.append("continuity %s retells unknown quest %s" % (bid, qid))
                continue
            name = RETELL_NAMES.get(qid)
            if name is None:
                errors.append("continuity %s retells %s with no RETELL_NAMES entry"
                              % (bid, qid))
                continue
            text = (beat.get("on_start", "") + " " + beat.get("objective", "")).lower()
            if name.lower() not in text:
                errors.append("continuity %s retells %s but the beat never names %s"
                              % (bid, qid, name))
    return errors


if __name__ == "__main__":
    errs = validate_josh_continuity()
    if errs:
        print("FAILED (%d):" % len(errs))
        for e in errs:
            print("  - " + e)
        raise SystemExit(1)
    print("PASSED: josh continuity (%d beats, all references on the main path, all retells told in-beat)"
          % len(CONTINUITY))
