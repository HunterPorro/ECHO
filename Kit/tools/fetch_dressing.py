"""Download the Poly Haven furniture and plants (CC0) listed in Kit/assets/dressing.json into
<project>/RawAssets/dressing and write RawAssets/dressing.lock.json. Standard library only (runs on Unreal's bundled Python).

    python fetch_dressing.py --project C:/UnrealProjects/ECHO
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch_assets import Http, _safe_join   # noqa: E402  (same retries and path checks as the scans)

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.polyhaven.com/files/"
# map role -> suffix of the Poly Haven file keys ("leaves_diff", or plain "Diffuse" on single-material models)
ROLES = {"color": ("diff", "Diffuse"), "normal": ("nor_dx", "nor_dx"), "rough": ("rough", "Rough"),
         "alpha": ("alpha", "Alpha"), "metal": ("metal", "Metal")}


def texture_groups(files):
    """{group: {role: file key}}; the unprefixed maps form the group "base"."""
    groups = {}
    for key in files:
        for role, (suffix, plain) in ROLES.items():
            if key == plain:
                groups.setdefault("base", {})[role] = key
            elif key.endswith("_" + suffix):
                groups.setdefault(key[:-len(suffix) - 1], {})[role] = key
    return dict((g, m) for g, m in groups.items() if "color" in m)


def get_file(http, entry, root, rel):
    dst = _safe_join(root, rel)
    size = entry.get("size")
    if os.path.exists(dst) and os.path.getsize(dst) == size:
        return dst
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    data = http.get(entry["url"])
    if size is not None and len(data) != size:
        raise RuntimeError("%s: got %d bytes, expected %d" % (rel, len(data), size))
    with open(dst + ".part", "wb") as fh:
        fh.write(data)
    os.replace(dst + ".part", dst)
    return dst


def main(argv=None, http=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--project", default=os.path.join(HERE, "..", ".."))
    ap.add_argument("--catalog", default=os.path.join(HERE, "..", "assets", "dressing.json"))
    args = ap.parse_args(argv)
    with open(args.catalog, "r", encoding="utf-8") as fh:
        cat = json.load(fh)
    res = cat.get("resolution", "2k")
    out = os.path.abspath(os.path.join(args.project, "RawAssets"))
    root = os.path.join(out, "dressing")
    os.makedirs(root, exist_ok=True)
    http = http or Http()
    lock = {"version": 1, "models": {}}

    def rel_of(p):
        return os.path.relpath(p, out).replace("\\", "/")

    for slot, spec in cat["models"].items():
        ident = spec["id"]
        try:
            files = http.json(API + ident)
            fbx = files["fbx"][res]["fbx"]
            entry = {"id": ident, "mesh": rel_of(get_file(http, fbx, root, "%s/%s.fbx" % (ident, ident))),
                     "groups": {}}
            for group, maps in texture_groups(files).items():
                done = {}
                for role, key in maps.items():
                    by_fmt = files[key][res]
                    fmt = next(f for f in ("png", "jpg", "exr") if f in by_fmt)
                    done[role] = rel_of(get_file(http, by_fmt[fmt], root,
                                                 "%s/%s_%s_%s.%s" % (ident, ident, group, role, fmt)))
                entry["groups"][group] = done
            lock["models"][slot] = entry
            print("[ECHO]   + model %s (%s)" % (ident, ", ".join(sorted(entry["groups"]))))
        except Exception as exc:
            print("[ECHO]   ! model %s: %s" % (ident, exc))
    for slot, spec in cat.get("skies", {}).items():          # photographed panoramas (the view from a window)
        ident, sres = spec["id"], spec.get("resolution", "8k")
        try:
            hdr = http.json(API + ident)["hdri"][sres]["hdr"]
            lock.setdefault("skies", {})[slot] = {
                "id": ident, "file": rel_of(get_file(http, hdr, root, "skies/%s_%s.hdr" % (ident, sres)))}
            print("[ECHO]   + sky %s (%s)" % (ident, sres))
        except Exception as exc:
            print("[ECHO]   ! sky %s: %s" % (ident, exc))
    with open(os.path.join(out, "dressing.lock.json"), "w", encoding="utf-8") as fh:
        json.dump(lock, fh, indent=2)
    print("[ECHO] %d set-dressing models (Poly Haven, CC0)" % len(lock["models"]))
    return 0 if lock["models"] else 2


if __name__ == "__main__":
    sys.exit(main())
