"""Generate the QA triage file (Kit/qa/qa-triage.json) from Docs/qa-playtest.md.

Code sprint 47 (ECHO-CODE-47), Nov 23, 2026. Run from the repo root:

    python3 Kit/qa/gen_qa_triage.py

What it does: parses every QA case row out of Docs/qa-playtest.md
(567 cases, verified against the live doc — a case added to the doc
with no rule here fails loudly instead of silently dropping out of
the triage), classifies each one as offline-covered / pie-only /
blocked, and writes the machine-readable triage JSON the PIE
checklist in Docs/qa-triage.md is built from.

Classification rules, in order (see Docs/qa-triage.md for the
reasoning behind each):
  1. The doc marks the case BLOCKED -> blocked, blocker from the row.
  2. The case id is in OFFLINE -> offline-covered, with the
     validator that covers it (every one of these was run live
     this session: echo_validate.py, cpp_validate.py,
     intro_validate.py, campaign_walk.py, mock_run.py, audit6.py
     all pass, plus the named Python checks below).
  3. The case id is in BLOCKED -> blocked, with the blocker.
  4. The case's How starts with "Offline:" or says
     "Validator-enforced" -> offline-covered (validator named).
  5. Otherwise pie-only, assigned to a PIE checklist step by
     STEP_FOR (prefix / id rules). A case matching no step rule
     fails the run — the step map must cover the whole doc.

The triage JSON is the thing cpp_validate.py checks field for
field against the live doc (validate_qa_triage_classes): same
567 ids, no duplicates, every offline-covered case naming a
real validator, every PIE-only case naming a real checklist
step whose doc exists, every blocked case naming a blocker.
Re-run this generator after any edit to Docs/qa-playtest.md,
then re-run cpp_validate.py.
"""

import json
import os
import re
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
QA_DOC = os.path.join(REPO_ROOT, "Docs", "qa-playtest.md")
TRIAGE_JSON = os.path.join(os.path.dirname(__file__), "qa-triage.json")

CASE_RE = re.compile(r"^\| ([A-Z][A-Z0-9]*-[0-9]+) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|")
SECTION_RE = re.compile(r"^### (.+)$")

# id -> (validator label, validator reference).
# validator reference is "module.function", "mock_run:<target>",
# "echo_validate.py", or "repo-file-check". Every entry here was
# run live in the sprint-46 session and passed; the save entries
# were run live in the sprint-47 session (save_offline passes,
# 14 flows, 0 errors).
OFFLINE = {
    # save_offline.validate_save_offline() — the save / load
    # tranche (sprint 47): all 14 flows run live in throwaway
    # temp dirs, 0 errors. The autosave cases (SV-04, SV2-04,
    # SV3-06) drive the arm (complete_beat) and the write
    # (save_to_slot("autosave")) halves; save_shared() itself
    # needs the editor's Saved dir (see Docs/cpp-offline-coverage.md).
    "SV-01": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV-02": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV-03": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV-04": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV2-01": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV2-02": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV2-03": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV2-04": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV3-01": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV3-02": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV3-03": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV3-04": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV3-05": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    "SV3-06": ("save_offline.validate_save_offline()", "save_offline.validate_save_offline"),
    # trials_deepening_offline.validate_trials_deepening_offline()
    # — the trials-deepening tranche (sprint 48): all 30 flows run
    # live (dialogue sessions set each option's flag, Sight closes
    # read the flags, puzzles solve right and wrong, patrols loop
    # inside their maps, no new beat ripples or shifts), 0 errors.
    # TD6-07 stays on trials_difficulty (already offline above).
    "TD2-01": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD2-02": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD2-03": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD2-04": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD2-05": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD2-06": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD3-01": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD3-02": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD3-03": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD3-04": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD3-05": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD3-06": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD4-01": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD4-02": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD4-03": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD4-04": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD4-05": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD4-06": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD5-01": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD5-02": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD5-03": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD5-04": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD5-05": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD5-06": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD6-01": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD6-02": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD6-03": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD6-04": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD6-05": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    "TD6-06": ("trials_deepening_offline.validate_trials_deepening_offline()", "trials_deepening_offline.validate_trials_deepening_offline"),
    # mock_run.py targets (0 failures this session; slice reports
    # 53 beats / 78 trigger volumes / 46 notes / 5 PlayerStarts,
    # slice2 67 beats on its 5 maps / 181 triggers / 150 notes /
    # 5 starts, slice3 35 beats / 181 triggers / 150 notes /
    # 5 starts, all 0 failures).
    "VS-01": ("mock_run.py slice", "mock_run:slice"),
    "VS2-01": ("mock_run.py slice2", "mock_run:slice2"),
    "VS3-01": ("mock_run.py slice3", "mock_run:slice3"),
    "CW-01": ("mock_run.py all", "mock_run:all"),
    # regression re-runs (echo_validate.py + mock_run.py).
    "VS-12": ("echo_validate.py + mock_run.py slice", "echo_validate.py"),
    "VS2-12": ("echo_validate.py + mock_run.py slice2", "echo_validate.py"),
    "VS3-12": ("echo_validate.py + mock_run.py slice3", "echo_validate.py"),
    "CW-12": ("echo_validate.py + campaign_walk.py", "echo_validate.py"),
    # vo_script.validate_vo_script() — 0 errors, 263 beats / 527 lines.
    "HD2-06": ("vo_script.validate_vo_script()", "vo_script.validate_vo_script"),
    "HD3-06": ("vo_script.validate_vo_script()", "vo_script.validate_vo_script"),
    "HD4-06": ("vo_script.validate_vo_script()", "vo_script.validate_vo_script"),
    "HD5-06": ("vo_script.validate_vo_script()", "vo_script.validate_vo_script"),
    "HD6-06": ("vo_script.validate_vo_script()", "vo_script.validate_vo_script"),
    "VO-01": ("vo_script.validate_vo_script()", "vo_script.validate_vo_script"),
    "VO2-01": ("vo_script.validate_vo_script()", "vo_script.validate_vo_script"),
    # hub_economy.validate_economy() — 0 errors.
    "HD6-07": ("hub_economy.validate_economy()", "hub_economy.validate_economy"),
    # audio.validate_audio() — 0 errors, 34 sourced files, SHA-1 verified.
    "AU2-05": ("audio.validate_audio()", "audio.validate_audio"),
    "AU3-05": ("audio.validate_audio()", "audio.validate_audio"),
    "AU4-05": ("audio.validate_audio()", "audio.validate_audio"),
    "AU5-05": ("audio.validate_audio()", "audio.validate_audio"),
    # repo file check — the rejected Commons files are absent (0 found).
    "AU2-06": ("repo file check (rejected files absent)", "repo-file-check"),
    "AU3-06": ("repo file check (rejected files absent)", "repo-file-check"),
    "AU4-06": ("repo file check (rejected files absent)", "repo-file-check"),
    "AU5-06": ("repo file check (rejected files absent)", "repo-file-check"),
    # echo_validate.py cinematics bounds sections — validator passes.
    "CN2-05": ("echo_validate.py (cinematics bounds)", "echo_validate.py"),
    "CN2-06": ("echo_validate.py (cinematics bounds)", "echo_validate.py"),
    "CN4-05": ("echo_validate.py (cinematics bounds)", "echo_validate.py"),
    # editor_tools.build_cinematics() offline path — returns frame
    # counts with no unreal module (29 sequences; the 6 deepening-4
    # ones are 384 frames each).
    "CN2-04": ("editor_tools.build_cinematics() offline", "editor_tools.build_cinematics"),
    "CN4-04": ("editor_tools.build_cinematics() offline", "editor_tools.build_cinematics"),
    # accessibility.palette_colourblind_report() — 16 palettes.
    "AC2-02": ("accessibility.palette_colourblind_report()", "accessibility.palette_colourblind_report"),
    # difficulty balance notes — read back live.
    "DF2-02": ("difficulty.balance_note()", "difficulty.balance_note"),
    "DF3-02": ("difficulty.balance_note()", "difficulty.balance_note"),
    "DF4-02": ("difficulty.weapon_balance_note()", "difficulty.weapon_balance_note"),
    # combat_fairness.fairness_for() — 72 encounters, CE7_hub_icehouse 3.0 s.
    "CF7-01": ("combat_fairness.fairness_for()", "combat_fairness.fairness_for"),
    # trials_difficulty.validate_trials_difficulty() — 0 errors.
    "TD6-07": ("trials_difficulty.validate_trials_difficulty()", "trials_difficulty.validate_trials_difficulty"),
    # validator-enforced in echo_validate.py (re-check after any beat edit).
    "AD2-06": ("echo_validate.py (_trials_anchors_deep2)", "echo_validate.py"),
    "AD3-06": ("echo_validate.py (_trials_anchors_deep3)", "echo_validate.py"),
    "AD4-06": ("echo_validate.py (_trials_anchors_deep4)", "echo_validate.py"),
    "HS-04": ("echo_validate.py (historic fixed points)", "echo_validate.py"),
}

# id -> blocker. Doc-marked BLOCKED first (blocker text from the row
# is used instead — see parse_qa_doc), then the derived ones: a case
# whose How can only pass once an asset, a widget, a recording, or
# a Hunter decision exists. The per-system regression table in
# Docs/qa-playtest.md is the authority for the NPC / weapon /
# vehicle blocks.
BLOCKED = {
    # NPC AI brains: need the NPC Blueprints built on the laptop
    # (BP_NPC_Guard / BP_NPC_Squad / BP_NPC_Civilian /
    # BP_NPC_Companion, plus BP_NPC_WallGuard /
    # BP_NPC_HistoricAgent for NPC2-05 / NPC2-10). The pure-Python
    # brains are testable offline; the in-editor behaviour is not.
    "NPC2-02": "needs NPC Blueprints built (BP_NPC_Guard / BP_NPC_Squad / BP_NPC_Civilian / BP_NPC_Companion)",
    "NPC2-03": "needs NPC Blueprints built (BP_NPC_Guard / BP_NPC_Squad / BP_NPC_Civilian / BP_NPC_Companion)",
    "NPC2-04": "needs NPC Blueprints built (BP_NPC_Guard / BP_NPC_Squad / BP_NPC_Civilian / BP_NPC_Companion)",
    "NPC2-05": "needs NPC Blueprints built (BP_NPC_Guard / BP_NPC_Squad / BP_NPC_Civilian / BP_NPC_Companion / BP_NPC_WallGuard / BP_NPC_HistoricAgent)",
    "NPC2-06": "needs NPC Blueprints built (BP_NPC_Guard / BP_NPC_Squad / BP_NPC_Civilian / BP_NPC_Companion)",
    "NPC2-07": "needs NPC Blueprints built (BP_NPC_Guard / BP_NPC_Squad / BP_NPC_Civilian / BP_NPC_Companion)",
    "NPC2-08": "needs NPC Blueprints built (BP_NPC_Guard / BP_NPC_Squad / BP_NPC_Civilian / BP_NPC_Companion)",
    "NPC2-09": "needs NPC Blueprints built (BP_NPC_Guard / BP_NPC_Squad / BP_NPC_Civilian / BP_NPC_Companion)",
    "NPC2-10": "needs NPC Blueprints built (BP_NPC_Guard / BP_NPC_Squad / BP_NPC_Civilian / BP_NPC_Companion / BP_NPC_WallGuard / BP_NPC_HistoricAgent)",
    # Firefights and weapon handling: need the weapon Blueprint +
    # firing animation (per-system table: Combat BLOCKED).
    "CE-01": "needs the weapon Blueprint + firing animation (squad breach fire)",
    "CE-07": "needs the weapon Blueprint + firing animation (player firefight)",
    "CD2-03": "needs the weapon Blueprint + firing animation (player firefight)",
    "CD3-03": "needs the weapon Blueprint + firing animation (player firefight)",
    "CD3-05": "needs the weapon Blueprint + firing animation (player firefight)",
    "CD4-04": "needs the weapon Blueprint + firing animation (player firefight)",
    "CD4-08": "needs the weapon Blueprint + firing animation (player firefight)",
    "CD5-06": "needs the weapon Blueprint + firing animation (player firefight)",
    "CD6-06": "needs the weapon Blueprint + firing animation (player firefight)",
    "CD7-09": "needs the weapon Blueprint + firing animation (player firefight)",
    "DF-02": "needs the weapon Blueprint + firing animation (plays CE3_ch10_pit_flip, a firefight)",
    "DF2-01": "needs the weapon Blueprint + firing animation (plays CE4_ch11b_jump_cars and CE4_chT7_deal, firefights)",
    "DF3-01": "needs the weapon Blueprint + firing animation (plays CE5_t5_ruling, a firefight)",
    "DF4-01": "needs the weapon Blueprint + firing animation (plays CE6_t2_alley, a firefight)",
    "DF5-01": "needs the weapon Blueprint + firing animation (plays CE7_hub_icehouse, a firefight)",
    "WP-01": "needs the weapon Blueprint + firing animation (FAR rifle)",
    "WP-03": "needs the weapon Blueprint + melee animation (crowbar)",
    "WP2-01": "needs the weapon Blueprint + firing animation (squad pistol)",
    "WP3-01": "needs the weapon Blueprint + firing animation (squad knife)",
    "WP4-01": "needs the weapon Blueprint + firing animation (FAR shotgun)",
    "WP5-01": "needs the weapon Blueprint + firing animation (fireman's axe)",
    # Tool audio/visuals: the four tool .ogg files do not exist and
    # the smoke has no Niagara system (NS_Smoke) yet.
    "WP-02": "needs the flare tool files (S_FlareIgnition / S_FlareBurnLoop .ogg) + a flare visual",
    "WP-04": "needs the smoke tool files (S_SmokePop / S_SmokeHiss .ogg) + the NS_Smoke Niagara system",
    # UMG widgets: no widget layouts exist yet (designer / laptop step).
    "AM-01": "needs the menu widgets built (WBP_MainMenu)",
    "AM-02": "needs the journal widget built (WBP_Journal)",
    "AM-03": "needs the settings widget built (WBP_Settings)",
    "AM-04": "needs the settings widget built (WBP_Settings)",
    "AC2-01": "needs the settings widget built (WBP_Settings)",
    "AC2-04": "needs the settings widget built (WBP_Settings)",
    "AC2-05": "needs the settings widget built (WBP_Settings)",
    "AC2-06": "needs the settings widget built (WBP_Settings)",
    "DF-01": "needs the settings widget built (WBP_Settings difficulty select)",
    # VO recordings: 263 beats / 527 lines scripted, none recorded.
    # The subtitle half also needs a widget to display it in.
    "VO-02": "needs VO recorded + a subtitle widget (subtitle speaker check)",
    "VO-03": "needs VO recorded + a subtitle widget (subtitle speaker check)",
    "VO-04": "needs VO recorded (J19.2 lines); the outcome is also undecided (Q1)",
    "VO-06": "needs a recording session (no VO recorded yet)",
    "VO2-02": "needs VO recorded + a subtitle widget (subtitle speaker check)",
    "VO2-03": "needs VO recorded + a subtitle widget (subtitle speaker check)",
    "VO2-04": "needs VO recorded + a subtitle widget (subtitle speaker check)",
    "VO2-05": "needs VO recorded + a subtitle widget (subtitle speaker check)",
    "VO2-06": "needs VO recorded + a subtitle widget (subtitle speaker check)",
    # TTS: cleared in sprint 47 (ECHO-CODE-47) — the engine hook
    # exists (UEchoTTSEngine, owned by the game mode, fed by the
    # dialogue director and the conversation session). The case
    # itself (AC2-03) is now pie-only, in the audio step: the
    # queue is heard there. The other AC2 cases still need the
    # settings widget, so they stay blocked.
}

# PIE checklist steps, in run order: movement first, then save/load,
# then the directors (slices, trials, anchors), then cinematics,
# then combat/tools, then hub (shop/journal), then endings, audio,
# materials, and the full campaign walk last. "doc" is the primary
# doc for the step (must exist under Docs/ — checked by
# cpp_validate.py).
STEPS = {
    "slice1": ("Slice 1 — prologue, intro, Trial 1 (movement, holds, timed choices)",
               "Docs/vertical-slice.md"),
    "save": ("Save / load — slots, autosave, checksum, chapter select, NG+",
             "Docs/cpp-pause-savewriter.md"),
    "slice2": ("Slice 2 — Josh ch. 7–11b (ripples, sewers, convoy state machine)",
               "Docs/vertical-slice-2.md"),
    "slice3": ("Slice 3 — Josh ch. 17–19 + epilogue, Rivers interludes",
               "Docs/vertical-slice-3.md"),
    "trials": ("Trials 2–7 + deepening beats",
               "Docs/trials-plan.md"),
    "anchors": ("Anchors, historic quests, rescue quests",
                "Docs/anchors-plan.md"),
    "cinematics": ("Cinematics, set pieces, MRQ presets",
                   "Docs/cinematics-plan.md"),
    "combat": ("Combat + stealth encounters, traversal routes, puzzles, tools",
               "Docs/combat-deep.md"),
    "hub": ("Hub quests, side quests, scrip shop, journals",
            "Docs/game-systems.md"),
    "endings": ("Ending lenses + deepening choices (Josh + epilogue)",
                "Docs/josh-epilogue-deep2-plan.md"),
    "audio": ("Audio + SFX in PIE (sourced files, import as SoundWave)",
              "Docs/audio-menus-accessibility.md"),
    "materials": ("Materials, dressing, HDRI skies, models, Blender props",
                  "Docs/design-realism-4.md"),
    "campaign": ("Full campaign walk P → E",
                 "Docs/campaign-walk.md"),
}


def step_for(case_id):
    """PIE checklist step for a pie-only case (prefix / id rules)."""
    prefix = case_id.split("-")[0]
    if prefix in ("I", "VS") or (prefix == "T1" and case_id != "T1-13"):
        return "slice1"
    if prefix in ("SV", "SV2", "SV3"):
        return "save"
    if prefix == "VS2" or case_id in ("J-01", "J-02", "J-03", "J-04", "J-05",
                                     "J-06", "J-07", "J-08", "J-11", "J-12"):
        return "slice2"
    if prefix == "VS3" or case_id in ("J-09", "J-10") or prefix in ("RV", "RV2", "RV3"):
        return "slice3"
    if prefix in ("TR", "TD2", "TD3", "TD4", "TD5", "TD6"):
        return "trials"
    if prefix in ("H", "HD2", "HD3", "HD4", "HD5", "HD6", "LF2", "SC"):
        return "hub"
    if prefix in ("A", "AD2", "AD3", "AD4", "HS", "R"):
        return "anchors"
    if prefix in ("JD2", "JD3", "JD4", "JD5", "JD6",
                  "EL2", "EL3", "EL4", "EL5", "EL6"):
        return "endings"
    if prefix in ("CN", "CN2", "CN3", "CN4", "SP2", "SP3", "SP4", "SP5"):
        return "cinematics"
    if prefix in ("CE", "CD2", "CD3", "CD4", "CD5", "CD6", "CD7",
                  "TR2", "TR3", "PZ3", "NPC2") or case_id in (
            "WP2-02", "WP3-02", "WP4-02", "DF-03"):
        return "combat"
    if prefix in ("VO", "AU2", "AU3", "AU4", "AU5") or prefix == "AC2":
        return "audio"
    if prefix in ("D4", "D5", "D6", "D7", "D8", "D9", "D10"):
        return "materials"
    if prefix == "CW":
        return "campaign"
    return None


# Notes on individual cases (not a status change): stale count pins
# a later tranche superseded (the QA doc is a per-tranche record —
# the later case in each series carries the current pin), and
# missing-visual notes on cases whose mechanic is testable in PIE.
NOTES = {
    "CN2-04": "17-sequence count is the deepening-2 pin; live is 29 (see CN4-04).",
    "CN-06": "17-preset count is the deepening-1 pin; live is 29 (see CN4-06).",
    "CN3-06": "23-preset count is the deepening-3 pin; live is 29 (see CN4-06).",
    "AU2-05": "16-file count is the deepening-2 pin; live is 34 sourced files (see AU5-05).",
    "AU3-05": "22-file count is the deepening-3 pin; live is 34 sourced files (see AU5-05).",
    "HD3-06": "171 beats / 343 lines is the deepening-3 pin; live is 263 / 527 (see HD6-06).",
    "HD4-06": "201 beats / 403 lines is the deepening-4 pin; live is 263 / 527 (see HD6-06).",
    "HD2-05": "46 Echoes / 35 journals / 48 conversations is the deepening-2 pin; live is 87 / 88 / 82 (see HD6-05).",
    "HD3-05": "55 / 44 / 58 is the deepening-3 pin; live is 87 / 88 / 82 (see HD6-05).",
    "HD4-05": "64 / 53 / 68 is the deepening-4 pin; live is 87 / 88 / 82 (see HD6-05).",
    "D6-08": "84-key total is the pass-6 pin; live is 108 Material Instances (see D10-08).",
    "D7-08": "90-key total is the pass-7 pin; live is 108 (see D10-08).",
    "D8-08": "96-key total is the pass-8 pin; live is 108 (see D10-08).",
    "D9-08": "102-key total is the pass-9 pin; live is 108 (see D10-08).",
    "VS2-01": "Mock reports 67 beats on the 5 Josh maps (the slice is 52 of them); the case thresholds are trigger / note counts, which pass.",
    "VS3-01": "Mock reports 35 beats on the 5 Josh maps (the slice is 27 of them); the case thresholds are trigger / note counts, which pass.",
    "J-03": "BP_Convoy / BP_RamCar / helicopter meshes do not exist yet — the state machine is testable via D.ram() / D.pit() / D.defib() / D.heli(), the chase reads as greybox.",
    "J-07": "Spider mesh + laser Niagara do not exist yet — the hold-breath / sweep / reset mechanic is testable with a placeholder.",
    "J-08": "Elevator car asset does not exist yet — the duck / pick-a-floor mechanic is testable without it.",
    "D9-07": "Laptop step, not PIE: run the 4 Blender scripts headless, export the FBX files, import them and check scale before the next.",
    "T1-13": "Open decision for Hunter (Q, design doc). Do not 'fix' in a playtest.",
    "TR-08": "Confirm with Hunter before treating any Trial 2-7 target as final.",
}


def parse_qa_doc(path):
    """Return [(case_id, section, title, how, status), ...] in doc order."""
    cases = []
    section = ""
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            m = SECTION_RE.match(line)
            if m:
                section = m.group(1)
                continue
            m = CASE_RE.match(line)
            if not m:
                continue
            case_id, title, how, status = (g.strip() for g in m.groups())
            cases.append((case_id, section, title, how, status))
    return cases


def compress_ranges(case_ids):
    """Compress a sorted id list into contiguous ranges per prefix."""
    by_prefix = {}
    for case_id in case_ids:
        prefix, num = case_id.split("-")
        by_prefix.setdefault(prefix, []).append(int(num))
    out = []
    for prefix in sorted(by_prefix):
        nums = sorted(by_prefix[prefix])
        start = prev = nums[0]
        for num in nums[1:]:
            if num == prev + 1:
                prev = num
                continue
            out.append("%s-%02d" % (prefix, start) if start == prev
                       else "%s-%02d-%02d" % (prefix, start, prev))
            start = prev = num
        out.append("%s-%02d" % (prefix, start) if start == prev
                   else "%s-%02d-%02d" % (prefix, start, prev))
    return ", ".join(out)


def main():
    cases = parse_qa_doc(QA_DOC)
    ids = [c[0] for c in cases]
    if len(ids) != len(set(ids)):
        dupes = sorted({i for i in ids if ids.count(i) > 1})
        print("gen_qa_triage: FAILED — duplicate case ids in %s: %s"
              % (QA_DOC, dupes))
        return 1
    if len(cases) != 567:
        print("gen_qa_triage: FAILED — expected 567 QA cases in %s, "
              "found %d" % (QA_DOC, len(cases)))
        return 1

    triaged = []
    for case_id, section, title, how, status in cases:
        record = {"id": case_id, "section": section, "title": title}
        if "BLOCKED" in status:
            record["status"] = "blocked"
            blocker = status.replace("**", "")
            if "—" in blocker:
                blocker = blocker.split("—", 1)[1].strip()
            elif blocker.upper().startswith("BLOCKED"):
                blocker = blocker[len("BLOCKED"):].strip(" :")
            # H-11's status cell is just "4 mannequins" — take the
            # fuller explanation from the How cell when it carries
            # the BLOCKED note.
            if len(blocker) < 25 and "BLOCKED" in how:
                fuller = how.replace("**", "").replace("`", "")
                fuller = fuller.split("BLOCKED", 1)[1].strip(" —:")
                if fuller:
                    blocker = fuller
            record["blocker"] = blocker
        elif case_id in OFFLINE:
            record["status"] = "offline-covered"
            record["validator"] = OFFLINE[case_id][0]
            record["validator_ref"] = OFFLINE[case_id][1]
        elif case_id in BLOCKED:
            record["status"] = "blocked"
            record["blocker"] = BLOCKED[case_id]
        elif how.startswith("Offline:") or "Validator-enforced" in how:
            record["status"] = "offline-covered"
            record["validator"] = ("echo_validate.py"
                                   if "Validator-enforced" in how
                                   else how.split("`")[1] if "`" in how else how)
            record["validator_ref"] = "echo_validate.py"
        else:
            step = step_for(case_id)
            if step is None:
                print("gen_qa_triage: FAILED — no PIE step rule for %s "
                      "(%s)" % (case_id, title))
                return 1
            record["status"] = "pie-only"
            record["pie_step"] = step
        if case_id in NOTES:
            record["note"] = NOTES[case_id]
        triaged.append(record)

    counts = {"total": len(triaged)}
    for status in ("offline-covered", "pie-only", "blocked"):
        counts[status] = sum(1 for r in triaged if r["status"] == status)

    steps_out = {}
    for step_id, (title, doc) in STEPS.items():
        step_cases = [r["id"] for r in triaged
                      if r.get("pie_step") == step_id]
        steps_out[step_id] = {"title": title, "doc": doc,
                              "cases": step_cases,
                              "count": len(step_cases)}

    data = {
        "generated_by": "Kit/qa/gen_qa_triage.py (code sprint 47)",
        "source_doc": "Docs/qa-playtest.md",
        "counts": counts,
        "steps": steps_out,
        "cases": triaged,
    }
    with open(TRIAGE_JSON, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    print("gen_qa_triage: wrote %s" % TRIAGE_JSON)
    print("counts: total %d, offline-covered %d, pie-only %d, blocked %d"
          % (counts["total"], counts["offline-covered"],
             counts["pie-only"], counts["blocked"]))
    print()
    print("PIE checklist steps (in run order):")
    for step_id in STEPS:
        step_cases = steps_out[step_id]["cases"]
        print("  %s (%d): %s"
              % (step_id, len(step_cases), compress_ranges(step_cases)))
    print()
    print("Blocked by unblocker:")
    groups = {}
    for r in triaged:
        if r["status"] == "blocked":
            groups.setdefault(r["blocker"], []).append(r["id"])
    for blocker in sorted(groups):
        print("  [%d] %s: %s"
              % (len(groups[blocker]), blocker,
                 compress_ranges(sorted(groups[blocker]))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
