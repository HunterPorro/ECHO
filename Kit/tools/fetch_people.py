"""Download the Microsoft Rocketbox cast (MIT) listed in Kit/assets/people.json into <project>/RawAssets/people
and write RawAssets/people.lock.json. Standard library only (runs on Unreal's bundled Python).

    python fetch_people.py --project C:/UnrealProjects/ECHO
"""
import argparse
import json
import os
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch_assets import Http, _safe_join   # noqa: E402  (same retries and path checks as the scans)

HERE = os.path.dirname(os.path.abspath(__file__))
TEXTURE_ROLES = ("body_color", "body_normal", "body_specular", "head_color", "head_normal", "head_specular",
                 "opacity_color")


def raw_url(cat, path):
    return "https://raw.githubusercontent.com/%s/%s/%s" % (cat["repo"], cat["commit"], urllib.parse.quote(path))


def get_file(http, cat, path, root, rel, size=None):
    dst = _safe_join(root, rel)
    if os.path.exists(dst) and (size is None or os.path.getsize(dst) == size):
        return dst
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    data = http.get(raw_url(cat, path))
    if size is not None and len(data) != size:
        raise RuntimeError("%s: got %d bytes, expected %d" % (path, len(data), size))
    with open(dst + ".part", "wb") as fh:
        fh.write(data)
    os.replace(dst + ".part", dst)
    return dst


def main(argv=None, http=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--project", default=os.path.join(HERE, "..", ".."))
    ap.add_argument("--catalog", default=os.path.join(HERE, "..", "assets", "people.json"))
    args = ap.parse_args(argv)
    with open(args.catalog, "r", encoding="utf-8") as fh:
        cat = json.load(fh)
    out = os.path.abspath(os.path.join(args.project, "RawAssets"))
    root = os.path.join(out, "people")
    os.makedirs(root, exist_ok=True)
    http = http or Http()
    tree = http.json("https://api.github.com/repos/%s/git/trees/%s?recursive=1" % (cat["repo"], cat["commit"]))
    sizes = dict((e["path"], e.get("size")) for e in tree.get("tree", []) if e.get("type") == "blob")
    lock = {"version": 1, "commit": cat["commit"], "avatars": {}, "animations": {"male": [], "female": []}}

    def rel_of(p):
        return os.path.relpath(p, out).replace("\\", "/")

    get_file(http, cat, "LICENSE.md", root, "LICENSE-Rocketbox.md", sizes.get("LICENSE.md"))
    for name, a in cat["avatars"].items():
        try:
            fbx = "%s/Export/%s.fbx" % (a["path"], name)
            entry = {"female": a["female"], "roles": a["roles"], "textures": {},
                     "mesh": rel_of(get_file(http, cat, fbx, root, "%s/%s.fbx" % (name, name), sizes.get(fbx)))}
            prefix = a["path"] + "/Textures/"
            for path in sorted(sizes):
                if not path.startswith(prefix):
                    continue
                base = os.path.basename(path)
                role = next((r for r in TEXTURE_ROLES if base.lower().endswith("_" + r + ".tga")), None)
                if role:
                    entry["textures"][role] = rel_of(get_file(http, cat, path, root, "%s/%s" % (name, base),
                                                              sizes[path]))
            if "body_color" not in entry["textures"]:
                raise RuntimeError("no body colour texture")
            lock["avatars"][name] = entry
            print("[ECHO]   + avatar %s" % name)
        except Exception as exc:
            print("[ECHO]   ! avatar %s: %s" % (name, exc))
    for gender in ("male", "female"):
        for anim in cat["animations"][gender]:
            path = "%s/%s.max.fbx" % (cat["animations"]["dir"], anim)
            try:
                lock["animations"][gender].append(
                    rel_of(get_file(http, cat, path, root, "anims/%s.fbx" % anim, sizes.get(path))))
            except Exception as exc:
                print("[ECHO]   ! animation %s: %s" % (anim, exc))
    for kind in ("walks", "runs"):
        clips = cat.get(kind) or {}
        lock[kind] = {}
        for gender in ("male", "female"):
            if not clips.get(gender):
                continue
            path = "%s/%s.max.fbx" % (clips["dir"], clips[gender])
            try:
                lock[kind][gender] = rel_of(get_file(http, cat, path, root, "%s/%s.fbx" % (kind, clips[gender]),
                                                     sizes.get(path)))
            except Exception as exc:
                print("[ECHO]   ! %s %s: %s" % (kind, clips[gender], exc))
    with open(os.path.join(out, "people.lock.json"), "w", encoding="utf-8") as fh:
        json.dump(lock, fh, indent=2)
    print("[ECHO] %d avatars, %d animations (Microsoft Rocketbox, MIT)" % (
        len(lock["avatars"]), sum(len(v) for v in lock["animations"].values())))
    return 0 if lock["avatars"] else 2


if __name__ == "__main__":
    sys.exit(main())
