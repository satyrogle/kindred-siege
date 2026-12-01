"""Bloodridge stage 1, take 3 (THE SKY TELLS IT, Jacob's pick 18 Nov 2026) turned into real pixel art with PixelLab
image_to_pixelart, his 9 Nov settings (faithful false, init_image_strength 150, seed 717). Output max is 512 x 512, so
the 1376 x 768 stage goes in 6 overlapping tiles of 512 x 448 (1 generation each), stitched along the cheapest seams.
python s1_pixel.py tiles            -> pixel/in/t<r><c>.png (the take at 2x, 1024 x 896 a tile)
python s1_pixel.py log JOB...       -> pixel/credits.tsv (one line a job, 1 generation each)
python s1_pixel.py stitch           -> pixel/stage1_px.png, stage1_px_fight.png, compare.png, zoom.png"""
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T

SRC = HERE / "round2" / "take_3.png"
PX = HERE / "pixel"
(PX / "in").mkdir(parents=True, exist_ok=True)
(PX / "out").mkdir(parents=True, exist_ok=True)
W, H = 1376, 768
TW, TH = 512, 448
XS, YS = [0, 432, 864], [0, 320]          # overlaps: 80 px across, 128 px down


def tiles():
    big = Image.open(SRC).convert("RGB").resize((W * 2, H * 2), Image.LANCZOS)
    for r, y in enumerate(YS):
        for c, x in enumerate(XS):
            big.crop((2 * x, 2 * y, 2 * (x + TW), 2 * (y + TH))).save(PX / "in" / ("t%d%d.png" % (r, c)))
    print("tiles written:", sorted(p.name for p in (PX / "in").glob("t*.png")))


def log(jobs):
    with open(PX / "credits.tsv", "a", encoding="utf-8") as f:
        for j in jobs:
            f.write("%s\timage_to_pixelart\t1\tstage 1 take 3 tile, faithful false, strength 150, seed 717\t%s\n"
                    % (time.strftime("%Y-%m-%d %H:%M"), j))
    print("logged", len(jobs), "jobs")


def load(r, c):
    im = Image.open(PX / "out" / ("t%d%d.png" % (r, c))).convert("RGB")
    if im.size != (TW, TH):
        print("  tile t%d%d came back %s, resized nearest" % (r, c, im.size))
        im = im.resize((TW, TH), Image.NEAREST)
    return np.asarray(im).astype(np.int32)


def seam_cols(a, b):
    """For two equal overlap strips (h, w), the column per row where b takes over, on the cheapest path down."""
    cost = np.abs(a - b).sum(2).astype(np.float64)
    h, w = cost.shape
    m = cost.copy()
    for y in range(1, h):
        left = np.r_[np.inf, m[y - 1, :-1]]
        right = np.r_[m[y - 1, 1:], np.inf]
        m[y] += np.minimum(np.minimum(left, m[y - 1]), right)
    path = np.zeros(h, int)
    path[-1] = int(np.argmin(m[-1]))
    for y in range(h - 2, -1, -1):
        x = path[y + 1]
        lo, hi = max(0, x - 1), min(w, x + 2)
        path[y] = lo + int(np.argmin(m[y, lo:hi]))
    return path, float(cost[np.arange(h), path].mean())


def join_across(left, right, ov):
    """Join two pieces that overlap by ov columns, along the cheapest vertical seam."""
    a, b = left[:, -ov:], right[:, :ov]
    path, c = seam_cols(a, b)
    strip = a.copy()
    for y, x in enumerate(path):
        strip[y, x:] = b[y, x:]
    return np.concatenate([left[:, :-ov], strip, right[:, ov:]], 1), c


def stitch():
    rows, costs = [], []
    for r in range(len(YS)):
        row = load(r, 0)
        for c in range(1, len(XS)):
            ov = XS[c - 1] + TW - XS[c]
            row, k = join_across(row, load(r, c), ov)
            costs.append(("row %d seam %d" % (r, c), k))
        rows.append(row)
    ov = YS[0] + TH - YS[1]
    top, k = join_across(rows[0].transpose(1, 0, 2), rows[1].transpose(1, 0, 2), ov)
    costs.append(("rows seam", k))
    img = top.transpose(1, 0, 2)
    assert img.shape[:2] == (H, W), img.shape
    out = img.clip(0, 255).astype(np.uint8)
    Image.fromarray(out).save(PX / "stage1_px.png")
    b, m = T.fighters()
    f = out.copy()
    f[m] = b[m]
    Image.fromarray(f).save(PX / "stage1_px_fight.png")
    ncol = len(np.unique(out.reshape(-1, 3), axis=0))
    print("seam costs (mean abs RGB sum on the seam):", ", ".join("%s %.0f" % x for x in costs))
    print("colours in the stitched stage:", ncol)
    font = ImageFont.truetype("arialbd.ttf", 30)
    g = np.asarray(Image.open(HERE / "round2" / "take_3_fight.png").convert("RGB"))
    sh = Image.new("RGB", (W, 2 * H + 12), (255, 255, 255))
    sh.paste(Image.fromarray(g), (0, 0))
    sh.paste(Image.fromarray(f), (0, H + 12))
    d = ImageDraw.Draw(sh)
    for y, lab in ((0, "GPT TAKE 3"), (H + 12, "PIXELLAB, 6 TILES STITCHED")):
        d.rectangle((0, y, 24 + d.textlength(lab, font=font), y + 44), fill=(0, 0, 0))
        d.text((12, y + 6), lab, fill=(255, 230, 120), font=font)
    sh.save(PX / "compare.png")
    box = (520, 0, 1376, 300)                      # the gate, the pyramid and the eclipse
    zg = Image.open(HERE / "round2" / "take_3.png").convert("RGB").crop(box)
    zp = Image.fromarray(out).crop(box)
    z = Image.new("RGB", (zg.width * 2, zg.height * 4 + 12), (255, 255, 255))
    z.paste(zg.resize((zg.width * 2, zg.height * 2), Image.NEAREST), (0, 0))
    z.paste(zp.resize((zp.width * 2, zp.height * 2), Image.NEAREST), (0, zg.height * 2 + 12))
    z.save(PX / "zoom.png")
    print("written", PX / "stage1_px.png", PX / "compare.png", PX / "zoom.png")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "tiles":
        tiles()
    elif cmd == "log":
        log(sys.argv[2:])
    else:
        stitch()
