"""Trial difficulty notes — one entry per trial (T1–T7).

Pure data, no `unreal` import. Each trial gets an honest note: what
makes it hard, which player skill it tests, and what a fail costs.
A fail is a retry, never a death (the combat_deep convention): the
director resets to the beat itself (`retry_from`), and the world
reacts (see trials_beats.FAIL_STATES for the deepening-6 beats). The
only checkpoints in the game are the chapter autosaves in
game_state.AUTOSAVE_CHECKPOINTS — no trial promises one mid-beat, and
`worst_case_resume` is the last autosave the player has already passed
when the trial starts, so quitting without a quick-save is the honest
worst case. Note the gap this records: the Josh arc has no autosave
checkpoints between ch. 6c (T3B.12) and ch. 17 (J17.4), so Trials
4–7 all resume a long way back — that is the save system's shape,
not this sprint's to fix, and the notes say so instead of hiding it.

validate_trials_difficulty() is the pin: exactly one entry per trial,
`retry_from` is a real beat of that trial's chapter, `worst_case_resume`
is a real autosave checkpoint, and every beat id named in `retry_cost`
is a beat of that trial's chapter or a real autosave checkpoint — so
no trial's retry cost can promise a checkpoint that does not exist in
the save data.
"""
import re

from . import game_state as GS
from . import trial1_beats as T1B
from . import trials_beats as TRB

TRIALS = ("T1", "T2", "T3", "T4", "T5", "T6", "T7")

CHAPTER_FOR_TRIAL = {"T1": "6", "T2": "6b", "T3": "6c", "T4": "T4",
                     "T5": "T5", "T6": "T6", "T7": "T7"}

# trial -> {hard_part, skill, retry_from, worst_case_resume, retry_cost}
DIFFICULTY = {
    "T1": {
        "hard_part": "The kill: one shot at Cortaz in a house with two armed robbers, and the stealth through the apartment to reach him — no second chance in the fiction.",
        "skill": "Stealth and timing — wait for the patrol gap, move on the stairwell.",
        "retry_from": "B08",
        "worst_case_resume": "S04",
        "retry_cost": "Fail B08 and you restart B08 — the robbers hear you and the apartment resets. Quit without a quick-save and you resume at the intro autosave S04, the whole of Trial 1 again.",
    },
    "T2": {
        "hard_part": "The fire: the hall in smoke, two things to save and time for one — the child or the building.",
        "skill": "Triage under pressure — choose, then commit; the smoke does not wait.",
        "retry_from": "T2B.10d",
        "worst_case_resume": "B12",
        "retry_cost": "Fail T2B.10d and you restart T2B.10d — the second man raises the alarm and the rooftops reset. Quit without a quick-save and you resume at the Trial 1 aftermath autosave B12.",
    },
    "T3": {
        "hard_part": "Blending in at the fundraiser: one wrong answer and the donor notices the stranger in the suit.",
        "skill": "Social stealth — read the room, answer like a donor.",
        "retry_from": "T3B.10a",
        "worst_case_resume": "T2B.12",
        "retry_cost": "Fail T3B.10a and you restart T3B.10a — the grey coat keeps you in sight and the crowd resets. Quit without a quick-save and you resume at the Trial 2 snap-back autosave T2B.12.",
    },
    "T4": {
        "hard_part": "The site office: the survey is doctored, the foreman is watching, and the papers have to be read right.",
        "skill": "Deduction, then stealth — link the papers, then walk the floodlights.",
        "retry_from": "T4B.5c",
        "worst_case_resume": "T3B.12",
        "retry_cost": "Fail T4B.5c and you restart T4B.5c — the foreman calls the site office and the floodlights reset. Quit without a quick-save and you resume at the Trial 3 snap-back autosave T3B.12.",
    },
    "T5": {
        "hard_part": "The archive: two copies of the decree, and one swap is not enough — the second copy is in her chambers.",
        "skill": "Deduction and patience — the right seal, the right file, no rush.",
        "retry_from": "T5B.5b",
        "worst_case_resume": "T4B.7",
        "retry_cost": "Fail T5B.5b and you restart T5B.5b — the clerk rejects the decree and the chambers reset. Quit without a quick-save and you resume at the Trial 4 snap-back autosave T4B.7.",
    },
    "T6": {
        "hard_part": "The house: the edit is personal, the family is right there, and the street is watching.",
        "skill": "Timing — the van, the car, the street; move between the moments.",
        "retry_from": "T6B.5b",
        "worst_case_resume": "T5B.7",
        "retry_cost": "Fail T6B.5b and you restart T6B.5b — the father sees you at his door and the street resets. Quit without a quick-save and you resume at the Trial 5 snap-back autosave T5B.7.",
    },
    "T7": {
        "hard_part": "The deal: burn the only copy while the aide watches, and the Guard is already moving.",
        "skill": "Stealth and nerve — take the second copy too, then walk out like you belong.",
        "retry_from": "T7B.5b",
        "worst_case_resume": "T6B.7",
        "retry_cost": "Fail T7B.5b and you restart T7B.5b — the wrong list burns and the desk resets. Quit without a quick-save and you resume at the Trial 6 snap-back autosave T6B.7.",
    },
}

# Beat ids named in prose: intro beats (S04), Trial 1 beats (B08, B12),
# and trial beats (T2B.10d, T2B.12, ...).
_BEAT_RE = re.compile(r"\b(?:S\d+|B\d+[a-z]?|T\dB\.\d+[a-z]?)\b")


def validate_trials_difficulty():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    if set(DIFFICULTY) != set(TRIALS):
        errors.append("difficulty covers %s, expected one entry per trial %s"
                      % (sorted(DIFFICULTY), list(TRIALS)))
    checkpoints = {beat for beat, _label in GS.AUTOSAVE_CHECKPOINTS.values()}
    for trial in TRIALS:
        note = DIFFICULTY.get(trial)
        if note is None:
            continue
        chapter = CHAPTER_FOR_TRIAL[trial]
        beats = ({b["id"] for b in T1B.BEATS} if trial == "T1"
                 else {b["id"] for b in TRB.chapter_beats(chapter)})
        for field in ("hard_part", "skill", "retry_from",
                      "worst_case_resume", "retry_cost"):
            if not note.get(field):
                errors.append("%s difficulty is missing %s" % (trial, field))
        if note.get("retry_from") not in beats:
            errors.append("%s retry_from %s is not a beat of ch. %s"
                          % (trial, note.get("retry_from"), chapter))
        if note.get("worst_case_resume") not in checkpoints:
            errors.append("%s worst_case_resume %s is not an autosave checkpoint"
                          % (trial, note.get("worst_case_resume")))
        # No retry cost may promise a checkpoint that does not exist:
        # every beat id named in the prose must be a beat of this
        # trial's chapter or a real autosave checkpoint.
        for bid in _BEAT_RE.findall(note.get("retry_cost", "")):
            if bid not in beats and bid not in checkpoints:
                errors.append("%s retry_cost names %s, which is neither a ch. %s beat nor an autosave checkpoint"
                              % (trial, bid, chapter))
    return errors


def main():
    errs = validate_trials_difficulty()
    if errs:
        for e in errs:
            print("FAIL trials_difficulty:", e)
        return 1
    print("PASSED: trials difficulty — 7 trials, one entry each, retry costs name only real beats and checkpoints")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
