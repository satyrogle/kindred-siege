"""Bloodridge stage 1, layers fixed (Jacob, 18 Nov 2026: "go").
- Roots cut from the painted roots, not the block in (only 35% of the visible bark sat inside that mask): bark = warm
  dark pixels (luminance 25 under the floor's median, red over blue by 8, so the violet cast shadows stay out); thin
  structures (slab edge shadows) opened away below y 400; pieces of 400 px or more kept; then grown by 2 to 6 px with
  depth so each root's lit top and its own shadow come with it. The sun disc stays out.
- Prop cutter: old sand is any colour within 30 of the 40 commonest colours of the old floor, so only real prop pixels
  (and their contact shadows) come back; no old sand rectangle, no strip under the wall.
- Spent: the roots pulled out (sand from the row, a shadowed trench, a lit near lip), from the real roots.
python s9_layers.py -> pixel/stage1_px_v6.png, layers2/, cycle7/ (loop)"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s8_v5 as S8
import s1_motion as MO
import s1_takes as T

PX, F7, LAY = HERE / "pixel", HERE / "floor7", HERE / "layers2"
LAY.mkdir(exist_ok=True)
W, H, Y0 = S8.W, S8.H, S8.Y0
YY, XX = S8.YY, S8.XX
LUMW = S8.LUMW


def erode(m, n):
    for _ in range(n):
        m = m & np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)
    return m


def props_mask(v3):
    fl = v3[330:700, 200:1176].reshape(-1, 3)
    k = S8.key(fl)
    v, n = np.unique(k, return_counts=True)
    common = S8.unkey(v[np.argsort(-n)[:40]])
    near_sand = np.zeros((H, W), bool)
    for c in common:
        near_sand |= np.abs(v3 - c).sum(2) <= 30
    boxes = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in S8.PROP_BOXES:
        boxes[y0:y1, x0:x1] = True
    non = ~near_sand & boxes
    keep = np.zeros((H, W), bool)
    for ys, xs in MO.components(non, 60):
        keep[ys, xs] = True
    lum = v3 @ LUMW
    sand_l = (common @ LUMW).mean()
    shadow = near_sand & (lum < sand_l - 14) & MO.dilate(keep, 6) & boxes
    return keep | shadow


def roots_mask(img, floor):
    L = img @ LUMW
    med = np.median(L[floor])
    bark = floor & (L < med - 25) & (img[..., 0] > img[..., 2] + 8)
    disc = (((XX - 688) / 165.0) ** 2 + ((YY - 492) / 54.0) ** 2) <= 1
    bark &= ~disc
    opened = MO.dilate(erode(bark, 2), 2) & bark
    core = opened | (bark & (YY < 400))
    keep = np.zeros((H, W), bool)
    pieces = MO.components(core, 400)
    for ys, xs in pieces:
        keep[ys, xs] = True
    grown = keep.copy()
    for r in range(1, 7):
        ring = MO.dilate(keep, r) & ~keep
        depth = (YY - Y0) / (H - Y0)
        grown |= ring & (r <= 2 + 4 * depth)
    grown &= floor & ~disc
    return grown, bark, len(pieces)


def main():
    v3 = np.asarray(Image.open(PX / "stage1_px_v3.png").convert("RGB")).astype(np.int64)
    v5 = np.asarray(Image.open(PX / "stage1_px_v5.png").convert("RGB")).astype(np.int64)
    old_props = S8.props_mask(v3)
    v4 = np.asarray(Image.open(PX / "stage1_px_v4.png").convert("RGB")).astype(np.int64)
    rep = []
    # v5 = v4 shifted and calmed with the old props pasted; take the shifted floor back where the old cutter pasted
    # old sand, then paste only the real props
    props = props_mask(v3)
    base = v5.copy()
    wrong = old_props & ~props
    # under the wrongly pasted area the shifted floor is lost; rebuild it from v4 with the same colour shift
    floor_all = (YY >= Y0)
    k4 = S8.key(v4)
    k5 = S8.key(v5)
    good = floor_all & ~old_props
    lut = {}
    for kk in np.unique(k4[good]):
        m = (k4 == kk) & good
        vals, cnt = np.unique(k5[m], return_counts=True)
        lut[int(kk)] = S8.unkey(np.array(vals[np.argmax(cnt)]))
    pal = np.unique(v5[good].reshape(-1, 3), axis=0).astype(float)
    ys, xs = np.nonzero(wrong & floor_all)
    for y, x in zip(ys, xs):
        kk = int(k4[y, x])
        base[y, x] = lut[kk] if kk in lut else S8.nearest(v4[y, x][None].astype(float), pal)[0]
    rows_band = wrong & ~floor_all                         # the strip above the floor line: back to v4 (the stitch)
    base[rows_band] = v4[rows_band]
    base[props] = v3[props]
    rep.append("props: %d px now (was %d); %d px of old sand taken back out" %
               (int(props.sum()), int(old_props.sum()), int(wrong.sum())))
    floor = floor_all & ~props
    roots, bark, npieces = roots_mask(base, floor)
    cover = (bark & roots).sum() / max(1, bark.sum())
    rep.append("roots: %d pieces, %d px (%.0f%% of the floor); %.0f%% of the dark bark falls inside" %
               (npieces, int(roots.sum()), 100.0 * roots.sum() / floor.sum(), 100 * cover))
    Image.fromarray(base.astype(np.uint8)).save(PX / "stage1_px_v6.png")

    def rgba(img, m):
        a = np.zeros((H, W, 4), np.uint8)
        a[..., :3] = img.clip(0, 255).astype(np.uint8)
        a[..., 3] = np.where(m, 255, 0)
        return Image.fromarray(a)
    rgba(base, floor).save(LAY / "floor.png")
    rgba(v3, props).save(LAY / "props.png")
    rgba(base, roots).save(LAY / "roots.png")
    spent = base.copy()
    idx = np.arange(W)
    for y in np.unique(np.nonzero(roots)[0]):
        open_ = floor[y] & ~roots[y]
        lft = np.maximum.accumulate(np.where(open_, idx, -1))
        rgt = np.minimum.accumulate(np.where(open_, idx, W)[::-1])[::-1]
        use_l = (lft >= 0) & ((idx - lft <= rgt - idx) | (rgt >= W))
        near = np.where(use_l, lft, np.clip(rgt, 0, W - 1))
        spent[y, roots[y]] = base[y, near[roots[y]]]
    fpal = np.unique(base[floor].reshape(-1, 3), axis=0).astype(float)
    core = erode(roots, 2)
    lip = roots & ~np.roll(roots, -2, 0)
    spent[core] = S8.nearest(spent[core] * 0.62, fpal).astype(np.int64)
    sel = lip & ~core
    spent[sel] = S8.nearest(spent[sel] + (255 - spent[sel]) * 0.15, fpal).astype(np.int64)
    rgba(spent, floor).save(LAY / "floor_spent.png")
    for name in ("light_and_shadow.png",):
        Image.open(HERE / "layers" / name).save(LAY / name)
    notes = (HERE / "layers" / "notes.txt").read_text(encoding="utf-8").splitlines()
    rep += [ln for ln in notes if ln.startswith("fighters") or ln.startswith("floor palette")]
    (LAY / "notes.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))
    # sheet: stage with fighters, greyscale, masks (props yellow, roots green), spent
    b, m = T.fighters()
    f = base.copy()
    f[m] = b[m]
    g = (f @ LUMW).clip(0, 255).astype(np.uint8)
    pv = (base * 0.3).astype(np.int64)
    pv[props] = (255, 200, 60)
    pv[roots] = (120, 255, 120)
    tiles = [f, np.repeat(g[..., None], 3, 2), pv, spent]
    s = Image.new("RGB", (W + 12, H + 12), (255, 255, 255))
    for k, t in enumerate(tiles):
        s.paste(Image.fromarray(t.clip(0, 255).astype(np.uint8)).resize((W // 2, H // 2), Image.LANCZOS),
                ((k % 2) * (W // 2 + 12), (k // 2) * (H // 2 + 12)))
    s.save(LAY / "sheet.png")
    # the loop on v6 (s2_cycle must not be imported before this: it loads its still on import). S8.render writes to
    # cycle6; the folder is renamed to cycle7 by the caller so the v5 loop stays.
    S8.render(base.astype(np.int32), HERE / "fx2")


if __name__ == "__main__":
    main()
