"""Offline validation for the Epilogue + New Game+ pass — runs WITHOUT Unreal.

    python3 epilogue_validate.py            # from Content/Python/echo_kit/
    python3 -m echo_kit.epilogue_validate   # from Content/Python/

Checks (all data, no editor):
    1. epilogue.py validate_epilogue() — the walk, endings, NG+.
    2. The epilogue dialogue beat JE.8 is subtitled and VO-covered
       (it is a josh-arc-shaped dialogue table, so the shared systems
       must see it — accessibility / audio read the epilogue table).
    3. The whole tree still passes: echo_validate.main().
Any echo_validate failure IS a failure here — there are no tolerated lines.
"""
import os
import sys

# echo_validate (imported below) does bare `import intro_beats`, so the
# echo_kit directory itself must be on the path no matter where this
# wrapper is run from.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main():
    from . import accessibility as AC
    from . import audio as AU
    from . import epilogue as EP
    from . import echo_validate

    errors = list(EP.validate_epilogue())
    # JE.8 must be subtitled and VO-covered like every other dialogue
    # beat. The shared tables live in accessibility / audio, so this
    # check reads them directly rather than trusting the epilogue doc.
    if "JE.8" not in AC.all_subtitled_beats():
        errors.append("epilogue dialogue JE.8 has no subtitles")
    if "JE.8" not in AU.vo_lines():
        errors.append("epilogue dialogue JE.8 has no VO placeholder")
    if errors:
        print("FAILED (%d):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    print("epilogue beats: %d, triggers: %d, ending lenses: %d"
          % (len(EP.EPILOGUE_BEATS), len(EP.TRIGGERS), len(EP.ENDING_LENSES)))
    print("OK - all epilogue checks pass")
    return echo_validate.main()


if __name__ == "__main__":
    raise SystemExit(main())
