"""Bloodridge stage 2 recoloured onto stage 1's colours, shapes kept. Jacob, 20 Nov 2026: three sand colours turned down
("none"), then his answer "Stage 1's colours": recolour the forest, trees and floor together onto stage 1's approved
palette so the two stages read as one place; "go" to: two GPT recolours of take 1 (the forest standing on the sand,
st2/join/take_1.png) with stage 1 as the colour reference, the way the War Roll recolour was done, and a third built
in code (each band of stage 2 matched to the same band of stage 1 in Lab, then snapped onto stage 1's own colours).
The hex values in the prompt are sampled from stage 1 per material (median cut, most used first), not chosen.
python s41_st2_recolour.py paint   -> st2/recolour/take_1.png, take_2.png (GPT)
python s41_st2_recolour.py code    -> st2/recolour/take_3.png
python s41_st2_recolour.py sheet   -> st2/recolour/sheet.png (all three with the v43 men at 1.5x)"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T
import s22_stage2e as S22
import s38_st2_join as J
import s40_st2_colour as C

ST2 = HERE / "st2"
OUT = ST2 / "recolour"
OUT.mkdir(parents=True, exist_ok=True)
TAKE = ST2 / "join" / "take_1.png"
S1 = HERE / "pixel" / "stage1_px_v8.png"
W, H = 1376, 768
YY, XX = np.mgrid[0:H, 0:W]

PROMPT = """You are the lead pixel artist on a dark fantasy pixel art game. You recolour finished battle stages so that every stage of one region shares one look. When you recolour a picture you keep every shape exactly where it is.

Use your image generation tool to create ONE new image, 1536 x 1024 pixels: a recolour of image 1. The black bands at the top and bottom of both images are not part of them; leave them plain black. Image 1 is stage 2 of the region, a small desert forest on the road to a cave. Image 2 is stage 1 of the same region, the border gate, finished and approved: the whole of image 1 takes its colours from image 2. Match image 2's colours and how light and dark it is, not its content.

Keep everything in image 1 exactly as it is drawn: the same composition, every object the same size, shape and place, the same 16 bit pixel art style, the same wide picture shape. Keep the sky and its clouds, the eclipse, the citadel on the far hill, the canyon cliffs and the cave mouth, the thorn trees with their skulls and bandages, the palms, the bushes, the four hooded figures, the old stone road, the sand between the trees and the open ground, the long palm shadows, and the palms and bushes in the near corners. No characters, no text, no interface.

Change only the colours, like this, each from image 2:

The sky becomes image 2's sky: deep indigo blue violet (#3D467B, #3A3E6E, #423C6A) with lavender clouds (#685987, #666098, #936E9B), and red only close around the eclipse.

The canyon cliffs recede like image 2's distant mesas: dusky lavender violet (#594B75, #6B5882, #604F79) with warm rose red light only on their tops and edges (#7C4D65, #8E5F80). The cave mouth stays near black.

The dark thicket behind the trees becomes image 2's dark wall stone: charcoal plum (#2E1C23, #452D35, #3A272E, #180C0F).

The thorn tree bark and the palm trunks become image 2's pale bone and cloth: #ECBB8B in the light, #B87C5E and #936454 in shade. The bandages are the cream of image 2's drapes (#C48864), the ram skulls its bone.

The pink bushes become image 2's deep banner red, muted: #9C4229 in the light, #5A1D21 and #391D1C in shade.

The palm crowns turn a dull dark olive khaki, no brighter than image 2's canvas in shade (#633E42, #8F5742 are image 2's canvas; keep the leaves just as dull).

The hooded figures stay dark cloth, their eyes small embers.

The sand, between the trees and on the open ground, is exactly image 2's sand: #CC7246, #BF6A46, #AE6349, #A25D49 in the light, and the violet brown of image 2's gate shadow in the shade (#5F3D4A, #593946, #684045). The road slabs are image 2's causeway stone (#9D5843, #B56343, #8E4D39).

Shade every surface in two or three flat tones from that one small palette. The open ground stays calm and muted so the small fighters standing on it read clearly.

Do not write code, run commands, or create or edit any files. When the image is made, reply with only its full file path."""


def paint():
    T.OUT = S22.OUT = OUT
    S22.band(TAKE).save(OUT / "guide.png")
    S22.band(S1).save(OUT / "style_camp.png")
    T.IDEAS = {1: ("RECOLOUR A", ""), 2: ("RECOLOUR B", "")}
    for n in T.IDEAS:
        (OUT / ("prompt_%d.txt" % n)).write_text(PROMPT, encoding="utf-8")
    T.paint()
    for n in T.IDEAS:
        if (OUT / ("paint_%d.png" % n)).exists():
            S22.crop(n)


def to_lab(rgb):
    c = rgb / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def from_lab(lab):
    fy = (lab[..., 0] + 16) / 116
    fx, fz = fy + lab[..., 1] / 500, fy - lab[..., 2] / 200
    f = np.stack([fx, fy, fz], -1)
    xyz = np.where(f ** 3 > 0.008856, f ** 3, (f - 16 / 116) / 7.787) * np.array([0.95047, 1.0, 1.08883])
    M = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
    c = xyz @ M.T
    c = np.where(c > 0.0031308, 1.055 * np.clip(c, 0, None) ** (1 / 2.4) - 0.055, 12.92 * c)
    return (c * 255).clip(0, 255)


def code():
    t1 = np.asarray(Image.open(TAKE).convert("RGB")).astype(float)
    s1 = np.asarray(Image.open(S1).convert("RGB")).astype(float)
    sand = C.sand_mask(t1)
    bands2 = {"sky": (YY < 140) & ~sand, "back": (YY >= 140) & ~sand, "floor": sand}
    bands1 = {"sky": YY < 110, "back": (YY >= 110) & (YY < 300), "floor": YY >= 300}
    L2, L1 = to_lab(t1), to_lab(s1)
    out = L2.copy()
    for k in bands2:
        a, b = L2[bands2[k]], L1[bands1[k]]
        out[bands2[k]] = (a - a.mean(0)) / (a.std(0) + 1e-6) * b.std(0) + b.mean(0)
    pal = np.unique(s1.reshape(-1, 3), axis=0)
    pl = to_lab(pal)
    flat = out.reshape(-1, 3)
    idx = np.empty(len(flat), int)
    for i in range(0, len(flat), 8192):
        idx[i:i + 8192] = np.argmin(((flat[i:i + 8192, None] - pl[None]) ** 2).sum(2), 1)
    img = pal[idx].reshape(H, W, 3).astype(np.uint8)
    Image.fromarray(img).save(OUT / "take_3.png")
    print("take 3: %d of stage 1's %d colours used" % (len(np.unique(idx)), len(pal)))


def sheet():
    labs = {1: "1  GPT RECOLOUR A", 2: "2  GPT RECOLOUR B", 3: "3  BANDS MATCHED TO STAGE 1, ITS OWN COLOURS"}
    font = ImageFont.truetype("arialbd.ttf", 30)
    tw, th = 1032, 576
    tiles = [n for n in labs if (OUT / ("take_%d.png" % n)).exists()]
    sh = Image.new("RGB", (tw, len(tiles) * (th + 8)), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    for k, n in enumerate(tiles):
        a = J.men_preview(OUT / ("take_%d.png" % n), OUT / ("men_%d.png" % n))
        y = k * (th + 8)
        sh.paste(Image.fromarray(a).resize((tw, th), Image.LANCZOS), (0, y))
        d.rectangle((0, y, 24 + d.textlength(labs[n], font=font), y + 42), fill=(0, 0, 0))
        d.text((12, y + 4), labs[n], fill=(255, 230, 120), font=font)
    sh.save(OUT / "sheet.png")
    print("sheet", OUT / "sheet.png")


if __name__ == "__main__":
    {"paint": paint, "code": code, "sheet": sheet}[sys.argv[1]]()
