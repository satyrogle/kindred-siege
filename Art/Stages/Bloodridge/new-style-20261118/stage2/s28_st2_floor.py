"""Bloodridge stage 2, layer 1 (the fight floor). Jacob, 19 Nov 2026: "now do layer 1", then "go" to Claude's four:
  1 floor detail  the road from the gate to the cave as worn ruts, fallen fronds and tamarisk litter along the tree
                  line and in the near corners, a few spent ambush arrows in the sand near the edges; the middle stays
                  calm (two squads fight there). GPT paints it on the pixel stage, PixelLab redoes the floor as pixel
                  art in 3 tiles, stitched under the tree line.
  (2 to 4, the gags, are in s29_st2_gags.py)
python s28_st2_floor.py paint     -> st2/floor/take_1.png, take_2.png (two GPT takes, same prompt)
python s28_st2_floor.py tiles N   -> st2/floor/tiles_in/f<c>.png (3 tiles of take N at 2x for PixelLab)
python s28_st2_floor.py log JOB.. -> pixel/credits.tsv
python s28_st2_floor.py build     -> st2/stage2_px_v2.png, stage2_px_v2_fight.png, st2/floor/compare.png"""
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T
import s1_pixel as P
import s22_stage2e as S22

ST2 = HERE / "st2"
OUT = ST2 / "floor"
OUT.mkdir(parents=True, exist_ok=True)
PXS = ST2 / "stage2_px.png"
W, H = 1376, 768
TY0, TX, TS = 256, [0, 432, 864], 512
SEAM = (364, 392)                       # the new floor takes over below a seam found in these rows

PROMPT = """You are the lead pixel artist on a dark fantasy pixel art game. You edit finished battle stage backgrounds.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels. Image 1 is the stage as it is now; the black bands at the top and bottom are not part of it, leave them plain black. Keep EVERYTHING above the open sand exactly as it is, the same places, shapes, sizes, colours and pixel style: the sky, the eclipse, the citadel, the red canyon cliffs and the cave mouth, the thorn trees, palms, pink tamarisk and the hooded figures along the far edge, and the palms and tamarisk at the near left and near right corners. Keep the sand's own colour, light, wind ripples and fine cracks. Change only the open sand floor, like this:

This is a road through a small desert forest where travellers get ambushed. On the open sand add:
1. The road from the bottom of the picture to the cave mouth in the middle of the far edge: two faint worn cart ruts and a band of slightly trampled sand, very low contrast, getting narrower toward the cave.
2. Along the far edge where the sand meets the trees, a thin scatter of fallen dry palm fronds and pink tamarisk litter; and more of it, with a few fallen fronds, in the near left and near right corners around the base of the near trees.
3. A few spent arrows with dark red feathers stuck in the sand at angles: two near the left edge, two near the right edge and two near the far edge, small, never in the middle.

The middle of the open sand stays calm, smooth and empty, because two squads fight there: nothing on it but the faint ruts, no rocks, no rubble, no roots, no dust, no fog, no shadows across it.

Crisp pixel art in a late 16 bit console style, the same pixel size as image 1, hard pixel edges, no lettering, no people.

When the image is saved, reply with only its full file path."""


def paint():
    T.OUT = S22.OUT = OUT
    S22.band(PXS).save(OUT / "guide.png")
    S22.band(PXS).save(OUT / "style_camp.png")
    T.IDEAS = {1: ("FLOOR A", ""), 2: ("FLOOR B", "")}
    for n in T.IDEAS:
        (OUT / ("prompt_%d.txt" % n)).write_text(PROMPT, encoding="utf-8")
    T.paint()
    for n in T.IDEAS:
        if (OUT / ("paint_%d.png" % n)).exists():
            S22.crop(n)
    sh = Image.new("RGB", (W, 3 * H // 2 + 12), (255, 255, 255))
    sh.paste(Image.open(PXS).convert("RGB").resize((W // 2, H // 2)), (0, 0))
    for n in (1, 2):
        p = OUT / ("take_%d_fight.png" % n)
        if p.exists():
            sh.paste(Image.open(p).convert("RGB").resize((W // 2, H // 2)), ((n % 2) * (W // 2), (H // 2 + 6) * (n // 2 + (n == 1))))
    sh.save(OUT / "sheet.png")


def tiles(n):
    take = Image.open(OUT / ("take_%d.png" % n)).convert("RGB").resize((W * 2, H * 2), Image.LANCZOS)
    (OUT / "tiles_in").mkdir(exist_ok=True)
    (OUT / "tiles_out").mkdir(exist_ok=True)
    for c, x in enumerate(TX):
        take.crop((2 * x, 2 * TY0, 2 * (x + TS), 2 * (TY0 + TS))).save(OUT / "tiles_in" / ("f%d.png" % c))
    (OUT / "take_used.txt").write_text(str(n), encoding="utf-8")
    print("tiles written from take %d" % n)


def log(jobs):
    with open(HERE / "pixel" / "credits.tsv", "a", encoding="utf-8") as f:
        for j in jobs:
            f.write("%s\timage_to_pixelart\t1\tstage 2 layer 1 floor tile, faithful false, strength 150, seed 717\t%s\n"
                    % (time.strftime("%Y-%m-%d %H:%M"), j))
    print("logged", len(jobs))


def build():
    S = np.asarray(Image.open(PXS).convert("RGB")).astype(np.int32)
    t = [np.asarray(Image.open(OUT / "tiles_out" / ("f%d.png" % c)).convert("RGB")
                    .resize((TS, TS), Image.NEAREST)).astype(np.int32) for c in range(3)]
    row = t[0]
    for c in range(1, 3):
        row, _ = P.join_across(row, t[c], TX[c - 1] + TS - TX[c])
    a = S[SEAM[0]:SEAM[1]].transpose(1, 0, 2)
    b = row[SEAM[0] - TY0:SEAM[1] - TY0].transpose(1, 0, 2)
    path, cost = P.seam_cols(a, b)
    out = S.copy()
    for x in range(W):
        cut = SEAM[0] + int(path[x])
        out[cut:, x] = row[cut - TY0:, x]
    # one master palette: the new floor goes onto the stage's own colours, so the corners kept from the old floor
    # meet it with no step (19 Nov: restoring whole loop boxes left lighter rectangles under the near crowns)
    import s11_sky as SK
    new = (out != S).any(2)
    pal = np.unique(S.reshape(-1, 3), axis=0)
    out[new] = SK.snap(out[new].astype(np.int64), pal).astype(np.int32)
    # the near corner palms and tamarisk stay the stage's own pixels (their loops and layer were cut from them), and
    # so does the exact area each near crown loop paints over
    import s26_st2_live as L
    st = L.setup()
    keep = L.dil(st["near"], 1)
    for Lp in st["loops"]:
        x0, y0, x1, y1 = Lp["box"]
        if y0 >= 368:
            keep[y0:y1, x0:x1] |= L.dil(Lp["m"], 2)
    out[keep] = S[keep]
    o8 = out.clip(0, 255).astype(np.uint8)
    Image.fromarray(o8).save(ST2 / "stage2_px_v2.png")
    b_, m = T.fighters()
    f = o8.copy()
    f[m] = b_[m]
    Image.fromarray(f).save(ST2 / "stage2_px_v2_fight.png")
    font = ImageFont.truetype("arialbd.ttf", 30)
    old = np.asarray(Image.open(ST2 / "stage2_px_fight.png").convert("RGB"))
    sh = Image.new("RGB", (W, 2 * H + 12), (255, 255, 255))
    sh.paste(Image.fromarray(old), (0, 0))
    sh.paste(Image.fromarray(f), (0, H + 12))
    d = ImageDraw.Draw(sh)
    for y, lab in ((0, "BEFORE"), (H + 12, "LAYER 1 FLOOR")):
        d.rectangle((0, y, 24 + d.textlength(lab, font=font), y + 44), fill=(0, 0, 0))
        d.text((12, y + 6), lab, fill=(255, 230, 120), font=font)
    sh.save(OUT / "compare.png")
    print("seam cost %.0f; written %s" % (cost, ST2 / "stage2_px_v2.png"))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "paint":
        paint()
    elif cmd == "tiles":
        tiles(int(sys.argv[2]))
    elif cmd == "log":
        log(sys.argv[2:])
    else:
        build()
