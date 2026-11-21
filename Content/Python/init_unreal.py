"""Runs automatically when the ECHO editor starts (Unreal executes Content/Python/init_unreal.py).
Arms the Trial 1, Intro and Quest Play-In-Editor directors (echo_kit/trial1_runtime.py,
echo_kit/intro_runtime.py, echo_kit/quest_runtime.py). They only act while you Play-In-Editor on their
maps, so the gala and ripple maps are untouched by the Trial 1 director and
the intro director only acts on the gala + the intro maps.
Turn them off with settings.T1_DIRECTOR_AUTOSTART = False (or env ECHO_T1_DIRECTOR=0)
and intro_runtime.INTRO_DIRECTOR_AUTOSTART = False (or env ECHO_INTRO_DIRECTOR=0)
and quest_runtime.QUEST_DIRECTOR_AUTOSTART = False (or env ECHO_QUEST_DIRECTOR=0)
and josh_runtime.JOSH_DIRECTOR_AUTOSTART = False (or env ECHO_JOSH_DIRECTOR=0)
and trials_runtime.TRIALS_DIRECTOR_AUTOSTART = False (or env ECHO_TRIALS_DIRECTOR=0)
and anchors_runtime.ANCHORS_DIRECTOR_AUTOSTART = False (or env ECHO_ANCHORS_DIRECTOR=0)
and historic_runtime.HISTORIC_DIRECTOR_AUTOSTART = False (or env ECHO_HISTORIC_DIRECTOR=0)
and rivers_runtime.RIVERS_DIRECTOR_AUTOSTART = False (or env ECHO_RIVERS_DIRECTOR=0)
and epilogue_runtime.EPILOGUE_DIRECTOR_AUTOSTART = False (or env ECHO_EPILOGUE_DIRECTOR=0)."""
import os

try:
    import unreal
    if os.environ.get("ECHO_T1_DIRECTOR", "1") != "0" and not unreal.SystemLibrary.is_unattended():
        from echo_kit import settings as _S
        if getattr(_S, "T1_DIRECTOR_AUTOSTART", False):
            from echo_kit import trial1_runtime as _D
            _D.start()
    if os.environ.get("ECHO_INTRO_DIRECTOR", "1") != "0" and not unreal.SystemLibrary.is_unattended():
        from echo_kit import intro_runtime as _ID
        _ID.start()
    if os.environ.get("ECHO_QUEST_DIRECTOR", "1") != "0" and not unreal.SystemLibrary.is_unattended():
        from echo_kit import quest_runtime as _QD
        _QD.start()
    if os.environ.get("ECHO_JOSH_DIRECTOR", "1") != "0" and not unreal.SystemLibrary.is_unattended():
        from echo_kit import josh_runtime as _JD
        _JD.start()
    if os.environ.get("ECHO_TRIALS_DIRECTOR", "1") != "0" and not unreal.SystemLibrary.is_unattended():
        from echo_kit import trials_runtime as _TD
        _TD.start()
    if os.environ.get("ECHO_ANCHORS_DIRECTOR", "1") != "0" and not unreal.SystemLibrary.is_unattended():
        from echo_kit import anchors_runtime as _AD
        _AD.start()
    if os.environ.get("ECHO_HISTORIC_DIRECTOR", "1") != "0" and not unreal.SystemLibrary.is_unattended():
        from echo_kit import historic_runtime as _HD
        _HD.start()
    if os.environ.get("ECHO_RIVERS_DIRECTOR", "1") != "0" and not unreal.SystemLibrary.is_unattended():
        from echo_kit import rivers_runtime as _RD
        _RD.start()
    if os.environ.get("ECHO_EPILOGUE_DIRECTOR", "1") != "0" and not unreal.SystemLibrary.is_unattended():
        from echo_kit import epilogue_runtime as _ED
        _ED.start()
except Exception as _exc:     # never block the editor from starting
    try:
        unreal.log_warning("[ECHO INTRO] init_unreal: director not armed (%s)" % _exc)
    except Exception:
        pass
