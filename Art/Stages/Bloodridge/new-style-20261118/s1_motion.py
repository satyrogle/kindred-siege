"""Bloodridge stage 1 (the Tribute Gate, take 3 as PixelLab pixel art) brought to life. Jacob, 18 Nov 2026, "go" to:
the sun boats gliding, falling stars, the eclipse ring flickering, braziers and the gate's fire, banners in the wind,
and the faint sky step where the top tiles meet. Motion in code over the still, as the camp (pixel-spells: glow as
flat steps of the stage's own colours, fire moves at the tip and holds at the base, 12 fps, holds of 1 and 2 frames).
Where things are lives in s1_params.py (written after `inspect`, from numbers, not from looking).
python s1_motion.py inspect -> prints an ASCII map of the top band and the colour pieces with their boxes
python s1_motion.py check   -> motion/masks.png and the mask sizes
python s1_motion.py render  -> motion/frames/, stage1-loop.mp4 (2x), motion/audit.txt, motion/look.png"""
import shutil
import subprocess
import sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_pixel as P

OUT = HERE / "motion"
(OUT / "frames").mkdir(parents=True, exist_ok=True)
FFMPEG = r"C:/Users/jacob/Desktop/PR/dark-lattice-site/node_modules/ffmpeg-static/ffmpeg.exe"
W, H, N, FPS = 1376, 768, 96, 12
TAU = 2 * np.pi
YY, XX = np.mgrid[0:H, 0:W]


def components(mask, min_size=1):
    seen = np.zeros(mask.shape, bool)
    out = []
    for y0, x0 in zip(*np.nonzero(mask)):
        if seen[y0, x0]:
            continue
        q = deque([(y0, x0)])
        seen[y0, x0] = True
        ys, xs = [], []
        while q:
            y, x = q.popleft()
            ys.append(y)
            xs.append(x)
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < mask.shape[0] and 0 <= nx < mask.shape[1] and mask[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        q.append((ny, nx))
        if len(ys) >= min_size:
            out.append((np.array(ys), np.array(xs)))
    return out


def box(x0, y0, x1, y1):
    m = np.zeros((H, W), bool)
    m[y0:y1, x0:x1] = True
    return m


def dilate(m, n=1):
    for _ in range(n):
        g = m.copy()
        g[1:] |= m[:-1]; g[:-1] |= m[1:]; g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]
        m = g
    return m


# ------------------------------------------------------------------ the sky step: match the top corner tiles to t01
def fixed_still():
    """Re-stitch with the top left and top right tiles' upper colours moved onto the middle tile's, learned where they
    overlap (a colour takes the middle tile's most common colour at the same spots, if close and seen often)."""
    t = {(r, c): P.load(r, c) for r in range(2) for c in range(3)}
    rows_lim = 250
    report = []
    for c, (sa, sb) in ((0, (slice(432, 512), slice(0, 80))), (2, (slice(0, 80), slice(432, 512)))):
        a = t[(0, c)][:rows_lim, sa].reshape(-1, 3)
        b = t[(0, 1)][:rows_lim, sb].reshape(-1, 3)
        ka = a[:, 0] * 65536 + a[:, 1] * 256 + a[:, 2]
        kb = b[:, 0] * 65536 + b[:, 1] * 256 + b[:, 2]
        mp = {}
        for col in np.unique(ka):
            sel = kb[ka == col]
            v, n = np.unique(sel, return_counts=True)
            best, cnt = int(v[np.argmax(n)]), int(n.max())
            ca = np.array([col >> 16, (col >> 8) & 255, col & 255])
            cb = np.array([best >> 16, (best >> 8) & 255, best & 255])
            if cnt >= 15 and np.abs(ca - cb).sum() < 90 and col != best:
                mp[int(col)] = cb
        tile = t[(0, c)]
        k = tile[..., 0] * 65536 + tile[..., 1] * 256 + tile[..., 2]
        hit = np.zeros(k.shape, bool)
        for col, cb in mp.items():
            m = (k == col)
            m[rows_lim:] = False
            tile[m] = cb
            hit |= m
        report.append("tile t0%d: %d colours moved, %d px" % (c, len(mp), int(hit.sum())))
    rows = []
    for r in range(2):
        row = t[(r, 0)]
        for c in range(1, 3):
            row, _ = P.join_across(row, t[(r, c)], P.XS[c - 1] + P.TW - P.XS[c])
        rows.append(row)
    img, _ = P.join_across(rows[0].transpose(1, 0, 2), rows[1].transpose(1, 0, 2), P.YS[0] + P.TH - P.YS[1])
    img = img.transpose(1, 0, 2).astype(np.int32)
    old = np.asarray(Image.open(P.PX / "stage1_px.png").convert("RGB")).astype(np.int32)

    def step(a):
        return [float(np.abs(a[:200, x - 3:x].mean((0, 1)) - a[:200, x:x + 3].mean((0, 1))).sum()) for x in range(436, 512, 4)]
    report.append("sky step across the left seam band, max of 3 px column means: before %.1f, after %.1f"
                  % (max(step(old)), max(step(img))))
    return img, report


S = None
R = G = B = LUM = None


def load_still():
    global S, R, G, B, LUM
    S, rep = fixed_still()
    R, G, B = S[..., 0], S[..., 1], S[..., 2]
    LUM = (R * 30 + G * 59 + B * 11) // 100
    return rep


def classes():
    fire = (R > 200) & (G > 90) & (B < 110) & (R > G + 40)
    red = (R > 110) & (G < 70) & (B < 70) & (R > G + 60)
    bright = LUM > 215
    bronze = (R > G) & (G > B) & (R - B > 30) & (LUM > 55) & (LUM < 190) & ~fire & ~red
    sky = (B >= R - 12) & ~bright
    return fire, red, bright, bronze, sky


def inspect():
    rep = load_still()
    print("\n".join(rep))
    fire, red, bright, bronze, sky = classes()
    print("top band map, x step 8, y step 6 (# fire, R red, * bright, b bronze, . sky, o other)")
    for y in range(0, 330, 6):
        row = ""
        for x in range(0, W, 8):
            row += ("#" if fire[y, x] else "R" if red[y, x] else "*" if bright[y, x] else "b" if bronze[y, x]
                    else "." if sky[y, x] else "o")
        print("%3d %s" % (y, row))
    for name, m, lo in (("fire", fire, 4), ("red", red & (YY < 330), 25), ("bright sky", bright & (YY < 140), 2)):
        cs = components(m, lo)
        print(name, len(cs))
        for ys, xs in sorted(cs, key=lambda c: (c[0].min(), c[1].min())):
            print("   x %d..%d y %d..%d  %d px" % (xs.min(), xs.max(), ys.min(), ys.max(), len(ys)))


# ------------------------------------------------------------------ motion
def row_fill(mask, keep):
    out = S.copy()
    idx = np.arange(W)
    for y in np.unique(np.nonzero(mask)[0]):
        open_ = keep[y] & ~mask[y]
        lft = np.maximum.accumulate(np.where(open_, idx, -1))
        rgt = np.minimum.accumulate(np.where(open_, idx, W)[::-1])[::-1]
        use_l = (lft >= 0) & ((idx - lft <= rgt - idx) | (rgt >= W))
        near = np.where(use_l, lft, np.clip(rgt, 0, W - 1))
        out[y, mask[y]] = S[y, near[mask[y]]]
    return out


def ramp_of(mask):
    cols = np.unique(S[mask].reshape(-1, 3), axis=0)
    lum = cols @ np.array([30, 59, 11])
    return cols[np.argsort(lum)]


def ramp_index(ramp, ys, xs):
    key = S[ys, xs] @ np.array([65536, 256, 1])
    rk = ramp @ np.array([65536, 256, 1])
    order = np.argsort(rk)
    return order[np.searchsorted(rk[order], key)]


def hash01(*a):
    v = np.zeros_like(np.asarray(a[0]), dtype=np.int64)
    for k, x in enumerate(a):
        v = v * 1000003 + (np.asarray(x, dtype=np.int64) + 97 * (k + 1))
    v ^= v >> 13
    v = (v * 0x5bd1e995) & 0xFFFFFFFF
    v ^= v >> 15
    return (v % 10007) / 10007.0


HOLDS = [1, 2, 1, 1, 2, 1, 2, 2]                                # uneven 83 and 167 ms holds, 12 frames
STEP_OF = np.repeat(np.arange(len(HOLDS)), HOLDS)


def flame_step(f):
    f %= N                                                      # the flicker repeats with the loop, so the join is exact
    return int(STEP_OF[f % len(STEP_OF)]) + 100 * (f // len(STEP_OF))


class Pieces:
    """Things cut out of the still and redrawn moved (boats, banners), with what is behind them filled from the row."""

    def __init__(self, masks, keep):
        self.masks = masks
        allm = np.zeros((H, W), bool)
        for m in masks:
            allm |= m
        self.behind = row_fill(allm, keep)
        self.pix = [np.nonzero(m) for m in masks]


class Boats(Pieces):
    def __init__(self, Q):
        fire, red, bright, bronze, sky = classes()
        masks = []
        for (x0, y0, x1, y1) in Q.BOATS:
            m = box(x0, y0, x1, y1) & ~sky
            cs = components(m, 12)
            mm = np.zeros((H, W), bool)
            for ys, xs in cs:
                mm[ys, xs] = True
            masks.append(dilate(mm, 1) & box(x0, y0, x1, y1))
        super().__init__(masks, sky & (YY < 200))
        self.amp, self.ph = Q.BOAT_AMP, Q.BOAT_PH

    def apply(self, img, f):
        t = f / N
        for (ys, xs) in self.pix:
            img[ys, xs] = self.behind[ys, xs]
        for (ys, xs), a, ph in zip(self.pix, self.amp, self.ph):
            dx = int(round(a * np.sin(TAU * t + ph)))
            dy = int(round(1.0 * np.sin(TAU * 2 * t + ph * 1.7)))
            img[ys + dy, xs + dx] = S[ys, xs]
        return img


class Stars:
    """The painted falling stars are taken out; new ones fall in code, three a loop, each 8 frames."""

    def __init__(self, Q):
        fire, red, bright, bronze, sky = classes()
        m = np.zeros((H, W), bool)
        for (x0, y0, x1, y1) in Q.STAR_PAINTED:
            m |= box(x0, y0, x1, y1) & ~sky
        self.painted = dilate(m, 1) & ~(sky & ~m)
        self.clean = row_fill(self.painted, sky)
        self.sky = sky
        self.falls = Q.STAR_FALLS                       # (start frame, x, y)
        self.cols = [(255, 250, 228), (255, 214, 130), (240, 148, 70), (178, 78, 66)]

    def apply(self, img, f):
        m = self.painted
        img[m] = self.clean[m]
        for f0, x0, y0 in self.falls:
            k = (f - f0) % N
            if k >= 8:
                continue
            hx, hy = x0 - 7 * k, y0 + 3 * k                     # head moves down and left
            for j in range(0, 22):
                x, y = hx + int(round(j * 7 / 3.0 * 0.86)), hy - int(round(j * 0.86))
                if not (0 <= x < W and 0 <= y < H) or not self.sky[y, x]:
                    continue
                c = self.cols[0 if j < 2 else 1 if j < 7 else 2 if j < 14 else 3]
                if k >= 6 and j < 7:                               # it burns out: the head goes first
                    continue
                img[y, x] = c
            if k < 6:
                for dy, dx in ((0, 1), (1, 0), (1, 1)):
                    y, x = hy + dy, hx + dx
                    if 0 <= x < W and 0 <= y < H and self.sky[y, x]:
                        img[y, x] = self.cols[0]
        return img


class Eclipse:
    """The corona shimmers: each ray pixel steps one colour up or down its own ramp, in waves running round the disc;
    the inner ring breathes one step every 6 frames."""

    def __init__(self, Q):
        cx, cy = Q.ECL_C
        d = np.hypot(XX - cx, YY - cy)
        warm = (R > 120) & (R > B + 20)
        self.m = warm & (d >= Q.ECL_R0) & (d <= Q.ECL_R1)
        self.ramp = ramp_of(self.m)
        self.ys, self.xs = np.nonzero(self.m)
        self.i = ramp_index(self.ramp, self.ys, self.xs)
        self.ang = np.arctan2(self.ys - cy, self.xs - cx)
        self.d = d[self.ys, self.xs]
        self.inner = self.d <= Q.ECL_R0 + 4

    def apply(self, img, f):
        w = np.sin(5 * self.ang - TAU * f / 24.0) + 0.6 * np.sin(3 * self.ang + TAU * f / 32.0)
        s = np.where(w > 0.9, 1, np.where(w < -0.9, -1, 0))
        s = np.where(self.inner, [0, 1, 1, 0][(f // 6) % 4], s)
        j = np.clip(self.i + s, 0, len(self.ramp) - 1)
        img[self.ys, self.xs] = self.ramp[j]
        return img


class Fires:
    """Braziers and small flames: the tip flickers two steps of the fire's own ramp, the middle one, the base holds."""

    def __init__(self, Q):
        fire, red, bright, bronze, sky = classes()
        hot = fire | ((LUM > 200) & (R > B + 40))
        self.parts = []
        for (x0, y0, x1, y1) in Q.FLAMES:
            m = box(x0, y0, x1, y1) & hot
            if not m.any():
                continue
            ys, xs = np.nonzero(m)
            ramp = ramp_of(m)
            i = ramp_index(ramp, ys, xs)
            h = (ys.max() - ys) / max(1, ys.max() - ys.min())
            amp = np.where(h < 0.34, 0, np.where(h < 0.67, 1, 2))
            self.parts.append((ys, xs, ramp, i, amp))

    def apply(self, img, f):
        st = flame_step(f)
        for ys, xs, ramp, i, amp in self.parts:
            n = hash01(ys // 2, xs // 2, st)
            s = np.where(n < 0.33, -1, np.where(n > 0.66, 1, 0)) * amp
            img[ys, xs] = ramp[np.clip(i + s, 0, len(ramp) - 1)]
        return img


class Embers:
    """The gate's doorway glow and the obelisks' ember cracks breathe: one step of their ramp, a slow wave that runs
    up the cracks (lava glowing through, the 3 Oct look)."""

    def __init__(self, Q):
        fire, red, bright, bronze, sky = classes()
        hot = fire | ((LUM > 170) & (R > B + 60))
        self.parts = []
        for (x0, y0, x1, y1), period in Q.EMBERS:
            m = box(x0, y0, x1, y1) & hot
            if not m.any():
                continue
            ys, xs = np.nonzero(m)
            ramp = ramp_of(m)
            self.parts.append((ys, xs, ramp, ramp_index(ramp, ys, xs), period))

    def apply(self, img, f):
        for ys, xs, ramp, i, period in self.parts:
            w = np.sin(TAU * f / period + ys / 11.0)
            s = np.where(w > 0.55, 1, np.where(w < -0.75, -1, 0))
            img[ys, xs] = ramp[np.clip(i + s, 0, len(ramp) - 1)]
        return img


class Banners:
    """Hanging banners sway in the wind: pinned at the top, the free end moves up to 2 px, a ripple runs down them."""

    def __init__(self, Q):
        fire, red, bright, bronze, sky = classes()
        masks, self.geo = [], []
        for (x0, y0, x1, y1) in Q.BANNERS:
            b = box(x0, y0, x1, y1)
            m = np.zeros((H, W), bool)
            core = red & b
            for y in range(y0, y1):
                xs = np.nonzero(core[y])[0]
                if len(xs):
                    m[y, xs.min():xs.max() + 1] = True
            m = dilate(m, 1) & b
            masks.append(m)
            ys, xs = np.nonzero(m)
            self.geo.append((ys.min(), ys.max()))
        keep = ~np.zeros((H, W), bool)
        self.p = Pieces(masks, keep)
        self.ph = Q.BANNER_PH

    def apply(self, img, f):
        t = f / N
        for (ys, xs) in self.p.pix:
            img[ys, xs] = self.p.behind[ys, xs]
        for (ys, xs), (top, bot), ph in zip(self.p.pix, self.geo, self.ph):
            u = (ys - top) / max(1, bot - top)
            dx = np.round(2.0 * u ** 1.4 * np.sin(TAU * 3 * t + ph - (ys - top) / 9.0)).astype(int)
            tx = np.clip(xs + dx, 0, W - 1)
            img[ys, tx] = S[ys, xs]
        return img


def layers():
    import s1_params as Q
    return [Boats(Q), Stars(Q), Eclipse(Q), Embers(Q), Fires(Q), Banners(Q)]


def frame(f, ls):
    img = S.copy()
    for L in ls:
        img = L.apply(img, f)
    return img


def check():
    rep = load_still()
    print("\n".join(rep))
    ls = layers()
    vis = (S * 0.35).astype(np.int32)
    cols = [(80, 200, 255), (255, 255, 255), (255, 120, 40), (255, 200, 0), (255, 60, 60), (120, 255, 120)]
    for L, c in zip(ls, cols):
        if isinstance(L, Boats):
            ms = [m for m in L.masks]
        elif isinstance(L, Stars):
            ms = [L.painted]
        elif isinstance(L, Banners):
            ms = L.p.masks
        elif isinstance(L, Eclipse):
            ms = [L.m]
        else:
            ms = []
            for part in L.parts:
                m = np.zeros((H, W), bool)
                m[part[0], part[1]] = True
                ms.append(m)
        tot = 0
        for m in ms:
            vis[m] = c
            tot += int(m.sum())
        print("%-8s pieces %2d  px %6d" % (type(L).__name__, len(ms), tot))
    Image.fromarray(vis.clip(0, 255).astype(np.uint8)).save(OUT / "masks.png")
    Image.fromarray(S.clip(0, 255).astype(np.uint8)).save(OUT / "still_fixed.png")


def render():
    rep = load_still()
    ls = layers()
    fr = []
    for f in range(N):
        a = frame(f, ls).clip(0, 255).astype(np.uint8)
        Image.fromarray(a).save(OUT / "frames" / ("f%03d.png" % f))
        fr.append(a.astype(np.int16))
    again = frame(N, ls).clip(0, 255).astype(np.int16)
    st = np.stack(fr)
    moving = (st != st[0]).any(0).any(2)
    rep.append("pixels that move in the loop: %.1f%% of the stage" % (100 * moving.mean()))
    for name, b in (("sky band y<110", (0, 0, W, 110)), ("gate", (540, 60, 860, 300)), ("floor y>330", (0, 330, W, H))):
        x0, y0, x1, y1 = b
        rep.append("  %s: %.1f%%" % (name, 100 * moving[y0:y1, x0:x1].mean()))
    rep.append("loop join: frame %d equals frame 0: %s" % (N, bool((again == fr[0]).all())))
    pops = [int((fr[k] != fr[k - 1]).any(2).sum()) for k in range(1, N)]
    rep.append("changed px per frame: min %d, median %d, max %d" % (min(pops), int(np.median(pops)), max(pops)))
    colours = len(np.unique(st.reshape(-1, 3), axis=0))
    rep.append("colours across the loop: %d (still %d)" % (colours, len(np.unique(S.reshape(-1, 3), axis=0))))
    mp4 = OUT / "stage1-loop.mp4"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(OUT / "frames" / "f%03d.png"),
                    "-vf", "scale=%d:%d:flags=neighbor" % (2 * W, 2 * H), "-c:v", "libx264", "-crf", "1", "-tune",
                    "animation", "-x264-params", "no-deblock=1", "-pix_fmt", "yuv444p", "-colorspace", "bt709",
                    "-color_primaries", "bt709", "-color_trc", "bt709", str(mp4)], check=True)
    rep.append("mp4: %s (%d KB)" % (mp4, mp4.stat().st_size // 1024))
    vis = np.zeros((H, W, 3), np.uint8) + 20
    vis[moving] = (255, 220, 80)
    top = [Image.fromarray(fr[k].astype(np.uint8)).crop((0, 0, W, 320)) for k in (0, 12, 24, 36)]
    look = Image.new("RGB", (W, 320 * 4 + 30 + H // 2), (255, 255, 255))
    for k, im in enumerate(top):
        look.paste(im, (0, k * 330))
    look.paste(Image.fromarray(vis).resize((W // 2, H // 2), Image.NEAREST), (0, 4 * 330))
    look.paste(Image.fromarray(fr[0].astype(np.uint8)).resize((W // 2, H // 2), Image.NEAREST), (W // 2, 4 * 330))
    look.save(OUT / "look.png")
    (OUT / "audit.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    {"inspect": inspect, "check": check, "render": render}[sys.argv[1]]()
