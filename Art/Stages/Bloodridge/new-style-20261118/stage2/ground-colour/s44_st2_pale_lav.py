"""Bloodridge stage 2 ground: Jacob, 20 Nov 2026, on s43's three: "3 but in 2 form" = option 3's lavender dust, made
pale and flat the way option 2 was. Stage 1 has no lavender lighter than 126 (its lightest lavender pixels, the lit
clouds and mesa tops, run 114 to 126), so the pale lavender is those pixels only, mapped by brightness rank with quiet
A's spread kept (s43.recolour). Sheet: 3, 2 and the new one side by side, with the v43 men.
python s44_st2_pale_lav.py  -> st2/ground/opt_4.png, sheet_4.png, middle_4.png"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s38_st2_join as J
import s43_st2_ground as G

OUT = G.OUT


def main():
    s1 = np.asarray(Image.open(G.S1).convert("RGB")).astype(float)
    lum = s1 @ G.LUMW
    r, g, b = s1[..., 0], s1[..., 1], s1[..., 2]
    m1 = (b > g + 18) & (b >= r * 0.75) & (G.YY < 220) & (lum > 110)
    px = s1[m1]
    ramp = px[np.argsort(px @ G.LUMW)]
    a = np.asarray(Image.open(G.SRC).convert("RGB")).astype(float)
    m = G.ground_mask(a)
    o = G.recolour(a, m, ramp).clip(0, 255).astype(np.uint8)
    p = OUT / "opt_4.png"
    Image.fromarray(o).save(p)
    dh, lmean, g10, g90, lost = G.measure(p)
    w = (o.astype(float) @ G.LUMW)[400:740, 300:1076]
    print("4 PALE LAVENDER hue gap %3.0f deg, ground light %.0f (%.0f..%.0f), men px lost in it %.0f%%, walk area spread "
          "%.1f (%d stage 1 px)" % (dh, lmean, g10, g90, 100 * lost, w.std(), int(m1.sum())))
    font = ImageFont.truetype("arialbd.ttf", 30)
    tw, th = 1032, 576
    tiles = [("3  LAVENDER DUST", OUT / "opt_3.png"), ("2  PALE BLEACHED", OUT / "opt_2.png"),
             ("NEW  3 IN 2'S FORM", p)]
    sh = Image.new("RGB", (tw, 3 * (th + 8)), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    mids = []
    for k, (lab, q) in enumerate(tiles):
        im = J.men_preview(q, OUT / ("men4_%d.png" % k))
        y = k * (th + 8)
        sh.paste(Image.fromarray(im).resize((tw, th), Image.LANCZOS), (0, y))
        d.rectangle((0, y, 24 + d.textlength(lab, font=font), y + 42), fill=(0, 0, 0))
        d.text((12, y + 4), lab, fill=(255, 230, 120), font=font)
        mids.append(im[380:1100, 560:1500])
    sh.save(OUT / "sheet_4.png")
    gap = np.full((720, 8, 3), 255, np.uint8)
    Image.fromarray(np.concatenate([mids[0], gap, mids[1], gap, mids[2]], 1)).save(OUT / "middle_4.png")


if __name__ == "__main__":
    main()
