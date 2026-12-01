"""Bloodridge stage 1 motion, round 2 (18 Nov 2026). Jacob on round 1: "eyes hurt when i see the motion ... find a
better way", then Mark Ferrari's Living Worlds ("this is awesome look at them"), then "go".
What Living Worlds does (its player's own code and data, read 18 Nov): one fixed pixel map, only colours change;
bands of colour laid along the shape rotate slowly (5 to 6.6 steps a second) and blend between neighbours, so nothing
pops; only about 5% of a scene moves. Round 1 broke all three: per pixel random steps (about 2,000 px flipped every
frame), sine rounding jitter on the boats, every banner row wobbling on its own.
Here:
  glows   light bands laid along each shape (rings out of the eclipse, heat out of the doorway, lava up the cracks,
          flame bands up each fire), moving slowly and blended in thirds toward the shape's own brightest colour;
          neighbouring pixels share a phase, so a band passes as one shape. No noise anywhere.
  boats   glide at a constant 1 px every 6 or 8 frames, back and forth, and bob 1 px with 2 s holds.
  banners the whole cloth swings between held poses (bottom 0, 1, 2, 1 px), a gust running left to right.
  stars   three falling stars a loop, drawn streaks; all painted ones removed (the right one was missed in round 1).
Audit: per pixel change counts; outside the fires no pixel may change more than 4 times a second.
python s2_cycle.py render -> cycle/frames/, cycle/stage1-loop.mp4 (2x), cycle/audit.txt, cycle/look.png"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_run as RUN
import s1_params as Q

M = RUN.M
OUT = HERE / "cycle"
(OUT / "frames").mkdir(parents=True, exist_ok=True)
W, H, N, FPS = M.W, M.H, M.N, M.FPS
TAU = 2 * np.pi
M.load_still()
S, R, G, B, LUM = M.S, M.R, M.G, M.B, M.LUM
YY, XX = M.YY, M.XX


class Glow:
    """Colour cycling as Living Worlds does it: every pixel gets a band number from its place along the shape
    (6 bands a wavelength); the light pattern 0, 1/3, 2/3, 1, 2/3, 1/3 shifts one band at a time on a fixed beat, so a
    whole band changes in the same frame and nothing sparkles. Light means a blend toward the shape's own brightest
    colour by `amount`. Round 2a (smooth sine, rounded per pixel) left 9.6% of changes as lone pixels; bands fix that."""

    TRI = np.array([0.0, 1 / 3, 2 / 3, 1.0, 2 / 3, 1 / 3])
    NB = 6

    def __init__(self, name, mask, phase, cycles_per_loop, amount, base=None):
        self.name = name
        self.ys, self.xs = np.nonzero(mask)
        self.c = S[self.ys, self.xs].astype(np.float64)
        lum = self.c @ np.array([0.30, 0.59, 0.11])
        self.top = self.c[np.argmax(lum)]
        self.band = np.floor(phase[self.ys, self.xs] * self.NB).astype(int) % self.NB
        self.k = cycles_per_loop                       # k * 6 divides 96, so every step lands on a whole frame
        assert N % (self.k * self.NB) == 0, (name, self.k)
        self.every = N // (self.k * self.NB)           # frames a step is held
        self.amount = amount if base is None else amount * base[self.ys, self.xs]
        Glow.count = getattr(Glow, "count", 0) + 1     # stagger the beats: shapes step on different frames, so the
        self.off = (Glow.count * 3) % self.every       # stage never ticks all at once (round 2a: up to 13,659 px)

    def apply(self, img, f):
        shift = ((f % N) + self.off) // self.every
        s = self.TRI[(self.band - shift) % self.NB]
        a = (self.amount * s)[:, None]
        img[self.ys, self.xs] = np.round(self.c + (self.top - self.c) * a).astype(np.int32)
        return img


def norm(v):
    v = v.astype(np.float64)
    return (v - v.min()) / max(1e-9, v.max() - v.min())


def glows():
    out = []
    fire = (R > 200) & (G > 90) & (B < 110) & (R > G + 40)
    hot = fire | ((LUM > 170) & (R > B + 60))
    # the eclipse corona: rays only (orange and gold, B low), so the magenta clouds beside it stay still
    cx, cy = Q.ECL_C
    d = np.hypot(XX - cx, YY - cy)
    ray = (R > 140) & (B < 85) & (R > B + 70) & (d >= Q.ECL_R0) & (d <= Q.ECL_R1)
    out.append(Glow("corona", ray, (d - Q.ECL_R0) / 14.0, 4, 0.45))                  # rings flow outward, 2 s each
    # the doorway: heat rolls out from the brazier at its foot
    (x0, y0, x1, y1), _ = Q.EMBERS[0]
    door = M.box(x0, y0, x1, y1) & hot & ~M.box(686, 256, 714, 280)
    dd = np.hypot(XX - 700, YY - 290)
    # bands 6 px wide, one step every 8 frames: the heat rolls outward at 9 px a second
    out.append(Glow("doorway", door, dd / 36.0, 2, 0.35))
    # the lintel's sun and lines breathe as one: six steps of 8 frames, 4 s a breath
    (x0, y0, x1, y1), _ = Q.EMBERS[1]
    lin = M.box(x0, y0, x1, y1) & hot
    out.append(Glow("lintel", lin, np.zeros((H, W)), 2, 0.30))
    # lava creeps up the cracks: bands 4 px tall, one step every 4 frames, 12 px a second
    for (x0, y0, x1, y1), _ in Q.EMBERS[2:]:
        cr = M.box(x0, y0, x1, y1) & hot
        out.append(Glow("cracks", cr, (H - YY) / 24.0, 4, 0.50))
    # flames: bands run up each flame, a step every 2 frames (6 a second, Living Worlds' 6.6), stronger at the tip
    for (x0, y0, x1, y1) in Q.FLAMES:
        b = M.box(x0, y0, x1, y1)
        fl = b & (fire | ((LUM > 200) & (R > B + 40)))
        if not fl.any():
            continue
        ys, xs = np.nonzero(fl)
        h = np.zeros((H, W))
        h[ys, xs] = (ys.max() - ys) / max(1, ys.max() - ys.min())         # 0 at the base, 1 at the tip
        out.append(Glow("flame", fl, -h * 1.5, 8, 0.60, base=0.35 + 0.65 * h))
    return out


class BoatsSteady:
    """Constant speed glide (a triangle, 1 px every 6 or 8 frames) and a 1 px bob held 2 s up, 2 s down."""

    def __init__(self):
        self.b = RUN.BoatsV2(Q)
        self.amp = [4, 3, 3]
        self.off = [0, 32, 64]

    def apply(self, img, f):
        for (ys, xs) in self.b.pix:
            img[ys, xs] = self.b.behind[ys, xs]
        for (ys, xs), a, o in zip(self.b.pix, self.amp, self.off):
            u = ((f + o) % N) / N                                 # 0..1 across the loop
            tri = 1 - abs(2 * u - 1)                              # 0 -> 1 -> 0 at constant speed
            dx = int(np.floor(tri * 2 * a + 0.5)) - a
            dy = 0 if ((f + o) // 24) % 2 == 0 else -1
            img[ys + dy, xs + dx] = S[ys, xs]
        return img


class BannersHeld:
    """Each banner swings as one cloth between held poses: the free end 0, 1, 2, 1 px, 6 frames a pose, a gust
    running left to right (each banner's poses start later the further right it hangs)."""

    POSES = [0, 1, 2, 1]

    def __init__(self):
        self.p = M.Banners(Q)

    def apply(self, img, f):
        P = self.p
        for (ys, xs) in P.p.pix:
            img[ys, xs] = P.p.behind[ys, xs]
        for (ys, xs), (top, bot) in zip(P.p.pix, P.geo):
            lag = int(xs.min() // 120)
            pose = self.POSES[((f // 6) + lag) % 4]
            u = (ys - top) / max(1, bot - top)
            dx = np.floor(pose * u + 0.5).astype(int)
            img[ys, np.clip(xs + dx, 0, W - 1)] = S[ys, xs]
        return img


class StarsAll:
    """Round 1's falling stars, with the painted one at the right edge taken out too."""

    def __init__(self):
        self.s = M.Stars(Q)
        warm = ~RUN.blue_sky()
        boats = np.zeros((H, W), bool)
        for m in RUN.BoatsV2(Q).masks:
            boats |= M.dilate(m, 2)
        extra = M.box(1270, 50, W, 102) & warm & ~boats
        self.s.painted = self.s.painted | M.dilate(extra, 1) & M.box(1270, 50, W, 102) & ~boats
        self.s.clean = M.row_fill(self.s.painted, RUN.blue_sky())

    def apply(self, img, f):
        return self.s.apply(img, f)


def render():
    ls = [BoatsSteady(), StarsAll()] + glows() + [BannersHeld()]
    fr = []
    for f in range(N):
        img = S.copy()
        for L in ls:
            img = L.apply(img, f)
        a = img.clip(0, 255).astype(np.uint8)
        Image.fromarray(a).save(OUT / "frames" / ("f%03d.png" % f))
        fr.append(a.astype(np.int16))
    img = S.copy()
    for L in ls:
        img = L.apply(img, N)
    st = np.stack(fr)
    ch = (st[1:] != st[:-1]).any(3)                               # changed, frame to frame
    ch = np.concatenate([ch, (st[:1] != st[-1:]).any(3)], 0)      # and across the loop join
    count = ch.sum(0)                                             # changes per pixel per 8 s loop
    moving = count > 0
    fire_m = np.zeros((H, W), bool)
    for L in ls:
        if isinstance(L, Glow) and L.name == "flame":
            fire_m[L.ys, L.xs] = True
    rep = ["pixels that move: %.1f%% of the stage (Living Worlds' Mirror Pond: 4.9%%)" % (100 * moving.mean())]
    for name, (x0, y0, x1, y1) in (("sky band y<110", (0, 0, W, 110)), ("gate", (540, 60, 860, 300)),
                                   ("floor y>330", (0, 330, W, H))):
        rep.append("  %s: %.1f%%" % (name, 100 * moving[y0:y1, x0:x1].mean()))
    per_s = count / (N / FPS)
    rep.append("changes a second, worst pixel outside the fires: %.1f (limit 4); inside the fires: %.1f"
               % (per_s[~fire_m].max(), per_s[fire_m].max() if fire_m.any() else 0))
    rep.append("pixels outside the fires over 4 a second: %d" % int((per_s[~fire_m] > 4).sum()))
    per_f = ch.reshape(N, -1).sum(1)
    rep.append("changed px a frame: min %d, median %d, max %d (round 1: 744, 2218, 8227)"
               % (per_f.min(), int(np.median(per_f)), per_f.max()))
    rep.append("loop join: frame %d equals frame 0: %s" % (N, bool((img.clip(0, 255) == fr[0]).all())))
    rep.append("colours across the loop: %d (still %d)" % (len(np.unique(st.reshape(-1, 3), axis=0)),
                                                         len(np.unique(S.reshape(-1, 3), axis=0))))
    mp4 = OUT / "stage1-loop.mp4"
    subprocess.run([M.FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(OUT / "frames" / "f%03d.png"),
                    "-vf", "scale=%d:%d:flags=neighbor" % (2 * W, 2 * H), "-c:v", "libx264", "-crf", "1", "-tune",
                    "animation", "-x264-params", "no-deblock=1", "-pix_fmt", "yuv444p", str(mp4)], check=True)
    rep.append("mp4: %s (%d KB)" % (mp4, mp4.stat().st_size // 1024))
    # look: four frames of the top band, the change count map, a 2x zoom of the gate and eclipse at two frames
    heat = np.zeros((H, W, 3), np.uint8) + 16
    lv = np.clip(per_s / 4.0, 0, 1)
    heat[moving] = np.stack([255 * np.ones_like(lv), 220 * (1 - lv), 60 * (1 - lv)], -1)[moving].astype(np.uint8)
    heat[(per_s > 4) & ~fire_m] = (255, 0, 255)
    tops = [Image.fromarray(fr[k].astype(np.uint8)).crop((0, 0, W, 320)) for k in (0, 12, 24, 36)]
    zoom = [Image.fromarray(fr[k].astype(np.uint8)).crop((540, 0, 1060, 310)).resize((1040, 620), Image.NEAREST)
            for k in (0, 6)]
    look = Image.new("RGB", (W, 4 * 330 + H // 2 + 10 + 620), (255, 255, 255))
    for k, im in enumerate(tops):
        look.paste(im, (0, k * 330))
    look.paste(Image.fromarray(heat).resize((W // 2, H // 2), Image.NEAREST), (0, 4 * 330))
    look.paste(Image.fromarray(fr[0].astype(np.uint8)).resize((W // 2, H // 2), Image.NEAREST), (W // 2, 4 * 330))
    look.paste(zoom[0].crop((0, 0, 680, 620)), (0, 4 * 330 + H // 2 + 10))
    look.paste(zoom[1].crop((0, 0, 680, 620)), (696, 4 * 330 + H // 2 + 10))
    look.save(OUT / "look.png")
    (OUT / "audit.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    render()
