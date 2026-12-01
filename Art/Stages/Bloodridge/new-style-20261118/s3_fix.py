"""Bloodridge stage 1, fix pass (Jacob, 18 Nov 2026: "go" to the list).
1 Stars drawn as solid 1 px streaks (Bresenham) with a 2x2 head; round 2's were dotted (x stepped 2 px a point).
2 Far cliffs: lone pixels (a colour none of its 8 neighbours has) take their neighbours' main colour, rows 95..240,
  outside the objects, two passes. No new colours, nothing blurred.
3 Tile seams: measured, the sky step IS the seam: across the cut neighbours jump 16.1 against 3.3 ten px away (a
  diagonal from x 439 at the top to x 499 at row 110). Every seam pixel in plain sky or floor, and 3 px either side,
  takes the most common colour of its 5x5 neighbourhood of the same kind (mode filter, two passes, no new colours).
4 Glow colours snapped: a lit pixel takes the nearest of the shape's own colours plus 3 fixed glow shades, so the loop
  keeps a small palette (round 2: 941 colours over the loop, still 238).
python s3_fix.py -> pixel/stage1_px_v2.png, seams report; cycle2/ (frames, loop, audit, look)"""
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_run as RUN
import s1_pixel as P
import s1_params as Q

M = RUN.M
W, H = M.W, M.H
REPORT = []


# ------------------------------------------------------------------ the still
def seams():
    """The stitch's cut lines, rebuilt the way s1_pixel.stitch made them: list of (ys, xs) per seam."""
    t = {(r, c): P.load(r, c) for r in range(2) for c in range(3)}
    out, rows = [], []
    for r in range(2):
        row = t[(r, 0)]
        for c in range(1, 3):
            ov = P.XS[c - 1] + P.TW - P.XS[c]
            path, _ = P.seam_cols(row[:, -ov:], t[(r, c)][:, :ov])
            x0 = row.shape[1] - ov
            out.append(("tiles r%d c%d|c%d" % (r, c - 1, c), P.YS[r] + np.arange(len(path)), x0 + path))
            row, _ = P.join_across(row, t[(r, c)], ov)
        rows.append(row)
    ov = P.YS[0] + P.TH - P.YS[1]
    a, b = rows[0].transpose(1, 0, 2), rows[1].transpose(1, 0, 2)
    path, _ = P.seam_cols(a[:, -ov:], b[:, :ov])
    out.append(("rows", P.YS[1] + path, np.arange(len(path))))
    return out


def jump_across(img, ys, xs, kind, horizontal):
    d = []
    for y, x in zip(ys, xs):
        y2, x2 = (y - 1, x) if horizontal else (y, x - 1)
        if 0 <= y2 and 0 <= x2 and kind[y, x] and kind[y2, x2]:
            d.append(np.abs(img[y, x] - img[y2, x2]).sum())
    return float(np.mean(d)) if d else float("nan")


def mode_filter(img, targets, kind, r=2):
    out = img.copy()
    for y, x in zip(*np.nonzero(targets)):
        y0, y1, x0, x1 = max(0, y - r), min(H, y + r + 1), max(0, x - r), min(W, x + r + 1)
        win = img[y0:y1, x0:x1][kind[y0:y1, x0:x1]]
        if len(win) < 5:
            continue
        key = win[:, 0] * 65536 + win[:, 1] * 256 + win[:, 2]
        v, n = np.unique(key, return_counts=True)
        best = int(v[np.argmax(n)])
        out[y, x] = (best >> 16, (best >> 8) & 255, best & 255)
    return out


def lone_pixels(img, region):
    k = img[..., 0] * 65536 + img[..., 1] * 256 + img[..., 2]
    pad = np.pad(k, 1, mode="edge")
    neigh = [pad[1 + dy:H + 1 + dy, 1 + dx:W + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx]
    lone = region.copy()
    for nb in neigh:
        lone &= nb != k
    out = img.copy()
    for y, x in zip(*np.nonzero(lone)):
        vals = Counter(int(nb[y, x]) for nb in neigh)
        best = vals.most_common(1)[0][0]
        out[y, x] = (best >> 16, (best >> 8) & 255, best & 255)
    return out, int(lone.sum())


def fixed_still():
    img = np.asarray(Image.open(P.PX / "stage1_px.png").convert("RGB")).astype(np.int32)
    Rr, Gg, Bb = img[..., 0], img[..., 1], img[..., 2]
    sky = Bb > Gg + 14
    floor = np.zeros((H, W), bool)
    floor[330:] = True
    floor &= ~(M.box(0, 330, 40, 520) | M.box(1330, 330, W, 520) | M.box(90, 320, 180, 400) | M.box(0, 700, 140, H)
               | M.box(1260, 640, W, H))                       # the near corner pieces stay as drawn
    for name, ys, xs in seams():
        horizontal = name == "rows"
        kind = floor if horizontal else sky
        band = np.zeros((H, W), bool)
        for y, x in zip(ys, xs):
            if horizontal:
                band[max(0, y - 3):y + 4, x] = True
            else:
                band[y, max(0, x - 3):x + 4] = True
        band &= kind
        before = jump_across(img, ys, xs, kind, horizontal)
        for _ in range(2):
            img = mode_filter(img, band, kind)
        after = jump_across(img, ys, xs, kind, horizontal)
        REPORT.append("seam %-16s in %s: jump across %.1f -> %.1f (%d px filtered)"
                      % (name, "floor" if horizontal else "sky", before, after, int(band.sum())))
    land = np.zeros((H, W), bool)
    land[95:241] = True
    objects = [b for b in Q.BANNERS] + [b for b, _ in Q.EMBERS] + Q.FLAMES + Q.BOATS + [
        (40, 160, 410, 250), (1250, 95, 1350, 260), (860, 160, 1270, 265), (1120, 200, W, 340), (530, 60, 870, 300)]
    for (x0, y0, x1, y1) in objects:
        land &= ~M.box(x0, y0, x1, y1)
    total = 0
    for _ in range(2):
        img, n = lone_pixels(img, land)
        total += n
    REPORT.append("far land: %d lone pixels given their neighbours' colour (2 passes)" % total)
    REPORT.append("colours in the still: %d" % len(np.unique(img.reshape(-1, 3), axis=0)))
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(P.PX / "stage1_px_v2.png")
    return img


FIXED = fixed_still()
M.fixed_still = lambda: (FIXED, ["still v2: seams mode filtered, far land lone pixels cleaned"])
import s2_cycle as C2                                              # noqa: E402  (loads the still above)


# ------------------------------------------------------------------ the motion
class Glow2(C2.Glow):
    """The band cycling of round 2, each lit colour snapped to the shape's own colours plus 3 fixed glow shades."""

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        med = np.median(self.c, axis=0)
        shades = np.array([med + (self.top - med) * t for t in (1 / 3, 2 / 3, 1.0)])
        self.pal = np.unique(np.vstack([np.unique(self.c, axis=0), np.round(shades)]), axis=0)

    def apply(self, img, f):
        shift = ((f % C2.N) + self.off) // self.every
        s = self.TRI[(self.band - shift) % self.NB]
        a = (self.amount * s)[:, None]
        v = self.c + (self.top - self.c) * a
        idx = np.argmin(((v[:, None, :] - self.pal[None, :, :]) ** 2).sum(2), axis=1)
        img[self.ys, self.xs] = self.pal[idx].astype(np.int32)
        return img


def line(x0, y0, x1, y1):
    pts = []
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx + dy
    while True:
        pts.append((x0, y0))
        if x0 == x1 and y0 == y1:
            return pts
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


class StarsSolid(C2.StarsAll):
    """Round 2's falls and painted star removal, drawn as solid streaks: a 2x2 white head, then gold, orange and dim
    red along a 26 px tail; the head burns out first over the last two frames."""

    COLS = [(255, 250, 228), (255, 214, 130), (240, 148, 70), (178, 78, 66)]

    def __init__(self):
        super().__init__()
        self.sky = RUN.blue_sky()

    def apply(self, img, f):
        m = self.s.painted
        img[m] = self.s.clean[m]
        for f0, x0, y0 in self.s.falls:
            k = (f - f0) % C2.N
            if k >= 8:
                continue
            hx, hy = x0 - 7 * k, y0 + 3 * k
            pts = line(hx, hy, hx + 24, hy - 10)                   # back along the fall, about 26 px
            start = 0 if k < 6 else (10 if k == 6 else 18)
            for j, (x, y) in enumerate(pts):
                if j < start or not (0 <= x < W and 0 <= y < H) or not self.sky[y, x]:
                    continue
                img[y, x] = self.COLS[0 if j < 2 else 1 if j < 8 else 2 if j < 16 else 3]
            if k < 6:
                for dy in (0, 1):
                    for dx in (0, 1):
                        y, x = hy + dy, hx + dx
                        if 0 <= x < W and 0 <= y < H and self.sky[y, x]:
                            img[y, x] = self.COLS[0]
        return img


C2.Glow = Glow2
C2.StarsAll = StarsSolid
C2.OUT = HERE / "cycle2"
(C2.OUT / "frames").mkdir(parents=True, exist_ok=True)

if __name__ == "__main__":
    print("\n".join(REPORT))
    C2.render()
    (C2.OUT / "audit.txt").write_text("\n".join(REPORT) + "\n" + (C2.OUT / "audit.txt").read_text(encoding="utf-8"),
                                      encoding="utf-8")
