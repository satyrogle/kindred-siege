"""Bloodridge stage 1: the sky wedge at the top left tile seam, redone with PixelLab (Jacob, 18 Nov 2026: "yes pixel
lab", then "go"). The wedge is tile edge drift: near the seam the left tile's sky runs darker and the middle tile's
lighter, though their sky means agree within 2. So one new piece is drawn centred ON the seam (x 400..656, y 0..176,
1 generation, his 9 Nov settings, from the GPT take at 2x), its colours snapped to the stage's own 238, and only its sky
pixels go in, faded in over 32 px at its left, right and bottom edges with an 8x8 ordered dither (a pixel art fade, no
blur, no new colours). Objects in the box (the obelisk top, the boat's bow) keep their old pixels.
python s4_sky.py prep    -> pixel/sky_in.png (512x352 to upload)
python s4_sky.py apply   -> pixel/stage1_px_v3.png, pixel/sky_compare.png, then the smooth loop on it in cycle4/"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
PX = HERE / "pixel"
BOX = (400, 0, 656, 176)
FADE = 32
BAYER = np.array([[0, 32, 8, 40, 2, 34, 10, 42], [48, 16, 56, 24, 50, 18, 58, 26], [12, 44, 4, 36, 14, 46, 6, 38],
                  [60, 28, 52, 20, 62, 30, 54, 22], [3, 35, 11, 43, 1, 33, 9, 41], [51, 19, 59, 27, 49, 17, 57, 25],
                  [15, 47, 7, 39, 13, 45, 5, 37], [63, 31, 55, 23, 61, 29, 53, 21]]) / 64.0 + 1 / 128.0


def prep():
    x0, y0, x1, y1 = BOX
    take = Image.open(HERE / "round2" / "take_3.png").convert("RGB")
    take.crop(BOX).resize(((x1 - x0) * 2, (y1 - y0) * 2), Image.LANCZOS).save(PX / "sky_in.png")
    print("sky_in.png", (x1 - x0) * 2, (y1 - y0) * 2)


def jump_across_seam(img):
    import s1_pixel as P
    t00, t01 = P.load(0, 0), P.load(0, 1)
    path, _ = P.seam_cols(t00[:, -80:], t01[:, :80])
    sky = img[..., 2] > img[..., 1] + 14
    d = []
    for y in range(0, 110):
        x = 432 + int(path[y])
        if sky[y, x] and sky[y, x - 1]:
            d.append(np.abs(img[y, x] - img[y, x - 1]).sum())
    return float(np.mean(d))


def apply_patch():
    x0, y0, x1, y1 = BOX
    still = np.asarray(Image.open(PX / "stage1_px_v2.png").convert("RGB")).astype(np.int32)
    patch = np.asarray(Image.open(PX / "sky_out.png").convert("RGB").resize((x1 - x0, y1 - y0), Image.NEAREST)).astype(np.int32)
    pal = np.unique(still.reshape(-1, 3), axis=0)
    flat = patch.reshape(-1, 3)
    idx = np.argmin(((flat[:, None, :] - pal[None, :, :]) ** 2).sum(2), axis=1)
    patch = pal[idx].reshape(patch.shape)
    region = still[y0:y1, x0:x1]
    sky_old = region[..., 2] > region[..., 1] + 14
    sky_new = patch[..., 2] > patch[..., 1] + 14
    yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0]
    w = np.minimum.reduce([np.clip(xx / FADE, 0, 1), np.clip((x1 - x0 - 1 - xx) / FADE, 0, 1),
                           np.clip((y1 - y0 - 1 - yy) / FADE, 0, 1)])
    take = (w > BAYER[(yy + y0) % 8, (xx + x0) % 8]) & sky_old & sky_new
    out = still.copy()
    out[y0:y1, x0:x1][take] = patch[take]
    before, after = jump_across_seam(still), jump_across_seam(out)
    print("sky pixels replaced: %d; jump across the old seam %.1f -> %.1f (normal sky 3.5); colours %d"
          % (int(take.sum()), before, after, len(np.unique(out.reshape(-1, 3), axis=0))))
    Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(PX / "stage1_px_v3.png")
    a = Image.fromarray(still.astype(np.uint8)).crop((360, 0, 700, 200)).resize((680, 400), Image.NEAREST)
    b = Image.fromarray(out.astype(np.uint8)).crop((360, 0, 700, 200)).resize((680, 400), Image.NEAREST)
    s = Image.new("RGB", (1370, 400), (255, 255, 255))
    s.paste(a, (0, 0))
    s.paste(b, (690, 0))
    s.save(PX / "sky_compare.png")
    return out


def render(v3):
    import s1_run as RUN
    RUN.M.fixed_still = lambda: (v3, ["still v3: v2 plus the PixelLab sky patch over the top left seam"])
    import s2_cycle as C2
    plain_glow = C2.Glow
    import s3_fix as F                         # brings StarsSolid; it also sets the snap and its own folder
    C2.Glow = plain_glow                       # Jacob picked loop 1, the smooth one (no snap)
    C2.StarsAll = F.StarsSolid
    C2.OUT = HERE / "cycle4"
    (C2.OUT / "frames").mkdir(parents=True, exist_ok=True)
    C2.render()


if __name__ == "__main__":
    if sys.argv[1] == "prep":
        prep()
    else:
        render(apply_patch())
