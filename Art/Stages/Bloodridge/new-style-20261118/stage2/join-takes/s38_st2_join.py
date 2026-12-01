"""Bloodridge stage 2, the forest and the floor as one picture. Jacob, 20 Nov 2026, on v5: "units are lost in the
background and also the bgs look pasted onto each other layer 2 and layer 1 are literally pasted", then "go" to: one
GPT paint of the bottom of the forest and the whole floor together, the sand running in under the trees with trunks at
different depths and shade pooling at their feet, the far floor hazy and duller, the floor dull and dusty like stage
1's sand, the walk area clear, everything above the trunks as it is; two takes for him to pick.
Why it read pasted (measured on v5): every tree stood on one ruler line (the darkest row under the trees is y 361 or
362 in almost every column; stage 1's wall foot wanders 270 to 310), and the forest and floor were equally strong in
colour (saturation 0.70 and 0.68; stage 1 dulls its back to 0.45 against a 0.59 floor).
python s38_st2_join.py block    -> st2/join/block.png (the plan GPT paints over), block_men.png
python s38_st2_join.py paint    -> st2/join/take_1.png, take_2.png, sheet.png (v5, takes, with the v43 men on)"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T
import s22_stage2e as S22
import s26_st2_live as L

ST2 = HERE / "st2"
OUT = ST2 / "join"
OUT.mkdir(parents=True, exist_ok=True)
V5 = ST2 / "stage2_px_v5.png"
S1 = HERE / "pixel" / "stage1_px_v8.png"
W, H = 1376, 768
FOOT = 362                       # the ruler line the trees stand on
YY, XX = np.mgrid[0:H, 0:W]
LUMW = np.array([0.30, 0.59, 0.11])
FF = "C:/Users/jacob/Desktop/PR/dark-lattice-site/node_modules/ffmpeg-static/ffmpeg.exe"
WATCH = [(62, 284, 168, 370), (357, 294, 463, 370), (972, 294, 1078, 370), (1217, 294, 1323, 370)]


def smooth_noise(shape, scale, seed):
    r = np.random.default_rng(seed)
    g = r.random((shape[0] // scale + 3, shape[1] // scale + 3))
    im = Image.fromarray((g * 255).astype(np.uint8)).resize((shape[1] + 3 * scale, shape[0] + 3 * scale),
                                                            Image.BICUBIC)
    return np.asarray(im).astype(float)[:shape[0], :shape[1]] / 255.0


def keep_masks():
    near = L.dil(np.load(ST2 / "near_mask.npy"), 1)
    watch = np.zeros((H, W), bool)
    for (x0, y0, x1, y1) in WATCH:
        watch[y0:y1, x0:x1] = True
    return near, watch


def block():
    v5 = np.asarray(Image.open(V5).convert("RGB")).astype(float)
    s1 = np.asarray(Image.open(S1).convert("RGB")).astype(float)
    near, watch = keep_masks()
    img = v5.copy()
    lum = v5 @ LUMW
    floor = (YY >= FOOT) & ~near
    # 1 the floor toward stage 1's dull dusty sand: each channel's mean and spread matched to stage 1's floor
    f5, f1 = v5[floor], s1[(YY >= 330) & (YY < 740)]
    m5, s5, m1, s1d = f5.mean(0), f5.std(0), f1.mean(0), f1.std(0)
    img[floor] = (v5[floor] - m5) / s5 * s1d + m1
    # 2 haze on the far floor: lighter, duller, a little pink grey, fading out by y 480
    haze = s1[300:340].reshape(-1, 3).mean(0) * 1.08
    w = np.clip(1 - (YY - FOOT) / 118.0, 0, 1) ** 1.4 * 0.42
    hz = floor & (w > 0)
    img[hz] = img[hz] * (1 - w[hz, None]) + haze * w[hz, None]
    # 3 the sand runs in under the trees: the dark thicket between trunks and bushes, below a ragged top that wanders
    #   316 to 352 by column, becomes sand fading into the forest's shade (thin dark outlines kept: only wide dark
    #   areas, opened 2 px, are open ground)
    top = 316 + 36 * smooth_noise((1, W), 26, 5)[0]
    dark = (lum < 62) & (YY >= 300) & (YY <= FOOT + 1) & ~near & ~watch
    dark = L.dil(L.ero(dark, 2), 2) & dark
    sand_far = img[(YY >= FOOT + 2) & (YY < FOOT + 14) & ~near].reshape(-1, 3).mean(0)
    shade = np.array([58, 30, 52], float)
    t = np.clip((YY - top[None, :]) / np.maximum(1, FOOT - top[None, :]), 0, 1)
    open_ = dark & (YY >= top[None, :])
    n = smooth_noise((H, W), 6, 11)
    k = (t ** 1.3)[..., None]
    img[open_] = (shade * (1 - k) + sand_far * k * (0.92 + 0.12 * n[..., None]))[open_]
    # 4 shade pools at the foot of every trunk, bush and figure that reaches the old line: a soft violet pool spreading
    #   onto the sand, wider than the foot
    base_cols = (lum[FOOT - 3] >= 62) | watch[FOOT - 3]
    pools = Image.new("L", (W, H), 0)
    dp = ImageDraw.Draw(pools)
    x = 0
    while x < W:
        if base_cols[x] and not near[FOOT - 3, x]:
            x1 = x
            while x1 < W and base_cols[x1]:
                x1 += 1
            wdt = x1 - x
            if wdt >= 6:
                cx = (x + x1) / 2
                dp.ellipse((cx - wdt * 0.9 - 6, FOOT - 4, cx + wdt * 0.9 + 6, FOOT + 10 + wdt * 0.12), fill=150)
            x = x1
        x += 1
    pm = (np.asarray(pools) / 255.0) * (YY >= FOOT - 2) * ~near
    img = img * (1 - pm[..., None]) + (img * np.array([0.62, 0.55, 0.78])) * pm[..., None]
    # 5 canopy dapple only in the first steps of sand under the trees
    dap = (smooth_noise((H, W), 7, 23) > 0.6) & (YY >= FOOT) & (YY < FOOT + 22 + 18 * smooth_noise((H, W), 60, 2)) \
        & ~near
    img[dap] = img[dap] * np.array([0.84, 0.80, 0.90])
    img[near] = v5[near]
    out = img.clip(0, 255).astype(np.uint8)
    Image.fromarray(out).save(OUT / "block.png")
    men_preview(OUT / "block.png", OUT / "block_men.png")
    print("block: floor mean %s -> %s, haze %s, open sand under the trees %d px"
          % (m5.astype(int).tolist(), m1.astype(int).tolist(), haze.astype(int).tolist(), int(open_.sum())))


def men_layer(t=5.0):
    """The v43 men at t s, cut from the stage 2 film: where the film differs from the stage's own live frame."""
    p = OUT / ("men_%.0f.npz" % t)
    if p.exists():
        z = np.load(p)
        return z["rgb"], z["m"]
    raw = subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-ss", "%.3f" % t, "-i",
                          str(ST2 / "simtest" / "fight1.mp4"), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-"], capture_output=True).stdout
    film = np.frombuffer(raw, np.uint8).reshape(1152, 2064, 3).astype(np.int32)
    files = sorted((ST2 / "live5" / "frames").glob("f*.png"))
    s = Image.open(files[(int(round(t * 60)) * 12 // 60) % len(files)]).convert("RGB")
    bg = np.asarray(s.resize((W * 3, H * 3), Image.NEAREST).resize((2064, 1152), Image.BOX)).astype(np.int32)
    m = np.abs(film - bg).sum(2) > 60
    m = L.fill_holes(L.dil(L.ero(m, 1), 1))
    np.savez_compressed(p, rgb=film.astype(np.uint8), m=m)
    return film.astype(np.uint8), m


def men_preview(src, dst, t=5.0):
    rgb, m = men_layer(t)
    s = Image.open(src).convert("RGB")
    a = np.asarray(s.resize((W * 3, H * 3), Image.NEAREST).resize((2064, 1152), Image.BOX)).copy()
    a[m] = rgb[m]
    Image.fromarray(a).save(dst)
    return a


PROMPT = """You are the lead pixel artist on a dark fantasy pixel art game. You paint finished battle stage backgrounds: side view arenas where two squads fight on the open ground. Crisp, readable pixel art with clean edges and a limited palette.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels. Image 1 is this stage with the change blocked in; the black bands at the top and bottom of both images are not part of them, leave them plain black. Image 2 is the first stage of the same region, finished: use it for the pixel style, the pixel size and above all for the colour of its ground.

Keep exactly as they are in image 1: the sky, the eclipse, the citadel, the red canyon cliffs and the cave mouth, the tops of the thorn trees with their skulls and bandages, the palm crowns, the four hooded figures standing at the forest edge, the palms and pink tamarisk in the near left and near right corners, and the old stone road running to the cave. Same places, sizes and shapes.

What changes is where the forest meets the ground. This is a small desert forest and its trees grow out of the same sand as the open ground: the sand runs in between and behind the trunks and bushes and fades into the deep violet shade of the forest, so the forest edge is ragged and uneven, never a straight line. Some trunks stand a little forward on the sand, some further back. At every trunk, bush and hooded figure, roots and feet sit in the sand and a pool of cool violet shade spreads out onto it. Leaf shade dapples only the first few steps of sand under the trees.

The open ground: the same dull, dusty, sun faded sand as image 2, not bright orange; a calm narrow range of muted mid tones so the small fighters standing on it read clearly. Far away, near the trees, the ground is hazed by dusty evening air: lighter, duller and softer, with less contrast, so the forest sits behind the ground in the distance. Low soft drifts and the long palm shadows stay as in image 1. The open ground stays empty: no rocks, no props, no litter on it.

Crisp pixel art in a late 16 bit console style, the same pixel size and outline style as image 2, hard pixel edges, flat colour clusters of two to four shades per material, no painterly brushwork, no soft gradients, no lettering, no people other than the hooded figures already there.

When the image is saved, reply with only its full file path."""


def paint():
    T.OUT = S22.OUT = OUT
    S22.band(OUT / "block.png").save(OUT / "guide.png")
    S22.band(S1).save(OUT / "style_camp.png")
    T.IDEAS = {1: ("JOIN A", ""), 2: ("JOIN B", "")}
    for n in T.IDEAS:
        (OUT / ("prompt_%d.txt" % n)).write_text(PROMPT, encoding="utf-8")
    T.paint()
    sheet()


def sheet():
    tiles = [("V5 NOW", ST2 / "stage2_px_v5.png")]
    for n in (1, 2):
        if (OUT / ("paint_%d.png" % n)).exists():
            S22.crop(n)
            tiles.append(("TAKE %d" % n, OUT / ("take_%d.png" % n)))
    font = ImageFont.truetype("arialbd.ttf", 30)
    tw, th = 1032, 576
    sh = Image.new("RGB", (tw, len(tiles) * (th + 8)), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    for k, (lab, p) in enumerate(tiles):
        a = men_preview(p, OUT / ("men_%d.png" % k))
        sh.paste(Image.fromarray(a).resize((tw, th), Image.LANCZOS), (0, k * (th + 8)))
        d.rectangle((0, k * (th + 8), 24 + d.textlength(lab, font=font), k * (th + 8) + 42), fill=(0, 0, 0))
        d.text((12, k * (th + 8) + 4), lab, fill=(255, 230, 120), font=font)
    sh.save(OUT / "sheet.png")
    print("sheet", OUT / "sheet.png")


if __name__ == "__main__":
    {"block": block, "paint": paint, "sheet": sheet}[sys.argv[1]]()
