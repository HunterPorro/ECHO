"""Entry point for:  UnrealEditor-Cmd.exe ECHO.uproject -ExecutePythonScript="<Project>/Content/Python/echo_build_all.py"

Content/Python is on the editor's sys.path automatically, so the echo_kit package imports
directly. It can also be re-run from the editor:  Tools > Execute Python Script..., or in the
Output Log's Python console:  import echo_build_all  (set ECHO_QUIT=0 first to keep the editor open).
"""
import os
import sys

try:
    _here = os.path.dirname(os.path.abspath(__file__))
except NameError:
    _here = os.environ.get("ECHO_KIT_DIR", "")
if _here and _here not in sys.path:
    sys.path.insert(0, _here)

import importlib  # noqa: E402

import echo_kit.settings  # noqa: E402
import echo_kit.util  # noqa: E402
import echo_kit.materials  # noqa: E402
import echo_kit.gala  # noqa: E402
import echo_kit.sequence  # noqa: E402
import echo_kit.render  # noqa: E402
import echo_kit.ripple_materials  # noqa: E402
import echo_kit.riverside  # noqa: E402
import echo_kit.ripple  # noqa: E402
import echo_kit.trial1_beats  # noqa: E402
import echo_kit.trial1_materials  # noqa: E402
import echo_kit.trial1  # noqa: E402
import echo_kit.trial1_sequence  # noqa: E402
import echo_kit.trial1_runtime  # noqa: E402
import echo_kit.intro_beats  # noqa: E402
import echo_kit.intro_runtime  # noqa: E402
import echo_kit.intro_levels  # noqa: E402
import echo_kit.intro_validate  # noqa: E402
import echo_kit.timeline  # noqa: E402
import echo_kit.quests  # noqa: E402
import echo_kit.game_state  # noqa: E402
import echo_kit.timeline_runtime  # noqa: E402
import echo_kit.quest_beats  # noqa: E402
import echo_kit.quest_runtime  # noqa: E402
import echo_kit.hub_levels  # noqa: E402
import echo_kit.dialogue  # noqa: E402
import echo_kit.puzzles  # noqa: E402
import echo_kit.patrols  # noqa: E402
import echo_kit.lighting  # noqa: E402
import echo_kit.vehicles  # noqa: E402
import echo_kit.combat  # noqa: E402
import echo_kit.time_travel  # noqa: E402
import echo_kit.state_diffs  # noqa: E402
import echo_kit.josh_beats  # noqa: E402
import echo_kit.josh_runtime  # noqa: E402
import echo_kit.josh_levels  # noqa: E402
import echo_kit.trials_beats  # noqa: E402
import echo_kit.trials_runtime  # noqa: E402
import echo_kit.trials_levels  # noqa: E402
import echo_kit.anchors_beats  # noqa: E402
import echo_kit.anchors_runtime  # noqa: E402
import echo_kit.anchors_levels  # noqa: E402
import echo_kit.historic_beats  # noqa: E402
import echo_kit.historic_runtime  # noqa: E402
import echo_kit.historic_levels  # noqa: E402
import echo_kit.rivers_beats  # noqa: E402
import echo_kit.rivers_runtime  # noqa: E402
import echo_kit.rivers_levels  # noqa: E402
import echo_kit.epilogue  # noqa: E402
import echo_kit.epilogue_runtime  # noqa: E402
import echo_kit.vertical_slice_3  # noqa: E402
import echo_kit.collectibles  # noqa: E402
import echo_kit.hud  # noqa: E402
import echo_kit.visual_design  # noqa: E402
import echo_kit.cinematics  # noqa: E402
import echo_kit.editor_tools  # noqa: E402
import echo_kit.main  # noqa: E402

# reload so edits are picked up when re-running inside a live editor session
for _m in (echo_kit.settings, echo_kit.util, echo_kit.materials, echo_kit.gala, echo_kit.sequence,
           echo_kit.render, echo_kit.ripple_materials, echo_kit.riverside, echo_kit.ripple,
           echo_kit.trial1_beats, echo_kit.trial1_materials, echo_kit.trial1, echo_kit.trial1_sequence,
           echo_kit.intro_beats, echo_kit.intro_levels, echo_kit.intro_validate,
           echo_kit.timeline, echo_kit.quests, echo_kit.game_state, echo_kit.timeline_runtime,
           echo_kit.quest_beats, echo_kit.hub_levels, echo_kit.dialogue, echo_kit.puzzles,
           echo_kit.patrols, echo_kit.lighting, echo_kit.vehicles,
           echo_kit.combat, echo_kit.time_travel, echo_kit.state_diffs,
           echo_kit.josh_beats, echo_kit.josh_levels,
           echo_kit.trials_beats, echo_kit.trials_levels, echo_kit.hud,
           echo_kit.anchors_beats, echo_kit.anchors_levels,
           echo_kit.historic_beats, echo_kit.historic_levels,
           echo_kit.rivers_beats, echo_kit.rivers_levels,
           echo_kit.epilogue, echo_kit.vertical_slice_3,
           echo_kit.collectibles,
           echo_kit.visual_design, echo_kit.cinematics, echo_kit.editor_tools,
           echo_kit.main):     # (trial1_runtime, intro_runtime and quest_runtime are not reloaded:
    # a live director keeps its tick callback)
    importlib.reload(_m)
echo_kit.util.FAILURES.clear()

echo_kit.main.run()
