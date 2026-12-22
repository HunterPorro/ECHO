"""Chapter 2 Play-In-Editor director - the garage investigation board, without a single Blueprint.

Runs as an editor Slate tick callback while you Play-In-Editor on L_Ch2_Garage (it ignores every other map).
The cards, the deductions and the news are data (ch2_beats.py); the pure logic is plain Python so the
offline tests play it through.

    import echo_kit.ch2_runtime as D; D.start()     # Content/Python/init_unreal.py does this
    D.status()     D.pick(1)     D.skip()     D.stop()

    G01 the board   walk up to the board on the east wall
    G02 links       three questions; answer each with the card that fits (keys 1, 2, 3). A wrong card
                    "doesn't fit" and the question stays. Each right answer pins a red string
    G03 the news    the TV comes on (the CCTV airs), then his algorithm finds them; ends on the chapter card
Keys are read with PlayerController.is_input_key_down; from the console, D.pick(i) answers (0-based).
"""
import time

import unreal

from . import ch2_beats as GB
from . import prologue_runtime as PR
from . import settings as S
from . import trial1_runtime as TR

MAP_KEY = "L_Ch2_Garage"
STATE = {"cb": None, "world": None, "errors": 0}
KEYS = (("One", "NumPadOne"), ("Two", "NumPadTwo"), ("Three", "NumPadThree"))


# =========================================================================== pure logic (offline-tested)
def question_text(i):
    q, opts, _ok, _s, _l = GB.DEDUCTIONS[i]
    labels = "   ".join("[%d] %s" % (k + 1, GB.CARDS[c][2].split("  -  ")[0]) for k, c in enumerate(opts))
    return "%s   %s" % (q, labels)


def answer(i, pick):
    """(solved, line to show) for picking option `pick` on deduction i."""
    if GB.answer_ok(i, pick):
        return True, GB.DEDUCTIONS[i][4]
    return False, "Doesn't fit."


# =========================================================================== engine access
def _world():
    try:
        w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
    except Exception:
        return None
    if w is None:
        return None
    try:
        if MAP_KEY not in w.get_name() and MAP_KEY not in str(w.get_path_name()):
            return None
    except Exception:
        return None
    return w


def _say(w, text, seconds=4.0, color=(1.0, 0.86, 0.55), key=None):
    TR._say(w, text, seconds, color, key)


def _first(w, tag):
    got = TR._tagged(w, tag)
    return got[0] if got else None


def _set_light(w, tag, cd):
    a = _first(w, tag)
    if a is None:
        return
    try:
        a.light_component.set_intensity(float(cd))
    except Exception:
        pass


def _fade(w, k):
    a = _first(w, "G2.Fade")
    if a is not None:
        try:
            a.set_editor_property("blend_weight", float(max(0.0, min(1.0, k))))
        except Exception:
            pass


def _pressed(w):
    for i, names in enumerate(KEYS[:GB.CHOICE_KEYS]):
        if PR._key_down(w, names):
            return i
    return None


# =========================================================================== beats
def _beat():
    i = STATE.get("beat", 0)
    return GB.BEATS[i] if 0 <= i < len(GB.BEATS) else None


def _start_beat(w):
    b = _beat()
    if b is None:
        return
    STATE["beat_t0"] = time.time()
    if b.get("on_start"):
        _say(w, b["on_start"], 6.0, (0.85, 0.9, 1.0))
    if b.get("objective"):
        _say(w, "OBJECTIVE: " + b["objective"], 6.0, key="obj")
    if b["id"] == "G02":
        STATE["q"] = 0
        STATE["released"] = True
    if b["id"] == "G03":
        STATE["news_t0"] = time.time()
        TR._show(TR._tagged(w, "G2.News"), True)
        _set_light(w, "G2.TVLight", S.CH2_TV_CD)


def _complete(w, b):
    STATE.setdefault("done", set()).add(b["id"])
    STATE["beat"] += 1
    _start_beat(w)


def _tick_deduce(w, b):
    i = STATE["q"]
    if i >= len(GB.DEDUCTIONS):
        if time.time() - STATE.get("solved_t", 0.0) > 3.0:
            _complete(w, b)
        return
    _say(w, question_text(i), 2.5, (1.0, 0.95, 0.6), key="question")
    pick = STATE.pop("forced_pick", None)
    if pick is None:
        k = _pressed(w)
        if k is None:
            STATE["released"] = True          # one answer per key press, not one per frame
        elif STATE.get("released"):
            STATE["released"] = False
            pick = k
    if pick is None:
        return
    ok, line = answer(i, pick)
    STATE.setdefault("answers", []).append((i, pick, ok))
    _say(w, line, 5.0, (0.9, 0.92, 1.0) if ok else (1.0, 0.6, 0.5), key="answer")
    if ok:
        TR._show(TR._tagged(w, "G2.String.%d" % i), True)
        STATE["q"] = i + 1
        STATE["solved_t"] = time.time()


def _tick_news(w, b):
    t = time.time() - STATE["news_t0"]
    line = GB.line_at(GB.NEWS_LINES, t)
    if line and line != STATE.get("news_line"):
        STATE["news_line"] = line
        _say(w, line, 6.0, (0.92, 0.92, 1.0), key="news")
        if line.startswith("Rivers turns the TV off"):
            TR._show(TR._tagged(w, "G2.News"), False)
            _set_light(w, "G2.TVLight", 0.0)
    if t >= GB.NEWS_SECONDS - 3.0:
        _fade(w, (t - (GB.NEWS_SECONDS - 3.0)) / 3.0)
    if t >= GB.NEWS_SECONDS and not STATE.get("complete"):
        STATE["complete"] = True
        STATE.setdefault("done", set()).add(b["id"])


def _reset(w):
    STATE.update({"world": w, "beat": 0, "done": set(), "q": 0, "answers": [], "news_line": None,
                  "complete": False, "released": True})
    TR.STATE.setdefault("msgs", {})
    for i in range(len(GB.DEDUCTIONS)):
        TR._show(TR._tagged(w, "G2.String.%d" % i), False)
    TR._show(TR._tagged(w, "G2.News"), False)
    _set_light(w, "G2.TVLight", 0.0)
    _fade(w, 0.0)
    pawn = TR._pawn(w)
    if pawn is not None:
        PR._dress_pawn(pawn)
    _start_beat(w)


def _tick(dt):
    w = _world()
    if w is None:
        if STATE["world"] is not None:
            STATE["world"] = None
        return
    if STATE["world"] is None or STATE["world"] != w:
        _reset(w)
    pawn = TR._pawn(w)
    if pawn is None:
        return
    PR.drive_cast(pawn)
    b = _beat()
    if b is None:
        return
    v = pawn.get_actor_location()
    if b["kind"] == "reach":
        if GB.at_board(v.x, v.y):
            _complete(w, b)
    elif b["kind"] == "deduce":
        if GB.at_board(v.x, v.y):
            _tick_deduce(w, b)
        else:
            _say(w, "Back to the board.", 1.0, (0.7, 0.8, 0.9), key="away")
    elif b["kind"] == "broadcast":
        _tick_news(w, b)


def _safe_tick(dt):
    try:
        _tick(dt)
    except Exception as exc:
        STATE["errors"] += 1
        if STATE["errors"] <= 5:
            unreal.log_warning("[ECHO C2] director tick: %s" % exc)
        if STATE["errors"] > 200:
            stop()


# =========================================================================== API
def start():
    if STATE["cb"] is not None:
        return True
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        unreal.log("[ECHO C2] Chapter 2 director armed (Play-In-Editor on %s)" % S.CH2_MAP_NAME)
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO C2] could not arm the director: %s" % exc)
        return False


def stop():
    if STATE["cb"] is not None:
        try:
            unreal.unregister_slate_post_tick_callback(STATE["cb"])
        except Exception:
            pass
    STATE["cb"] = None
    STATE["world"] = None


def status():
    b = _beat()
    s = "beat %s (%s) | question %s | answers %s | done %s" % (
        b["id"] if b else "-", b["name"] if b else "complete", STATE.get("q"), STATE.get("answers"),
        sorted(STATE.get("done", [])))
    unreal.log("[ECHO C2] " + s)
    return s


def pick(i):
    STATE["forced_pick"] = int(i)
    return status()


def skip():
    w = _world()
    b = _beat()
    if w is not None and b is not None:
        if b["id"] == "G02":
            for i in range(STATE.get("q", 0), len(GB.DEDUCTIONS)):
                TR._show(TR._tagged(w, "G2.String.%d" % i), True)
            STATE["q"] = len(GB.DEDUCTIONS)
            STATE["solved_t"] = 0.0
        elif b["id"] == "G03":
            STATE["news_t0"] = time.time() - GB.NEWS_SECONDS
        else:
            _complete(w, b)
    return status()
