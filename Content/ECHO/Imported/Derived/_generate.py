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




def _streaks(base_rgb, streak_rgb, n, seed, horizontal=True, alpha_range=(18, 60), width_range=(1, 3)):
    """Horizontal (or vertical) brushed streaks over a base colour."""
    import random
    from PIL import Image, ImageDraw, ImageFilter
    w = h = 1024
    rnd = random.Random(seed)
    out = Image.new("RGB", (w, h), base_rgb)
    layer = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(layer)
    for _ in range(n):
        a = rnd.randint(*alpha_range)
        if horizontal:
            y = rnd.randint(0, h); x0 = rnd.randint(-200, w); x1 = x0 + rnd.randint(200, 1200)
            d.line([x0, y, x1, y], fill=a, width=rnd.randint(*width_range))
        else:
            x = rnd.randint(0, w); y0 = rnd.randint(-200, h); y1 = y0 + rnd.randint(200, 1200)
            d.line([x, y0, x, y1], fill=a, width=rnd.randint(*width_range))
    layer = layer.filter(ImageFilter.GaussianBlur(1.0))
    return Image.composite(Image.new("RGB", (w, h), streak_rgb), out, layer)


def _rough(value, seed, spread=14):
    import random
    from PIL import Image, ImageFilter
    w = h = 1024
    rnd = random.Random(seed)
    r = Image.new("L", (w, h))
    r.putdata([min(255, max(0, value + rnd.randint(-spread, spread))) for _ in range(w * h)])
    return r.filter(ImageFilter.GaussianBlur(1.0))


def _save(out, rough, folder, name):
    import os
    dest = os.path.join(HERE, folder)
    os.makedirs(dest, exist_ok=True)
    out.save(os.path.join(dest, name + "_diff_1k.jpg"), quality=90)
    rough.save(os.path.join(dest, name + "_rough_1k.jpg"), quality=90)
    return out.size


def gold_brass():
    # Brushed gold/brass: warm gold base, lighter brushed streaks.
    # Honest stand-in: Poly Haven has no gold texture; this is derived
    # from scratch. In Unreal set metalness 1.0, roughness from the map.
    out = _streaks((201, 162, 39), (232, 199, 92), 900, 2026)
    return _save(out, _rough(89, 2026), "gold_brass", "gold_brass")


def car_paint_pearl():
    # Near-black pearl car paint: dark base + fine metallic flakes.
    import random
    from PIL import Image, ImageDraw
    w = h = 1024
    rnd = random.Random(2026)
    out = Image.new("RGB", (w, h), (14, 14, 18))
    d = ImageDraw.Draw(out)
    for _ in range(9000):
        x, y = rnd.randint(0, w), rnd.randint(0, h)
        v = rnd.randint(40, 160)
        d.point((x, y), fill=(v, v, v + 12))
    return _save(out, _rough(31, 2026, spread=8), "car_paint_pearl", "car_paint_pearl")


def chrome():
    # Polished chrome: near-white, very low roughness. No real chrome
    # texture exists on Poly Haven; this is a derived spec texture.
    # In Unreal: metalness 1.0, base colour from this map, roughness 0.08.
    out = _streaks((216, 216, 218), (240, 240, 242), 500, 2026, alpha_range=(8, 28))
    return _save(out, _rough(20, 2026, spread=6), "chrome", "chrome")


def tire_rubber():
    # Tire rubber: near-black with diagonal tread grooves + grain.
    import random
    from PIL import Image, ImageDraw, ImageFilter
    w = h = 1024
    rnd = random.Random(2026)
    out = Image.new("RGB", (w, h), (26, 26, 26))
    layer = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(layer)
    for i in range(-8, 24):
        d.line([i * 64, -40, i * 64 + 400, h + 40], fill=90, width=14)
        d.line([i * 64 + 32, -40, i * 64 + 432, h + 40], fill=50, width=6)
    layer = layer.filter(ImageFilter.GaussianBlur(2.0))
    out = Image.composite(Image.new("RGB", (w, h), (8, 8, 8)), out, layer)
    grain = Image.new("L", (w, h))
    grain.putdata([rnd.randint(0, 40) for _ in range(w * h)])
    grain = grain.filter(ImageFilter.GaussianBlur(1.0))
    out = Image.composite(Image.new("RGB", (w, h), (40, 40, 40)), out, grain)
    return _save(out, _rough(230, 2026, spread=10), "tire_rubber", "tire_rubber")


def dark_glass():
    # Dark car glass (MI_CarGlass_Dark): near-black blue-grey with a
    # faint vertical sheen gradient. Poly Haven has no glass texture;
    # this is derived from scratch, same as chrome/gold. In Unreal:
    # metalness 0.0, roughness 0.05, base colour from this map.
    import random
    from PIL import Image, ImageDraw, ImageFilter
    w = h = 1024
    rnd = random.Random(2026)
    out = Image.new("RGB", (w, h), (15, 20, 32))
    layer = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(layer)
    for x in range(0, w, 7):
        d.line([x, 0, x + 180, h], fill=rnd.randint(8, 30), width=3)
    layer = layer.filter(ImageFilter.GaussianBlur(3.0))
    out = Image.composite(Image.new("RGB", (w, h), (48, 62, 88)), out, layer)
    return _save(out, _rough(13, 2026, spread=5), "dark_glass", "dark_glass")


def frosted_glass():
    # Frosted glass (MI_Glass_Frosted): pale blue-grey with heavy
    # blurred blotches — the diffusion a frosted pane gives. No glass
    # texture exists on Poly Haven; derived from scratch. In Unreal:
    # translucent, roughness 0.4, opacity 0.35, refraction 1.0.
    import random
    from PIL import Image, ImageDraw, ImageFilter
    w = h = 1024
    rnd = random.Random(2026)
    base = Image.new("RGB", (w, h), (191, 227, 232))
    noise = Image.new("L", (w, h))
    noise.putdata([rnd.randint(170, 235) for _ in range(w * h)])
    noise = noise.filter(ImageFilter.GaussianBlur(2.0))
    out = Image.composite(Image.new("RGB", (w, h), (160, 200, 210)), base,
                          noise.point(lambda v: 255 - v))
    blotch = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(blotch)
    for _ in range(40):
        x, y = rnd.randint(0, w), rnd.randint(0, h)
        r = rnd.randint(30, 140)
        d.ellipse([x - r, y - r, x + r, y + r], fill=rnd.randint(15, 45))
    blotch = blotch.filter(ImageFilter.GaussianBlur(30))
    out = Image.composite(Image.new("RGB", (w, h), (210, 235, 238)), out, blotch)
    return _save(out, _rough(102, 2026, spread=10), "frosted_glass", "frosted_glass")


def blue_ceramic_tile():
    # Blue glazed ceramic tile (MI_Tile_Blue_Ceramic): 8x8 grid of
    # 128 px tiles, per-tile blue variation, cream grout lines, gloss
    # speckle. No Poly Haven floor tile is actually blue — the only
    # blue-pattern tile on Poly Haven (blue_floor_tiles_01) averages
    # beige (#958B71), a blue pattern on a cream field — so a genuinely
    # blue floor is derived from scratch here, same honest-derived
    # approach as chrome/glass. In Unreal: roughness 0.35, metalness 0.
    import random
    from PIL import Image, ImageDraw, ImageFilter
    w = h = 1024
    rnd = random.Random(1989)
    out = Image.new("RGB", (w, h), (224, 214, 196))  # grout
    d = ImageDraw.Draw(out)
    tile = 128
    for ty in range(8):
        for tx in range(8):
            # Per-tile blue: deep cobalt to dusty sky blue.
            base = (rnd.randint(38, 62), rnd.randint(88, 122), rnd.randint(138, 172))
            x0, y0 = tx * tile + 4, ty * tile + 4
            d.rectangle([x0, y0, x0 + tile - 9, y0 + tile - 9], fill=base)
            # Glaze speckle: lighter flecks, darker corner wear.
            for _ in range(60):
                x, y = rnd.randint(x0, x0 + tile - 10), rnd.randint(y0, y0 + tile - 10)
                v = rnd.randint(150, 220)
                d.point((x, y), fill=(v - 40, v - 10, v))
            d.rectangle([x0, y0, x0 + tile - 9, y0 + 8], fill=(base[0] + 18, base[1] + 18, base[2] + 14))
    out = out.filter(ImageFilter.GaussianBlur(0.6))
    return _save(out, _rough(89, 1989, spread=8), "blue_ceramic_tile", "blue_ceramic_tile")


if __name__ == "__main__":
    print("scorched_brick:", scorched_brick())
    print("aged_paper:", aged_paper())
    print("gold_brass:", gold_brass())
    print("car_paint_pearl:", car_paint_pearl())
    print("chrome:", chrome())
    print("tire_rubber:", tire_rubber())
    print("dark_glass:", dark_glass())
    print("frosted_glass:", frosted_glass())
    print("blue_ceramic_tile:", blue_ceramic_tile())
