#!/usr/bin/env python3
"""Generate the two in-repo derived textures for ECHO.

These are NOT downloads — they are made here from a CC0 source
(scorched brick) or from scratch (aged paper), so they are in-repo
procedural assets, free to ship. Re-run to regenerate byte-identically
(the random seed is fixed).

    python3 _generate.py

Outputs (under this folder):
    scorched_brick/scorched_brick_diff_1k.jpg
        red_brick (Poly Haven, CC0) darkened + desaturated + soot
        blotches. Rough/normal are shared with the red_brick source
        (see Docs/ASSETS-SOURCED.md) — do not duplicate them.
    aged_paper/aged_paper_diff_1k.jpg
        cream paper with fibre noise, edge burn and stains, for the
        Lakemont Ledger pages / notes. Rough is a flat mid-grey
        (aged_paper_rough_1k.jpg, generated here too).
"""
import os
import random

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_TEX = os.path.join(HERE, "..", "PolyHaven", "Textures")


def scorched_brick():
    src = Image.open(os.path.join(REPO_TEX, "red_brick", "red_brick_diff_1k.jpg")).convert("RGB")
    # Darken + desaturate: scorch, not a new brick.
    px = src.load()
    w, h = src.size
    rnd = random.Random(1978)
    # Soot blotches: random dark radial blobs, drawn on a mask.
    mask = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(mask)
    for _ in range(26):
        x, y = rnd.randint(0, w), rnd.randint(0, h)
        r = rnd.randint(60, 220)
        d.ellipse([x - r, y - r, x + r, y + r], fill=rnd.randint(70, 150))
    mask = mask.filter(ImageFilter.GaussianBlur(40))
    dark = Image.new("RGB", (w, h), (12, 8, 6))
    out = Image.composite(dark, src, mask)
    # Global darken/desaturate via point ops.
    out = out.point(lambda v: int(v * 0.52))
    grey = out.convert("L")
    out = Image.blend(out, grey.convert("RGB"), 0.35)
    dest = os.path.join(HERE, "scorched_brick")
    os.makedirs(dest, exist_ok=True)
    out.save(os.path.join(dest, "scorched_brick_diff_1k.jpg"), quality=90)
    return out.size


def aged_paper():
    w = h = 1024
    rnd = random.Random(1989)
    base = Image.new("RGB", (w, h), (232, 220, 200))
    # Fibre noise: small random speckles, blurred.
    noise = Image.new("L", (w, h))
    noise.putdata([rnd.randint(200, 245) for _ in range(w * h)])
    noise = noise.filter(ImageFilter.GaussianBlur(1.2))
    base = Image.composite(base, Image.new("RGB", (w, h), (210, 196, 170)),
                           noise.point(lambda v: 255 - v))
    # Stains: a few soft brown blotches.
    stains = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(stains)
    for _ in range(9):
        x, y = rnd.randint(0, w), rnd.randint(0, h)
        r = rnd.randint(40, 160)
        d.ellipse([x - r, y - r, x + r, y + r], fill=rnd.randint(25, 70))
    stains = stains.filter(ImageFilter.GaussianBlur(60))
    base = Image.composite(Image.new("RGB", (w, h), (176, 148, 110)), base, stains)
    # Edge burn: darken toward the borders.
    edge = Image.new("L", (w, h), 0)
    de = ImageDraw.Draw(edge)
    de.rectangle([0, 0, w, h], outline=110, width=90)
    edge = edge.filter(ImageFilter.GaussianBlur(50))
    base = Image.composite(Image.new("RGB", (w, h), (150, 122, 88)), base, edge)
    dest = os.path.join(HERE, "aged_paper")
    os.makedirs(dest, exist_ok=True)
    base.save(os.path.join(dest, "aged_paper_diff_1k.jpg"), quality=90)
    rough = Image.new("L", (w, h), 200)
    rough.putdata([min(255, max(0, 200 + rnd.randint(-18, 18))) for _ in range(w * h)])
    rough = rough.filter(ImageFilter.GaussianBlur(1.0))
    rough.save(os.path.join(dest, "aged_paper_rough_1k.jpg"), quality=90)
    return base.size


if __name__ == "__main__":
    print("scorched_brick:", scorched_brick())
    print("aged_paper:", aged_paper())
