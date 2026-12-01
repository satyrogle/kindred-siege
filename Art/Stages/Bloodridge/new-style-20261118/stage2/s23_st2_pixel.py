"""Bloodridge stage 2 (the desert forest, s22 take 2 PALMS IN FRONT, Jacob's pick 19 Nov 2026) turned into real pixel
art with PixelLab image_to_pixelart, the same settings as stage 1 (faithful false, init_image_strength 150, seed 717):
6 overlapping tiles of 512 x 448 (1 generation each) stitched along the cheapest seams (s1_pixel.py's join).
python s23_st2_pixel.py tiles          -> st2/px/in/t<r><c>.png (the take at 2x, 1024 x 896 a tile)
python s23_st2_pixel.py log JOB...     -> pixel/credits.tsv
python s23_st2_pixel.py stitch         -> st2/stage2_px.png, stage2_px_fight.png, compare.png, zoom.png"""
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T
import s1_pixel as P

SRC = HERE / "stage2e" / "take_2.png"
ST2 = HERE / "st2"
PXD = ST2 / "px"
(PXD / "in").mkdir(parents=True, exist_ok=True)
(PXD / "out").mkdir(parents=True, exist_ok=True)
W, H = 1376, 768
TW, TH = P.TW, P.TH
XS, YS = P.XS, P.YS


def tiles():
    big = Image.open(SRC).convert("RGB").resize((W * 2, H * 2), Image.LANCZOS)
    for r, y in enumerate(YS):
        for c, x in enumerate(XS):
            big.crop((2 * x, 2 * y, 2 * (x + TW), 2 * (y + TH))).save(PXD / "in" / ("t%d%d.png" % (r, c)))
    print("tiles written:", sorted(p.name for p in (PXD / "in").glob("t*.png")))


def log(jobs):
    with open(HERE / "pixel" / "credits.tsv", "a", encoding="utf-8") as f:
        for j in jobs:
            f.write("%s\timage_to_pixelart\t1\tstage 2 forest tile, faithful false, strength 150, seed 717\t%s\n"
                    % (time.strftime("%Y-%m-%d %H:%M"), j))
    print("logged", len(jobs), "jobs")


def load(r, c):
    im = Image.open(PXD / "out" / ("t%d%d.png" % (r, c))).convert("RGB")
    if im.size != (TW, TH):
        print("  tile t%d%d came back %s, resized nearest" % (r, c, im.size))
        im = im.resize((TW, TH), Image.NEAREST)
    return np.asarray(im).astype(np.int32)


def stitch():
    rows, costs = [], []
    for r in range(len(YS)):
        row = load(r, 0)
        for c in range(1, len(XS)):
            row, k = P.join_across(row, load(r, c), XS[c - 1] + TW - XS[c])
            costs.append(("row %d seam %d" % (r, c), k))
        rows.append(row)
    top, k = P.join_across(rows[0].transpose(1, 0, 2), rows[1].transpose(1, 0, 2), YS[0] + TH - YS[1])
    costs.append(("rows seam", k))
    out = top.transpose(1, 0, 2).clip(0, 255).astype(np.uint8)
    assert out.shape[:2] == (H, W), out.shape
    Image.fromarray(out).save(ST2 / "stage2_px.png")
    b, m = T.fighters()
    f = out.copy()
    f[m] = b[m]
    Image.fromarray(f).save(ST2 / "stage2_px_fight.png")
    print("seam costs:", ", ".join("%s %.0f" % x for x in costs))
    print("colours:", len(np.unique(out.reshape(-1, 3), axis=0)))
    font = ImageFont.truetype("arialbd.ttf", 30)
    g = np.asarray(Image.open(HERE / "stage2e" / "take_2_fight.png").convert("RGB"))
    sh = Image.new("RGB", (W, 2 * H + 12), (255, 255, 255))
    sh.paste(Image.fromarray(g), (0, 0))
    sh.paste(Image.fromarray(f), (0, H + 12))
    d = ImageDraw.Draw(sh)
    for y, lab in ((0, "GPT TAKE 2"), (H + 12, "PIXELLAB, 6 TILES STITCHED")):
        d.rectangle((0, y, 24 + d.textlength(lab, font=font), y + 44), fill=(0, 0, 0))
        d.text((12, y + 6), lab, fill=(255, 230, 120), font=font)
    sh.save(ST2 / "compare.png")
    box = (400, 0, 1100, 380)                      # the cave, the citadel, the eclipse and the watchers
    zg = Image.open(SRC).convert("RGB").crop(box)
    zp = Image.fromarray(out).crop(box)
    z = Image.new("RGB", (zg.width * 2, zg.height * 4 + 12), (255, 255, 255))
    z.paste(zg.resize((zg.width * 2, zg.height * 2), Image.NEAREST), (0, 0))
    z.paste(zp.resize((zp.width * 2, zp.height * 2), Image.NEAREST), (0, zg.height * 2 + 12))
    z.save(ST2 / "zoom.png")
    print("written", ST2 / "stage2_px.png")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "tiles":
        tiles()
    elif cmd == "log":
        log(sys.argv[2:])
    else:
        stitch()
