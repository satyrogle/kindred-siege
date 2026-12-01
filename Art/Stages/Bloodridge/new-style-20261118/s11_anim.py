"""Bloodridge stage 1, moving layers pass: cloth, sails and the ox as drawn loops. Each piece is cropped from the stage
at 1x and animated in place by PixelLab's PixMiniMax (first and last frame pinned to the crop, so the loop joins),
then snapped back to the crop's own colours.
python s11_anim.py crops ['{overrides}']  -> anim/in/<name>.png, anim/boxes.json (box, motion text, timing)
    overrides: {"<name>": {"box": [x0, y0, x1, y1], "hold": 2, "mode": "loop"|"pingpong", ...}, "<name>": null}
python s11_anim.py build [name ...]       -> anim/<name>/loop.npz, anim/<name>/sheet.png, anim/report.txt
Frames come back into anim/out/<name>/f0.png .. f<n>.png (f0 is PixelLab's copy of the input; it is skipped)."""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE / "anim"
(OUT / "in").mkdir(parents=True, exist_ok=True)
(OUT / "out").mkdir(parents=True, exist_ok=True)
V7 = HERE / "pixel" / "stage1_px_v7.png"
WIND = "in a steady wind from the left"
CLOTH = "the cloth sways and ripples gently %s, poles, ropes and everything else stay perfectly still" % WIND
ENT = {
    "ox": dict(box=[52, 152, 144, 214], desc="the ox breathes slowly, flicks its tail and dips its head a little, its "
               "legs and the harness stay in place", subject="a shaggy pack ox in harness", direction="west"),
    "banner_caravan": dict(box=[268, 190, 306, 244], desc=CLOTH, subject="a small red cloth banner on a pole"),
    "banner_left": dict(box=[428, 164, 480, 260], desc=CLOTH, subject="a long red sun banner hanging from a crossbar"),
    "tents": dict(box=[896, 166, 1124, 258], desc="the tent canvas and the hanging red banners ripple and sway gently "
                  "%s, poles, ropes and crates stay perfectly still" % WIND,
                  subject="a row of canvas tents with red sun banners on poles"),
    "tower": dict(box=[1256, 64, 1350, 124], desc="the cloth canopy on top of the watch tower flaps gently %s, the "
                  "wooden frame stays perfectly still" % WIND, subject="the cloth canopy of a wooden watch tower"),
    "boat1": dict(box=[168, 4, 404, 100], desc="the red sail billows and ripples %s and the pennants flutter, the "
                  "hull stays perfectly still" % WIND, subject="a flying wooden sky ship with a red sun sail",
                  direction="east"),
    "boat2": dict(box=[700, 20, 848, 84], desc="the red sail billows and ripples %s, the hull stays perfectly still"
                  % WIND, subject="a small flying wooden sky ship with a red sail", direction="east"),
    "boat3": dict(box=[1144, 38, 1264, 94], desc="the red sail billows and ripples %s, the hull stays perfectly still"
                  % WIND, subject="a small flying wooden sky ship with a red sail", direction="east"),
    "wall_left": dict(box=[0, 238, 250, 282], desc="the cloth drapes hanging between the posts sway gently %s, the "
                      "skulls, posts and stones stay perfectly still" % WIND,
                      subject="a stone wall top with ox skulls on posts and hanging cloth drapes"),
}
for e in ENT.values():
    e.setdefault("direction", "south")
    e.setdefault("view", "side")
    e.setdefault("hold", 2)
    e.setdefault("mode", "loop")
    e.setdefault("frames", 8)


def snap(cols, pal):
    out = np.empty((len(cols), 3), np.int64)
    pal = pal.astype(np.float64)
    for i in range(0, len(cols), 4096):
        c = cols[i:i + 4096].astype(np.float64)
        d = ((c[:, None, :] - pal[None, :, :]) ** 2).sum(2)
        out[i:i + 4096] = pal[np.argmin(d, 1)].astype(np.int64)
    return out


def dil(m, n=1):
    for _ in range(n):
        m = m | np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)
    return m


def boxes():
    return json.loads((OUT / "boxes.json").read_text(encoding="utf-8"))


def crops(argv):
    ents = {k: dict(v) for k, v in ENT.items()}
    if (OUT / "boxes.json").exists():
        ents.update(boxes())
    if argv:
        for k, v in json.loads(argv[0]).items():
            if v is None:
                ents.pop(k, None)
            else:
                ents.setdefault(k, {}).update(v)
    v7 = Image.open(V7).convert("RGB")
    for name, e in ents.items():
        v7.crop(tuple(e["box"])).save(OUT / "in" / ("%s.png" % name))
        x0, y0, x1, y1 = e["box"]
        print("%-15s box %s  %d x %d" % (name, e["box"], x1 - x0, y1 - y0))
    (OUT / "boxes.json").write_text(json.dumps(ents, indent=1), encoding="utf-8")


def fill_rows(img, hole):
    """Each hole pixel takes the nearest pixel in its row that is not in the hole (inside the crop)."""
    out = img.copy()
    w = img.shape[1]
    idx = np.arange(w)
    for y in np.unique(np.nonzero(hole)[0]):
        ok = ~hole[y]
        if not ok.any():
            continue
        lft = np.maximum.accumulate(np.where(ok, idx, -1))
        rgt = np.minimum.accumulate(np.where(ok, idx, w)[::-1])[::-1]
        use_l = (lft >= 0) & ((idx - lft <= rgt - idx) | (rgt >= w))
        near = np.where(use_l, lft, np.clip(rgt, 0, w - 1))
        out[y, hole[y]] = img[y, near[hole[y]]]
    return out


def build(names):
    ents = boxes()
    rep = []
    for name in (names or list(ents)):
        e = ents[name]
        src = OUT / "out" / name
        files = sorted(src.glob("f*.png"), key=lambda p: int(p.stem[1:])) if src.exists() else []
        if len(files) < 3:
            rep.append("%-15s no frames yet" % name)
            continue
        x0, y0, x1, y1 = e["box"]
        w, h = x1 - x0, y1 - y0
        crop = np.asarray(Image.open(OUT / "in" / ("%s.png" % name)).convert("RGB")).astype(np.int64)
        pal = np.unique(crop.reshape(-1, 3), axis=0)
        frames = []
        for p in files[1:]:
            im = Image.open(p).convert("RGBA")
            if im.size != (w, h):
                im = im.resize((w, h), Image.NEAREST)
            a = np.asarray(im).astype(np.int64)
            op = a[..., 3] > 127
            fr = np.zeros((h, w, 4), np.uint8)
            if op.any():
                fr[op, :3] = snap(a[op, :3], pal).astype(np.uint8)
            fr[op, 3] = 255
            frames.append(fr)
        frames = np.stack(frames)
        union = (frames[..., 3] > 0).any(0)
        steps = [int(((frames[k, ..., 3] > 0) != (frames[k - 1, ..., 3] > 0)).sum()
                     + ((frames[k, ..., :3] != frames[k - 1, ..., :3]).any(2) & (frames[k, ..., 3] > 0)).sum())
                 for k in range(1, len(frames))]
        last_vs_crop = (frames[-1, ..., 3] > 0) & (np.abs(frames[-1, ..., :3].astype(np.int64) - crop).sum(2) > 30)
        ys, xs = np.nonzero(union)
        rep.append("%-15s %d frames %dx%d; subject %d px (%.0f%% of the box), bbox x %d..%d y %d..%d; px changed a "
                   "step: %s; last frame off the crop at %d px; mode %s, hold %d"
                   % (name, len(frames), w, h, int(union.sum()), 100.0 * union.mean(), xs.min(), xs.max(), ys.min(),
                      ys.max(), steps, int(last_vs_crop.sum()), e["mode"], e["hold"]))
        d = OUT / name
        d.mkdir(exist_ok=True)
        np.savez_compressed(d / "loop.npz", frames=frames, box=np.array(e["box"]), hold=e["hold"],
                            mode=np.array(e["mode"]))
        # the sheet: the crop, the crop with the subject taken out, then every frame in place, at a readable scale
        hole = dil(union, 1)
        back = fill_rows(crop, hole)
        tiles = [crop, back]
        for fr in frames:
            t = back.copy()
            m = fr[..., 3] > 0
            t[m] = fr[m, :3]
            tiles.append(t)
        s = max(1, min(4, 360 // max(w, 1)))
        cols = 4
        rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (cols * (w * s + 6), rows * (h * s + 6)), (255, 255, 255))
        for k, t in enumerate(tiles):
            im = Image.fromarray(t.clip(0, 255).astype(np.uint8)).resize((w * s, h * s), Image.NEAREST)
            sh.paste(im, ((k % cols) * (w * s + 6), (k // cols) * (h * s + 6)))
        sh.save(d / "sheet.png")
    (OUT / "report.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    if sys.argv[1] == "crops":
        crops(sys.argv[2:])
    elif sys.argv[1] == "build":
        build(sys.argv[2:])
