"""Bloodridge stage 1, floor pass 2 follow up (Jacob, 18 Nov 2026: "go"):
1 Near props back as their own layer: cut from the v3 still inside their known boxes (the broken pylon block, both near
  edge braziers, the bottom left block, the jars, the tribute heap and its obelisk, the wall's foot), as everything that
  is not the old pale sand, plus their contact shadows.
2 Sand back toward violet: each floor colour moves 60% toward the mean colour the GPT take (the one picked for its
  violet sand) has where that colour sits. One colour in, one colour out, so the palette does not grow.
3 Roots calmer where the fighters stand: in the fight band, pixels 40 or more below the band's median luminance move a
  third of the way to the median colour, snapped back to the floor's own colours.
4 Layers for the Spells chat (layers/): floor (no props, no fighters), props, roots (transparent), spent (the roots
  pulled out: sand filled from the row, a shadowed trench and a lit near lip), light and shadow masks, the fight rows
  with a fighter's height at each, and the floor's 16 colour palette as hex.
5 Fires: the drawn flames' near black outline becomes the fire ramp's darkest red (pixel-spells: light sources get no
  black outline), then the loop is rendered on the new still (cycle6/).
python s8_v5.py -> pixel/stage1_px_v5.png, layers/, fx2/, cycle6/, layers/sheet.png"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageSequence

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T
import s1_motion as MO

PX, F7, LAY = HERE / "pixel", HERE / "floor7", HERE / "layers"
LAY.mkdir(exist_ok=True)
W, H, Y0 = 1376, 768, 296
LUMW = np.array([0.30, 0.59, 0.11])
YY, XX = np.mgrid[0:H, 0:W]
PROP_BOXES = [(80, 310, 190, 410), (0, 370, 50, 530), (1320, 300, W, 530), (0, 690, 150, H), (1250, 630, W, H),
              (1100, 180, W, 345), (380, 250, 470, 320), (0, 262, W, 300)]


def key(a):
    return a[..., 0] * 65536 + a[..., 1] * 256 + a[..., 2]


def unkey(k):
    return np.stack([k >> 16, (k >> 8) & 255, k & 255], -1)


def nearest(cols, pal):
    idx = np.argmin(((cols[:, None, :] - pal[None, :, :]) ** 2).sum(2), axis=1)
    return pal[idx]


def props_mask(v3):
    band = v3[400:700, 300:1000].reshape(-1, 3)
    sand = np.median(band, axis=0)
    dist = np.abs(v3 - sand).sum(2)
    lum = v3 @ LUMW
    boxes = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in PROP_BOXES:
        boxes[y0:y1, x0:x1] = True
    non = (dist > 45) & boxes
    keep = np.zeros((H, W), bool)
    for ys, xs in MO.components(non, 60):
        keep[ys, xs] = True
    shadow = (dist < 110) & (lum < sand @ LUMW - 12) & MO.dilate(keep, 8) & boxes
    return keep | shadow


def main():
    v3 = np.asarray(Image.open(PX / "stage1_px_v3.png").convert("RGB")).astype(np.int64)
    v4 = np.asarray(Image.open(PX / "stage1_px_v4.png").convert("RGB")).astype(np.int64)
    take = np.asarray(Image.open(F7 / "take_1.png").convert("RGB")).astype(np.int64)
    masks = np.load(F7 / "masks.npz")
    rep = []
    props = props_mask(v3)
    floor = (YY >= Y0) & ~props
    # 2 palette toward violet
    k4 = key(v4)
    out = v4.copy()
    ks = np.unique(k4[floor])
    lut = {}
    for k in ks:
        m = (k4 == k) & floor
        target = take[m].mean(0)
        c = unkey(np.array(k))
        lut[int(k)] = np.round(c + 0.6 * (target - c)).astype(np.int64)
    flat_k = k4[floor]
    out[floor] = np.array([lut[int(k)] for k in flat_k])
    pal = np.unique(out[floor].reshape(-1, 3), axis=0)
    rep.append("floor colours: %d before the shift, %d after" % (len(ks), len(pal)))
    # 3 calm the darkest root pixels in the fight band
    band = np.zeros((H, W), bool)
    band[330:700, 150:1230] = True
    band &= floor
    L = out @ LUMW
    med_l = np.median(L[band])
    med_c = np.median(out[band].reshape(-1, 3), axis=0)
    dark = band & (L < med_l - 40)
    moved = out[dark] + (med_c - out[dark]) / 3.0
    out[dark] = nearest(moved, pal.astype(float)).astype(np.int64)
    L2 = out @ LUMW
    rep.append("fight band: %d dark root px lifted; band luminance spread %.1f -> %.1f" %
               (int(dark.sum()), float(L[band].std()), float(L2[band].std())))
    # 1 props back
    out[props] = v3[props]
    rep.append("props restored: %d px" % int(props.sum()))
    Image.fromarray(out.astype(np.uint8)).save(PX / "stage1_px_v5.png")
    # 4 layers
    def rgba(img, m):
        a = np.zeros((H, W, 4), np.uint8)
        a[..., :3] = img.clip(0, 255).astype(np.uint8)
        a[..., 3] = np.where(m, 255, 0)
        return Image.fromarray(a)
    rgba(out, floor).save(LAY / "floor.png")
    rgba(v3, props).save(LAY / "props.png")
    roots = MO.dilate(masks["roots"], 3) & floor
    Lf = out @ LUMW
    bark = (Lf < np.median(Lf[floor]) - 30) & floor
    rep.append("roots layer: %d px; %.0f%% of the floor's dark bark pixels fall inside it (mask from the block in)" %
               (int(roots.sum()), 100.0 * (bark & roots).sum() / max(1, bark.sum())))
    rgba(out, roots).save(LAY / "roots.png")
    # spent: roots pulled out, sand filled from the row, then a trench (dark inside) with a lit near lip
    spent = out.copy()
    idx = np.arange(W)
    for y in np.unique(np.nonzero(roots)[0]):
        open_ = floor[y] & ~roots[y]
        lft = np.maximum.accumulate(np.where(open_, idx, -1))
        rgt = np.minimum.accumulate(np.where(open_, idx, W)[::-1])[::-1]
        use_l = (lft >= 0) & ((idx - lft <= rgt - idx) | (rgt >= W))
        near = np.where(use_l, lft, np.clip(rgt, 0, W - 1))
        spent[y, roots[y]] = out[y, near[roots[y]]]
    core = roots.copy()
    for _ in range(2):
        core = core & np.roll(core, 1, 0) & np.roll(core, -1, 0) & np.roll(core, 1, 1) & np.roll(core, -1, 1)
    lip = roots & ~np.roll(roots, -2, 0)                      # the bottom edge of each furrow, facing us
    spent[core] = nearest(spent[core] * 0.62, pal.astype(float)).astype(np.int64)
    spent[lip & ~core] = nearest(spent[lip & ~core] + (255 - spent[lip & ~core]) * 0.15, pal.astype(float)).astype(np.int64)
    rgba(spent, floor).save(LAY / "floor_spent.png")
    sh = masks["shadow"] & floor
    li = masks["light"]
    a = np.zeros((H, W, 4), np.uint8)
    a[sh] = (60, 40, 110, 90)
    a[li > 0] = (255, 170, 90, 0)
    a[..., 3][li > 0] = (li[li > 0] * 30).astype(np.uint8)
    Image.fromarray(a).save(LAY / "light_and_shadow.png")
    # fight rows and fighter heights, from the test fight's fighters
    b, m = T.fighters()
    rows = []
    for ys, xs in MO.components(m, 300):
        rows.append((int(ys.max()), int(ys.max() - ys.min() + 1), int((xs.min() + xs.max()) // 2)))
    rows.sort()
    rep.append("fighters (feet y, height px, centre x): %s" % rows)
    q = Image.fromarray(out.astype(np.uint8)).crop((0, Y0, W, H)).quantize(16, method=Image.Quantize.MEDIANCUT)
    p = q.getpalette()[:48]
    hexes = ["#%02X%02X%02X" % tuple(p[i:i + 3]) for i in range(0, 48, 3)]
    rep.append("floor palette (16, median cut): %s" % " ".join(hexes))
    # 5 fire outline: near black -> the fire ramp's darkest red
    fx2 = HERE / "fx2"
    fx2.mkdir(exist_ok=True)
    for gif in (HERE / "fx").glob("*.gif"):
        im = Image.open(gif)
        frs = []
        for fr in ImageSequence.Iterator(im):
            f = np.asarray(fr.convert("RGBA")).copy()
            lum = f[..., :3].astype(float) @ LUMW
            dk = (f[..., 3] > 127) & (lum < 45)
            f[dk, :3] = (122, 30, 20)
            frs.append(Image.fromarray(f))
        frs[0].save(fx2 / gif.name, save_all=True, append_images=frs[1:], duration=100, loop=0, disposal=2)
    rep.append("fires: outline recoloured in %d effects" % len(list(fx2.glob("*.gif"))))
    (LAY / "notes.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))
    render(out.astype(np.int32), fx2)
    sheet(out, spent, props, roots)


def render(still, fxdir):
    """s6_fx.main on a given still and effects folder (same logic: drawn fires replace the painted flames)."""
    import s1_run as RUN
    RUN.M.fixed_still = lambda: (still, ["still v5"])
    import s2_cycle as C2
    import s1_params as Q
    plain_glow = C2.Glow
    import s3_fix as F
    import s6_fx as S6
    C2.Glow = plain_glow
    C2.StarsAll = F.StarsSolid
    S6.FX = fxdir
    fxs = S6.load_fx()
    S = C2.S
    N, FPS = C2.N, C2.FPS
    hot = ((C2.R > 200) & (C2.G > 90) & (C2.B < 110) & (C2.R > C2.G + 40)) | ((C2.LUM > 200) & (C2.R > C2.B + 40))
    base = S.copy()
    replaced = []
    for e in fxs:
        for (x0, y0, x1, y1) in Q.FLAMES:
            if x0 <= e["x"] < x1 and y0 <= e["y"] <= y1 + 6:
                replaced.append((x0, y0, x1, y1))
                mm = np.zeros((H, W), bool)
                mm[y0:y1, x0:x1] = hot[y0:y1, x0:x1]
                for y in np.unique(np.nonzero(mm)[0]):
                    cool = [x for x in range(x0, x1) if not mm[y, x]]
                    for x in np.nonzero(mm[y])[0]:
                        if cool:
                            base[y, x] = S[y, min(cool, key=lambda c: abs(c - x))]
    Q.FLAMES = [bx for bx in Q.FLAMES if bx not in replaced]
    C2.S[:] = base
    glows = C2.glows()

    def draw(img, e, f):
        t = int(round((f % N) * 1000.0 / FPS)) % e["total"]
        k = int(np.searchsorted(e["ends"], t, side="right"))
        fr = e["frames"][min(k, len(e["frames"]) - 1)]
        h, w = fr.shape[:2]
        x0, y0 = e["x"] - w // 2, e["y"] - h
        ys, xs = np.nonzero(fr[..., 3] > 127)
        ty, tx = ys + y0, xs + x0
        ok = (ty >= 0) & (ty < H) & (tx >= 0) & (tx < W)
        img[ty[ok], tx[ok]] = fr[ys[ok], xs[ok], :3]

    class Front(C2.BannersHeld):
        def apply(self, img, f):
            img = super().apply(img, f)
            for e in fxs:
                draw(img, e, f)
            return img

    C2.glows = lambda: glows
    C2.BannersHeld = Front
    C2.OUT = HERE / "cycle6"
    (C2.OUT / "frames").mkdir(parents=True, exist_ok=True)
    C2.render()


def sheet(out, spent, props, roots):
    b, m = T.fighters()
    f = out.copy()
    f[m] = b[m]
    g = (f @ LUMW).clip(0, 255).astype(np.uint8)
    pv = (out * 0.3).astype(np.int64)
    pv[props] = (255, 200, 60)
    pv[roots] = (120, 255, 120)
    tiles = [f, np.repeat(g[..., None], 3, 2), pv, spent]
    s = Image.new("RGB", (W + 12, H + 12), (255, 255, 255))
    for k, t in enumerate(tiles):
        s.paste(Image.fromarray(t.clip(0, 255).astype(np.uint8)).resize((W // 2, H // 2), Image.LANCZOS),
                ((k % 2) * (W // 2 + 12), (k // 2) * (H // 2 + 12)))
    s.save(LAY / "sheet.png")


if __name__ == "__main__":
    main()
