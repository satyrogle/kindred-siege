"""Bloodridge stage 2, the sand's colour. Jacob, 20 Nov 2026, on the s38 takes: "none change the colour bro to something
coherent bro not what ever you want", then "go" to three mocks on take 1, each colour taken from something already
approved, nothing picked by Claude:
  1 the floor of his pick (s22 take 2 PALMS IN FRONT, its pixel pass st2/stage2_px.png), painted with this forest
  2 stage 1's sand (pixel/stage1_px_v8.png)
  3 the v5 floor (st2/stage2_px_v5.png, the PixelLab floor of v3)
Take 1's sand keeps its own light and shade order: each sand pixel takes the source floor's colour at the same
brightness rank (its quantile among take 1's sand pixels -> the source's sand colour at that quantile). The trees,
bushes, figures, near corners, road slabs and everything above stay take 1's.
python s40_st2_colour.py  -> st2/colour/mask.png, opt_1..3.png, sheet.png (with the v43 men at 1.5x)"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s26_st2_live as L
import s38_st2_join as J

ST2 = HERE / "st2"
OUT = ST2 / "colour"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1376, 768
YY, XX = np.mgrid[0:H, 0:W]
LUMW = np.array([0.30, 0.59, 0.11])
SOURCES = {1: ("YOUR STAGE 2 PICK'S SAND", ST2 / "stage2_px.png"),
           2: ("STAGE 1'S SAND", HERE / "pixel" / "stage1_px_v8.png"),
           3: ("THE V5 FLOOR", ST2 / "stage2_px_v5.png")}


def load(p):
    return np.asarray(Image.open(p).convert("RGB")).astype(float)


def road(margin=10):
    d = np.clip((YY - 364) / (H - 364), 0, 1)
    c = 690 + 24 * d
    return (YY >= 330) & (np.abs(XX - c) < 30 + 124 * d + margin)


def kmeans(px, k, it=12, seed=3):
    r = np.random.default_rng(seed)
    c = px[r.choice(len(px), k, replace=False)]
    for _ in range(it):
        lab = np.argmin(((px[:, None] - c[None]) ** 2).sum(2), 1)
        for j in range(k):
            if (lab == j).any():
                c[j] = px[lab == j].mean(0)
    return c


def sand_mask(t1):
    """Take 1's sand: colours near the open floor's own colour clusters, below the canopy, off the corners and road."""
    near = L.dil(np.load(ST2 / "near_mask.npy"), 1)
    ref = (YY >= 460) & (YY < 730) & ~near & ~road(40) & (((XX > 120) & (XX < 560)) | ((XX > 860) & (XX < 1240)))
    rp = t1[ref][::7]
    cen = kmeans(rp, 24)
    zone = (YY >= 292) & ~near & ~road(4)
    d = np.full((H, W), 1e9)
    for c in cen:
        d = np.minimum(d, ((t1 - c) ** 2).sum(2))
    m = zone & (np.sqrt(d) < 16)
    # sand reads as wide areas: drop specks (trunk and bush colours that happen to match)
    m = L.dil(L.ero(m, 1), 1) & m
    return m


def source_ramp(p):
    a = load(p)
    near = L.dil(np.load(ST2 / "near_mask.npy"), 1)
    if "stage1" in p.name:
        sel = (YY >= 330) & (YY < 760) & (XX > 140) & (XX < 1236)
    else:
        sel = (YY >= 372) & (YY < 760) & ~near & ~road(40)
    px = a[sel]
    lum = px @ LUMW
    return px[np.argsort(lum)]


def recolour(t1, m, ramp):
    out = t1.copy()
    lum = t1[m] @ LUMW
    q = (np.argsort(np.argsort(lum)) + 0.5) / len(lum)
    out[m] = ramp[np.clip((q * len(ramp)).astype(int), 0, len(ramp) - 1)]
    return out


def main():
    t1 = load(ST2 / "join" / "take_1.png")
    m = sand_mask(t1)
    ov = (t1 * 0.4).astype(np.uint8)
    ov[m] = [60, 255, 60]
    Image.fromarray(ov).save(OUT / "mask.png")
    print("sand px %d (%.0f%% of the picture below y 292)" % (int(m.sum()), 100 * m.sum() / (YY >= 292).sum()))
    font = ImageFont.truetype("arialbd.ttf", 30)
    tw, th = 1032, 576
    sh = Image.new("RGB", (tw, 3 * (th + 8)), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    for n, (lab, p) in SOURCES.items():
        o = recolour(t1, m, source_ramp(p)).clip(0, 255).astype(np.uint8)
        Image.fromarray(o).save(OUT / ("opt_%d.png" % n))
        a = J.men_preview(OUT / ("opt_%d.png" % n), OUT / ("opt_%d_men.png" % n))
        y = (n - 1) * (th + 8)
        sh.paste(Image.fromarray(a).resize((tw, th), Image.LANCZOS), (0, y))
        t = "%d  %s" % (n, lab)
        d.rectangle((0, y, 24 + d.textlength(t, font=font), y + 42), fill=(0, 0, 0))
        d.text((12, y + 4), t, fill=(255, 230, 120), font=font)
    sh.save(OUT / "sheet.png")
    print("sheet", OUT / "sheet.png")


if __name__ == "__main__":
    main()
