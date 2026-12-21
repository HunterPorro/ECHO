"""Chapter 1 materials: MIC1_* instances for the Rivers lake house (no new graphs).

All are instances of the masters the gala stage already builds (M_ECHO_Surface, M_ECHO_Emissive,
M_ECHO_Glass, M_ECHO_CarPaint, M_ECHO_SkyDome). Colours are linear and art-directed for a cold,
storm-lit modern house: pale plaster and polished concrete that read blue-grey by moonlight, walnut
and brass that turn warm only where a practical lands. The real-asset stage (catalog.json) replaces
the big surfaces with CC0 scans and keeps these values as its tint and roughness reference.
"""
import unreal

from . import materials as M
from . import settings as S
from .util import log, warn

MATS = {}


def _p(name, base, rough, metal=0.0, spec=0.5, vein=None, vstr=0.0, vscale=0.004, rvar=0.0, **extra):
    s = M.load_master("M_ECHO_Surface")
    mi = M._surf(s, name, base, rough, metal, spec, vein, vstr, vscale, rvar, **extra)
    MATS[name] = mi
    return mi


def _e(name, color, strength, flicker=0.0, speed=9.0):
    mi = M._mi(name, M.load_master("M_ECHO_Emissive"),
               {"Strength": strength, "FlickerAmount": flicker, "FlickerSpeed": speed}, {"Color": color})
    MATS[name] = mi
    return mi


def _g(name, tint, opacity, edge, rough):
    mi = M._mi(name, M.load_master("M_ECHO_Glass"), {"Opacity": opacity, "EdgeOpacity": edge, "Roughness": rough},
               {"Tint": tint})
    MATS[name] = mi
    return mi


def build_all():
    if M.load_master("M_ECHO_Surface") is None:
        warn("M_ECHO_Surface not on disk yet - chapter 1 instances will be re-parented on the next build")
    # --- architecture
    _p("MIC1_Concrete_Polished", (0.16, 0.16, 0.165), 0.16, spec=0.55, vein=(0.11, 0.11, 0.115), vstr=0.35,
       vscale=0.006, rvar=0.08)
    _p("MIC1_Plaster_White", (0.62, 0.61, 0.59), 0.85, vein=(0.55, 0.54, 0.52), vstr=0.15, vscale=0.01)
    _p("MIC1_Plaster_Ceiling", (0.5, 0.5, 0.49), 0.9)
    _p("MIC1_Walnut", (0.045, 0.024, 0.013), 0.4, vein=(0.015, 0.008, 0.005), vstr=0.8, vscale=0.05,
       axis=(0.08, 1, 1))
    _p("MIC1_Oak_Floor", (0.16, 0.10, 0.06), 0.35, vein=(0.08, 0.05, 0.03), vstr=0.6, vscale=0.04,
       axis=(0.06, 1, 1), tile=120.0, grout=0.4, grout_w=0.003, tile_var=0.25, grout_col=(0.04, 0.025, 0.015))
    _p("MIC1_Marble_Island", (0.7, 0.69, 0.66), 0.1, spec=0.6, vein=(0.25, 0.25, 0.26), vstr=0.9, vscale=0.012)
    _p("MIC1_Steel_Black", (0.02, 0.02, 0.022), 0.35, metal=1.0)
    _p("MIC1_Brass", (0.85, 0.62, 0.3), 0.28, metal=1.0, rvar=0.08, vscale=0.4)
    _p("MIC1_Stone_Terrace", (0.11, 0.105, 0.1), 0.35, vein=(0.06, 0.06, 0.06), vstr=0.4, vscale=0.01,
       tile=90.0, grout=0.8, tile_var=0.2, rvar=0.25)
    _p("MIC1_Stone_Plinth", (0.07, 0.068, 0.066), 0.55, vein=(0.04, 0.04, 0.04), vstr=0.3, vscale=0.01)
    _p("MIC1_Asphalt_Drive", (0.025, 0.025, 0.027), 0.22, vein=(0.01, 0.01, 0.011), vstr=0.5, vscale=0.02,
       rvar=0.35)
    _p("MIC1_Grass_Wet", (0.012, 0.022, 0.012), 0.7, vein=(0.006, 0.012, 0.006), vstr=0.6, vscale=0.05)
    _p("MIC1_Water_Lake", (0.004, 0.006, 0.008), 0.03, spec=0.8, vein=(0.002, 0.003, 0.004), vstr=0.4,
       vscale=0.002, rvar=0.06)
    _p("MIC1_Wood_Deck", (0.07, 0.045, 0.03), 0.5, vein=(0.03, 0.02, 0.012), vstr=0.6, vscale=0.05,
       axis=(1, 0.06, 1), tile=30.0, grout=0.7, grout_w=0.02, grout_col=(0.01, 0.008, 0.006))
    # --- furnishings
    _p("MIC1_Fabric_Sofa", (0.12, 0.11, 0.1), 0.8, spec=0.3, sheen=0.4, sheen_col=(0.35, 0.33, 0.3))
    _p("MIC1_Fabric_Bedding", (0.55, 0.54, 0.52), 0.85, sheen=0.3, sheen_col=(0.8, 0.8, 0.78))
    _p("MIC1_Rug", (0.06, 0.055, 0.05), 0.95, spec=0.25, sheen=0.5, sheen_col=(0.2, 0.18, 0.16))
    _p("MIC1_Leather_Dark", (0.025, 0.015, 0.01), 0.45, spec=0.45, sheen=0.15)
    _p("MIC1_Shoe_Red", (0.11, 0.008, 0.02), 0.28, spec=0.5)                        # her patent heel (C08)
    _p("MIC1_Art_Canvas", (0.25, 0.08, 0.06), 0.8, vein=(0.02, 0.03, 0.06), vstr=0.8, vscale=0.02)
    _p("MIC1_Ceramic_White", (0.75, 0.74, 0.72), 0.12, spec=0.6)
    _p("MIC1_Leaf", (0.015, 0.05, 0.02), 0.45, sheen=0.2, sheen_col=(0.1, 0.2, 0.1))
    _p("MIC1_Pill_Bottle", (0.35, 0.12, 0.02), 0.2, spec=0.7)
    _p("MIC1_Cloth_Robber", (0.018, 0.018, 0.02), 0.85, spec=0.3, sheen=0.2, sheen_col=(0.08, 0.08, 0.09))
    _p("MIC1_Cloth_Robber2", (0.03, 0.028, 0.025), 0.8, spec=0.3, sheen=0.2, sheen_col=(0.1, 0.09, 0.08))
    _p("MIC1_Shard", (0.4, 0.45, 0.47), 0.05, spec=1.0)
    # --- the limo
    paint = M.load_master("M_ECHO_CarPaint")
    if paint is not None:
        mi = M._mi("MIC1_Limo_Paint", paint, {"Roughness": 0.12, "Metallic": 0.7, "SpecularBoost": 0.6,
                                              "FlakeMetallic": 0.1}, {"BaseColor": (0.004, 0.004, 0.005),
                                                                      "FlipColor": (0.02, 0.02, 0.025)})
        MATS["MIC1_Limo_Paint"] = mi
    else:
        _p("MIC1_Limo_Paint", (0.004, 0.004, 0.005), 0.12, metal=0.7, spec=0.8)
    _p("MIC1_Tire", (0.008, 0.008, 0.008), 0.9)
    _p("MIC1_Chrome", (0.9, 0.9, 0.92), 0.06, metal=1.0)
    _g("MIC1_Glass_Clear", (0.62, 0.7, 0.74), 0.06, 0.45, 0.02)
    _g("MIC1_Glass_Car", (0.05, 0.06, 0.07), 0.7, 0.92, 0.03)
    # --- light sources (nits)
    _e("MIC1_E_Pendant", (1.0, 0.72, 0.45), S.E_CH1_PRACTICAL)
    _e("MIC1_E_Strip", (1.0, 0.78, 0.55), S.E_CH1_PRACTICAL * 0.5)
    _e("MIC1_E_Sconce", (1.0, 0.66, 0.38), S.E_CH1_PRACTICAL * 0.8)
    _e("MIC1_E_Fire", (1.0, 0.38, 0.08), S.E_CH1_FIRE, flicker=0.22, speed=7.0)
    _e("MIC1_E_FireCore", (1.0, 0.7, 0.35), S.E_CH1_FIRE * 1.6, flicker=0.3, speed=11.0)
    _e("MIC1_E_Headlight", (0.85, 0.92, 1.0), 220.0)
    _e("MIC1_E_Taillight", (1.0, 0.03, 0.02), 60.0)
    _e("MIC1_E_Bollard", (1.0, 0.75, 0.5), 30.0)
    _e("MIC1_E_City", (1.0, 0.72, 0.45), 18.0, flicker=0.05, speed=0.7)
    _e("MIC1_E_Flashlight", (0.9, 0.95, 1.0), 400.0)
    _e("MIC1_E_TV_Standby", (1.0, 0.05, 0.02), 25.0)
    # --- sky: the storm over the lake (gala sky master: horizon -> zenith)
    sky = M.load_master("M_ECHO_SkyDome")
    if sky is not None:
        MATS["MIC1_SkyDome"] = M._mi("MIC1_SkyDome", sky, {"Strength": S.CH1_SKY_STRENGTH},
                                     {"Horizon": S.CH1_SKY_HORIZON, "Zenith": S.CH1_SKY_ZENITH})
    else:
        warn("sky master missing - flat storm sky")
        _e("MIC1_SkyDome", S.CH1_SKY_HORIZON, S.CH1_SKY_STRENGTH)
    log("chapter 1 materials ready: %d instances" % len(MATS))
    return MATS


def get(name):
    if name in MATS and MATS[name] is not None:
        return MATS[name]
    path = S.MAT_DIR + "/" + name
    if unreal.EditorAssetLibrary.does_asset_exist(path):
        MATS[name] = unreal.EditorAssetLibrary.load_asset(path)
        return MATS[name]
    return M.get(name)
