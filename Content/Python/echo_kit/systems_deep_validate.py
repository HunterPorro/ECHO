"""Offline validation for the Sprint 5 systems-deepening pass — runs
WITHOUT Unreal.

    python3 systems_deep_validate.py          # from Content/Python/echo_kit/
    python3 -m echo_kit.systems_deep_validate  # from Content/Python/

This validator covers ONLY the Sprint 5 files (systems_deep.py). It does
NOT run echo_validate.py — the parent agent is reconciling sibling
tranches in the same working tree, so whole-tree results are the
parent's job; this file reports Sprint 5 only.

Checks (all data, no editor):
    1. systems_deep.validate_systems_deep() passes (the module's own
       checks: duplicate ids, banned brands, beat/map references,
       difficulty monotonicity, route bounds / checkpoints / slip
       resets, set-piece event kinds + time order + slow-mo range,
       audio cue / SFX / ambience references, VO placeholders,
       chapter-select rules, journal flags, subtitle / flash checks).
    2. Counts are the ones the sprint promised: >= 8 combat encounters,
       >= 6 traversal routes, >= 4 set pieces, >= 12 audio entries
       (music + SFX + ambience), VO placeholders for the bark beats.
    3. register() merges cleanly and idempotently: routes land in
       traversal.ROUTES (with "squeeze" in KINDS), pieces + rails in
       setpieces, audio entries in audio.MUSIC_CUES / SFX_EVENTS /
       AMBIENCE; a second register() changes nothing; the merged
       traversal validator still passes on the new routes' shape.
    4. A tuned() spot-check: the holdout on Story / Standard / Hard is
       27/45/63 %/s suspicion, 12/6/4 ammo, waves [2] / [3] / [3, 2];
       the spider sweep is 12/8/6 s.
    5. A DeepTraversalRun smoke check: 60 s on the Trial 2 stairwell
       drains 60 grip (no slip yet); 120 s slips to a checkpoint with
       grip refilled.

Exit code 0 = all checks pass.
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import systems_deep as SD
from echo_kit import traversal as TRV

FAILURES = []


def check(cond, msg):
    if not cond:
        FAILURES.append(msg)
    return cond


def main():
    print("-- systems_deep module validation --")
    errors = SD.validate_systems_deep()
    for e in errors:
        FAILURES.append(e)
    print("module checks: %d errors" % len(errors))

    print("-- promised counts --")
    check(len(SD.ENCOUNTERS) >= 8,
          "only %d combat encounters, expected >= 8" % len(SD.ENCOUNTERS))
    check(len(SD.DEEP_ROUTES) >= 6,
          "only %d traversal routes, expected >= 6" % len(SD.DEEP_ROUTES))
    check(len(SD.DEEP_PIECES) >= 4,
          "only %d set pieces, expected >= 4" % len(SD.DEEP_PIECES))
    audio_n = len(SD.MUSIC_DEEP) + len(SD.SFX_DEEP) + len(SD.AMBIENCE_DEEP)
    check(audio_n >= 12, "only %d audio entries, expected >= 12" % audio_n)
    check(len(SD.VO_DEEP) >= 4,
          "only %d VO beats, expected >= 4" % len(SD.VO_DEEP))
    check(len(SD.CHAPTER_SELECT_DEEP) == len(SD.ENCOUNTERS),
          "chapter rules %d != encounters %d"
          % (len(SD.CHAPTER_SELECT_DEEP), len(SD.ENCOUNTERS)))
    check(len(SD.JOURNAL_DEEP) == 6,
          "journal entries %d, expected 6" % len(SD.JOURNAL_DEEP))

    print("-- register() merge (idempotent) --")
    before_routes = set(TRV.ROUTES.keys())
    summary = SD.register()
    check(set(TRV.ROUTES.keys()) == before_routes | set(SD.DEEP_ROUTES.keys()),
          "register() did not add the deep routes to traversal.ROUTES")
    check("squeeze" in TRV.KINDS, "register() did not add 'squeeze' to KINDS")
    from echo_kit import audio as AU
    from echo_kit import setpieces as SP
    check(set(SP.PIECES.keys()) >= set(SD.DEEP_PIECES.keys()),
          "register() did not add the deep pieces to setpieces.PIECES")
    check(set(SP.CAMERA_RAILS.keys()) >= set(SD.DEEP_CAMERA_RAILS.keys()),
          "register() did not add the deep rails")
    check(set(AU.MUSIC_CUES.keys()) >= set(SD.MUSIC_DEEP.keys()),
          "register() did not add the deep music cues")
    check(set(AU.SFX_EVENTS.keys()) >= set(SD.SFX_DEEP.keys()),
          "register() did not add the deep SFX events")
    check(set(AU.AMBIENCE.keys()) >= set(SD.AMBIENCE_DEEP.keys()),
          "register() did not add the deep ambience variations")
    check(getattr(AU, "VO_DEEP", None) is SD.VO_DEEP,
          "register() did not attach VO_DEEP to audio")
    summary2 = SD.register()
    check(summary == summary2, "register() is not idempotent: %s vs %s"
          % (summary, summary2))
    # the merged routes still satisfy traversal's own shape rules
    for rid in SD.DEEP_ROUTES:
        spec = TRV.ROUTES[rid]
        check(len(spec["nodes"]) >= 4, "merged route %s has < 4 nodes" % rid)
        check(0 in spec["checkpoints"], "merged route %s has no node-0 checkpoint" % rid)

    print("-- tuned() spot-check (holdout CE_far_yard_holdout) --")
    tuned = {d: SD.tuned("CE_far_yard_holdout", d) for d in SD.DIFFICULTIES}
    check([tuned[d]["suspicion_rate"] for d in ("story", "standard", "hard")]
          == [27.0, 45.0, 63.0],
          "holdout suspicion is %s, expected [27.0, 45.0, 63.0]"
          % [tuned[d]["suspicion_rate"] for d in SD.DIFFICULTIES])
    check([tuned[d]["ammo"] for d in ("story", "standard", "hard")] == [12, 6, 4],
          "holdout ammo is %s, expected [12, 6, 4]"
          % [tuned[d]["ammo"] for d in SD.DIFFICULTIES])
    check([tuned[d]["waves"] for d in ("story", "standard", "hard")]
          == [[2], [3], [3, 2]],
          "holdout waves are %s, expected [[2], [3], [3, 2]]"
          % [tuned[d]["waves"] for d in SD.DIFFICULTIES])
    spider = {d: SD.tuned("CE_spider_upper_sweep", d)["spider_sweep_seconds"]
              for d in SD.DIFFICULTIES}
    check([spider[d] for d in ("story", "standard", "hard")] == [12.0, 8.0, 6.0],
          "spider sweep is %s, expected [12.0, 8.0, 6.0]"
          % [spider[d] for d in SD.DIFFICULTIES])

    print("-- smoke hazard run (Trial 2 stairwell) --")
    run = SD.DeepTraversalRun("RT_trial2_stairwell")
    run.tick(60.0)
    check(run.grip == 40.0 and run.slips == 0,
          "60 s of smoke should drain 60 grip, no slip yet (grip %.0f, slips %d)"
          % (run.grip, run.slips))
    run.tick(60.0)
    check(run.slips == 1 and run.grip == TRV.MAX_GRIP,
          "120 s of smoke did not slip + refill grip (slips %d, grip %.0f)"
          % (run.slips, run.grip))

    print()
    print("counts: %d encounters, %d routes, %d set pieces, %d rails, "
          "%d music cues, %d SFX, %d ambience variations, %d VO beats "
          "(%d lines), %d chapter rules, %d journal notes, %d subtitles, "
          "%d flash events"
          % (len(SD.ENCOUNTERS), len(SD.DEEP_ROUTES), len(SD.DEEP_PIECES),
             len(SD.DEEP_CAMERA_RAILS), len(SD.MUSIC_DEEP), len(SD.SFX_DEEP),
             len(SD.AMBIENCE_DEEP), len(SD.VO_DEEP),
             sum(len(v) for v in SD.VO_DEEP.values()),
             len(SD.CHAPTER_SELECT_DEEP), len(SD.JOURNAL_DEEP),
             len(SD.SUBTITLES_DEEP), len(SD.FLASH_DEEP)))
    if FAILURES:
        print("FAILED (%d):" % len(FAILURES))
        for f in FAILURES:
            print("  - %s" % f)
        return 1
    print("PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
