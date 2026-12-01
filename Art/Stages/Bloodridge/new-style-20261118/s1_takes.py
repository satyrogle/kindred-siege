"""Bloodridge stage 1, the Tribute Gate (Jacob's 31 Oct region plan, tools/stage_painter/stage_region.py STAGES["1"]),
three takes in the new style (18 Nov 2026, Jacob: "go"). GPT images through the Codex app's own codex.exe, free.
Same camera, same pieces, same light in all three; the idea differs:
  1 AS LAID OUT   the 31 Oct layout, with real depth planes
  2 BIG WORLD     the far ridge, pyramid, a rising sun disc and their sun boats make the sky huge
  3 LIVED BORDER  the far edge and middle terrace full of border life (stalls, pens, kilns, scales), no people
python s1_takes.py -> takes/take_<n>.png (1376x768), takes/take_<n>_fight.png (the old test fighters on it),
                      takes/sheet.png (now + 1, 2, 3), takes/paint_log.txt"""
import re
import shutil
import subprocess
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "takes"
OUT.mkdir(exist_ok=True)
CODEX = Path(r"C:/Users/jacob/AppData/Local/OpenAI/Codex/bin/5449c1f0f26f1f98/codex.exe")
GEN = Path.home() / ".codex" / "generated_images"
ST = Path(r"C:/Users/jacob/KS-Painter/Art/Stages/Bloodridge")
CAMP = Path(r"C:/Users/jacob/KS-Painter/Art/Camp/PixelLab-20261106/v23/camp-v35.png")
W, H = 1376, 768
GW, GH = 1536, 1024
BAND = round(GW * H / W)            # 857: the stage's own shape inside GPT's 1536 x 1024
TOP = (GH - BAND) // 2

HEAD = """You are the lead pixel artist on a dark fantasy pixel art game. You paint finished battle stage backgrounds: side view arenas where two small squads fight on the open ground. Crisp, readable pixel art with clean edges and a limited palette. When you are given a layout, you keep its camera, its horizon and where everything stands.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels. Image 1 is the layout of this stage: keep its camera, its horizon, the line where the landmarks stand, a third of the way down the stage, and the wide empty ground below that line. The black bands at the top and bottom of image 1 are not part of the stage; leave them plain black. Image 2 is a finished scene from the same game: match its pixel art style, its pixel size, its dark outlines, its flat shading and its hazy depth exactly, not its content and not its colours.

The stage is the Tribute Gate, the border of the Bloodridge's land at dawn. The Bloodridge are a sun cult of faceless hooded guardians: low tents of rotted sepia and ash brown rags, tall black stone obelisks with thin glowing ember cracks, ragged banners with a dark red sun disc on poles, bronze braziers, ram skulls and burial bandages hung on poles, temple gates in the manner of ancient Egypt. Ash brown, sepia and corroded bronze, with ember light only in the obelisk cracks, the braziers and the gate's doorway.

Keep the pieces of image 1 where they are: the dark stone border gate of two sloped pylon towers in the middle with ember light in its open doorway; a tall black obelisk on each side of it; a low wall of dark stone blocks along the far edge of the ground with a row of ragged sun disc banners; far off on the left, a foreign tribe's caravan waiting in line, covered wagons of woven reeds and a giant shaggy pack beast under a tower of bundles; far off on the right, a watchtower of poles and sepia rags on stilts and a row of low rag tents; at the near left, a broken pylon block with a bronze brazier on it; at the near right, a heap of tribute, bronze chests, rolled carpets and clay jars. Cool low dawn light from the left, soft violet shadows. The ground below the landmarks is flat pale sand coloured packed road, calm, even and empty from the left edge to the right edge: two squads fight there, so nothing stands on it, no rubble, no dust and no fog.

"""
IDEAS = {
    1: ("AS LAID OUT", "Paint exactly this layout, with real depth in clear planes: the sky and the far blood red ridge "
                       "palest and haziest, the middle terrace a little clearer, the gate, obelisks and wall sharpest, "
                       "and the near pieces at the left and right darkest."),
    2: ("BIG WORLD", "Make the world behind the gate huge: the long blood red ridge far away rises high over everything, "
                     "with a dark stepped pyramid on its top; a giant pale gold sun disc is rising behind the ridge with "
                     "thin flat rays; two of their sun boats, long bronze barges with a sun disc sail, glide high in the "
                     "dawn sky. Everything along the far edge of the ground stays where image 1 puts it."),
    3: ("LIVED BORDER", "Make the border a lived in place, along the far edge and the middle terrace only: a market of "
                        "rag stalls beside the watchtower, a bronze weighing scale with sacks of tribute by the gate, "
                        "pens of shaggy beasts by the caravan, a smoking clay kiln, rag pavilions, small stone huts "
                        "and a little roadside shrine, so it is not only tents. No people and no animals out on the "
                        "ground."),
}
TAIL = """

Crisp pixel art in a late 16 bit console style, the same pixel size and outline style as image 2, hard pixel edges, flat colour clusters of two to four shades per material, glow drawn as two or three flat bands of colour, no painterly brushwork and no soft gradients. The picture has no lettering, no numbers and no people.

When the image is saved, reply with only its full file path."""


def prep():
    st = Image.open(ST / "stage-1.png").convert("RGB").resize((GW, BAND), Image.LANCZOS)
    g = Image.new("RGB", (GW, GH), (0, 0, 0))
    g.paste(st, (0, TOP))
    g.save(OUT / "guide.png")
    shutil.copy(CAMP, OUT / "style_camp.png")
    for n, (_, idea) in IDEAS.items():
        (OUT / ("prompt_%d.txt" % n)).write_text(HEAD + idea + TAIL, encoding="utf-8")


def paint():
    start = time.time()
    procs = {}
    for n in IDEAS:
        cmd = [str(CODEX), "exec", "-m", "gpt-6-astra", "--sandbox", "read-only", "--skip-git-repo-check", "-C", str(OUT),
               "-i", str(OUT / "guide.png"), "-i", str(OUT / "style_camp.png"), "-o", str(OUT / ("last_%d.txt" % n))]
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
        if not found and GEN.exists():
            new = sorted((f for f in GEN.rglob("*.png") if f.stat().st_mtime >= start - 5 and f not in taken),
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


def fighters():
    """The old test fight's fighters and their shadows, as the pixels that differ from the empty stage."""
    a = np.asarray(Image.open(ST / "stage-1.png").convert("RGB")).astype(int)
    b = np.asarray(Image.open(ST / "stage-1-test-fight.png").convert("RGB")).astype(int)
    m = np.abs(a - b).max(2) > 0
    return b, m


def crop(n):
    im = Image.open(OUT / ("paint_%d.png" % n)).convert("RGB")
    w, h = im.size
    band = round(w * H / W)
    top = (h - band) // 2
    im = im.crop((0, top, w, top + band)).resize((W, H), Image.LANCZOS)
    im.save(OUT / ("take_%d.png" % n))
    b, m = fighters()
    a = np.asarray(im).copy()
    a[m] = b[m]
    Image.fromarray(a.astype(np.uint8)).save(OUT / ("take_%d_fight.png" % n))
    return a


def sheet():
    font = ImageFont.truetype("arialbd.ttf", 34)
    tiles = [("NOW", np.asarray(Image.open(ST / "stage-1-test-fight.png").convert("RGB")))]
    for n, (name, _) in IDEAS.items():
        p = OUT / ("take_%d_fight.png" % n)
        if p.exists():
            tiles.append(("%d  %s" % (n, name), np.asarray(Image.open(p).convert("RGB"))))
    half = [Image.fromarray(t).resize((W // 2, H // 2), Image.LANCZOS) for _, t in tiles]
    sh = Image.new("RGB", (W + 12, H + 12), (255, 255, 255))
    for k, (im, (lab, _)) in enumerate(zip(half, tiles)):
        x, y = (k % 2) * (W // 2 + 12), (k // 2) * (H // 2 + 12)
        sh.paste(im, (x, y))
        d = ImageDraw.Draw(sh)
        d.rectangle((x, y, x + 24 + d.textlength(lab, font=font), y + 48), fill=(0, 0, 0))
        d.text((x + 12, y + 6), lab, fill=(255, 230, 120), font=font)
    sh.save(OUT / "sheet.png")
    print("sheet", OUT / "sheet.png")


if __name__ == "__main__":
    prep()
    paint()
    for n in IDEAS:
        if (OUT / ("paint_%d.png" % n)).exists():
            crop(n)
    sheet()
