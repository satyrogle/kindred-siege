"""Bloodridge stage 2 v5: layer 1 made to hold the unit combat study's fight (sim2 v43). Jacob, 20 Nov 2026: "can you
check with other chat and make the necessary changes so the layer will be coherent and can hold the sim and also wagon
is between the way bro how is this even a thing", then "it is the v43 and do what you can to make it better", "go".
The sim lets men walk anywhere in x 60..1316, y 370..750 of this 1376 x 768 picture (sim2 Core.cs R.Floor*, at 1.5x).
v3's floor plan only kept 10 test spots clear, so the wagon, jars, carpets, shields, spear, banner, rocks, standing
arrows and the far edge litter stood on the walk area. From v3, no new paint:
  1 far edge: the old floor's pale strip under the tree line (left by v3's seam) becomes the new floor's own pixels
    from the PixelLab floor tiles, which run right up to the trees; the palm shadows then join their trunks
  2 every standing prop and the far edge litter (v3's, and the tiles' own that the strip had hidden) is filled with
    sand copied from beside it at nearly the same depth (rows up to 64 px off), joined along least difference seams;
    a rect with no clean source is split in two; filled sand becomes a clean source; palm shadows a fill crossed are
    put back; the walk area keeps only flat marks (road slabs, ruts, drifts, shade)
  3 pink and red specks (petals, arrow feathers) off the walk area's floor, the road and the bottom frame left alone;
    the pale rim the tiles left under the right half of the tree line takes the sand just below it
  4 the long shadow with no palm (x 930) goes; one is cast from the palm that stands at x 860
No brightness correction on the copies: v3's floor is as bright at its sides as in its middle (medians 103 to 113).
python s34_st2_v5.py build   -> st2/stage2_px_v5.png, st2/v5work/compare_*.png, report"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

ST2 = HERE / "st2"
WK = ST2 / "v5work"
WK.mkdir(exist_ok=True)
W, H = 1376, 768
Y0 = 364
WALK = (60, 370, 1316, 750)
YY, XX = np.mgrid[0:H, 0:W]
GROW = 12

# props on the walk area, as painted in v3 and in the tiles (read off gridded close ups, st2/v5work/*grid*.png),
# filled in this order: litter first, the near right pile, the arrows, the wagon's shadow scraps, the wagon last
FAR = [(50, 362, 152, 399), (194, 366, 304, 401), (474, 364, 534, 393), (918, 368, 990, 391),
       (1118, 382, 1214, 403), (1241, 374, 1330, 396), (1324, 372, 1362, 393),
       (1008, 371, 1034, 385), (898, 373, 920, 391), (1094, 382, 1114, 397), (1126, 364, 1150, 378),
       (1216, 374, 1242, 388)]
NEAR = [(1230, 402, 1260, 444),                     # arrow, near right
        (1230, 446, 1292, 484),                     # shield
        (1181, 498, 1294, 544),                     # broken spear and the frond under it
        (1184, 524, 1340, 622),                     # the torn sun banner and its shadow
        (1048, 574, 1084, 612),                     # arrow
        (1216, 616, 1298, 658),                     # shield, behind the tamarisk
        (1064, 692, 1136, 734),                     # shield
        (334, 700, 366, 740),                       # arrow
        (146, 434, 170, 460), (80, 400, 106, 436),  # arrows, near left
        (254, 592, 310, 658),                       # the wagon's shadow, past its box
        (34, 472, 256, 668)]                        # the toppled wagon, wheels, jars, chests, carpets
SHADOWS = (40, 270, 520, 1050, 1290)                # the palms' long shadows that stay (plan x at the tree foot)
SHADOW_X0 = 930                                     # cast from no palm
PALM_X0 = 860                                       # the palm with no shadow
VP = (690, 300)


def load(p):
    return np.asarray(Image.open(p).convert("RGB")).astype(np.int32)


def dp_seam(cost):
    """cost (n, m): one cut index per row i, moving at most 1 between rows, least total cost."""
    n, m = cost.shape
    acc = cost.astype(float).copy()
    back = np.zeros((n, m), np.int32)
    for i in range(1, n):
        prev = acc[i - 1]
        cand = np.stack([np.r_[np.inf, prev[:-1]], prev, np.r_[prev[1:], np.inf]])
        k = np.argmin(cand, 0)
        acc[i] += cand[k, np.arange(m)]
        back[i] = np.arange(m) + k - 1
    path = np.zeros(n, np.int32)
    path[-1] = int(np.argmin(acc[-1]))
    for i in range(n - 1, 0, -1):
        path[i - 1] = back[i, path[i]]
    return path


def snap(px, pal):
    out = np.empty_like(px)
    for i in range(0, len(px), 4096):
        c = px[i:i + 4096]
        d = ((c[:, None, :] - pal[None, :, :]) ** 2).sum(2)
        out[i:i + 4096] = pal[np.argmin(d, 1)]
    return out


def fill(img, rect, keep, dirty, ring=10, mask=None, rep=None, name="", top=0):
    """Fill rect (or mask inside it) with floor copied from (dx, dy) away, dy at most 64 px so the depth hardly
    changes, where the source is clean floor; least difference seams in a ring round it join the copy in.
    Returns (dx, dy), or None when no clean source exists."""
    x0, y0, x1, y1 = rect
    gx0, gy0, gx1, gy1 = max(0, x0 - ring), max(top, y0 - ring), min(W, x1 + ring), min(H, y1 + ring)
    hole = np.zeros((H, W), bool)
    if mask is None:
        hole[y0:y1, x0:x1] = True
    else:
        hole = mask.copy()
    hole &= ~keep
    R = np.zeros((H, W), bool)
    R[gy0:gy1, gx0:gx1] = True
    hole &= R
    if not hole.any():
        return (0, 0)
    ringm = R & ~hole & ~keep
    need = (R & ~keep)[gy0:gy1, gx0:gx1]
    rm = ringm[gy0:gy1, gx0:gx1]
    d = img[gy0:gy1, gx0:gx1]
    best = None
    for dy in range(-64, 65, 8):
        if gy0 + dy < top or gy1 + dy > H:
            continue
        for dx in range(-700, 701, 2):
            if (abs(dx) < (x1 - x0) + 2 and abs(dy) < (y1 - y0) + 2) or gx0 + dx < 0 or gx1 + dx > W:
                continue
            if dirty[gy0 + dy:gy1 + dy, gx0 + dx:gx1 + dx][need].any():
                continue
            s = img[gy0 + dy:gy1 + dy, gx0 + dx:gx1 + dx]
            cost = np.abs(s - d).sum(2)[rm].mean() + 0.4 * abs(dy)
            if best is None or cost < best[0]:
                best = (cost, dx, dy)
    if best is None:
        return None
    _, dx, dy = best
    src = np.zeros_like(img)
    src[gy0:gy1, gx0:gx1] = img[gy0 + dy:gy1 + dy, gx0 + dx:gx1 + dx]
    diff = np.abs(src - img).sum(2) + keep * 10000
    inside = np.ones((H, W), bool)
    hb = np.nonzero(hole[gy0:gy1, gx0:gx1])
    hy0, hy1, hx0, hx1 = gy0 + hb[0].min(), gy0 + hb[0].max() + 1, gx0 + hb[1].min(), gx0 + hb[1].max() + 1
    # a least difference cut through each side of the ring (outside the cut stays)
    if hy0 > gy0:
        c = dp_seam(diff[gy0:hy0, gx0:gx1].T)
        inside[gy0:hy0, gx0:gx1] &= (YY[gy0:hy0, gx0:gx1] - gy0) >= c[None, :]
    if gy1 > hy1:
        c = dp_seam(diff[hy1:gy1, gx0:gx1].T)
        inside[hy1:gy1, gx0:gx1] &= (YY[hy1:gy1, gx0:gx1] - hy1) < c[None, :]
    if hx0 > gx0:
        c = dp_seam(diff[gy0:gy1, gx0:hx0])
        inside[gy0:gy1, gx0:hx0] &= (XX[gy0:gy1, gx0:hx0] - gx0) >= c[:, None]
    if gx1 > hx1:
        c = dp_seam(diff[gy0:gy1, hx1:gx1])
        inside[gy0:gy1, hx1:gx1] &= (XX[gy0:gy1, hx1:gx1] - hx1) < c[:, None]
    put = (R & inside & ~keep) | hole
    img[put] = src[put]
    if rep is not None:
        rep.append("%-10s dx %+4d dy %+3d ring diff %.0f, %d px" % (name, dx, dy, best[0], int(put.sum())))
    return (dx, dy)


class Dirt:
    """Where a copy may not come from: the base (trees, near corners, road, shadows) and every prop not yet filled."""

    def __init__(self, base, rects):
        self.base = base
        self.todo = list(rects)

    def mask(self):
        m = self.base.copy()
        for (x0, y0, x1, y1) in self.todo:
            m[max(0, y0 - GROW):y1 + GROW, max(0, x0 - GROW):x1 + GROW] = True
        return m


def fill_split(img, rect, keep, dirt, rep, name, top=0, parent=None):
    """fill(); a rect with no clean source anywhere is split in two along its longer side, down to 20 px pieces."""
    if parent is None:
        parent = rect
    dm = dirt.mask()
    if fill(img, rect, keep, dm, rep=rep, name=name, top=top) is not None:
        return True
    x0, y0, x1, y1 = rect
    if max(x1 - x0, y1 - y0) < 20:
        rep.append("%-10s left as it was" % name)
        return False
    if x1 - x0 >= y1 - y0:
        xm = (x0 + x1) // 2
        parts = [(x0, y0, xm, y1), (xm, y0, x1, y1)]
    else:
        ym = (y0 + y1) // 2
        parts = [(x0, y0, x1, ym), (x0, ym, x1, y1)]
    ok = True
    for k, r in enumerate(parts):
        ok &= fill_split(img, r, keep, dirt, rep, name + "ab"[k], top=top, parent=parent)
    return ok


def shadow_poly(x0, y_end=Y0 + 150):
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).polygon([(x0 - 10, Y0), (x0 + 10, Y0), (x0 + 30 + 0.12 * (x0 - VP[0]), y_end),
                                (x0 + 6 + 0.12 * (x0 - VP[0]), y_end)], fill=255)
    return np.asarray(sh) > 0


def build():
    rep = []
    v3 = load(ST2 / "stage2_px_v3.png")
    old = load(ST2 / "stage2_px.png")
    tiles = np.load(WK / "row_full.npy").astype(np.int32)       # the PixelLab floor tiles, stitched (v3's build)
    near = np.load(ST2 / "near_mask.npy")
    import s26_st2_live as L
    nearK = L.dil(near, 1)
    # 1 far edge: v3 pixels still the old stage's and in the old floor's colours, below the tree foot, take the tiles
    oldfloor = {tuple(c) for c in np.unique(old[392:440].reshape(-1, 3), axis=0)}
    band = (YY >= 350) & (YY < 404)
    same = (v3 == old).all(2)
    cols = v3.reshape(-1, 3)
    isold = np.array([tuple(c) in oldfloor for c in map(tuple, cols)]).reshape(H, W)
    strip = band & same & isold & ~nearK
    img = v3.copy()
    img[strip] = tiles[strip]
    rep.append("far strip: %d old floor px take the floor tiles" % int(strip.sum()))
    # what never changes: the tree line (old pixels that are not old floor, above 384) and the near corners
    lum3 = v3 @ np.array([0.30, 0.59, 0.11])
    tree = (YY < 350) | ((YY < 384) & same & ~isold & ~strip & ((lum3 <= 130) | (YY < 361)))
    keep = tree | nearK
    fl = (YY >= 372) & ~keep
    pal = np.unique(img[fl].reshape(-1, 3), axis=0)          # the floor's own colours
    # the shadow tone, learned from the painted 520 shadow against the sand just beside it
    s520 = shadow_poly(520) & (YY > 400) & (YY < 500)
    ratio = (v3[s520].mean(0) + 1) / (v3[np.roll(s520, 34, axis=1)].mean(0) + 1)
    d = np.clip((YY - Y0) / (H - Y0), 0, 1)
    road_c = VP[0] + (714 - VP[0]) * d
    road = (YY >= Y0 - 4) & (np.abs(XX - road_c) < 30 + 124 * d + 24 + 96 * d * 0.1 + 14)
    base = keep | road
    for x0 in SHADOWS + (SHADOW_X0, PALM_X0):
        base |= L.dil(shadow_poly(x0), 6)
    before = img.copy()
    # 2 the props and litter
    dirt = Dirt(base, FAR + NEAR)
    for k, r in enumerate(FAR):
        fill_split(img, r, keep, dirt, rep, "far%d" % k, top=366)
        dirt.todo.remove(r)
    for k, r in enumerate(NEAR):
        fill_split(img, r, keep, dirt, rep, "near%d" % k)
        dirt.todo.remove(r)
    # the palm shadows a fill crossed go back on, in the painted shadows' own tone
    sh_all = np.zeros((H, W), bool)
    for x0 in SHADOWS:
        sh_all |= shadow_poly(x0)
    redo = sh_all & (np.abs(img - before).sum(2) > 0) & ~keep
    img[redo] = snap((img[redo] * ratio).round().astype(np.int32), pal)
    rep.append("shadow px put back after fills: %d" % int(redo.sum()))
    # 4 the shadow with no palm goes, one from the palm at 860
    sm = shadow_poly(SHADOW_X0)
    sh_rect = (SHADOW_X0 - 14, Y0, int(SHADOW_X0 + 36 + 0.12 * (SHADOW_X0 - VP[0])), Y0 + 158)
    m = L.dil(sm, 4) & (YY >= Y0)
    dm = base & ~m
    for x0 in (SHADOW_X0,):
        dm &= ~L.dil(shadow_poly(x0), 6) | m
    if fill(img, sh_rect, keep, dm, mask=m, rep=rep, name="shadow930", top=366) is None:
        rep.append("shadow930  no clean source, left as it was")
    nm = shadow_poly(PALM_X0) & ~keep & (YY >= 366)
    img[nm] = snap((img[nm] * ratio).round().astype(np.int32), pal)
    rep.append("shadow 860: %d px at %s of the sand" % (int(nm.sum()), np.round(ratio, 3).tolist()))
    # 3 pink petals and red feather specks on the walk area's floor (not the road, not the bottom frame)
    r_, g_, b_ = img[..., 0], img[..., 1], img[..., 2]
    spk = ((b_ > g_ + 12) & (r_ > 140)) | ((g_ < 0.36 * r_) & (r_ > 110))
    road_core = (YY >= Y0 - 4) & (np.abs(XX - road_c) < 30 + 124 * d + 6)
    spk &= (YY >= 362) & (YY < 716) & ~keep & ~road_core
    spk = L.dil(spk, 1) & ~keep & ~road_core
    ys, xs = np.nonzero(spk)
    for y, x in zip(ys, xs):
        for dx_ in (-6, 6, -9, 9, -12, 12):
            if 0 <= x + dx_ < W and not spk[y, x + dx_] and not keep[y, x + dx_]:
                img[y, x] = img[y, x + dx_]
                break
    rep.append("pink and red specks: %d px" % int(spk.sum()))
    # the pale rim the tiles left under the right half of the tree line (the left half meets the trees clean): those
    # pixels take the sand a few rows below them
    lum = img @ np.array([0.30, 0.59, 0.11])
    rim = (YY >= 361) & (YY < 370) & ((XX < 620) | (XX > 760)) & (lum > 112) & ~keep
    for y, x in zip(*np.nonzero(rim)):
        for k in (5, 6, 7, 8, 4, 9, 10, 11):
            if y + k < H and lum[y + k, x] <= 112 and not keep[y + k, x]:
                img[y, x] = img[y + k, x]
                break
    rep.append("pale rim px under the right tree line: %d" % int(rim.sum()))
    img[keep] = v3[keep]
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(ST2 / "stage2_px_v5.png")
    # close ups, v3 above v5
    for name, box in {"nearL": (0, 380, 420, 700), "nearR": (980, 380, 1376, 760), "farL": (0, 340, 688, 440),
                      "farR": (688, 340, 1376, 440)}.items():
        x0, y0, x1, y1 = box
        a = np.concatenate([v3[y0:y1, x0:x1], np.full((6, x1 - x0, 3), 255), img[y0:y1, x0:x1]], 0)
        Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize(((x1 - x0) * 2, a.shape[0] * 2),
                                                                 Image.NEAREST).save(WK / ("compare_%s.png" % name))
    ncol = len(np.unique(img.reshape(-1, 3), axis=0))
    rep.append("colours: v3 %d, v5 %d" % (len(np.unique(v3.reshape(-1, 3), axis=0)), ncol))
    (WK / "report.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    {"build": build}[sys.argv[1]]()
