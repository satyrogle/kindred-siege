"""Bloodridge stage 2, the desert forest, mixed. Jacob, 19 Nov 2026, on s21's three forests: "2 and 3" (the dead thorn
trees and the doum palms), then "go" to three mix takes:
  1 THORNS IN FRONT  the dead thorn trees along the far edge and corners, the palms and tamarisk behind
  2 PALMS IN FRONT   the palms and tamarisk along the far edge and corners, the dead thorns behind
  3 THE SPLIT        dead thorns on the left half, living palms and tamarisk on the right, meeting at the road
All: take 2's violet sky and far edge line (so the back row stands on open ground), a clear cave mouth, the citadel
small under the eclipse, hooded watchers with ember eyes, a floor with sand ripples and cracks at stage 1's detail.
Images: 1 = s21 take 2 (layout, sky, thorn trees), 2 = s21 take 3 (palms, tamarisk), 3 = stage 1's still (detail).
python s22_stage2e.py -> stage2e/take_<n>.png, take_<n>_fight.png, sheet.png (stage 1, then 1, 2, 3)"""
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T

OUT = HERE / "stage2e"
OUT.mkdir(exist_ok=True)
S1 = HERE / "pixel" / "stage1_px_v8.png"
THORN = HERE / "stage2d" / "take_2.png"
PALM = HERE / "stage2d" / "take_3.png"
W, H = 1376, 768
IMAGES = ["img1_thorns.png", "img2_palms.png", "img3_stage1.png"]

COMMON = """You are the lead pixel artist on a dark fantasy pixel art game. You paint finished battle stage backgrounds: side view arenas where two small squads fight on the open ground.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels, filled edge to edge. The black bands at the top and bottom of the three images are not part of them; leave them plain black in yours too.

Image 1 is the layout of this stage, a small desert forest in a dry hollow: keep exactly its camera, its violet evening sky with the black eclipse ringed in red fire, the canyon's jagged red rock cliffs far ahead, the small citadel (a dark stepped pyramid with fire on its top) beyond the cliffs right under the eclipse, and the line a third of the way down where the far edge of the open ground is, at the same height as in image 1. Image 1's trees are dead bone white thorn trees with ram skulls and strips of burial bandage hung in them. Image 2 shows the other trees of this forest: doum palms with forked grey trunks and dusty grey green fan crowns, with thickets of dusty pink tamarisk between them. Image 3 is stage 1 of the region: match exactly its pixel art style, pixel size, dark outlines, flat shading and its rich level of detail.

In the middle, through a wide gap in the trees, the road runs to a big dark cave mouth at the foot of the cliffs, clearly visible. It is a place of ambush: among the trunks along the far edge, half hidden in shadow, a few faceless hooded figures in rotted sepia rags crouch and watch, their small ember eyes glowing.

The open ground below the far edge is a dry wash of packed pale ochre earth with low wind ripples of sand, fine cracks and a few small pebbles, drawn with the same care and detail as the floor of image 3 but in calm low contrast so it stays quiet: smooth and walkable, even and empty from the left edge to the right edge, because two squads fight there. No tree shadows across it, no roots, no rubble, no dust and no fog. No sand dunes and no red sand.

The trees: """
IDEAS = {
    1: ("THORNS IN FRONT", "along the far edge of the open ground and at the near left and near right corners stand "
                           "the dead thorn trees of image 1; behind them, filling the middle distance up to the "
                           "cliffs, a dense grove of the doum palms and pink tamarisk of image 2."),
    2: ("PALMS IN FRONT", "along the far edge of the open ground and at the near left and near right corners stand "
                          "the doum palms and pink tamarisk of image 2; behind them, rising up to the cliffs, the dead "
                          "bone white thorn trees of image 1 with their skulls and bandages."),
    3: ("THE SPLIT", "the left half of the forest, and the near left corner, is the dead bone white thorn trees of "
                     "image 1 with their skulls and bandages; the right half, and the near right corner, is the living "
                     "doum palms and pink tamarisk of image 2; the two halves meet at the gap in the middle where the "
                     "road runs to the cave."),
}
TAIL = """

Crisp pixel art in a late 16 bit console style, the same pixel size and outline style as image 3, hard pixel edges, flat colour clusters of two to four shades per material, glow drawn as two or three flat bands of colour, no painterly brushwork and no soft gradients. The picture has no lettering and no numbers, and no people other than the hooded watchers in the trees.

When the image is saved, reply with only its full file path."""


def band(p):
    st = Image.open(p).convert("RGB").resize((T.GW, T.BAND), Image.LANCZOS)
    g = Image.new("RGB", (T.GW, T.GH), (0, 0, 0))
    g.paste(st, (0, T.TOP))
    return g


def paint():
    """s1_takes.paint with three images instead of two."""
    start = time.time()
    procs = {}
    for n in IDEAS:
        cmd = [str(T.CODEX), "exec", "-m", T.MODEL, "--sandbox", "read-only", "--skip-git-repo-check", "-C", str(OUT)]
        for im in IMAGES:
            cmd += ["-i", str(OUT / im)]
        cmd += ["-o", str(OUT / ("last_%d.txt" % n))]
        procs[n] = subprocess.Popen(cmd, stdin=open(OUT / ("prompt_%d.txt" % n), "rb"),
                                    stdout=open(OUT / ("codex_%d.log" % n), "wb"), stderr=subprocess.STDOUT)
    log, taken = [], set()
    for n, p in procs.items():
        try:
            p.wait(timeout=900)
        except subprocess.TimeoutExpired:
            p.kill()
            log.append("%d: timed out" % n)
            continue
        lp = OUT / ("last_%d.txt" % n)
        txt = lp.read_text(encoding="utf-8", errors="ignore") if lp.exists() else ""
        found = [Path(m) for m in re.findall(r"([A-Za-z]:[\\/][^\s\"'<>|*?]+?\.png)", txt)]
        found = [f for f in found if f.exists() and f.stat().st_mtime >= start - 5 and f not in taken]
        if not found and T.GEN.exists():
            new = sorted((f for f in T.GEN.rglob("*.png") if f.stat().st_mtime >= start - 5 and f not in taken),
                         key=lambda f: f.stat().st_mtime)
            found = new[-1:]
        if found:
            taken.add(found[-1])
            shutil.copy(found[-1], OUT / ("paint_%d.png" % n))
            log.append("%d -> %s (exit %s)" % (n, found[-1], p.returncode))
        else:
            log.append("%d: no picture (exit %s); last message: %s" % (n, p.returncode, txt[:300].replace("\n", " ")))
    log.append("took %.0f s" % (time.time() - start))
    (OUT / "paint_log.txt").write_text("\n".join(log), encoding="utf-8")
    print("\n".join(log))


def crop(n):
    """The stage band, shrunk inside the painted area when GPT paints short (s21 take 3 came with black bars)."""
    im = Image.open(OUT / ("paint_%d.png" % n)).convert("RGB")
    w, h = im.size
    bh = round(w * H / W)
    top = (h - bh) // 2
    lum = np.asarray(im.convert("L")).astype(int)
    rows = np.where(lum.mean(1) > 12)[0]
    y0, y1 = max(top, rows[0] + 2), min(top + bh, rows[-1] - 1)
    bw = round((y1 - y0) * W / H)
    x0 = (w - bw) // 2
    im = im.crop((x0, y0, x0 + bw, y1)).resize((W, H), Image.LANCZOS)
    im.save(OUT / ("take_%d.png" % n))
    b, m = T.fighters()
    a = np.asarray(im).copy()
    a[m] = b[m]
    Image.fromarray(a.astype(np.uint8)).save(OUT / ("take_%d_fight.png" % n))
    print("take %d crop" % n, (x0, y0, x0 + bw, y1))


def sheet():
    font = ImageFont.truetype("arialbd.ttf", 40)
    tiles = [("STAGE 1", HERE / "graves" / "v8_fight.png")]
    tiles += [("%d  %s" % (n, name), OUT / ("take_%d_fight.png" % n)) for n, (name, _) in IDEAS.items()]
    sh = Image.new("RGB", (2 * W + 12, 2 * H + 12), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    for k, (lab, p) in enumerate(tiles):
        x, y = (k % 2) * (W + 12), (k // 2) * (H + 12)
        if p.exists():
            sh.paste(Image.open(p).convert("RGB"), (x, y))
        d.rectangle((x, y, x + 28 + d.textlength(lab, font=font), y + 58), fill=(0, 0, 0))
        d.text((x + 14, y + 8), lab, fill=(255, 230, 120), font=font)
    sh.save(OUT / "sheet.png")
    print("sheet", OUT / "sheet.png")


def main():
    for name, src in zip(IMAGES, (THORN, PALM, S1)):
        band(src).save(OUT / name)
    for n, (_, idea) in IDEAS.items():
        (OUT / ("prompt_%d.txt" % n)).write_text(COMMON + idea + TAIL, encoding="utf-8")
    paint()
    for n in IDEAS:
        if (OUT / ("paint_%d.png" % n)).exists():
            crop(n)
    sheet()


if __name__ == "__main__":
    main()
