"""Bloodridge stage 2 v6, the pixel pass held to the picked painting. PixelLab (s45) kept the floor as quiet as the
painting (brightness spread 4.8 against 5.1, road 4.4 against 4.5) but drew the road's slab joints, the palm shadows and
some patches in red and rose: 4.2 percent of the walk area's ground against 0 in the painting Jacob picked ("3 but in 2
form", then "go"). Each red or rose ground pixel takes the lavender ground colour of the same brightness from v6's own
ground, so every pixel shape stays and only the hue goes back to the pick's. Nothing else is touched.
python s46_st2_v6fix.py  -> st2/stage2_px_v6_raw.png (PixelLab as stitched), st2/stage2_px_v6.png (fixed),
                            st2/px6/sheet.png (painting, v6 raw, v6 with the v43 men), report"""
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s26_st2_live as L
import s38_st2_join as J
import s42_st2_quiet as Q
import s43_st2_ground as G

ST2 = HERE / "st2"
OUT = ST2 / "px6"
PICK = ST2 / "ground" / "opt_4.png"


def main():
    raw = ST2 / "stage2_px_v6_raw.png"
    if not raw.exists():
        shutil.copy(ST2 / "stage2_px_v6.png", raw)
    a = np.asarray(Image.open(raw).convert("RGB")).astype(float)
    pick = np.asarray(Image.open(PICK).convert("RGB")).astype(float)
    ground = G.ground_mask(pick) & ~L.dil(np.load(ST2 / "near_mask.npy"), 2)
    h, s = G.hue(a.reshape(-1, 3))
    h, s = h.reshape(a.shape[:2]), s.reshape(a.shape[:2])
    red = ground & ((h < 25) | (h > 335)) & (s > 0.18)
    ok = ground & ~red
    lum = a @ G.LUMW
    cols = np.unique(a[ok].reshape(-1, 3), axis=0)
    cl = cols @ G.LUMW
    order = np.argsort(cl)
    cols, cl = cols[order], cl[order]
    idx = np.clip(np.searchsorted(cl, lum[red]), 0, len(cl) - 1)
    out = a.copy()
    out[red] = cols[idx]
    o8 = out.clip(0, 255).astype(np.uint8)
    Image.fromarray(o8).save(ST2 / "stage2_px_v6.png")
    walk = ground & (G.YY >= 400) & (G.YY < 740) & (G.XX >= 60) & (G.XX < 1316)
    rep = ["red or rose ground px recoloured: %d (%.1f%% of the walk area's ground)"
           % (int(red.sum()), 100 * (red & walk).sum() / walk.sum())]
    for n, p in (("painting", PICK), ("v6 raw", raw), ("v6", ST2 / "stage2_px_v6.png")):
        im = np.asarray(Image.open(p).convert("RGB")).astype(float)
        sp, b, r, sd = Q.walk_stats(im, 400)
        dh, lm, g10, g90, lost = G.measure(p)
        rep.append("%-9s walk spread %.1f, road %.1f | hue gap %.0f, ground %.0f (%.0f..%.0f), men lost %.0f%%"
                   % (n, sp, r, dh, lm, g10, g90, 100 * lost))
    rep.append("colours in v6: %d" % len(np.unique(o8.reshape(-1, 3), axis=0)))
    font = ImageFont.truetype("arialbd.ttf", 30)
    tw, th = 1032, 576
    tiles = [("PICKED PAINTING", PICK), ("V6 PIXEL, AS PIXELLAB DREW IT", raw), ("V6 PIXEL, RED PUT BACK", ST2 / "stage2_px_v6.png")]
    sh = Image.new("RGB", (tw, 3 * (th + 8)), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    for k, (lab, p) in enumerate(tiles):
        im = J.men_preview(p, OUT / ("men_%d.png" % k))
        y = k * (th + 8)
        sh.paste(Image.fromarray(im).resize((tw, th), Image.LANCZOS), (0, y))
        d.rectangle((0, y, 24 + d.textlength(lab, font=font), y + 42), fill=(0, 0, 0))
        d.text((12, y + 4), lab, fill=(255, 230, 120), font=font)
    sh.save(OUT / "sheet.png")
    m = np.asarray(Image.open(OUT / "men_2.png"))
    Image.fromarray(m[380:1100, 560:1500]).save(OUT / "middle_v6.png")
    (OUT / "report.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
