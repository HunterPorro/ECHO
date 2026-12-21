"""Runs automatically when the ECHO editor starts (Unreal executes Content/Python/init_unreal.py).
Arms the Play-In-Editor directors: the Prologue (echo_kit/prologue_runtime.py, L_Prologue_Gala), Trial 1
(echo_kit/trial1_runtime.py, L_Trial1_Riverside2008), Chapter 1 (echo_kit/ch1_runtime.py, L_Ch1_LakeHouse) and
Chapter 2 (echo_kit/ch2f_runtime.py, L_Ch2_Funeral, then echo_kit/ch2_runtime.py, L_Ch2_Garage).
Each only acts while you Play-In-Editor on its own map, so the ripple map is untouched.
Turn them off with settings.P_/T1_/CH1_/CH2_DIRECTOR_AUTOSTART = False
(or env ECHO_P_DIRECTOR=0 / ECHO_T1_DIRECTOR=0 / ECHO_CH1_DIRECTOR=0 / ECHO_CH2_DIRECTOR=0)."""
import os

try:
    import unreal
    if not unreal.SystemLibrary.is_unattended():
        from echo_kit import settings as _S
        if os.environ.get("ECHO_P_DIRECTOR", "1") != "0" and getattr(_S, "P_DIRECTOR_AUTOSTART", False):
            from echo_kit import prologue_runtime as _DP
            _DP.start()
        if os.environ.get("ECHO_T1_DIRECTOR", "1") != "0" and getattr(_S, "T1_DIRECTOR_AUTOSTART", False):
            from echo_kit import trial1_runtime as _D
            _D.start()
        if os.environ.get("ECHO_CH1_DIRECTOR", "1") != "0" and getattr(_S, "CH1_DIRECTOR_AUTOSTART", False):
            from echo_kit import ch1_runtime as _D1
            _D1.start()
        if os.environ.get("ECHO_CH2_DIRECTOR", "1") != "0" and getattr(_S, "CH2_DIRECTOR_AUTOSTART", False):
            from echo_kit import ch2_runtime as _D2
            _D2.start()
        if os.environ.get("ECHO_CH2F_DIRECTOR", "1") != "0" and getattr(_S, "CH2F_DIRECTOR_AUTOSTART", False):
            from echo_kit import ch2f_runtime as _D2F
            _D2F.start()
except Exception as _exc:     # never block the editor from starting
    try:
        unreal.log_warning("[ECHO] init_unreal: director not armed (%s)" % _exc)
    except Exception:
        pass
