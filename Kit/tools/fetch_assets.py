"""Download ECHO's real-world scanned assets (all CC0) and write a lock file the Unreal build reads.

Sources (both CC0 - free for commercial use, no attribution required, credited anyway):
    Poly Haven  https://polyhaven.com   photoscanned textures, HDRI skies, scanned 3D models
    ambientCG   https://ambientcg.com   photoscanned / photogrammetry PBR materials (fallback)
    Freesound   https://freesound.org   field-recorded ambience (CC0 results only; needs a free API key
                                        in FREESOUND_API_KEY - without one the sounds are skipped)

    python Kit/tools/fetch_assets.py --project C:/UnrealProjects/ECHO          # 2k (4k for hero slots)
    python Kit/tools/fetch_assets.py --project . --resolution 1k --no-hero      # light download
    python Kit/tools/fetch_assets.py --project . --dry-run                      # resolve only, print the plan
    python Kit/tools/fetch_assets.py --project . --only surfaces,hdris          # skip the models

What it writes, all under <project>/RawAssets/ (git-ignored):
    surfaces/<slot>/*.jpg      colour, DirectX normal, roughness, AO (+ metalness when the scan has it)
    hdris/<slot>/*.hdr         equirectangular HDR sky
    models/<slot>/*.fbx        scanned mesh + textures/
    sounds/<slot>/*.ogg        looping ambience beds (Freesound HQ preview)
    assets.lock.json           what was picked for each slot, its files, license and author
    CREDITS.md                 human-readable credits (copy it next to anything you ship)

Uses only the Python standard library, so Unreal's bundled interpreter runs it too
(setup.ps1 -FetchAssets does exactly that). Re-runs skip files that are already on disk.
"""
import argparse
import hashlib
import json
import math
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CATALOG = os.path.join(HERE, "..", "assets", "catalog.json")
USER_AGENT = "ECHO-asset-fetch/1.0 (Unreal game kit; CC0 assets)"
PH_API = "https://api.polyhaven.com"
ACG_API = "https://ambientcg.com/api/v2/full_json"
FS_API = "https://freesound.org/apiv2/search/text/"
KINDS = ("surfaces", "hdris", "models", "sounds")
LOCK_NAME = "assets.lock.json"
RES_ORDER = ["1k", "2k", "4k", "8k"]

# texture role from the *trailing* token of a file name, so asset names like "metal_plate" or
# "rough_plaster" don't confuse it. Poly Haven: x_diff_2k.jpg / ambientCG: X_2K-JPG_Color.jpg
ROLE_TOKENS = {
    "diff": "diffuse", "diffuse": "diffuse", "albedo": "diffuse", "basecolor": "diffuse", "color": "diffuse",
    "col": "diffuse",
    "nor_dx": "normal_dx", "normaldx": "normal_dx", "normal_dx": "normal_dx",
    "nor_gl": "normal_gl", "normalgl": "normal_gl", "normal_gl": "normal_gl", "normal": "normal_gl", "nor": "normal_gl",
    "rough": "rough", "roughness": "rough",
    "ao": "ao", "ambientocclusion": "ao",
    "arm": "arm",
    "metal": "metal", "metalness": "metal", "metallic": "metal",
    "disp": "disp", "displacement": "disp", "height": "disp",
    "opacity": "opacity", "alpha": "opacity",
}
IMAGE_EXT = (".jpg", ".jpeg", ".png", ".exr", ".tga")
_RES_TOKEN = re.compile(r"^(\d+k)(-(jpg|png|exr))?$")


def classify(filename):
    """Map a texture file name to its PBR role (None if it isn't a texture we use)."""
    base = os.path.basename(filename).lower()
    if not base.endswith(IMAGE_EXT):
        return None
    toks = [t for t in re.split(r"[_.\-]", os.path.splitext(base)[0]) if t]
    while toks and (_RES_TOKEN.match(toks[-1]) or toks[-1] in ("jpg", "png", "exr")):
        toks.pop()
    if toks and toks[-1].endswith("k") and toks[-1][:-1].isdigit():
        toks.pop()
    for n in (2, 1):   # two-token roles first: nor_gl, nor_dx
        if len(toks) >= n:
            key = "_".join(toks[-n:])
            if key in ROLE_TOKENS:
                return ROLE_TOKENS[key]
    return None


def material_group(filename):
    """Poly Haven model textures are '<material>_<role>_<res>.jpg': return '<material>'."""
    toks = [t for t in re.split(r"[_.\-]", os.path.splitext(os.path.basename(filename).lower())[0]) if t]
    while toks and (_RES_TOKEN.match(toks[-1]) or (toks[-1].endswith("k") and toks[-1][:-1].isdigit())):
        toks.pop()
    for n in (2, 1):
        if len(toks) > n and "_".join(toks[-n:]) in ROLE_TOKENS:
            toks = toks[:-n]
            break
    return "_".join(toks)


# --------------------------------------------------------------------------- http
class Http:
    """Tiny GET helper with retries and a JSON cache. Tests swap `get` for a fixture reader."""

    def __init__(self, retries=3, timeout=60, verbose=True):
        self.retries, self.timeout, self.verbose = retries, timeout, verbose
        self._json = {}

    def get(self, url):
        last = None
        for attempt in range(self.retries):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
                with urllib.request.urlopen(req, timeout=self.timeout) as r:
                    return r.read()
            except Exception as exc:   # network blips: back off and retry
                last = exc
                time.sleep(1.5 * (attempt + 1))
        raise RuntimeError("GET %s failed: %s" % (url, last))

    def json(self, url):
        if url not in self._json:
            self._json[url] = json.loads(self.get(url).decode("utf-8"))
        return self._json[url]


# --------------------------------------------------------------------------- scoring
def _tokens(*parts):
    out = set()
    for p in parts:
        if isinstance(p, (list, tuple, set)):
            for q in p:
                out |= _tokens(q)
        elif p:
            out |= set(t for t in re.split(r"[^a-z0-9]+", str(p).lower()) if t)
    return out


def score_candidate(slot, ident, name, tags, cats, downloads=0):
    """Higher is better; <= 0 means 'no keyword matched'."""
    idn = _tokens(ident, name)
    tg = _tokens(tags)
    ct = _tokens(cats)
    kw_hits = 0.0
    for k in slot.get("keywords", []):
        kt = _tokens(k)
        if kt and kt <= idn:
            kw_hits += 3.0
        elif kt and kt <= (tg | ct):
            kw_hits += 2.0
    if kw_hits <= 0:
        return 0.0
    # "require": the asset's own id / name must contain one of these words, so a loose tag match
    # can't put a carved elephant where a pallet belongs (the slot stays procedural instead)
    req = _tokens(slot.get("require", []))
    if req and not (req & idn):
        return 0.0
    s = kw_hits
    for c in slot.get("categories", []):
        if _tokens(c) <= ct:
            s += 1.5
    for a in slot.get("avoid", []):
        at = _tokens(a)
        if at and at <= (idn | tg | ct):
            s -= 4.0
    s += 0.4 * math.log10(1.0 + float(downloads or 0))
    return s


def pick_res(available, wanted):
    """Closest resolution <= wanted, else the smallest available above it."""
    avail = [r for r in RES_ORDER if r in available]
    if not avail:
        avail = sorted(available)
        return avail[0] if avail else None
    lower = [r for r in avail if RES_ORDER.index(r) <= RES_ORDER.index(wanted)]
    return lower[-1] if lower else avail[0]


# --------------------------------------------------------------------------- Poly Haven
PH_TYPES = {"surfaces": "textures", "hdris": "hdris", "models": "models"}
PH_MAP_KEYS = {   # files.json keys per role, case-insensitive, first match wins
    "diffuse": ["diffuse", "diff", "albedo", "col"],
    "normal_dx": ["nor_dx"],
    "normal_gl": ["nor_gl"],
    "rough": ["rough", "roughness"],
    "ao": ["ao"],
    "metal": ["metal", "metalness"],
}


def ph_candidates(http, kind):
    return http.json("%s/assets?t=%s" % (PH_API, PH_TYPES[kind]))


def ph_rank(http, kind, slot, used):
    listing = ph_candidates(http, kind)
    pin = slot.get("pin_polyhaven") or slot.get("pin")
    ranked = []
    for ident, meta in listing.items():
        if ident in used:
            continue
        s = score_candidate(slot, ident, meta.get("name", ""), meta.get("tags", []), meta.get("categories", []),
                            meta.get("download_count", 0))
        if pin and ident == pin:
            s += 1000.0
        if s > 0:
            ranked.append((s, ident, meta))
    ranked.sort(key=lambda t: (-t[0], t[1]))
    return ranked


def _ph_file(entry, res, exts):
    """entry = files[key] -> {res: {ext: {url, size, md5}}}"""
    if not isinstance(entry, dict):
        return None
    r = pick_res(entry.keys(), res)
    if not r:
        return None
    for e in exts:
        f = entry[r].get(e)
        if isinstance(f, dict) and f.get("url"):
            return f
    return None


def ph_plan(http, kind, ident, meta, res):
    files = http.json("%s/files/%s" % (PH_API, ident))
    low = dict((k.lower(), v) for k, v in files.items())
    plan = {"source": "polyhaven", "id": ident, "name": meta.get("name", ident),
            "url": "https://polyhaven.com/a/" + ident, "license": "CC0 1.0",
            "authors": sorted((meta.get("authors") or {}).keys()), "downloads": []}
    if kind == "surfaces":
        for role, keys in PH_MAP_KEYS.items():
            for k in keys:
                f = _ph_file(low.get(k), res, ("jpg", "png"))
                if f:
                    plan["downloads"].append({"role": role, "url": f["url"], "md5": f.get("md5"),
                                              "path": os.path.basename(urllib.parse.urlparse(f["url"]).path)})
                    break
        roles = set(d["role"] for d in plan["downloads"])
        if "normal_dx" in roles:
            plan["downloads"] = [d for d in plan["downloads"] if d["role"] != "normal_gl"]
        if "diffuse" not in roles:
            return None
    elif kind == "hdris":
        f = _ph_file(low.get("hdri"), res, ("hdr", "exr"))
        if not f:
            return None
        plan["downloads"].append({"role": "hdr", "url": f["url"], "md5": f.get("md5"),
                                  "path": os.path.basename(urllib.parse.urlparse(f["url"]).path)})
    else:   # models: the FBX plus every texture it references
        f = _ph_file(low.get("fbx"), res, ("fbx",))
        if not f:
            return None
        plan["downloads"].append({"role": "mesh", "url": f["url"], "md5": f.get("md5"),
                                  "path": os.path.basename(urllib.parse.urlparse(f["url"]).path)})
        for rel, inc in sorted((f.get("include") or {}).items()):
            role = classify(rel)
            if role is None or not inc.get("url"):
                continue
            plan["downloads"].append({"role": role, "url": inc["url"], "md5": inc.get("md5"), "path": rel,
                                      "group": material_group(rel)})
    return plan


# --------------------------------------------------------------------------- ambientCG (surfaces only)
def acg_rank(http, slot, used):
    q = slot.get("ambientcg_q") or " ".join(slot.get("keywords", [])[:2])
    url = "%s?%s" % (ACG_API, urllib.parse.urlencode({"type": "Material", "q": q, "sort": "Popular", "limit": 30,
                                                       "include": "tagData,downloadData"}))
    data = http.json(url)
    ranked = []
    for i, a in enumerate(data.get("foundAssets", [])):
        ident = a.get("assetId")
        if not ident or ident in used:
            continue
        s = score_candidate(slot, ident, a.get("displayName", ""), a.get("tags", []), [a.get("displayCategory", "")],
                            a.get("downloadCount", 0))
        if slot.get("pin_ambientcg") == ident:
            s += 1000.0
        if s > 0:
            ranked.append((s - 0.01 * i, ident, a))
    ranked.sort(key=lambda t: (-t[0], t[1]))
    return ranked


def acg_plan(asset, res):
    want = res.upper() + "-JPG"
    zips = []
    for folder in (asset.get("downloadFolders") or {}).values():
        cats = folder.get("downloadFiletypeCategories") or {}
        for d in (cats.get("zip") or {}).get("downloads", []):
            zips.append(d)
    pick = None
    for d in zips:
        if d.get("attribute", "").upper() == want:
            pick = d
    if pick is None:
        jpg = [d for d in zips if d.get("attribute", "").upper().endswith("-JPG")]
        jpg.sort(key=lambda d: RES_ORDER.index(d["attribute"].split("-")[0].lower())
                 if d["attribute"].split("-")[0].lower() in RES_ORDER else 99)
        below = [d for d in jpg if d["attribute"].split("-")[0].lower() in RES_ORDER and
                 RES_ORDER.index(d["attribute"].split("-")[0].lower()) <= RES_ORDER.index(res)]
        pick = (below[-1] if below else (jpg[0] if jpg else None))
    if pick is None:
        return None
    ident = asset["assetId"]
    return {"source": "ambientcg", "id": ident, "name": asset.get("displayName", ident),
            "url": "https://ambientcg.com/view?id=" + ident, "license": "CC0 1.0",
            "authors": ["ambientCG (Lennart Demes)"],
            "downloads": [{"role": "zip", "url": pick["downloadLink"], "path": pick.get("fileName", ident + ".zip")}]}


# --------------------------------------------------------------------------- Freesound (sounds, CC0 only)
def fs_rank(http, slot, used, key):
    lo, hi = slot.get("duration", [5, 600])
    params = {"query": slot.get("query") or " ".join(slot.get("keywords", [])),
              "filter": 'license:"Creative Commons 0" duration:[%s TO %s]' % (lo, hi),
              "sort": "rating_desc", "page_size": 30, "token": key,
              "fields": "id,name,username,license,previews,url,duration,tags,avg_rating,num_downloads"}
    data = http.json(FS_API + "?" + urllib.parse.urlencode(params))
    ranked = []
    for r in data.get("results", []):
        ident = str(r.get("id"))
        if ident in used or "zero" not in str(r.get("license", "")).lower() and "cc0" not in str(r.get("license", "")).lower():
            continue
        s = score_candidate(slot, ident, r.get("name", ""), r.get("tags", []), [], r.get("num_downloads", 0))
        s += 0.5 * float(r.get("avg_rating") or 0)
        if s > 0:
            ranked.append((s, ident, r))
    ranked.sort(key=lambda t: (-t[0], t[1]))
    return ranked


def fs_plan(r):
    prev = r.get("previews") or {}
    url = prev.get("preview-hq-ogg") or prev.get("preview-lq-ogg")
    if not url:
        return None
    ident = str(r["id"])
    return {"source": "freesound", "id": ident, "name": r.get("name", ident), "url": r.get("url") or
            "https://freesound.org/s/%s/" % ident, "license": "CC0 1.0", "authors": [r.get("username", "-")],
            "downloads": [{"role": "audio", "url": url, "path": "fs_%s.ogg" % ident}]}


# --------------------------------------------------------------------------- resolve + download
def resolve(http, catalog, kinds, res_default, res_hero, log=print, freesound_key=None):
    used = set()
    plan = {}
    for kind in kinds:
        plan[kind] = {}
        if kind == "sounds":
            if not freesound_key:
                if catalog.get("sounds"):
                    log("  - sounds skipped: set FREESOUND_API_KEY (free at https://freesound.org/apiv2/apply)")
                continue
            for slot_name, slot in catalog.get("sounds", {}).items():
                got = None
                try:
                    for s, ident, r in fs_rank(http, slot, used, freesound_key)[:3]:
                        got = fs_plan(r)
                        if got:
                            got["score"] = round(s, 2)
                            break
                except Exception as exc:
                    log("  ! sounds %s: %s" % (slot_name, exc))
                if not got:
                    log("  - %-9s %-22s no match" % (kind, slot_name))
                    continue
                used.add(got["id"])
                got.update({"resolution": "hq", "slot": slot_name})
                plan[kind][slot_name] = got
                log("  + %-9s %-22s freesound:%s %s" % (kind, slot_name, got["id"], got["name"][:40]))
            continue
        for slot_name, slot in catalog.get(kind, {}).items():
            res = res_hero if slot.get("hero") and res_hero else res_default
            got = None
            sources = ["polyhaven", "ambientcg"] if kind == "surfaces" else ["polyhaven"]
            if slot.get("prefer") == "ambientcg":
                sources.reverse()
            for src in sources:
                try:
                    if src == "polyhaven":
                        for s, ident, meta in ph_rank(http, kind, slot, used)[:4]:
                            got = ph_plan(http, kind, ident, meta, res)
                            if got:
                                got["score"] = round(s, 2)
                                break
                    else:
                        for s, ident, asset in acg_rank(http, slot, used)[:4]:
                            got = acg_plan(asset, res)
                            if got:
                                got["score"] = round(s, 2)
                                break
                except Exception as exc:
                    log("  ! %s %s via %s: %s" % (kind, slot_name, src, exc))
                    got = None
                if got:
                    break
            if not got:
                log("  - %-9s %-22s no match (left procedural)" % (kind, slot_name))
                continue
            used.add(got["id"])
            got["resolution"] = res
            got["slot"] = slot_name
            plan[kind][slot_name] = got
            log("  + %-9s %-22s %s:%s (%s, score %.1f)" % (kind, slot_name, got["source"], got["id"], res,
                                                         got.get("score", 0)))
    return plan


def _safe_join(root, rel):
    p = os.path.normpath(os.path.join(root, rel))
    if not (p == root or p.startswith(os.path.normpath(root) + os.sep)):
        raise ValueError("unsafe path in download: %r" % rel)
    return p


def _md5(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download(http, plan, out_dir, log=print):
    """Fetch every planned file; returns the lock dict (paths relative to out_dir)."""
    lock = {"version": 1, "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "surfaces": {},
            "hdris": {}, "models": {}, "sounds": {}}
    for kind, slots in plan.items():
        for slot_name, item in slots.items():
            root = os.path.join(out_dir, kind, slot_name)
            os.makedirs(root, exist_ok=True)
            files, groups = {}, {}
            ok = True
            for d in item["downloads"]:
                dst = _safe_join(root, d["path"])
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                fresh = not os.path.exists(dst) or (d.get("md5") and _md5(dst) != d["md5"])
                if fresh:
                    try:
                        data = http.get(d["url"])
                    except Exception as exc:
                        log("  ! %s/%s: %s" % (slot_name, d["path"], exc))
                        ok = d["role"] not in ("diffuse", "hdr", "mesh", "zip", "audio")
                        continue
                    with open(dst, "wb") as fh:
                        fh.write(data)
                if d["role"] == "zip":
                    with zipfile.ZipFile(dst) as z:
                        for info in z.infolist():
                            role = classify(info.filename)
                            if role is None or role in ("disp", "opacity") and kind == "surfaces":
                                continue
                            tgt = _safe_join(root, os.path.basename(info.filename))
                            if not os.path.exists(tgt):
                                with z.open(info) as src, open(tgt, "wb") as fh:
                                    fh.write(src.read())
                            files.setdefault(role, os.path.relpath(tgt, out_dir).replace("\\", "/"))
                    continue
                rel = os.path.relpath(dst, out_dir).replace("\\", "/")
                if d.get("group"):
                    groups.setdefault(d["group"], {})[d["role"]] = rel
                else:
                    files[d["role"]] = rel
            if not ok or (kind == "surfaces" and "diffuse" not in files) or \
                    (kind == "hdris" and "hdr" not in files) or (kind == "models" and "mesh" not in files) or \
                    (kind == "sounds" and "audio" not in files):
                log("  ! %s %s incomplete - skipped" % (kind, slot_name))
                continue
            if "normal_dx" in files:
                files.pop("normal_gl", None)
            entry = dict((k, item[k]) for k in ("source", "id", "name", "url", "license", "authors", "resolution"))
            entry["files"] = files
            if groups:
                entry["material_groups"] = groups
            lock[kind][slot_name] = entry
    return lock


def write_credits(lock, path):
    lines = ["# ECHO - third-party asset credits", "",
             "Every asset below is **CC0 1.0** (public domain): free for commercial use, no attribution",
             "required. They are credited anyway. Generated by Kit/tools/fetch_assets.py on %s." % lock.get("generated", ""),
             "", "| Use | Asset | Source | Author(s) | License |", "|---|---|---|---|---|"]
    names = {"polyhaven": "Poly Haven", "ambientcg": "ambientCG", "freesound": "Freesound"}
    for kind in KINDS:
        for slot, e in sorted(lock.get(kind, {}).items()):
            lines.append("| %s: %s | %s | [%s](%s) | %s | %s |" % (
                kind[:-1], slot, e["name"].replace("|", "/"), names.get(e["source"], e["source"]), e["url"],
                ", ".join(e.get("authors") or ["-"]), e["license"]))
    lines += ["", "Licenses: https://polyhaven.com/license, https://docs.ambientcg.com/license/ and",
              "https://creativecommons.org/publicdomain/zero/1.0/ (Freesound CC0)", ""]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))


def main(argv=None, http=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--project", default=os.path.join(HERE, "..", ".."), help="Unreal project folder (has ECHO.uproject)")
    ap.add_argument("--catalog", default=DEFAULT_CATALOG)
    ap.add_argument("--out", default=None, help="download folder (default <project>/RawAssets)")
    ap.add_argument("--resolution", default=None, choices=RES_ORDER, help="texture/HDRI resolution (default: catalog)")
    ap.add_argument("--no-hero", action="store_true", help="don't bump hero slots to the catalog's hero_resolution")
    ap.add_argument("--only", default=",".join(KINDS))
    ap.add_argument("--freesound-key", default=os.environ.get("FREESOUND_API_KEY", ""),
                    help="Freesound API key for the ambience (default: FREESOUND_API_KEY)")
    ap.add_argument("--dry-run", action="store_true", help="resolve and print, download nothing")
    args = ap.parse_args(argv)

    with open(args.catalog, "r", encoding="utf-8") as fh:
        catalog = json.load(fh)
    out_dir = os.path.abspath(args.out or os.path.join(args.project, "RawAssets"))
    res = args.resolution or catalog.get("resolution", "2k")
    hero = None if args.no_hero else catalog.get("hero_resolution")
    if hero and RES_ORDER.index(hero) < RES_ORDER.index(res):
        hero = res
    kinds = [k.strip() for k in args.only.split(",") if k.strip() in KINDS]
    http = http or Http()
    print("[ECHO] resolving %s (%s, hero %s) -> %s" % (",".join(kinds), res, hero or res, out_dir))
    plan = resolve(http, catalog, kinds, res, hero, freesound_key=args.freesound_key or None)
    n = sum(len(v) for v in plan.values())
    if args.dry_run:
        print(json.dumps(dict((k, dict((s, {"source": e["source"], "id": e["id"], "files": len(e["downloads"])})
                                       for s, e in v.items())) for k, v in plan.items()), indent=2))
        return 0
    os.makedirs(out_dir, exist_ok=True)
    print("[ECHO] downloading %d assets" % n)
    lock = download(http, plan, out_dir)
    # keep slots resolved earlier that this run didn't touch (e.g. --only hdris)
    lock_path = os.path.join(out_dir, LOCK_NAME)
    if os.path.exists(lock_path):
        try:
            with open(lock_path, "r", encoding="utf-8") as fh:
                old = json.load(fh)
            for kind in KINDS:
                if kind not in kinds or (kind == "sounds" and not args.freesound_key):
                    lock[kind] = old.get(kind, {})
        except Exception:
            pass
    with open(lock_path, "w", encoding="utf-8") as fh:
        json.dump(lock, fh, indent=2)
    write_credits(lock, os.path.join(out_dir, "CREDITS.md"))
    got = sum(len(lock.get(k, {})) for k in KINDS)
    print("[ECHO] %d assets ready. Lock: %s" % (got, lock_path))
    print("[ECHO] next: setup.ps1 -SkipTemplate -Stages real   (imports them and upgrades every level)")
    return 0 if got else 2


if __name__ == "__main__":
    sys.exit(main())
