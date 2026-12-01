"""Bloodridge stage 2 v6 pixel pass. Jacob, 20 Nov 2026: picked "3 but in 2 form" (st2/ground/opt_4.png: the forest
standing on the sand, recoloured onto stage 1's colours, the walk area quietened, the ground stage 1's lightest
lavender), then "go" to the PixelLab pixel pass. The recolour changed the whole picture, so the whole stage is passed,
as s23 did for stage 2's first pixel pass: 6 overlapping tiles of 512 x 448 cut from the picture at 2x, PixelLab
image_to_pixelart with stage 1's settings (faithful false, init_image_strength 150, seed 717), 1 generation each,
stitched along the cheapest seams (s1_pixel.join_across). Writes new files only; stage2_px.png stays the first pass.
python s45_st2_px6.py tiles     -> st2/px6/in/t<r><c>.png
python s45_st2_px6.py stitch    -> st2/stage2_px_v6.png, st2/px6/compare.png (the painting above, pixels below)"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_pixel as P

SRC = HERE / "st2" / "ground" / "opt_4.png"
ST2 = HERE / "st2"
PXD = ST2 / "px6"
(PXD / "in").mkdir(parents=True, exist_ok=True)
(PXD / "out").mkdir(parents=True, exist_ok=True)
W, H = 1376, 768
TW, TH, XS, YS = P.TW, P.TH, P.XS, P.YS


def tiles():
    big = Image.open(SRC).convert("RGB").resize((W * 2, H * 2), Image.LANCZOS)
    for r, y in enumerate(YS):
        for c, x in enumerate(XS):
            big.crop((2 * x, 2 * y, 2 * (x + TW), 2 * (y + TH))).save(PXD / "in" / ("t%d%d.png" % (r, c)))
    print("tiles:", sorted(p.name for p in (PXD / "in").glob("t*.png")))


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
    Image.fromarray(out).save(ST2 / "stage2_px_v6.png")
    print("seam costs:", ", ".join("%s %.0f" % x for x in costs))
    print("colours:", len(np.unique(out.reshape(-1, 3), axis=0)))
    font = ImageFont.truetype("arialbd.ttf", 30)
    g = np.asarray(Image.open(SRC).convert("RGB"))
    sh = Image.new("RGB", (W, 2 * H + 12), (255, 255, 255))
    sh.paste(Image.fromarray(g), (0, 0))
    sh.paste(Image.fromarray(out), (0, H + 12))
    d = ImageDraw.Draw(sh)
    for y, lab in ((0, "PICKED PAINTING"), (H + 12, "PIXELLAB, 6 TILES STITCHED")):
        d.rectangle((0, y, 24 + d.textlength(lab, font=font), y + 44), fill=(0, 0, 0))
        d.text((12, y + 6), lab, fill=(255, 230, 120), font=font)
    sh.save(PXD / "compare.png")
    print("written", ST2 / "stage2_px_v6.png")


if __name__ == "__main__":
    {"tiles": tiles, "stitch": stitch}[sys.argv[1]]()
